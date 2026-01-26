# Copyright (c) 2026, Mock Engine and contributors
# For license information, please see license.txt

"""
Data Manager Module

This module orchestrates the mock data generation process, coordinating
between the doctype analyzer, dependency resolver, generators, and
progress tracker to create realistic mock data for Frappe DocTypes.

Main Functions:
- execute_generation: Main entry point for background job execution
- create_record: Create a single mock document
- delete_mock_data: Delete mock data by request ID
- rollback_generation: Rollback a generation request

Features:
- Topological sorting for dependency resolution
- AI-powered data generation with Gemini fallback to field generators
- Progress tracking with realtime events
- Transaction management with savepoints for partial rollback
- Child table data generation
- Image attachment support
"""

import time
import traceback
import uuid
from typing import Any, Dict, List, Optional, Set, Tuple

import frappe
from frappe import _
from frappe.utils import now_datetime

# Import LinkResolver and CreatedRecordsCache for Link field resolution
from mock_engine.core.link_resolver import (
    CreatedRecordsCache,
    LinkResolver,
    resolve_all_links_in_data,
)


# =============================================================================
# CIRCULAR DEPENDENCY HANDLER
# =============================================================================


class CircularDependencyHandler:
    """
    Handles two-pass creation strategy for DocTypes with circular dependencies.

    When DocTypes have circular Link references (e.g., Marketplace Shipment <-> Sub Order),
    standard single-pass creation fails because each DocType requires the other to exist.

    The two-pass strategy solves this:
    - Pass 1: Create records with circular Link fields as NULL/deferred
    - Pass 2: Update records with resolved circular references

    Example:
        >>> handler = CircularDependencyHandler()
        >>> handler.register_cycle({"Marketplace Shipment", "Sub Order"})
        >>> handler.is_in_cycle("Marketplace Shipment")
        True
        >>> # Pass 1: Create with deferred links
        >>> doc_name = handler.create_with_deferred_links(
        ...     doctype="Marketplace Shipment",
        ...     data={"title": "Test"},
        ...     deferred_fields=["sub_order"]
        ... )
        >>> handler.add_deferred_update("Marketplace Shipment", doc_name, "sub_order", "SUB-001")
        >>> # Pass 2: Apply deferred updates
        >>> handler.apply_deferred_updates()

    Attributes:
        cycles: Set of frozensets representing detected cycles
        doctypes_in_cycles: Set of all DocType names that are part of any cycle
        deferred_updates: List of pending updates to apply in Pass 2
        created_records: Dict mapping DocType -> list of created record names
    """

    def __init__(self):
        """Initialize the circular dependency handler."""
        self.cycles: Set[frozenset] = set()
        self.doctypes_in_cycles: Set[str] = set()
        self.deferred_updates: List[Dict[str, Any]] = []
        self.created_records: Dict[str, List[str]] = {}
        self._pass_number: int = 1

    def register_cycle(self, cycle: Set[str]) -> None:
        """
        Register a detected circular dependency cycle.

        Args:
            cycle: Set of DocType names that form a cycle

        Example:
            >>> handler.register_cycle({"Marketplace Shipment", "Sub Order"})
        """
        if not cycle or len(cycle) < 2:
            return

        frozen_cycle = frozenset(cycle)
        self.cycles.add(frozen_cycle)
        self.doctypes_in_cycles.update(cycle)

    def register_cycles_from_resolver(self, cycles: List[List[str]]) -> None:
        """
        Register multiple cycles from dependency resolver output.

        Args:
            cycles: List of cycles, where each cycle is a list of DocType names

        Example:
            >>> handler.register_cycles_from_resolver([
            ...     ["Marketplace Shipment", "Sub Order"],
            ...     ["A", "B", "C"]
            ... ])
        """
        for cycle in cycles:
            if cycle:
                self.register_cycle(set(cycle))

    def is_in_cycle(self, doctype: str) -> bool:
        """
        Check if a DocType is part of any circular dependency.

        Args:
            doctype: DocType name to check

        Returns:
            True if the DocType is in a cycle, False otherwise
        """
        return doctype in self.doctypes_in_cycles

    def get_cycle_partners(self, doctype: str) -> Set[str]:
        """
        Get all DocTypes that share a cycle with the given DocType.

        Args:
            doctype: DocType name

        Returns:
            Set of DocType names in the same cycle(s), excluding the input DocType
        """
        partners = set()
        for cycle in self.cycles:
            if doctype in cycle:
                partners.update(cycle)
        partners.discard(doctype)
        return partners

    def get_deferred_link_fields(
        self,
        doctype: str,
        link_fields: List[Dict[str, Any]]
    ) -> Tuple[List[str], List[str]]:
        """
        Determine which Link fields should be deferred vs immediate.

        For DocTypes in a cycle, Link fields pointing to other cycle members
        should be deferred (set to NULL in Pass 1, updated in Pass 2).
        Required Link fields pointing outside the cycle should be resolved immediately.

        Args:
            doctype: The DocType being created
            link_fields: List of Link field metadata dicts

        Returns:
            Tuple of (deferred_fieldnames, immediate_fieldnames)

        Example:
            >>> deferred, immediate = handler.get_deferred_link_fields(
            ...     "Marketplace Shipment",
            ...     [{"fieldname": "sub_order", "link_doctype": "Sub Order", "reqd": False}]
            ... )
            >>> deferred
            ['sub_order']
        """
        deferred = []
        immediate = []

        if not self.is_in_cycle(doctype):
            # Not in a cycle - all links are immediate
            return [], [f.get("fieldname") for f in link_fields if f.get("fieldname")]

        cycle_partners = self.get_cycle_partners(doctype)

        for field in link_fields:
            fieldname = field.get("fieldname")
            if not fieldname:
                continue

            # Check if this link points to a cycle partner
            link_doctype = field.get("link_doctype") or field.get("options")
            if link_doctype in cycle_partners:
                # Optional links to cycle partners are deferred
                # Required links to cycle partners are problematic - log warning
                if field.get("reqd"):
                    frappe.log_error(
                        message=_(
                            "Required Link field {0}.{1} points to cycle partner {2}. "
                            "This may cause issues. Consider making it optional."
                        ).format(doctype, fieldname, link_doctype),
                        title=_("Circular Dependency Warning")
                    )
                deferred.append(fieldname)
            else:
                immediate.append(fieldname)

        return deferred, immediate

    def create_with_deferred_links(
        self,
        doctype: str,
        data: Dict[str, Any],
        deferred_fields: List[str],
        request_id: Optional[str] = None,
    ) -> Optional[str]:
        """
        Create a document with circular Link fields deferred (set to NULL).

        This is Pass 1 of the two-pass creation strategy.

        Args:
            doctype: DocType name
            data: Generated data dictionary
            deferred_fields: List of fieldnames to defer (set to NULL)
            request_id: Optional request ID for logging

        Returns:
            Created document name, or None if creation failed

        Example:
            >>> doc_name = handler.create_with_deferred_links(
            ...     doctype="Marketplace Shipment",
            ...     data={"title": "Test", "sub_order": "SUB-001"},
            ...     deferred_fields=["sub_order"]
            ... )
        """
        try:
            # Create document with deferred fields removed
            doc = frappe.new_doc(doctype)

            for fieldname, value in data.items():
                if fieldname in deferred_fields:
                    continue  # Skip deferred fields
                if hasattr(doc, fieldname) and value is not None:
                    field_meta = doc.meta.get_field(fieldname)
                    if field_meta and field_meta.fieldtype == "Table":
                        continue  # Skip Table fields - handled separately
                    try:
                        setattr(doc, fieldname, value)
                    except Exception:
                        pass

            # Insert with deferred links as NULL
            doc.flags.ignore_permissions = True
            doc.flags.ignore_mandatory = True
            doc.insert()

            # Track created record
            if doctype not in self.created_records:
                self.created_records[doctype] = []
            self.created_records[doctype].append(doc.name)

            # Store deferred values for Pass 2
            for fieldname in deferred_fields:
                if fieldname in data and data[fieldname]:
                    self.add_deferred_update(
                        doctype=doctype,
                        doc_name=doc.name,
                        fieldname=fieldname,
                        value=data[fieldname]
                    )

            frappe.db.commit()
            return doc.name

        except Exception as e:
            frappe.log_error(
                message=traceback.format_exc(),
                title=_("Two-Pass Creation Error (Pass 1): {0}").format(doctype)
            )
            return None

    def add_deferred_update(
        self,
        doctype: str,
        doc_name: str,
        fieldname: str,
        value: Any
    ) -> None:
        """
        Queue a deferred update for Pass 2.

        Args:
            doctype: DocType name
            doc_name: Document name to update
            fieldname: Field to update
            value: Value to set
        """
        self.deferred_updates.append({
            "doctype": doctype,
            "doc_name": doc_name,
            "fieldname": fieldname,
            "value": value,
        })

    def add_pending_circular_link(
        self,
        doctype: str,
        doc_name: str,
        fieldname: str,
        target_doctype: str
    ) -> None:
        """
        Add a pending circular link to be resolved in Pass 2.

        The actual value will be resolved from created_records when
        apply_deferred_updates() is called.

        Args:
            doctype: DocType of the document to update
            doc_name: Name of the document to update
            fieldname: Link field to update
            target_doctype: DocType to link to (value will be resolved from created_records)
        """
        self.deferred_updates.append({
            "doctype": doctype,
            "doc_name": doc_name,
            "fieldname": fieldname,
            "target_doctype": target_doctype,
            "resolve_from_created": True,
        })

    def apply_deferred_updates(self) -> Dict[str, Any]:
        """
        Apply all deferred updates (Pass 2 of two-pass creation).

        Updates all documents that had circular Link fields deferred in Pass 1.

        Returns:
            Dict with:
                - success: bool
                - updated_count: int
                - errors: List of error messages

        Example:
            >>> result = handler.apply_deferred_updates()
            >>> result["success"]
            True
            >>> result["updated_count"]
            5
        """
        self._pass_number = 2
        updated_count = 0
        errors = []

        for update in self.deferred_updates:
            try:
                doctype = update["doctype"]
                doc_name = update["doc_name"]
                fieldname = update["fieldname"]

                # Resolve value if needed
                if update.get("resolve_from_created"):
                    target_doctype = update["target_doctype"]
                    records = self.created_records.get(target_doctype, [])
                    if records:
                        import random
                        value = random.choice(records)
                    else:
                        # Skip if no records created for target
                        continue
                else:
                    value = update["value"]

                # Update the document
                doc = frappe.get_doc(doctype, doc_name)
                setattr(doc, fieldname, value)
                doc.flags.ignore_permissions = True
                doc.flags.ignore_mandatory = True
                doc.save()
                updated_count += 1

                frappe.db.commit()

            except Exception as e:
                error_msg = _(
                    "Failed to apply deferred update {0}.{1}.{2}: {3}"
                ).format(
                    update.get("doctype"),
                    update.get("doc_name"),
                    update.get("fieldname"),
                    str(e)
                )
                errors.append(error_msg)
                frappe.log_error(
                    message=traceback.format_exc(),
                    title=_("Two-Pass Creation Error (Pass 2)")
                )

        return {
            "success": len(errors) == 0,
            "updated_count": updated_count,
            "errors": errors,
        }

    def get_created_record(self, doctype: str) -> Optional[str]:
        """
        Get a random created record for a DocType.

        Useful for resolving circular links during Pass 2.

        Args:
            doctype: DocType name

        Returns:
            Random document name, or None if no records exist
        """
        records = self.created_records.get(doctype, [])
        if not records:
            return None
        import random
        return random.choice(records)

    def has_deferred_updates(self) -> bool:
        """Check if there are pending deferred updates."""
        return len(self.deferred_updates) > 0

    def clear(self) -> None:
        """Reset the handler state for a new generation run."""
        self.cycles.clear()
        self.doctypes_in_cycles.clear()
        self.deferred_updates.clear()
        self.created_records.clear()
        self._pass_number = 1

    @property
    def pass_number(self) -> int:
        """Get the current pass number (1 or 2)."""
        return self._pass_number

    def __repr__(self) -> str:
        """Return string representation."""
        return (
            f"CircularDependencyHandler("
            f"cycles={len(self.cycles)}, "
            f"doctypes={len(self.doctypes_in_cycles)}, "
            f"deferred_updates={len(self.deferred_updates)})"
        )


# =============================================================================
# MAIN EXECUTION FUNCTION
# =============================================================================


def execute_generation(request_id: str) -> Dict[str, Any]:
    """
    Execute mock data generation for a request.

    This is the main entry point called by the background job when
    a Mock Generation Request is submitted. It orchestrates the entire
    generation process including:
    1. Loading and validating the request
    2. Building dependency graph and determining generation order
    3. Generating data for each DocType in order
    4. Tracking progress and updating the request
    5. Handling errors and partial failures

    Args:
        request_id: The Mock Generation Request document name

    Returns:
        dict: Result with:
            - success: bool
            - records_created: int
            - errors: int
            - execution_time: float
            - error_message: Optional str
    """
    start_time = time.time()
    records_created = 0
    errors = 0
    error_message = None

    try:
        # Load the request document
        request_doc = frappe.get_doc("Mock Generation Request", request_id)

        # Check if request was cancelled
        if request_doc.status == "Cancelled":
            return {
                "success": False,
                "records_created": 0,
                "errors": 0,
                "execution_time": 0,
                "error_message": _("Request was cancelled")
            }

        # Update status to Processing
        request_doc.set_status("Processing")
        request_doc.update_progress(0, _("Starting generation..."))

        # Import dependencies here to avoid circular imports
        from mock_engine.core.doctype_analyzer import (
            get_doctype_fields,
            analyze_doctype
        )
        from mock_engine.core.dependency_resolver import (
            get_generation_order
        )
        from mock_engine.core.progress_tracker import (
            ProgressTracker,
            emit_progress,
            emit_error
        )
        from mock_engine.core.gemini_generator import (
            GenerationConfig,
            get_generation_config_from_request
        )

        # Get enabled DocType configs
        enabled_configs = request_doc.get_enabled_doctype_configs()
        
        # If no specific configs, auto-discover DocTypes from target_app
        if not enabled_configs:
            from mock_engine.core.doctype_analyzer import get_app_doctypes
            target_app = request_doc.target_app
            app_doctypes = get_app_doctypes(target_app)
            
            # Filter only generatable DocTypes (not single, not table)
            default_record_count = frappe.db.get_single_value("Mock Engine Settings", "default_record_count") or 10
            
            # Create a simple config-like structure for each DocType
            class SimpleConfig:
                def __init__(self, doctype_name, record_count):
                    self.doctype_link = doctype_name
                    self.record_count = record_count
                    self.include_attachments = False
                    self.include_comments = False
                    self.custom_prompt = None
                    self.enabled = True
                    self.child_table_min = 1
                    self.child_table_max = 3
                    self.use_ai_generation = True
                    self.skip_validation = False
                def get(self, key, default=None):
                    return getattr(self, key, default)
            
            enabled_configs = []
            for dt_info in app_doctypes:
                if not dt_info.get("is_single") and not dt_info.get("istable"):
                    enabled_configs.append(SimpleConfig(dt_info["name"], default_record_count))
            
            if not enabled_configs:
                request_doc.mark_completed(execution_time=time.time() - start_time)
                return {
                    "success": True,
                    "records_created": 0,
                    "errors": 0,
                    "execution_time": time.time() - start_time,
                    "error_message": "No generatable DocTypes found in target app"
                }

        # Get DocType names and record counts
        doctype_names = [config.doctype_link for config in enabled_configs]
        config_map = {config.doctype_link: config for config in enabled_configs}

        # Resolve dependencies and get generation order
        order_result = get_generation_order(
            doctype_names,
            break_cycles=True,
            cycle_breaker_strategy="optional_links"
        )

        if not order_result.get("success") and order_result.get("cycles"):
            # Log warning about cycles but continue
            for warning in order_result.get("warnings", []):
                request_doc.append_error_log(warning, commit=False)

        generation_order = order_result.get("order", doctype_names)

        # =================================================================
        # INITIALIZE CIRCULAR DEPENDENCY HANDLER AND LINK RESOLVER
        # =================================================================
        # Initialize CircularDependencyHandler for two-pass creation strategy
        circular_handler = CircularDependencyHandler()

        # Register any detected cycles from the dependency resolver
        detected_cycles = order_result.get("cycles", [])
        if detected_cycles:
            circular_handler.register_cycles_from_resolver(detected_cycles)
            request_doc.update_progress(
                percent=0,
                message=_("Detected {0} circular dependency cycle(s). Using two-pass creation strategy.").format(
                    len(detected_cycles)
                ),
                commit=False
            )

        # Initialize LinkResolver with a fresh CreatedRecordsCache
        # This will track all records created during this generation run
        link_cache = CreatedRecordsCache()
        link_resolver = LinkResolver(cache=link_cache, use_database_fallback=True)

        # Update dependency_order in configs
        for idx, dt_name in enumerate(generation_order):
            if dt_name in config_map:
                config_map[dt_name].dependency_order = idx

        # Calculate total records
        total_records = sum(
            (config_map.get(dt, {}).record_count or 0)
            for dt in generation_order
            if dt in config_map
        )

        # Initialize progress tracker
        tracker = ProgressTracker(request_id=request_id)
        tracker.start(
            total_doctypes=len(generation_order),
            total_records=total_records
        )

        # Get generation config from request
        gen_config = get_generation_config_from_request(request_doc)

        # Track existing link values for Link field population
        # Pre-populate with existing database records for common DocTypes
        existing_link_values = {}
        
        # Get commonly used Link targets from database
        common_link_doctypes = [
            "Country", "Currency", "Company", "User", "Customer", "Supplier",
            "Item", "Warehouse", "Cost Center", "Account", "Territory",
            "Customer Group", "Supplier Group", "Item Group", "Brand",
            "UOM", "Price List", "Sales Person", "Department"
        ]
        
        for link_dt in common_link_doctypes:
            try:
                if frappe.db.exists("DocType", link_dt):
                    records = frappe.get_all(link_dt, limit=50, pluck="name")
                    if records:
                        existing_link_values[link_dt] = records
            except Exception:
                pass  # Skip if DocType doesn't exist or has issues
        
        # Also pre-populate with any existing records from target app DocTypes
        for dt_name in generation_order:
            try:
                existing = frappe.get_all(dt_name, limit=20, pluck="name")
                if existing:
                    existing_link_values[dt_name] = existing
            except Exception:
                pass

        # Generate data for each DocType in order
        for doctype_name in generation_order:
            # Check if request was cancelled
            request_doc.reload()
            if request_doc.status == "Cancelled":
                tracker.finish(success=False, message=_("Generation cancelled by user"))
                return {
                    "success": False,
                    "records_created": records_created,
                    "errors": errors,
                    "execution_time": time.time() - start_time,
                    "error_message": _("Cancelled by user")
                }

            # Skip if not in config map (dependency not in user's selection)
            if doctype_name not in config_map:
                continue

            config = config_map[doctype_name]
            record_count = config.record_count or 10

            # Start tracking this DocType
            tracker.start_doctype(doctype_name, record_count)
            request_doc.update_progress(
                percent=tracker.get_percent(),
                message=_("Generating {0}...").format(doctype_name),
                current_doctype=doctype_name,
                commit=False
            )

            # Generate records for this DocType
            doctype_records_created = 0
            doctype_errors = 0

            # =============================================================
            # PASS 1: Create records (circular Link fields are deferred)
            # =============================================================
            # For DocTypes in a cycle, circular Link fields will be NULL
            # in Pass 1. They will be resolved in Pass 2 after all records
            # are created.
            is_in_cycle = circular_handler.is_in_cycle(doctype_name)
            if is_in_cycle:
                request_doc.update_progress(
                    percent=tracker.get_percent(),
                    message=_("Pass 1: Creating {0} (circular dependency)...").format(doctype_name),
                    current_doctype=doctype_name,
                    commit=False
                )

            for i in range(record_count):
                try:
                    result = create_record(
                        doctype_name=doctype_name,
                        request_id=request_id,
                        gen_config=gen_config,
                        existing_link_values=existing_link_values,
                        include_attachments=config.include_attachments,
                        custom_prompt=config.custom_prompt,
                        child_table_min=config.child_table_min or 1,
                        child_table_max=config.child_table_max or 5,
                        link_resolver=link_resolver,
                        circular_handler=circular_handler,
                    )

                    if result.get("success"):
                        doctype_records_created += 1
                        records_created += 1

                        # Add to existing_link_values for future Link fields
                        if doctype_name not in existing_link_values:
                            existing_link_values[doctype_name] = []
                        existing_link_values[doctype_name].append(result["document_name"])

                        tracker.increment_record(success=True)
                    else:
                        doctype_errors += 1
                        errors += 1
                        tracker.increment_record(success=False)
                        emit_error(
                            request_id=request_id,
                            error=result.get("error", _("Unknown error")),
                            doctype=doctype_name,
                            record_index=i
                        )
                        request_doc.append_error_log(
                            f"{doctype_name} record {i+1}: {result.get('error', 'Unknown error')}",
                            commit=False
                        )

                except Exception as e:
                    doctype_errors += 1
                    errors += 1
                    tracker.increment_record(success=False)
                    error_msg = f"{doctype_name} record {i+1}: {str(e)}"
                    emit_error(
                        request_id=request_id,
                        error=str(e),
                        doctype=doctype_name,
                        record_index=i
                    )
                    request_doc.append_error_log(error_msg, commit=False)
                    frappe.log_error(
                        message=traceback.format_exc(),
                        title=_("Mock Generation Error: {0}").format(doctype_name)
                    )

                # Commit periodically to avoid holding locks too long
                if (i + 1) % 10 == 0:
                    frappe.db.commit()

            # Finish DocType tracking
            tracker.finish_doctype(doctype_name)
            request_doc.update_stats(
                records_created=records_created,
                errors=errors,
                commit=True
            )

            # Commit after each DocType batch to ensure data persistence
            # and release database locks between batches
            frappe.db.commit()

        # =================================================================
        # PASS 2: Apply deferred updates for circular dependencies
        # =================================================================
        # After all Pass 1 records are created, resolve circular Link fields
        # that were left as NULL. Now we have records from all DocTypes in
        # the cycle, so we can set the proper references.
        if circular_handler.has_deferred_updates():
            pending_updates_count = len(circular_handler.deferred_updates)
            request_doc.update_progress(
                percent=95,
                message=_("Pass 2: Resolving {0} circular reference(s)...").format(
                    pending_updates_count
                ),
                commit=True
            )

            # Apply all deferred updates
            deferred_result = circular_handler.apply_deferred_updates()

            if deferred_result.get("success"):
                request_doc.update_progress(
                    percent=98,
                    message=_("Pass 2 complete: Updated {0} circular reference(s)").format(
                        deferred_result.get("updated_count", 0)
                    ),
                    commit=True
                )
            else:
                # Log errors but don't fail the entire generation
                for error in deferred_result.get("errors", []):
                    errors += 1
                    request_doc.append_error_log(
                        f"Pass 2 (circular resolution): {error}",
                        commit=False
                    )
                    emit_error(
                        request_id=request_id,
                        error=error,
                        doctype="Circular Dependency Resolution",
                        record_index=0
                    )

                request_doc.update_progress(
                    percent=98,
                    message=_("Pass 2 complete with {0} error(s)").format(
                        len(deferred_result.get("errors", []))
                    ),
                    commit=True
                )

            frappe.db.commit()

        # Mark as completed
        execution_time = time.time() - start_time
        tracker.finish(success=True)

        if errors > 0:
            request_doc.db_set("status", "Completed")
            request_doc.db_set("progress_percent", 100)
            request_doc.db_set("progress_message",
                _("Completed with {0} errors").format(errors))
        else:
            request_doc.mark_completed(execution_time=execution_time)

        request_doc.db_set("execution_time", execution_time)
        frappe.db.commit()

        return {
            "success": True,
            "records_created": records_created,
            "errors": errors,
            "execution_time": execution_time,
            "error_message": None
        }

    except Exception as e:
        execution_time = time.time() - start_time
        error_message = str(e)

        frappe.log_error(
            message=traceback.format_exc(),
            title=_("Mock Generation Failed: {0}").format(request_id)
        )

        try:
            request_doc = frappe.get_doc("Mock Generation Request", request_id)
            request_doc.mark_failed(
                error_message=error_message,
                execution_time=execution_time
            )
        except Exception:
            pass

        return {
            "success": False,
            "records_created": records_created,
            "errors": errors + 1,
            "execution_time": execution_time,
            "error_message": error_message
        }


# =============================================================================
# RECORD CREATION
# =============================================================================


def create_record(
    doctype_name: str,
    request_id: str,
    gen_config: Optional[Any] = None,
    existing_link_values: Optional[Dict[str, List[str]]] = None,
    include_attachments: bool = True,
    custom_prompt: Optional[str] = None,
    child_table_min: int = 1,
    child_table_max: int = 5,
    use_ai: bool = True,
    link_resolver: Optional[LinkResolver] = None,
    circular_handler: Optional['CircularDependencyHandler'] = None,
) -> Dict[str, Any]:
    """
    Create a single mock record for a DocType.

    Generates mock data using either Gemini AI or field generators,
    creates the document in Frappe, handles child tables, and
    optionally attaches images.

    Args:
        doctype_name: Name of the DocType to create record for
        request_id: The parent Mock Generation Request ID
        gen_config: GenerationConfig object with locale, industry settings
        existing_link_values: Dict mapping DocType names to existing document names
        include_attachments: Whether to fetch and attach images
        custom_prompt: Optional custom prompt for AI generation
        child_table_min: Minimum number of child table rows
        child_table_max: Maximum number of child table rows
        use_ai: Whether to try AI generation first (falls back to field generators)
        link_resolver: Optional LinkResolver instance for resolving Link fields
        circular_handler: Optional CircularDependencyHandler for two-pass creation

    Returns:
        dict: Result with:
            - success: bool
            - document_name: str (created document name)
            - mock_uuid: str (unique tracking ID)
            - error: Optional str
    """
    from mock_engine.core.doctype_analyzer import (
        get_doctype_fields,
        analyze_doctype
    )
    from mock_engine.core.gemini_generator import (
        generate_mock_data,
        generate_child_table_data,
        GenerationConfig
    )
    from mock_engine.core.field_generators import (
        generate_document_data,
        generate_field_value
    )
    from mock_engine.mock_engine.doctype.mock_generation_log.mock_generation_log import (
        create_log_entry
    )

    mock_uuid = str(uuid.uuid4())
    gemini_prompt = None
    gemini_response = None

    try:
        # Get DocType analysis
        analysis = analyze_doctype(doctype_name)

        if not analysis.get("is_generatable"):
            return {
                "success": False,
                "document_name": None,
                "mock_uuid": mock_uuid,
                "error": _("DocType {0} is not generatable: {1}").format(
                    doctype_name,
                    ", ".join(analysis.get("reasons_not_generatable", []))
                )
            }

        fields = analysis.get("fields", [])
        child_tables = analysis.get("child_tables", [])

        # Use default config if not provided
        if gen_config is None:
            gen_config = GenerationConfig()

        # Generate mock data
        generated_data = None

        if use_ai:
            try:
                # Try AI generation first
                ai_results = generate_mock_data(
                    doctype_name=doctype_name,
                    fields=fields,
                    count=1,
                    config=gen_config,
                    existing_link_values=existing_link_values,
                )

                if ai_results:
                    generated_data = ai_results[0]
                    # Store prompt/response for logging
                    from mock_engine.core.gemini_generator import build_prompt
                    gemini_prompt = build_prompt(
                        doctype_name=doctype_name,
                        fields=fields,
                        config=gen_config,
                        count=1,
                        existing_link_values=existing_link_values,
                    )
                    gemini_response = str(ai_results)

            except Exception as ai_error:
                # Log AI error but continue with fallback
                frappe.log_error(
                    message=f"AI generation failed for {doctype_name}: {str(ai_error)}",
                    title=_("AI Generation Fallback")
                )

        # Fallback to field generators if AI failed
        if not generated_data:
            generated_data = generate_document_data(
                doctype_name=doctype_name,
                fields=fields,
                locale=gen_config.locale if hasattr(gen_config, 'locale') else "tr_TR",
                context=gen_config.industry if hasattr(gen_config, 'industry') else "Genel",
                date_range_type=gen_config.date_range_type if hasattr(gen_config, 'date_range_type') else "mixed",
                existing_link_values=existing_link_values,
            )

        if not generated_data:
            return {
                "success": False,
                "document_name": None,
                "mock_uuid": mock_uuid,
                "error": _("Failed to generate data for {0}").format(doctype_name)
            }

        # Use LinkResolver to resolve any missing Link fields
        if link_resolver:
            # Determine which Link fields should be skipped (deferred for circular deps)
            skip_link_fields = set()
            if circular_handler and circular_handler.is_in_cycle(doctype_name):
                # Get Link fields that point to cycle partners - these will be deferred
                link_fields = analysis.get("link_fields", [])
                deferred, _unused = circular_handler.get_deferred_link_fields(
                    doctype_name, link_fields
                )
                skip_link_fields = set(deferred)

            # Resolve all Link fields that aren't deferred
            generated_data = resolve_all_links_in_data(
                data=generated_data,
                doctype_name=doctype_name,
                resolver=link_resolver,
                skip_fields=skip_link_fields,
            )

        # Create the document
        doc = frappe.new_doc(doctype_name)

        # Set generated field values
        for fieldname, value in generated_data.items():
            if value is None:
                continue
            # Get field metadata - skip if field doesn't exist in DocType
            field_meta = doc.meta.get_field(fieldname)
            if not field_meta:
                continue
            # Skip Table fields - handled separately
            if field_meta.fieldtype == "Table":
                continue
            try:
                setattr(doc, fieldname, value)
            except Exception:
                pass

        # Generate child table data
        for child_table in child_tables:
            child_fieldname = child_table.get("fieldname")
            child_doctype = child_table.get("child_doctype")

            if not child_fieldname or not child_doctype:
                continue

            try:
                child_rows = _generate_child_table_rows(
                    parent_doctype=doctype_name,
                    child_doctype=child_doctype,
                    parent_data=generated_data,
                    gen_config=gen_config,
                    existing_link_values=existing_link_values,
                    min_rows=child_table_min,
                    max_rows=child_table_max,
                    use_ai=use_ai,
                    link_resolver=link_resolver,
                )

                for row_data in child_rows:
                    doc.append(child_fieldname, row_data)

            except Exception as child_error:
                frappe.log_error(
                    message=f"Child table generation failed for {child_doctype}: {str(child_error)}",
                    title=_("Child Table Error")
                )

        # Insert the document
        doc.flags.ignore_permissions = True
        doc.flags.ignore_mandatory = True  # We generate all required fields
        doc.insert()

        # Add created record to LinkResolver cache for future Link field resolution
        if link_resolver:
            link_resolver.add_to_cache(doctype_name, doc.name)

        # Track created record in CircularDependencyHandler for two-pass resolution
        if circular_handler:
            if doctype_name not in circular_handler.created_records:
                circular_handler.created_records[doctype_name] = []
            circular_handler.created_records[doctype_name].append(doc.name)

            # Queue deferred updates for circular Link fields
            if circular_handler.is_in_cycle(doctype_name):
                link_fields = analysis.get("link_fields", [])
                deferred, _unused = circular_handler.get_deferred_link_fields(
                    doctype_name, link_fields
                )
                for fieldname in deferred:
                    # Get the target DocType from analysis
                    for lf in link_fields:
                        if lf.get("fieldname") == fieldname:
                            target_doctype = lf.get("link_doctype") or lf.get("options")
                            if target_doctype:
                                circular_handler.add_pending_circular_link(
                                    doctype=doctype_name,
                                    doc_name=doc.name,
                                    fieldname=fieldname,
                                    target_doctype=target_doctype,
                                )
                            break

        # Handle attachments if requested
        if include_attachments:
            _attach_images_to_document(
                doc=doc,
                fields=fields,
                industry=gen_config.industry if hasattr(gen_config, 'industry') else "Genel",
            )

        # Create log entry
        create_log_entry(
            generation_request=request_id,
            doctype=doctype_name,
            document_name=doc.name,
            mock_uuid=mock_uuid,
            gemini_prompt_used=gemini_prompt,
            gemini_response=gemini_response,
            status="Created"
        )

        return {
            "success": True,
            "document_name": doc.name,
            "mock_uuid": mock_uuid,
            "error": None
        }

    except Exception as e:
        error_msg = str(e)
        frappe.log_error(
            message=traceback.format_exc(),
            title=_("Create Record Error: {0}").format(doctype_name)
        )

        return {
            "success": False,
            "document_name": None,
            "mock_uuid": mock_uuid,
            "error": error_msg
        }


def _generate_child_table_rows(
    parent_doctype: str,
    child_doctype: str,
    parent_data: Dict[str, Any],
    gen_config: Any,
    existing_link_values: Optional[Dict[str, List[str]]] = None,
    min_rows: int = 1,
    max_rows: int = 5,
    use_ai: bool = True,
    link_resolver: Optional[LinkResolver] = None,
) -> List[Dict[str, Any]]:
    """
    Generate rows for a child table.

    Args:
        parent_doctype: Parent DocType name
        child_doctype: Child table DocType name
        parent_data: Generated parent document data for context
        gen_config: Generation configuration
        existing_link_values: Existing link values
        min_rows: Minimum rows to generate
        max_rows: Maximum rows to generate
        use_ai: Whether to use AI generation
        link_resolver: Optional LinkResolver instance for resolving Link fields

    Returns:
        List of dicts with child table row data
    """
    import random
    from mock_engine.core.doctype_analyzer import get_doctype_fields
    from mock_engine.core.gemini_generator import generate_child_table_data
    from mock_engine.core.field_generators import generate_document_data

    # Determine number of rows
    num_rows = random.randint(min_rows, max_rows)
    rows = []

    # Get child table fields
    child_fields = get_doctype_fields(child_doctype)

    if use_ai:
        try:
            ai_rows = generate_child_table_data(
                parent_doctype=parent_doctype,
                child_doctype=child_doctype,
                fields=child_fields,
                min_rows=min_rows,
                max_rows=max_rows,
                config=gen_config,
                parent_context=parent_data,
                existing_link_values=existing_link_values,
            )

            if ai_rows:
                # Use LinkResolver to resolve any missing Link fields in AI-generated rows
                if link_resolver:
                    resolved_rows = []
                    for row_data in ai_rows[:max_rows]:
                        resolved_row = resolve_all_links_in_data(
                            data=row_data,
                            doctype_name=child_doctype,
                            resolver=link_resolver,
                        )
                        resolved_rows.append(resolved_row)
                    return resolved_rows
                return ai_rows[:max_rows]

        except Exception:
            pass

    # Fallback to field generators
    for _i in range(num_rows):
        row_data = generate_document_data(
            doctype_name=child_doctype,
            fields=child_fields,
            locale=gen_config.locale if hasattr(gen_config, 'locale') else "tr_TR",
            context=gen_config.industry if hasattr(gen_config, 'industry') else "Genel",
            date_range_type=gen_config.date_range_type if hasattr(gen_config, 'date_range_type') else "mixed",
            existing_link_values=existing_link_values,
        )

        # Use LinkResolver to resolve any missing Link fields in child rows
        if link_resolver and row_data:
            row_data = resolve_all_links_in_data(
                data=row_data,
                doctype_name=child_doctype,
                resolver=link_resolver,
            )

        rows.append(row_data)

    return rows


def _attach_images_to_document(
    doc: Any,
    fields: List[Dict[str, Any]],
    industry: str = "Genel",
) -> None:
    """
    Attach images to image/attach fields on a document.

    Args:
        doc: The Frappe document to attach images to
        fields: List of field metadata
        industry: Industry context for image selection
    """
    from mock_engine.core.image_fetcher import fetch_contextual_image

    image_fieldtypes = ("Attach Image", "Attach", "Image")

    for field in fields:
        if field.get("fieldtype") not in image_fieldtypes:
            continue

        fieldname = field.get("fieldname")
        if not fieldname:
            continue

        # Skip if already has a value
        current_value = getattr(doc, fieldname, None)
        if current_value:
            continue

        try:
            result = fetch_contextual_image(
                doctype_name=doc.doctype,
                fieldname=fieldname,
                industry=industry,
            )

            if result.get("success") and result.get("file_url"):
                doc.db_set(fieldname, result["file_url"])

        except Exception as e:
            frappe.log_error(
                message=f"Image attachment failed for {doc.doctype}.{fieldname}: {str(e)}",
                title=_("Image Attachment Error")
            )


# =============================================================================
# DELETION AND ROLLBACK
# =============================================================================


def delete_mock_data(request_id: str, commit: bool = True) -> Dict[str, Any]:
    """
    Delete all mock data generated by a specific request.

    Deletes all documents that were created during the generation
    request and updates the log entries to "Deleted" status.

    Args:
        request_id: The Mock Generation Request ID
        commit: Whether to commit after deletion

    Returns:
        dict: Result with:
            - success: bool
            - deleted_count: int
            - errors: List of error messages
            - doctypes_processed: List of processed DocTypes
    """
    from mock_engine.mock_engine.doctype.mock_generation_log.mock_generation_log import (
        get_logs_by_request,
        mark_logs_deleted
    )

    deleted_count = 0
    errors = []
    doctypes_processed = set()

    try:
        # Get all log entries for this request with "Created" status
        logs = get_logs_by_request(request_id, status="Created")

        if not logs:
            return {
                "success": True,
                "deleted_count": 0,
                "errors": [],
                "doctypes_processed": [],
                "message": _("No mock data found for this request")
            }

        # Group by doctype for efficient deletion
        docs_by_doctype = {}
        for log in logs:
            dt = log.get("doctype")
            if dt not in docs_by_doctype:
                docs_by_doctype[dt] = []
            docs_by_doctype[dt].append({
                "name": log.get("document_name"),
                "log_name": log.get("name")
            })

        # Delete in reverse dependency order (child tables first, etc.)
        # For simplicity, just iterate through doctypes
        for doctype_name, docs in docs_by_doctype.items():
            doctypes_processed.add(doctype_name)

            for doc_info in docs:
                doc_name = doc_info.get("name")
                log_name = doc_info.get("log_name")

                try:
                    # Check if document exists
                    if frappe.db.exists(doctype_name, doc_name):
                        # Delete the document
                        frappe.delete_doc(
                            doctype_name,
                            doc_name,
                            force=True,
                            ignore_permissions=True,
                            delete_permanently=True
                        )
                        deleted_count += 1

                    # Mark log as deleted
                    if log_name:
                        log_doc = frappe.get_doc("Mock Generation Log", log_name)
                        log_doc.mark_deleted(commit=False)

                except Exception as e:
                    error_msg = f"Failed to delete {doctype_name}/{doc_name}: {str(e)}"
                    errors.append(error_msg)
                    frappe.log_error(
                        message=traceback.format_exc(),
                        title=_("Mock Data Deletion Error")
                    )

        # Bulk update remaining logs
        mark_logs_deleted(request_id, commit=False)

        if commit:
            frappe.db.commit()

        return {
            "success": len(errors) == 0,
            "deleted_count": deleted_count,
            "errors": errors,
            "doctypes_processed": list(doctypes_processed),
            "message": _("Deleted {0} records").format(deleted_count) if deleted_count > 0 else _("No records deleted")
        }

    except Exception as e:
        error_msg = str(e)
        frappe.log_error(
            message=traceback.format_exc(),
            title=_("Delete Mock Data Error: {0}").format(request_id)
        )

        return {
            "success": False,
            "deleted_count": deleted_count,
            "errors": [error_msg],
            "doctypes_processed": list(doctypes_processed),
            "message": error_msg
        }


def rollback_generation(
    request_id: str,
    delete_data: bool = True,
    reset_status: bool = True,
) -> Dict[str, Any]:
    """
    Rollback a generation request.

    This function undoes a generation by optionally deleting all created
    data and resetting the request status to allow re-execution.

    Args:
        request_id: The Mock Generation Request ID
        delete_data: Whether to delete generated mock data
        reset_status: Whether to reset the request status to Draft

    Returns:
        dict: Result with:
            - success: bool
            - deleted_count: int (if delete_data is True)
            - new_status: str (if reset_status is True)
            - error: Optional str
    """
    result = {
        "success": True,
        "deleted_count": 0,
        "new_status": None,
        "error": None
    }

    try:
        # Load the request
        request_doc = frappe.get_doc("Mock Generation Request", request_id)

        # Delete mock data if requested
        if delete_data:
            delete_result = delete_mock_data(request_id, commit=False)
            result["deleted_count"] = delete_result.get("deleted_count", 0)

            if not delete_result.get("success"):
                result["success"] = False
                result["error"] = "; ".join(delete_result.get("errors", []))

        # Reset status if requested
        if reset_status:
            # Can only reset if not in Draft
            if request_doc.docstatus == 1:  # Submitted
                # We can't un-submit, but we can update status for re-run
                request_doc.db_set("status", "Draft")
                request_doc.db_set("progress_percent", 0)
                request_doc.db_set("progress_message", "")
                request_doc.db_set("current_doctype", "")
                request_doc.db_set("total_records_created", 0)
                request_doc.db_set("total_errors", 0)
                request_doc.db_set("execution_time", 0)
                request_doc.db_set("error_log", "")
                result["new_status"] = "Draft"

        frappe.db.commit()

        return result

    except Exception as e:
        error_msg = str(e)
        frappe.log_error(
            message=traceback.format_exc(),
            title=_("Rollback Generation Error: {0}").format(request_id)
        )

        return {
            "success": False,
            "deleted_count": result.get("deleted_count", 0),
            "new_status": None,
            "error": error_msg
        }


# =============================================================================
# UTILITY FUNCTIONS
# =============================================================================


def get_generation_stats(request_id: str) -> Dict[str, Any]:
    """
    Get statistics for a generation request.

    Args:
        request_id: The Mock Generation Request ID

    Returns:
        dict: Statistics including:
            - total_records_created: int
            - records_by_doctype: dict mapping DocType to count
            - total_errors: int
            - status: str
            - execution_time: float
            - progress_percent: float
    """
    try:
        request_doc = frappe.get_doc("Mock Generation Request", request_id)

        # Get records by DocType from logs
        logs = frappe.get_all(
            "Mock Generation Log",
            filters={"generation_request": request_id, "status": "Created"},
            fields=["doctype"],
        )

        records_by_doctype = {}
        for log in logs:
            dt = log.get("doctype")
            records_by_doctype[dt] = records_by_doctype.get(dt, 0) + 1

        return {
            "success": True,
            "total_records_created": request_doc.total_records_created or 0,
            "records_by_doctype": records_by_doctype,
            "total_errors": request_doc.total_errors or 0,
            "status": request_doc.status,
            "execution_time": request_doc.execution_time or 0,
            "progress_percent": request_doc.progress_percent or 0,
            "progress_message": request_doc.progress_message or "",
            "current_doctype": request_doc.current_doctype or "",
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }


def cancel_generation(request_id: str) -> Dict[str, Any]:
    """
    Cancel an in-progress generation.

    Sets the request status to "Cancelled" which will be detected
    by the running job and cause it to stop.

    Args:
        request_id: The Mock Generation Request ID

    Returns:
        dict: Result with success and message
    """
    try:
        request_doc = frappe.get_doc("Mock Generation Request", request_id)

        if request_doc.status not in ("Queued", "Processing"):
            return {
                "success": False,
                "message": _("Cannot cancel request in {0} status").format(request_doc.status)
            }

        request_doc.db_set("status", "Cancelled")
        request_doc.db_set("progress_message", _("Cancellation requested..."))
        frappe.db.commit()

        # Emit progress event
        from mock_engine.core.progress_tracker import emit_status
        emit_status(
            request_id=request_id,
            status="Cancelled",
            message=_("Generation cancelled by user")
        )

        return {
            "success": True,
            "message": _("Cancellation requested. The job will stop shortly.")
        }

    except Exception as e:
        return {
            "success": False,
            "message": str(e)
        }


def preview_generation(
    doctype_name: str,
    count: int = 1,
    industry: str = "Genel",
    locale: str = "tr_TR",
) -> Dict[str, Any]:
    """
    Generate a preview of mock data without saving.

    Useful for testing configuration before running full generation.

    Args:
        doctype_name: DocType to preview
        count: Number of records to preview
        industry: Industry context
        locale: Locale for generation

    Returns:
        dict: Preview data with sample records
    """
    from mock_engine.core.doctype_analyzer import (
        get_doctype_fields,
        analyze_doctype
    )
    from mock_engine.core.gemini_generator import (
        generate_mock_data,
        GenerationConfig
    )
    from mock_engine.core.field_generators import generate_document_data

    try:
        analysis = analyze_doctype(doctype_name)

        if not analysis.get("is_generatable"):
            return {
                "success": False,
                "error": _("DocType is not generatable"),
                "reasons": analysis.get("reasons_not_generatable", [])
            }

        fields = analysis.get("fields", [])

        config = GenerationConfig(
            locale=locale,
            industry=industry,
            date_range_type="mixed",
        )

        # Try AI generation
        try:
            ai_results = generate_mock_data(
                doctype_name=doctype_name,
                fields=fields,
                count=count,
                config=config,
            )

            if ai_results:
                return {
                    "success": True,
                    "source": "ai",
                    "records": ai_results,
                    "count": len(ai_results),
                }

        except Exception:
            pass

        # Fallback to field generators
        records = []
        for _i in range(count):
            record = generate_document_data(
                doctype_name=doctype_name,
                fields=fields,
                locale=locale,
                context=industry,
                date_range_type="mixed",
            )
            records.append(record)

        return {
            "success": True,
            "source": "field_generators",
            "records": records,
            "count": len(records),
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }
