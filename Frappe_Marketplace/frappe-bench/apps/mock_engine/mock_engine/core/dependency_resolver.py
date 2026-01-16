# Copyright (c) 2026, Mock Engine and contributors
# For license information, please see license.txt

"""
Dependency Resolver Module

Provides functions for building a dependency graph from DocType Link fields,
performing topological sorting using Kahn's algorithm, detecting circular
dependencies, and determining the optimal order for mock data generation.

The core algorithm is Kahn's topological sort which processes nodes with
no incoming edges first, ensuring all dependencies are satisfied before
generating data for dependent DocTypes.
"""

import frappe
from frappe import _
from collections import defaultdict, deque
from typing import Dict, List, Set, Tuple, Optional


def build_dependency_graph(doctype_names: List[str], include_non_generatable: bool = False) -> Dict[str, Dict]:
    """
    Build a dependency graph from a list of DocTypes.

    Analyzes Link fields in each DocType to determine dependencies.
    A dependency exists when DocType A has a required Link field to DocType B,
    meaning B must be generated before A.

    Args:
        doctype_names: List of DocType names to include in the graph
        include_non_generatable: If True, include dependencies to non-generatable
            DocTypes (useful for understanding full dependency chain)

    Returns:
        dict: Dependency graph structure:
            {
                "nodes": set of all DocType names in the graph,
                "edges": dict mapping each node to set of its dependencies,
                "reverse_edges": dict mapping each node to set of dependents,
                "in_degree": dict mapping each node to count of incoming edges,
                "dependency_details": dict with detailed dependency info per node
            }
    """
    from mock_engine.mock_engine.core.doctype_analyzer import (
        get_link_dependencies,
        is_generatable
    )

    # Initialize graph structures
    nodes = set(doctype_names)
    edges = defaultdict(set)  # node -> set of dependencies (outgoing edges point to dependencies)
    reverse_edges = defaultdict(set)  # node -> set of dependents
    in_degree = defaultdict(int)  # count of dependencies for each node
    dependency_details = defaultdict(list)  # detailed info about each dependency

    # Build the graph
    for doctype_name in doctype_names:
        # Ensure node exists even if it has no dependencies
        if doctype_name not in edges:
            edges[doctype_name] = set()

        # Get Link dependencies
        dependencies = get_link_dependencies(doctype_name)

        for dep in dependencies:
            linked_doctype = dep.get("linked_doctype")
            if not linked_doctype:
                continue

            # Skip if linked DocType is not in our target list
            # unless include_non_generatable is True
            if linked_doctype not in nodes:
                if include_non_generatable and dep.get("is_generatable", False):
                    # Add the linked DocType to our nodes
                    nodes.add(linked_doctype)
                else:
                    continue

            # Skip self-references
            if linked_doctype == doctype_name:
                continue

            # Only consider required Link fields for hard dependencies
            # Non-required links are soft dependencies (optional)
            is_hard_dependency = dep.get("is_required", False)

            # Record dependency detail
            dependency_details[doctype_name].append({
                "linked_doctype": linked_doctype,
                "fieldname": dep.get("fieldname"),
                "label": dep.get("label"),
                "is_required": is_hard_dependency,
                "from_child_table": dep.get("from_child_table"),
            })

            # Add edge: doctype_name depends on linked_doctype
            # For topological sort, we need to know that linked_doctype must come first
            edges[doctype_name].add(linked_doctype)
            reverse_edges[linked_doctype].add(doctype_name)

    # Calculate in-degree (number of dependencies) for each node
    for node in nodes:
        # in_degree is the number of DocTypes this node depends on
        in_degree[node] = len(edges.get(node, set()))

    return {
        "nodes": nodes,
        "edges": dict(edges),
        "reverse_edges": dict(reverse_edges),
        "in_degree": dict(in_degree),
        "dependency_details": dict(dependency_details),
    }


def topological_sort(graph: Dict) -> Tuple[List[str], bool]:
    """
    Perform topological sort using Kahn's algorithm.

    Processes nodes with no incoming edges (no dependencies) first,
    then removes those nodes and repeats until all nodes are processed
    or a cycle is detected.

    Args:
        graph: Dependency graph from build_dependency_graph()

    Returns:
        tuple: (sorted_list, success)
            - sorted_list: List of DocType names in generation order
                (dependencies first, dependents last)
            - success: True if sort completed (no cycles), False otherwise
    """
    if not graph or not graph.get("nodes"):
        return [], True

    nodes = graph["nodes"].copy() if isinstance(graph["nodes"], set) else set(graph["nodes"])
    edges = {k: v.copy() if isinstance(v, set) else set(v) for k, v in graph.get("edges", {}).items()}
    reverse_edges = {k: v.copy() if isinstance(v, set) else set(v) for k, v in graph.get("reverse_edges", {}).items()}

    # Create mutable in_degree copy
    in_degree = {}
    for node in nodes:
        in_degree[node] = len(edges.get(node, set()))

    # Initialize queue with nodes that have no dependencies (in_degree == 0)
    queue = deque([node for node in nodes if in_degree.get(node, 0) == 0])
    sorted_result = []
    processed_count = 0

    while queue:
        # Get next node with no remaining dependencies
        current = queue.popleft()
        sorted_result.append(current)
        processed_count += 1

        # For each node that depends on current (reverse edges)
        for dependent in reverse_edges.get(current, set()):
            if dependent in in_degree:
                in_degree[dependent] -= 1
                # If all dependencies satisfied, add to queue
                if in_degree[dependent] == 0:
                    queue.append(dependent)

    # If we didn't process all nodes, there's a cycle
    success = processed_count == len(nodes)

    return sorted_result, success


def detect_circular_dependencies(graph: Dict) -> List[List[str]]:
    """
    Detect and return all circular dependencies in the graph.

    Uses depth-first search with recursion stack tracking to find cycles.
    Returns all unique cycles found in the dependency graph.

    Args:
        graph: Dependency graph from build_dependency_graph()

    Returns:
        list: List of cycles, where each cycle is a list of DocType names
            forming the cycle (e.g., ["A", "B", "C", "A"] for A->B->C->A)
    """
    if not graph or not graph.get("nodes"):
        return []

    nodes = graph["nodes"]
    edges = graph.get("edges", {})

    # Track visited nodes and current recursion stack
    visited = set()
    rec_stack = set()
    cycles = []
    path = []

    def dfs(node: str) -> None:
        """DFS to detect cycles."""
        visited.add(node)
        rec_stack.add(node)
        path.append(node)

        for neighbor in edges.get(node, set()):
            if neighbor not in visited:
                dfs(neighbor)
            elif neighbor in rec_stack:
                # Found a cycle - extract it from the path
                cycle_start_idx = path.index(neighbor)
                cycle = path[cycle_start_idx:] + [neighbor]

                # Normalize cycle to avoid duplicates (start from lexicographically smallest)
                min_idx = cycle.index(min(cycle[:-1]))  # Exclude last element (duplicate of first)
                normalized_cycle = cycle[min_idx:-1] + cycle[:min_idx] + [cycle[min_idx]]

                # Check if this cycle already exists
                if normalized_cycle not in cycles:
                    cycles.append(normalized_cycle)

        path.pop()
        rec_stack.remove(node)

    # Run DFS from each unvisited node
    for node in nodes:
        if node not in visited:
            dfs(node)

    return cycles


def get_generation_order(
    doctype_names: List[str],
    break_cycles: bool = False,
    cycle_breaker_strategy: str = "optional_links"
) -> Dict:
    """
    Get the optimal order for generating mock data across DocTypes.

    This is the main entry point for dependency resolution. It builds the
    dependency graph, detects circular dependencies, and returns the
    sorted generation order.

    Args:
        doctype_names: List of DocType names to generate data for
        break_cycles: If True, attempt to break circular dependencies
            using the specified strategy
        cycle_breaker_strategy: Strategy for breaking cycles:
            - "optional_links": Remove optional (non-required) Link dependencies
            - "alphabetical": Remove the alphabetically last dependency in each cycle
            - "manual": Return cycles for manual resolution

    Returns:
        dict: Generation order result:
            {
                "success": bool - True if order was determined successfully,
                "order": list - DocType names in generation order,
                "has_cycles": bool - True if circular dependencies exist,
                "cycles": list - List of detected cycles,
                "broken_links": list - Links that were broken to resolve cycles,
                "warnings": list - Warning messages about the resolution,
                "dependency_graph": dict - The complete dependency graph,
                "dependency_order_map": dict - Maps DocType name to its order index
            }
    """
    if not doctype_names:
        return {
            "success": True,
            "order": [],
            "has_cycles": False,
            "cycles": [],
            "broken_links": [],
            "warnings": [],
            "dependency_graph": {},
            "dependency_order_map": {},
        }

    # Remove duplicates while preserving order
    doctype_names = list(dict.fromkeys(doctype_names))

    # Build the dependency graph
    graph = build_dependency_graph(doctype_names)
    broken_links = []
    warnings = []

    # Detect circular dependencies
    cycles = detect_circular_dependencies(graph)
    has_cycles = len(cycles) > 0

    if has_cycles and break_cycles:
        # Attempt to break cycles
        graph, broken_links, cycle_warnings = _break_cycles(
            graph, cycles, cycle_breaker_strategy
        )
        warnings.extend(cycle_warnings)

        # Re-detect cycles after breaking
        cycles = detect_circular_dependencies(graph)
        has_cycles = len(cycles) > 0

    # Perform topological sort
    sorted_order, sort_success = topological_sort(graph)

    # If sort failed due to remaining cycles, include unsorted nodes at the end
    if not sort_success:
        missing_nodes = set(graph["nodes"]) - set(sorted_order)
        sorted_order.extend(sorted(missing_nodes))
        warnings.append(_("Some DocTypes could not be sorted due to circular dependencies"))

    # Build order map
    dependency_order_map = {dt: idx for idx, dt in enumerate(sorted_order)}

    # Add cycles information to warnings
    if cycles:
        for cycle in cycles:
            cycle_str = " -> ".join(cycle)
            warnings.append(_("Circular dependency detected: {0}").format(cycle_str))

    return {
        "success": sort_success and not has_cycles,
        "order": sorted_order,
        "has_cycles": has_cycles,
        "cycles": cycles,
        "broken_links": broken_links,
        "warnings": warnings,
        "dependency_graph": graph,
        "dependency_order_map": dependency_order_map,
    }


def _break_cycles(
    graph: Dict,
    cycles: List[List[str]],
    strategy: str
) -> Tuple[Dict, List[Dict], List[str]]:
    """
    Attempt to break circular dependencies using the specified strategy.

    Args:
        graph: Dependency graph
        cycles: List of detected cycles
        strategy: Breaking strategy to use

    Returns:
        tuple: (modified_graph, broken_links, warnings)
    """
    broken_links = []
    warnings = []

    # Create mutable copies
    edges = {k: v.copy() if isinstance(v, set) else set(v) for k, v in graph.get("edges", {}).items()}
    reverse_edges = {k: v.copy() if isinstance(v, set) else set(v) for k, v in graph.get("reverse_edges", {}).items()}
    dependency_details = dict(graph.get("dependency_details", {}))

    if strategy == "optional_links":
        # Remove optional (non-required) links that are part of cycles
        for cycle in cycles:
            for i, node in enumerate(cycle[:-1]):
                next_node = cycle[i + 1]

                # Check if there's a non-required link from node to next_node
                details = dependency_details.get(node, [])
                for detail in details:
                    if detail.get("linked_doctype") == next_node and not detail.get("is_required"):
                        # Remove this edge
                        if next_node in edges.get(node, set()):
                            edges[node].discard(next_node)
                            if node in reverse_edges.get(next_node, set()):
                                reverse_edges[next_node].discard(node)

                            broken_links.append({
                                "from": node,
                                "to": next_node,
                                "fieldname": detail.get("fieldname"),
                                "reason": "optional_link_in_cycle"
                            })
                            warnings.append(
                                _("Broke optional link from {0} to {1} ({2}) to resolve cycle").format(
                                    node, next_node, detail.get("fieldname", "unknown")
                                )
                            )
                            break

    elif strategy == "alphabetical":
        # Remove the alphabetically last edge in each cycle
        for cycle in cycles:
            if len(cycle) < 2:
                continue

            # Find the alphabetically last edge (node -> next_node)
            edges_in_cycle = []
            for i, node in enumerate(cycle[:-1]):
                next_node = cycle[i + 1]
                edges_in_cycle.append((node, next_node))

            # Sort by source node, then target node, and pick the last
            edges_in_cycle.sort(key=lambda e: (e[0], e[1]))
            edge_to_break = edges_in_cycle[-1]
            from_node, to_node = edge_to_break

            if to_node in edges.get(from_node, set()):
                edges[from_node].discard(to_node)
                if from_node in reverse_edges.get(to_node, set()):
                    reverse_edges[to_node].discard(from_node)

                # Find fieldname from details
                fieldname = "unknown"
                for detail in dependency_details.get(from_node, []):
                    if detail.get("linked_doctype") == to_node:
                        fieldname = detail.get("fieldname", "unknown")
                        break

                broken_links.append({
                    "from": from_node,
                    "to": to_node,
                    "fieldname": fieldname,
                    "reason": "alphabetical_cycle_break"
                })
                warnings.append(
                    _("Broke link from {0} to {1} to resolve cycle (alphabetical strategy)").format(
                        from_node, to_node
                    )
                )

    elif strategy == "manual":
        # Don't break anything, just report
        warnings.append(_("Manual resolution required for {0} circular dependencies").format(len(cycles)))

    # Recalculate in_degree
    in_degree = {}
    for node in graph["nodes"]:
        in_degree[node] = len(edges.get(node, set()))

    modified_graph = {
        "nodes": graph["nodes"],
        "edges": edges,
        "reverse_edges": reverse_edges,
        "in_degree": in_degree,
        "dependency_details": dependency_details,
    }

    return modified_graph, broken_links, warnings


def get_dependency_chain(doctype_name: str, graph: Dict, max_depth: int = 10) -> List[str]:
    """
    Get the full dependency chain for a single DocType.

    Performs a depth-first traversal to find all DocTypes that must be
    generated before the specified DocType.

    Args:
        doctype_name: The DocType to get dependencies for
        graph: Dependency graph from build_dependency_graph()
        max_depth: Maximum traversal depth to prevent infinite loops

    Returns:
        list: DocType names in dependency order (deepest dependencies first)
    """
    if not graph or doctype_name not in graph.get("nodes", set()):
        return [doctype_name]

    edges = graph.get("edges", {})
    visited = set()
    result = []

    def dfs(node: str, depth: int) -> None:
        if depth > max_depth or node in visited:
            return

        visited.add(node)

        # First visit all dependencies
        for dep in edges.get(node, set()):
            dfs(dep, depth + 1)

        result.append(node)

    dfs(doctype_name, 0)
    return result


def validate_generation_order(order: List[str], graph: Dict) -> Dict:
    """
    Validate that a generation order satisfies all dependencies.

    Checks that for each DocType in the order, all its dependencies
    appear earlier in the order.

    Args:
        order: Proposed generation order
        graph: Dependency graph

    Returns:
        dict: Validation result:
            {
                "valid": bool - True if order is valid,
                "violations": list - List of dependency violations,
                "warnings": list - Warning messages
            }
    """
    if not order or not graph:
        return {"valid": True, "violations": [], "warnings": []}

    edges = graph.get("edges", {})
    position = {dt: idx for idx, dt in enumerate(order)}
    violations = []
    warnings = []

    for doctype in order:
        pos = position[doctype]
        dependencies = edges.get(doctype, set())

        for dep in dependencies:
            if dep not in position:
                warnings.append(
                    _("Dependency {0} of {1} not in generation order").format(dep, doctype)
                )
            elif position[dep] > pos:
                violations.append({
                    "doctype": doctype,
                    "dependency": dep,
                    "doctype_position": pos,
                    "dependency_position": position[dep],
                    "message": _("{0} depends on {1} but {1} comes after {0}").format(doctype, dep)
                })

    return {
        "valid": len(violations) == 0,
        "violations": violations,
        "warnings": warnings,
    }


def get_independent_doctypes(doctype_names: List[str]) -> List[str]:
    """
    Get DocTypes that have no dependencies on other DocTypes in the list.

    These DocTypes can be generated first without waiting for any other
    DocType to be generated.

    Args:
        doctype_names: List of DocType names to analyze

    Returns:
        list: DocType names with no dependencies
    """
    if not doctype_names:
        return []

    graph = build_dependency_graph(doctype_names)
    edges = graph.get("edges", {})

    independent = [
        dt for dt in doctype_names
        if len(edges.get(dt, set())) == 0
    ]

    return independent


def get_generation_batches(doctype_names: List[str]) -> List[List[str]]:
    """
    Group DocTypes into batches that can be generated in parallel.

    Each batch contains DocTypes whose dependencies are satisfied by
    previous batches. DocTypes within the same batch have no dependencies
    on each other and can be generated concurrently.

    Args:
        doctype_names: List of DocType names

    Returns:
        list: List of batches, where each batch is a list of DocType names
            that can be generated in parallel
    """
    if not doctype_names:
        return []

    result = get_generation_order(doctype_names, break_cycles=True)

    if not result.get("success"):
        # If there are unresolved cycles, return single-item batches
        return [[dt] for dt in result.get("order", doctype_names)]

    graph = result.get("dependency_graph", {})
    edges = graph.get("edges", {})
    order = result.get("order", [])

    batches = []
    remaining = set(order)
    generated = set()

    while remaining:
        # Find all DocTypes whose dependencies are all in generated set
        current_batch = []
        for dt in order:
            if dt not in remaining:
                continue

            deps = edges.get(dt, set())
            if deps.issubset(generated):
                current_batch.append(dt)

        if not current_batch:
            # Shouldn't happen if topological sort succeeded, but handle it
            current_batch = [next(iter(remaining))]

        batches.append(current_batch)
        for dt in current_batch:
            remaining.discard(dt)
            generated.add(dt)

    return batches
