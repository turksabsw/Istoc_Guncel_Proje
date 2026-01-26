# Copyright (c) 2026, Mock Engine and contributors
# For license information, please see license.txt

import json
import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import now_datetime


def get_settings():
    """
    Get the Mock Engine Settings singleton.

    Returns:
        MockEngineSettings: The settings document
    """
    return frappe.get_single("Mock Engine Settings")


def get_settings_value(field_name, default=None):
    """
    Get a value from Mock Engine Settings.

    Args:
        field_name: The field name to retrieve
        default: Default value if field is not set

    Returns:
        The field value or default
    """
    settings = get_settings()
    return getattr(settings, field_name, default) or default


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

    Note: Configuration settings (locale, industry, date ranges, etc.) are now
    stored in Mock Engine Settings singleton. This DocType only tracks runtime
    state and progress.
    """

    def validate(self):
        """Validate the request before saving."""
        self.validate_target_app()

    def validate_target_app(self):
        """Ensure target app is provided."""
        if not self.target_app:
            frappe.throw(_("Target App is required"))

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

    def get_doctype_configs(self):
        """
        Get DocType configurations from Mock Engine Settings.

        The configurations are stored as JSON in the Settings singleton.
        Format: [{"doctype": "Customer", "record_count": 10, "enabled": true}, ...]

        Returns:
            list: List of DocType configuration dictionaries
        """
        settings = get_settings()
        doctype_configs = settings.doctype_configs or "[]"

        try:
            if isinstance(doctype_configs, str):
                configs = json.loads(doctype_configs)
            else:
                configs = doctype_configs
            return configs if isinstance(configs, list) else []
        except (json.JSONDecodeError, TypeError):
            return []

    def get_enabled_doctype_configs(self):
        """
        Get list of enabled DocType configurations from Settings.

        Returns:
            list: List of enabled DocType config dictionaries
        """
        return [config for config in self.get_doctype_configs() if config.get("enabled", True)]

    def get_total_records_to_generate(self):
        """
        Calculate total number of records to generate.

        Uses configurations from Mock Engine Settings. If no specific configs,
        falls back to the default_record_count from Settings.

        Returns:
            int: Total records to generate across all enabled DocTypes
        """
        enabled_configs = self.get_enabled_doctype_configs()

        if not enabled_configs:
            # No specific configs - use default from settings
            return get_settings_value("default_record_count", 10)

        total = 0
        for config in enabled_configs:
            total += config.get("record_count", 0) or get_settings_value("default_record_count", 10)
        return total

    def get_generation_settings(self):
        """
        Get all generation-related settings from Mock Engine Settings.

        Returns a dictionary with all settings needed for mock data generation.

        Returns:
            dict: Dictionary containing generation settings
        """
        settings = get_settings()
        return {
            "locale": getattr(settings, "default_locale", "tr_TR") or "tr_TR",
            "industry": getattr(settings, "default_industry", "Genel") or "Genel",
            "date_range_type": getattr(settings, "date_range_type", "last_year") or "last_year",
            "date_range_start": getattr(settings, "date_range_start", None),
            "date_range_end": getattr(settings, "date_range_end", None),
            "generation_strategy": getattr(settings, "generation_strategy", "sequential") or "sequential",
            "enable_turkish_validation": getattr(settings, "enable_turkish_validation", True),
            "auto_resolve_links": getattr(settings, "auto_resolve_links", True),
            "default_record_count": getattr(settings, "default_record_count", 10) or 10,
            "default_child_table_min": getattr(settings, "default_child_table_min", 1) or 1,
            "default_child_table_max": getattr(settings, "default_child_table_max", 5) or 5,
            "batch_size": getattr(settings, "batch_size", 10) or 10,
            "rate_limit_delay": getattr(settings, "rate_limit_delay", 0.5) or 0.5,
        }
