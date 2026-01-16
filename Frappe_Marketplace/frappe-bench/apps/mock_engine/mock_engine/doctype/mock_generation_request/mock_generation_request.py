# Copyright (c) 2026, Mock Engine and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import now_datetime


class MockGenerationRequest(Document):
    """
    Submittable DocType for managing mock data generation requests.

    Workflow states:
    - Draft: Initial state, can be edited
    - Queued: Submitted and waiting for background job
    - Processing: Background job is running
    - Completed: Generation finished successfully
    - Failed: Generation encountered errors
    - Cancelled: Request was cancelled
    """

    def validate(self):
        """Validate the request before saving."""
        self.validate_target_app()
        self.validate_date_range()
        self.validate_doctype_configs()

    def validate_target_app(self):
        """Ensure target app is provided."""
        if not self.target_app:
            frappe.throw(_("Target App is required"))

    def validate_date_range(self):
        """Validate date range if both dates are provided."""
        if self.date_range_start and self.date_range_end:
            if self.date_range_start > self.date_range_end:
                frappe.throw(_("Date Range Start cannot be after Date Range End"))

    def validate_doctype_configs(self):
        """Validate DocType configurations."""
        if self.doctype_configs:
            for config in self.doctype_configs:
                if config.record_count and config.record_count < 0:
                    frappe.throw(_("Record count cannot be negative for {0}").format(
                        config.doctype_link
                    ))
                if config.child_table_min and config.child_table_max:
                    if config.child_table_min > config.child_table_max:
                        frappe.throw(_("Child table min cannot be greater than max for {0}").format(
                            config.doctype_link
                        ))

    def before_submit(self):
        """Prepare the request for submission."""
        self.status = "Queued"
        self.progress_percent = 0
        self.progress_message = _("Waiting in queue...")
        self.total_records_created = 0
        self.total_errors = 0
        self.execution_time = 0
        self.error_log = None

    def on_submit(self):
        """Queue the background job after submission."""
        frappe.enqueue(
            method="mock_engine.mock_engine.core.data_manager.execute_generation",
            queue="long",
            timeout=3600,
            request_id=self.name,
            enqueue_after_commit=True
        )
        frappe.msgprint(
            _("Generation request {0} has been queued for processing").format(self.name),
            indicator="blue",
            alert=True
        )

    def on_cancel(self):
        """Handle request cancellation."""
        if self.status in ("Queued", "Processing"):
            self.db_set("status", "Cancelled")
            frappe.msgprint(
                _("Generation request {0} has been cancelled").format(self.name),
                indicator="orange",
                alert=True
            )

    def set_status(self, status, commit=True):
        """
        Update the request status.

        Args:
            status: New status value
            commit: Whether to commit the transaction
        """
        self.db_set("status", status)
        if commit:
            frappe.db.commit()

    def update_progress(self, percent, message=None, current_doctype=None, commit=True):
        """
        Update generation progress.

        Args:
            percent: Progress percentage (0-100)
            message: Optional progress message
            current_doctype: Optional current DocType being processed
            commit: Whether to commit the transaction
        """
        self.db_set("progress_percent", percent)
        if message:
            self.db_set("progress_message", message)
        if current_doctype:
            self.db_set("current_doctype", current_doctype)
        if commit:
            frappe.db.commit()

    def update_stats(self, records_created=None, errors=None, execution_time=None, commit=True):
        """
        Update generation statistics.

        Args:
            records_created: Number of records created
            errors: Number of errors encountered
            execution_time: Total execution time in seconds
            commit: Whether to commit the transaction
        """
        if records_created is not None:
            self.db_set("total_records_created", records_created)
        if errors is not None:
            self.db_set("total_errors", errors)
        if execution_time is not None:
            self.db_set("execution_time", execution_time)
        if commit:
            frappe.db.commit()

    def increment_records_created(self, count=1, commit=True):
        """
        Increment the total records created count.

        Args:
            count: Number to increment by
            commit: Whether to commit the transaction
        """
        current = self.total_records_created or 0
        self.db_set("total_records_created", current + count)
        if commit:
            frappe.db.commit()

    def increment_errors(self, count=1, commit=True):
        """
        Increment the total errors count.

        Args:
            count: Number to increment by
            commit: Whether to commit the transaction
        """
        current = self.total_errors or 0
        self.db_set("total_errors", current + count)
        if commit:
            frappe.db.commit()

    def append_error_log(self, error_message, commit=True):
        """
        Append an error message to the error log.

        Args:
            error_message: Error message to append
            commit: Whether to commit the transaction
        """
        current_log = self.error_log or ""
        timestamp = now_datetime().strftime("%Y-%m-%d %H:%M:%S")
        new_entry = f"[{timestamp}] {error_message}\n"
        self.db_set("error_log", current_log + new_entry)
        if commit:
            frappe.db.commit()

    def mark_completed(self, execution_time=None, commit=True):
        """
        Mark the request as completed.

        Args:
            execution_time: Total execution time in seconds
            commit: Whether to commit the transaction
        """
        self.db_set("status", "Completed")
        self.db_set("progress_percent", 100)
        self.db_set("progress_message", _("Generation completed successfully"))
        if execution_time is not None:
            self.db_set("execution_time", execution_time)
        if commit:
            frappe.db.commit()

    def mark_failed(self, error_message=None, execution_time=None, commit=True):
        """
        Mark the request as failed.

        Args:
            error_message: Optional error message to log
            execution_time: Total execution time in seconds
            commit: Whether to commit the transaction
        """
        self.db_set("status", "Failed")
        self.db_set("progress_message", _("Generation failed"))
        if error_message:
            self.append_error_log(error_message, commit=False)
        if execution_time is not None:
            self.db_set("execution_time", execution_time)
        if commit:
            frappe.db.commit()

    def get_enabled_doctype_configs(self):
        """
        Get list of enabled DocType configurations.

        Returns:
            list: List of enabled Mock DocType Config rows
        """
        return [config for config in self.doctype_configs if config.enabled]

    def get_total_records_to_generate(self):
        """
        Calculate total number of records to generate.

        Returns:
            int: Total records to generate across all enabled DocTypes
        """
        total = 0
        for config in self.get_enabled_doctype_configs():
            total += config.record_count or 0
        return total
