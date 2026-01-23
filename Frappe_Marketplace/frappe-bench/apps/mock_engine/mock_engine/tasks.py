"""
Mock Engine Scheduled Tasks

This module contains scheduled tasks for cleaning up
old generation logs and maintaining the mock data system.
"""

import frappe
from frappe import _
from frappe.utils import add_days, now_datetime


def cleanup_old_generation_logs():
    """
    Daily task to clean up old generation logs.
    Deletes logs older than 30 days that have status 'Deleted'.
    """
    try:
        cutoff_date = add_days(now_datetime(), -30)

        # Find old deleted logs
        old_logs = frappe.get_all(
            "Mock Generation Log",
            filters={
                "status": "Deleted",
                "modified": ["<", cutoff_date]
            },
            pluck="name",
            limit=1000  # Process in batches to avoid timeouts
        )

        for log_name in old_logs:
            frappe.delete_doc(
                "Mock Generation Log",
                log_name,
                ignore_permissions=True,
                force=True
            )

        if old_logs:
            frappe.db.commit()
            frappe.logger().info(
                f"Mock Engine: Cleaned up {len(old_logs)} old generation logs"
            )

    except Exception as e:
        frappe.log_error(
            message=str(e),
            title=_("Mock Engine Log Cleanup Error")
        )


def cleanup_orphan_logs():
    """
    Weekly task to clean up orphan generation logs.
    Deletes logs whose parent generation request no longer exists.
    """
    try:
        # Find orphan logs (logs with no valid parent request)
        orphan_logs = frappe.db.sql("""
            SELECT mgl.name
            FROM `tabMock Generation Log` mgl
            LEFT JOIN `tabMock Generation Request` mgr
                ON mgl.generation_request = mgr.name
            WHERE mgr.name IS NULL
            AND mgl.generation_request IS NOT NULL
            AND mgl.generation_request != ''
            LIMIT 1000
        """, as_dict=True)

        for log in orphan_logs:
            frappe.delete_doc(
                "Mock Generation Log",
                log.name,
                ignore_permissions=True,
                force=True
            )

        if orphan_logs:
            frappe.db.commit()
            frappe.logger().info(
                f"Mock Engine: Cleaned up {len(orphan_logs)} orphan generation logs"
            )

    except Exception as e:
        frappe.log_error(
            message=str(e),
            title=_("Mock Engine Orphan Log Cleanup Error")
        )
