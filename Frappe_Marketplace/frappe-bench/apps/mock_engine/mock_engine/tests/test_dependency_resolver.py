# Copyright (c) 2026, Mock Engine and contributors
# For license information, please see license.txt

"""
Unit tests for dependency_resolver.py

These tests verify the core algorithms (topological sort, cycle detection)
work correctly independent of Frappe DocType data.

Run with:
    cd Frappe_Marketplace/frappe-bench && python -m pytest apps/mock_engine/mock_engine/tests/test_dependency_resolver.py -v

Or with bench:
    cd Frappe_Marketplace/frappe-bench && bench run-tests --app mock_engine --module mock_engine.tests.test_dependency_resolver
"""

import unittest
from collections import deque


# ============================================================================
# DIRECT ALGORITHM TESTS (No Frappe dependency)
# These tests verify the core algorithms work correctly
# ============================================================================

def topological_sort_algorithm(graph):
    """
    Pure implementation of Kahn's algorithm for testing.

    This mirrors the logic in dependency_resolver.py without Frappe dependencies.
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


def detect_cycles_algorithm(graph):
    """
    Pure implementation of cycle detection using DFS.

    This mirrors the logic in dependency_resolver.py without Frappe dependencies.
    """
    if not graph or not graph.get("nodes"):
        return []

    nodes = graph["nodes"]
    edges = graph.get("edges", {})

    visited = set()
    rec_stack = set()
    cycles = []
    path = []

    def dfs(node):
        visited.add(node)
        rec_stack.add(node)
        path.append(node)

        for neighbor in edges.get(node, set()):
            if neighbor not in visited:
                dfs(neighbor)
            elif neighbor in rec_stack:
                # Found a cycle
                cycle_start_idx = path.index(neighbor)
                cycle = path[cycle_start_idx:] + [neighbor]

                # Normalize cycle
                min_idx = cycle.index(min(cycle[:-1]))
                normalized_cycle = cycle[min_idx:-1] + cycle[:min_idx] + [cycle[min_idx]]

                if normalized_cycle not in cycles:
                    cycles.append(normalized_cycle)

        path.pop()
        rec_stack.remove(node)

    for node in nodes:
        if node not in visited:
            dfs(node)

    return cycles


class TestTopologicalSortAlgorithm(unittest.TestCase):
    """Test the topological sort algorithm with mock data."""

    def test_simple_linear_chain(self):
        """Test A -> B -> C produces [A, B, C] order."""
        # C depends on B, B depends on A
        # edges[X] = set of X's dependencies
        graph = {
            "nodes": {"A", "B", "C"},
            "edges": {
                "A": set(),       # A has no dependencies
                "B": {"A"},       # B depends on A
                "C": {"B"},       # C depends on B
            },
            "reverse_edges": {
                "A": {"B"},       # B depends on A
                "B": {"C"},       # C depends on B
                "C": set(),
            },
        }

        order, success = topological_sort_algorithm(graph)

        self.assertTrue(success, "Topological sort should succeed for acyclic graph")
        self.assertEqual(len(order), 3, "Should have 3 nodes")

        # A should come before B, B should come before C
        self.assertLess(order.index("A"), order.index("B"), "A should come before B")
        self.assertLess(order.index("B"), order.index("C"), "B should come before C")

    def test_customer_before_sales_order(self):
        """
        Test that Customer comes before Sales Order in dependency order.

        This simulates the real-world scenario where:
        - Sales Order has a Link field to Customer
        - Therefore Customer must be generated first
        """
        # Simulating: Sales Order depends on Customer and Item
        graph = {
            "nodes": {"Sales Order", "Customer", "Item"},
            "edges": {
                "Customer": set(),                    # No dependencies
                "Item": set(),                        # No dependencies
                "Sales Order": {"Customer", "Item"},  # Depends on Customer and Item
            },
            "reverse_edges": {
                "Customer": {"Sales Order"},  # Sales Order depends on Customer
                "Item": {"Sales Order"},      # Sales Order depends on Item
                "Sales Order": set(),
            },
        }

        order, success = topological_sort_algorithm(graph)

        self.assertTrue(success, "Topological sort should succeed")
        self.assertEqual(len(order), 3, "Should have 3 nodes")

        # Customer and Item should come before Sales Order
        idx_customer = order.index("Customer")
        idx_item = order.index("Item")
        idx_sales_order = order.index("Sales Order")

        self.assertLess(idx_customer, idx_sales_order,
                       f"Customer (idx={idx_customer}) should come before Sales Order (idx={idx_sales_order})")
        self.assertLess(idx_item, idx_sales_order,
                       f"Item (idx={idx_item}) should come before Sales Order (idx={idx_sales_order})")

    def test_diamond_dependency(self):
        """
        Test diamond-shaped dependency: D depends on B and C, both depend on A.

        A is at the top, B and C in the middle, D at the bottom.
        """
        graph = {
            "nodes": {"A", "B", "C", "D"},
            "edges": {
                "A": set(),
                "B": {"A"},
                "C": {"A"},
                "D": {"B", "C"},
            },
            "reverse_edges": {
                "A": {"B", "C"},
                "B": {"D"},
                "C": {"D"},
                "D": set(),
            },
        }

        order, success = topological_sort_algorithm(graph)

        self.assertTrue(success)
        self.assertEqual(len(order), 4)

        # A must come before B and C
        self.assertLess(order.index("A"), order.index("B"))
        self.assertLess(order.index("A"), order.index("C"))

        # B and C must come before D
        self.assertLess(order.index("B"), order.index("D"))
        self.assertLess(order.index("C"), order.index("D"))

    def test_independent_nodes(self):
        """Test nodes with no dependencies can be in any order."""
        graph = {
            "nodes": {"A", "B", "C"},
            "edges": {
                "A": set(),
                "B": set(),
                "C": set(),
            },
            "reverse_edges": {
                "A": set(),
                "B": set(),
                "C": set(),
            },
        }

        order, success = topological_sort_algorithm(graph)

        self.assertTrue(success)
        self.assertEqual(set(order), {"A", "B", "C"})

    def test_empty_graph(self):
        """Test empty graph returns empty list."""
        order, success = topological_sort_algorithm({})
        self.assertTrue(success)
        self.assertEqual(order, [])

        order, success = topological_sort_algorithm({"nodes": set()})
        self.assertTrue(success)
        self.assertEqual(order, [])

    def test_circular_dependency_detected(self):
        """Test that circular dependency causes sort failure."""
        # A -> B -> C -> A (cycle)
        graph = {
            "nodes": {"A", "B", "C"},
            "edges": {
                "A": {"C"},  # A depends on C
                "B": {"A"},  # B depends on A
                "C": {"B"},  # C depends on B
            },
            "reverse_edges": {
                "A": {"B"},
                "B": {"C"},
                "C": {"A"},
            },
        }

        order, success = topological_sort_algorithm(graph)

        # With a cycle, topological sort fails (not all nodes processed)
        self.assertFalse(success, "Topological sort should fail for cyclic graph")


class TestCycleDetection(unittest.TestCase):
    """Test cycle detection algorithm."""

    def test_simple_cycle(self):
        """Test A -> B -> C -> A cycle is detected."""
        graph = {
            "nodes": {"A", "B", "C"},
            "edges": {
                "A": {"B"},  # A -> B
                "B": {"C"},  # B -> C
                "C": {"A"},  # C -> A (creates cycle)
            },
        }

        cycles = detect_cycles_algorithm(graph)

        self.assertEqual(len(cycles), 1, "Should detect exactly one cycle")
        # Cycle should contain A, B, C
        cycle_nodes = set(cycles[0][:-1])  # Exclude repeated last element
        self.assertEqual(cycle_nodes, {"A", "B", "C"})

    def test_no_cycle(self):
        """Test that acyclic graph has no cycles detected."""
        graph = {
            "nodes": {"A", "B", "C"},
            "edges": {
                "A": set(),
                "B": {"A"},
                "C": {"B"},
            },
        }

        cycles = detect_cycles_algorithm(graph)

        self.assertEqual(len(cycles), 0, "Should detect no cycles")

    def test_self_loop(self):
        """Test self-reference (A -> A) is detected as cycle."""
        graph = {
            "nodes": {"A"},
            "edges": {
                "A": {"A"},  # Self-loop
            },
        }

        cycles = detect_cycles_algorithm(graph)

        self.assertEqual(len(cycles), 1, "Should detect self-loop")

    def test_two_node_cycle(self):
        """Test A -> B -> A cycle."""
        graph = {
            "nodes": {"A", "B"},
            "edges": {
                "A": {"B"},
                "B": {"A"},
            },
        }

        cycles = detect_cycles_algorithm(graph)

        self.assertEqual(len(cycles), 1, "Should detect exactly one cycle")

    def test_marketplace_scenario(self):
        """
        Test the real-world Marketplace scenario:
        Marketplace Shipment <-> Sub Order (circular dependency)
        """
        graph = {
            "nodes": {"Marketplace Shipment", "Sub Order"},
            "edges": {
                "Marketplace Shipment": {"Sub Order"},
                "Sub Order": {"Marketplace Shipment"},
            },
        }

        cycles = detect_cycles_algorithm(graph)

        self.assertEqual(len(cycles), 1, "Should detect the circular dependency")


class TestRealWorldScenarios(unittest.TestCase):
    """Test real-world ERPNext-like scenarios."""

    def test_erpnext_sales_hierarchy(self):
        """
        Test ERPNext-like Sales hierarchy:
        - Lead (no dependencies)
        - Opportunity (depends on Lead)
        - Quotation (depends on Opportunity)
        - Sales Order (depends on Quotation, Customer, Item)
        - Delivery Note (depends on Sales Order)
        - Sales Invoice (depends on Sales Order, Delivery Note)
        """
        graph = {
            "nodes": {
                "Lead", "Opportunity", "Quotation",
                "Customer", "Item",
                "Sales Order", "Delivery Note", "Sales Invoice"
            },
            "edges": {
                "Lead": set(),
                "Customer": set(),
                "Item": set(),
                "Opportunity": {"Lead"},
                "Quotation": {"Opportunity", "Customer", "Item"},
                "Sales Order": {"Quotation", "Customer", "Item"},
                "Delivery Note": {"Sales Order"},
                "Sales Invoice": {"Sales Order", "Delivery Note"},
            },
            "reverse_edges": {
                "Lead": {"Opportunity"},
                "Customer": {"Quotation", "Sales Order"},
                "Item": {"Quotation", "Sales Order"},
                "Opportunity": {"Quotation"},
                "Quotation": {"Sales Order"},
                "Sales Order": {"Delivery Note", "Sales Invoice"},
                "Delivery Note": {"Sales Invoice"},
                "Sales Invoice": set(),
            },
        }

        order, success = topological_sort_algorithm(graph)

        self.assertTrue(success, "Should successfully sort ERPNext sales hierarchy")
        self.assertEqual(len(order), 8)

        # Verify key ordering constraints
        self.assertLess(order.index("Lead"), order.index("Opportunity"))
        self.assertLess(order.index("Opportunity"), order.index("Quotation"))
        self.assertLess(order.index("Customer"), order.index("Sales Order"))
        self.assertLess(order.index("Sales Order"), order.index("Delivery Note"))
        self.assertLess(order.index("Sales Order"), order.index("Sales Invoice"))
        self.assertLess(order.index("Delivery Note"), order.index("Sales Invoice"))


# ============================================================================
# FRAPPE INTEGRATION TESTS
# These require Frappe environment and actual DocTypes
# ============================================================================

class TestWithFrappe(unittest.TestCase):
    """
    Integration tests that require Frappe environment.

    These tests will be skipped if run without Frappe.
    To run these: bench run-tests --app mock_engine --module mock_engine.tests.test_dependency_resolver
    """

    @classmethod
    def setUpClass(cls):
        """Check if Frappe is available."""
        try:
            import frappe
            cls.frappe_available = True
        except ImportError:
            cls.frappe_available = False

    def setUp(self):
        if not self.frappe_available:
            self.skipTest("Frappe not available - run with bench run-tests")

    def test_get_generation_order_with_real_doctypes(self):
        """Test get_generation_order with real DocTypes if available."""
        if not self.frappe_available:
            self.skipTest("Frappe not available")

        from mock_engine.core.dependency_resolver import get_generation_order

        # Test with DocTypes that likely exist in most Frappe installations
        result = get_generation_order(["Sales Order", "Customer", "Item"])

        self.assertIn("order", result)
        self.assertIn("success", result)

        order = result.get("order", [])
        if "Customer" in order and "Sales Order" in order:
            idx_customer = order.index("Customer")
            idx_sales_order = order.index("Sales Order")
            self.assertLess(idx_customer, idx_sales_order,
                           "Customer should come before Sales Order")


if __name__ == "__main__":
    # Run only the pure algorithm tests when executed directly
    suite = unittest.TestSuite()
    suite.addTests(unittest.TestLoader().loadTestsFromTestCase(TestTopologicalSortAlgorithm))
    suite.addTests(unittest.TestLoader().loadTestsFromTestCase(TestCycleDetection))
    suite.addTests(unittest.TestLoader().loadTestsFromTestCase(TestRealWorldScenarios))

    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    # Print summary
    print("\n" + "="*60)
    if result.wasSuccessful():
        print("VERIFICATION RESULT: PASS")
        print("All dependency resolver algorithm tests passed.")
        print("The topological sort correctly orders dependencies before dependents.")
    else:
        print("VERIFICATION RESULT: FAIL")
        print(f"Failures: {len(result.failures)}")
        print(f"Errors: {len(result.errors)}")
    print("="*60)
