# Copyright (c) 2026, Mock Engine and contributors
# For license information, please see license.txt

"""
Mock Engine API Module

This module provides 9 whitelisted API endpoints for the Mock Engine app.
These endpoints are accessible via Frappe's REST API and are used by the
frontend dashboard and workspace for mock data generation operations.

Endpoints:
1. get_available_apps - Get list of installed apps (excluding Frappe core)
2. get_app_doctypes - Get generatable DocTypes for an app
3. analyze_doctype - Get comprehensive DocType analysis
4. get_dependency_order - Get topological sort order for DocTypes
5. start_generation - Start a mock data generation background job
6. cancel_generation - Cancel an in-progress generation
7. delete_mock_data - Delete mock data by request ID
8. get_generation_stats - Get statistics for a generation request
9. preview_generation - Preview mock data without saving
"""

import json
from typing import List, Optional

import frappe
from frappe import _


# =============================================================================
# APP AND DOCTYPE DISCOVERY ENDPOINTS
# =============================================================================


@frappe.whitelist()
def get_available_apps() -> List[str]:
    """
    Get list of installed Frappe apps that can have mock data generated.

    Excludes Frappe core and any user-configured excluded apps from
    Mock Engine Settings.

    Returns:
        list: List of app names available for mock data generation

    Example Response:
        ["erpnext", "hrms", "tr_tradehub"]
    """
    try:
        from mock_engine.mock_engine.core.doctype_analyzer import get_installed_apps

        apps = get_installed_apps()

        return apps

    except Exception as e:
        frappe.log_error(
            message=str(e),
            title=_("API Error: get_available_apps")
        )
        frappe.throw(_("Failed to get available apps: {0}").format(str(e)))


@frappe.whitelist()
def get_app_doctypes(app_name: str) -> List[dict]:
    """
    Get all generatable DocTypes for a specific app.

    Returns DocTypes that can have mock data generated, excluding system,
    virtual, single, and child table DocTypes.

    Args:
        app_name: The name of the app to get DocTypes for

    Returns:
        list: List of dicts with DocType metadata:
            - name: DocType name
            - module: Module name
            - description: DocType description
            - is_submittable: Whether it's submittable
            - field_count: Number of fields
            - link_count: Number of Link field dependencies

    Example Response:
        [
            {
                "name": "Customer",
                "module": "Selling",
                "description": "Customer master",
                "is_submittable": false,
                "field_count": 25,
                "link_count": 3
            }
        ]
    """
    if not app_name:
        frappe.throw(_("App name is required"))

    try:
        from mock_engine.mock_engine.core.doctype_analyzer import get_app_doctypes as _get_app_doctypes

        doctypes = _get_app_doctypes(app_name)

        return doctypes

    except Exception as e:
        frappe.log_error(
            message=str(e),
            title=_("API Error: get_app_doctypes")
        )
        frappe.throw(_("Failed to get DocTypes for app {0}: {1}").format(app_name, str(e)))


@frappe.whitelist()
def analyze_doctype(doctype: str) -> dict:
    """
    Get comprehensive analysis of a DocType for mock data generation.

    Combines field information, dependency analysis, and generatability
    checks into a single comprehensive response.

    Args:
        doctype: The name of the DocType to analyze

    Returns:
        dict: Comprehensive DocType analysis:
            - name: DocType name
            - module: Module name
            - is_generatable: Whether mock data can be generated
            - is_submittable: Whether DocType is submittable
            - fields: List of field metadata
            - link_dependencies: List of Link dependencies
            - child_tables: List of child table DocTypes
            - required_fields: Count of required fields
            - link_fields: Count of Link fields
            - table_fields: Count of Table fields
            - reasons_not_generatable: List of reasons if not generatable

    Example Response:
        {
            "name": "Customer",
            "module": "Selling",
            "is_generatable": true,
            "is_submittable": false,
            "fields": [...],
            "link_dependencies": [...],
            "child_tables": [...],
            "required_fields": 5,
            "link_fields": 3,
            "table_fields": 2,
            "reasons_not_generatable": []
        }
    """
    if not doctype:
        frappe.throw(_("DocType name is required"))

    try:
        from mock_engine.mock_engine.core.doctype_analyzer import analyze_doctype as _analyze_doctype

        analysis = _analyze_doctype(doctype)

        return analysis

    except Exception as e:
        frappe.log_error(
            message=str(e),
            title=_("API Error: analyze_doctype")
        )
        frappe.throw(_("Failed to analyze DocType {0}: {1}").format(doctype, str(e)))


# =============================================================================
# DEPENDENCY RESOLUTION ENDPOINTS
# =============================================================================


@frappe.whitelist()
def get_dependency_order(doctypes: str) -> dict:
    """
    Get the optimal order for generating mock data across DocTypes.

    Performs topological sorting based on Link field dependencies to
    ensure all dependencies are generated before dependent DocTypes.

    Args:
        doctypes: JSON string of DocType names list, e.g., '["Customer", "Sales Order"]'

    Returns:
        dict: Generation order result:
            - success: Whether order was determined successfully
            - order: DocType names in generation order
            - has_cycles: Whether circular dependencies exist
            - cycles: List of detected cycles
            - broken_links: Links broken to resolve cycles
            - warnings: Warning messages
            - dependency_order_map: Maps DocType name to order index

    Example Response:
        {
            "success": true,
            "order": ["Territory", "Customer", "Item", "Sales Order"],
            "has_cycles": false,
            "cycles": [],
            "broken_links": [],
            "warnings": [],
            "dependency_order_map": {"Territory": 0, "Customer": 1, "Item": 2, "Sales Order": 3}
        }
    """
    if not doctypes:
        frappe.throw(_("DocTypes list is required"))

    try:
        # Parse JSON string to list
        if isinstance(doctypes, str):
            doctype_list = json.loads(doctypes)
        else:
            doctype_list = doctypes

        if not isinstance(doctype_list, list):
            frappe.throw(_("DocTypes must be a list"))

        from mock_engine.mock_engine.core.dependency_resolver import get_generation_order as _get_generation_order

        result = _get_generation_order(
            doctype_names=doctype_list,
            break_cycles=True,
            cycle_breaker_strategy="optional_links"
        )

        # Remove internal graph data from response (too large for API)
        if "dependency_graph" in result:
            del result["dependency_graph"]

        return result

    except json.JSONDecodeError:
        frappe.throw(_("Invalid JSON format for doctypes parameter"))
    except Exception as e:
        frappe.log_error(
            message=str(e),
            title=_("API Error: get_dependency_order")
        )
        frappe.throw(_("Failed to get dependency order: {0}").format(str(e)))


# =============================================================================
# GENERATION CONTROL ENDPOINTS
# =============================================================================


@frappe.whitelist()
def start_generation(request_id: str) -> dict:
    """
    Start a mock data generation background job.

    Enqueues the generation task to the "long" queue for background
    execution. The job will update the request status and emit
    realtime progress events.

    Args:
        request_id: The Mock Generation Request document name

    Returns:
        dict: Job enqueue status:
            - success: Whether job was enqueued successfully
            - message: Status message
            - request_id: The request ID
            - job_id: Background job ID (if available)

    Example Response:
        {
            "success": true,
            "message": "Generation started",
            "request_id": "MGR-2026-00001"
        }
    """
    if not request_id:
        frappe.throw(_("Request ID is required"))

    try:
        # Validate request exists and is in correct state
        request_doc = frappe.get_doc("Mock Generation Request", request_id)

        if request_doc.status not in ("Draft", "Queued"):
            return {
                "success": False,
                "message": _("Cannot start generation for request in {0} status").format(request_doc.status),
                "request_id": request_id
            }

        # Check if request has DocType configs
        enabled_configs = request_doc.get_enabled_doctype_configs()
        if not enabled_configs:
            return {
                "success": False,
                "message": _("No DocTypes configured for generation"),
                "request_id": request_id
            }

        # Update status to Queued
        request_doc.db_set("status", "Queued")
        request_doc.db_set("progress_message", _("Queued for generation..."))
        frappe.db.commit()

        # Enqueue the background job
        from frappe.utils.background_jobs import enqueue

        job = enqueue(
            method="mock_engine.mock_engine.core.data_manager.execute_generation",
            queue="long",
            timeout=3600,  # 1 hour timeout
            request_id=request_id,
            enqueue_after_commit=True
        )

        # Emit realtime event
        frappe.publish_realtime(
            event="mock_engine_status",
            message={
                "request_id": request_id,
                "status": "Queued",
                "message": _("Generation queued")
            },
            user=frappe.session.user
        )

        return {
            "success": True,
            "message": _("Generation started"),
            "request_id": request_id,
            "job_id": getattr(job, "id", None) if job else None
        }

    except frappe.DoesNotExistError:
        frappe.throw(_("Mock Generation Request {0} not found").format(request_id))
    except Exception as e:
        frappe.log_error(
            message=str(e),
            title=_("API Error: start_generation")
        )
        frappe.throw(_("Failed to start generation: {0}").format(str(e)))


@frappe.whitelist()
def cancel_generation(request_id: str) -> dict:
    """
    Cancel an in-progress mock data generation.

    Sets the request status to "Cancelled" which will be detected
    by the running background job and cause it to stop gracefully.

    Args:
        request_id: The Mock Generation Request document name

    Returns:
        dict: Cancellation result:
            - success: Whether cancellation was successful
            - message: Status message

    Example Response:
        {
            "success": true,
            "message": "Cancellation requested. The job will stop shortly."
        }
    """
    if not request_id:
        frappe.throw(_("Request ID is required"))

    try:
        from mock_engine.mock_engine.core.data_manager import cancel_generation as _cancel_generation

        result = _cancel_generation(request_id)

        return result

    except frappe.DoesNotExistError:
        frappe.throw(_("Mock Generation Request {0} not found").format(request_id))
    except Exception as e:
        frappe.log_error(
            message=str(e),
            title=_("API Error: cancel_generation")
        )
        frappe.throw(_("Failed to cancel generation: {0}").format(str(e)))


# =============================================================================
# DATA MANAGEMENT ENDPOINTS
# =============================================================================


@frappe.whitelist()
def delete_mock_data(request_id: str) -> dict:
    """
    Delete all mock data generated by a specific request.

    Deletes all documents that were created during the generation
    request and updates the log entries to "Deleted" status.

    Args:
        request_id: The Mock Generation Request document name

    Returns:
        dict: Deletion result:
            - success: Whether deletion was successful
            - deleted_count: Number of records deleted
            - errors: List of error messages
            - doctypes_processed: List of processed DocTypes
            - message: Summary message

    Example Response:
        {
            "success": true,
            "deleted_count": 150,
            "errors": [],
            "doctypes_processed": ["Customer", "Sales Order"],
            "message": "Deleted 150 records"
        }
    """
    if not request_id:
        frappe.throw(_("Request ID is required"))

    try:
        from mock_engine.mock_engine.core.data_manager import delete_mock_data as _delete_mock_data

        result = _delete_mock_data(request_id, commit=True)

        # Emit realtime event
        frappe.publish_realtime(
            event="mock_engine_status",
            message={
                "request_id": request_id,
                "status": "DataDeleted",
                "message": result.get("message", _("Mock data deleted")),
                "deleted_count": result.get("deleted_count", 0)
            },
            user=frappe.session.user
        )

        return result

    except frappe.DoesNotExistError:
        frappe.throw(_("Mock Generation Request {0} not found").format(request_id))
    except Exception as e:
        frappe.log_error(
            message=str(e),
            title=_("API Error: delete_mock_data")
        )
        frappe.throw(_("Failed to delete mock data: {0}").format(str(e)))


@frappe.whitelist()
def get_generation_stats(request_id: str) -> dict:
    """
    Get statistics for a mock data generation request.

    Returns current progress, record counts, errors, and timing
    information for the specified generation request.

    Args:
        request_id: The Mock Generation Request document name

    Returns:
        dict: Statistics object:
            - success: Whether stats were retrieved successfully
            - total_records_created: Total count of created records
            - records_by_doctype: Dict mapping DocType to record count
            - total_errors: Count of errors during generation
            - status: Current request status
            - execution_time: Time taken in seconds
            - progress_percent: Current progress percentage
            - progress_message: Current progress message
            - current_doctype: DocType currently being processed

    Example Response:
        {
            "success": true,
            "total_records_created": 100,
            "records_by_doctype": {"Customer": 50, "Sales Order": 50},
            "total_errors": 2,
            "status": "Completed",
            "execution_time": 45.5,
            "progress_percent": 100,
            "progress_message": "Completed successfully",
            "current_doctype": ""
        }
    """
    if not request_id:
        frappe.throw(_("Request ID is required"))

    try:
        from mock_engine.mock_engine.core.data_manager import get_generation_stats as _get_generation_stats

        stats = _get_generation_stats(request_id)

        return stats

    except frappe.DoesNotExistError:
        frappe.throw(_("Mock Generation Request {0} not found").format(request_id))
    except Exception as e:
        frappe.log_error(
            message=str(e),
            title=_("API Error: get_generation_stats")
        )
        frappe.throw(_("Failed to get generation stats: {0}").format(str(e)))


# =============================================================================
# PREVIEW ENDPOINT
# =============================================================================


@frappe.whitelist()
def preview_generation(doctype: str, count: int = 1, context: Optional[str] = None) -> dict:
    """
    Generate a preview of mock data without saving to database.

    Useful for testing configuration and seeing sample data before
    running a full generation. Uses AI generation with fallback to
    field generators.

    Args:
        doctype: The DocType to preview data for
        count: Number of sample records to generate (default: 1, max: 10)
        context: Optional JSON string with context settings:
            - industry: Industry context (e.g., "Restoran", "Teknoloji")
            - locale: Locale for generation (e.g., "tr_TR", "en_US")

    Returns:
        dict: Preview data:
            - success: Whether preview was generated successfully
            - source: Data source ("ai" or "field_generators")
            - records: List of sample record data
            - count: Number of records generated
            - error: Error message if failed
            - reasons: Reasons if DocType is not generatable

    Example Response:
        {
            "success": true,
            "source": "ai",
            "records": [
                {
                    "customer_name": "Ahmet Yilmaz",
                    "email": "ahmet@example.com",
                    "phone": "+90 532 123 45 67"
                }
            ],
            "count": 1
        }
    """
    if not doctype:
        frappe.throw(_("DocType name is required"))

    try:
        # Parse count parameter
        count = int(count)
        if count < 1:
            count = 1
        if count > 10:
            count = 10  # Limit preview to 10 records

        # Parse context parameter
        industry = "Genel"
        locale = "tr_TR"

        if context:
            try:
                if isinstance(context, str):
                    context_data = json.loads(context)
                else:
                    context_data = context

                industry = context_data.get("industry", "Genel")
                locale = context_data.get("locale", "tr_TR")
            except json.JSONDecodeError:
                pass  # Use defaults

        from mock_engine.mock_engine.core.data_manager import preview_generation as _preview_generation

        result = _preview_generation(
            doctype_name=doctype,
            count=count,
            industry=industry,
            locale=locale
        )

        return result

    except ValueError:
        frappe.throw(_("Invalid count parameter"))
    except Exception as e:
        frappe.log_error(
            message=str(e),
            title=_("API Error: preview_generation")
        )
        frappe.throw(_("Failed to generate preview: {0}").format(str(e)))
