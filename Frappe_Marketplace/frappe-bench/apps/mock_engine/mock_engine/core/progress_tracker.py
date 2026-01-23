# Copyright (c) 2026, Mock Engine and contributors
# For license information, please see license.txt

"""
Progress Tracker Module

This module provides realtime progress tracking for mock data generation.
It uses Frappe's publish_realtime to emit progress events that can be
consumed by the frontend to display live progress updates.

Event Types:
- mock_engine_progress: Overall generation progress
- mock_engine_doctype_progress: Per-DocType progress
- mock_engine_status: Status change notifications
- mock_engine_error: Error notifications
"""

import frappe
from frappe import _
from frappe.utils import now_datetime, time_diff_in_seconds
from typing import Optional, Dict, Any
import time


class ProgressTracker:
    """
    Context manager and utility class for tracking generation progress.

    Tracks overall progress, per-DocType progress, timing information,
    and emits realtime events for frontend consumption.

    Usage:
        tracker = ProgressTracker(request_id="MGR-2026-00001")
        tracker.start()

        for doctype in doctypes:
            tracker.start_doctype(doctype, total_records=10)
            for i in range(10):
                # Create record...
                tracker.increment_record()
            tracker.finish_doctype()

        tracker.finish()
    """

    def __init__(self, request_id: str, user: Optional[str] = None):
        """
        Initialize the progress tracker.

        Args:
            request_id: The Mock Generation Request ID to track
            user: Optional user to emit events to (defaults to current user)
        """
        self.request_id = request_id
        self.user = user or frappe.session.user

        # Overall tracking
        self.start_time: Optional[float] = None
        self.total_doctypes: int = 0
        self.completed_doctypes: int = 0
        self.total_records: int = 0
        self.completed_records: int = 0

        # Per-DocType tracking
        self.current_doctype: Optional[str] = None
        self.doctype_start_time: Optional[float] = None
        self.doctype_total_records: int = 0
        self.doctype_completed_records: int = 0

        # Timing for ETA calculation
        self.record_times: list = []  # Store recent record creation times
        self.max_timing_samples: int = 50  # Max samples for moving average

    def start(self, total_doctypes: int = 0, total_records: int = 0):
        """
        Start tracking a generation session.

        Args:
            total_doctypes: Total number of DocTypes to process
            total_records: Total number of records to generate
        """
        self.start_time = time.time()
        self.total_doctypes = total_doctypes
        self.total_records = total_records
        self.completed_doctypes = 0
        self.completed_records = 0

        emit_progress(
            request_id=self.request_id,
            percent=0,
            message=_("Starting generation..."),
            user=self.user,
            extra_data={
                "phase": "starting",
                "total_doctypes": total_doctypes,
                "total_records": total_records
            }
        )

    def start_doctype(self, doctype_name: str, total_records: int):
        """
        Start tracking progress for a specific DocType.

        Args:
            doctype_name: Name of the DocType being processed
            total_records: Number of records to generate for this DocType
        """
        self.current_doctype = doctype_name
        self.doctype_start_time = time.time()
        self.doctype_total_records = total_records
        self.doctype_completed_records = 0

        emit_doctype_progress(
            request_id=self.request_id,
            doctype=doctype_name,
            current=0,
            total=total_records,
            message=_("Starting {0}...").format(doctype_name),
            user=self.user
        )

        # Update overall progress
        self._emit_overall_progress()

    def increment_record(self, success: bool = True):
        """
        Increment the record count after creating a record.

        Args:
            success: Whether the record was created successfully
        """
        # Track timing for ETA
        current_time = time.time()
        if self.doctype_start_time:
            elapsed = current_time - self.doctype_start_time
            if self.doctype_completed_records > 0:
                self.record_times.append(elapsed / self.doctype_completed_records)
                # Keep only recent samples
                if len(self.record_times) > self.max_timing_samples:
                    self.record_times.pop(0)

        # Update counts
        self.doctype_completed_records += 1
        if success:
            self.completed_records += 1

        # Emit per-DocType progress
        emit_doctype_progress(
            request_id=self.request_id,
            doctype=self.current_doctype,
            current=self.doctype_completed_records,
            total=self.doctype_total_records,
            message=_("Creating {0} ({1}/{2})").format(
                self.current_doctype,
                self.doctype_completed_records,
                self.doctype_total_records
            ),
            user=self.user
        )

        # Update overall progress less frequently to reduce overhead
        if self.doctype_completed_records % 5 == 0 or self.doctype_completed_records == self.doctype_total_records:
            self._emit_overall_progress()

    def finish_doctype(self, doctype_name: Optional[str] = None):
        """
        Mark a DocType as completed.

        Args:
            doctype_name: Optional DocType name (defaults to current)
        """
        doctype = doctype_name or self.current_doctype
        self.completed_doctypes += 1

        # Calculate time for this DocType
        elapsed = 0
        if self.doctype_start_time:
            elapsed = time.time() - self.doctype_start_time

        emit_doctype_progress(
            request_id=self.request_id,
            doctype=doctype,
            current=self.doctype_total_records,
            total=self.doctype_total_records,
            message=_("{0} completed in {1:.1f}s").format(doctype, elapsed),
            user=self.user,
            completed=True
        )

        # Reset DocType tracking
        self.current_doctype = None
        self.doctype_start_time = None

        self._emit_overall_progress()

    def finish(self, success: bool = True, message: Optional[str] = None):
        """
        Finish the generation session.

        Args:
            success: Whether generation completed successfully
            message: Optional completion message
        """
        elapsed = 0
        if self.start_time:
            elapsed = time.time() - self.start_time

        if success:
            final_message = message or _("Generation completed successfully in {0:.1f}s").format(elapsed)
            percent = 100
        else:
            final_message = message or _("Generation failed after {0:.1f}s").format(elapsed)
            percent = self.get_percent()

        emit_progress(
            request_id=self.request_id,
            percent=percent,
            message=final_message,
            user=self.user,
            extra_data={
                "phase": "completed" if success else "failed",
                "total_doctypes": self.total_doctypes,
                "completed_doctypes": self.completed_doctypes,
                "total_records": self.total_records,
                "completed_records": self.completed_records,
                "elapsed_seconds": elapsed
            }
        )

        # Emit status change
        emit_status(
            request_id=self.request_id,
            status="Completed" if success else "Failed",
            message=final_message,
            user=self.user
        )

    def get_percent(self) -> float:
        """
        Calculate the current progress percentage.

        Returns:
            Progress percentage (0-100)
        """
        if self.total_records == 0:
            if self.total_doctypes == 0:
                return 0
            # Use DocType progress if no record count
            return (self.completed_doctypes / self.total_doctypes) * 100

        return (self.completed_records / self.total_records) * 100

    def get_eta(self) -> Optional[float]:
        """
        Calculate estimated time to completion.

        Returns:
            ETA in seconds, or None if not calculable
        """
        return calculate_eta(
            completed=self.completed_records,
            total=self.total_records,
            start_time=self.start_time,
            record_times=self.record_times
        )

    def _emit_overall_progress(self):
        """Emit overall progress update."""
        percent = self.get_percent()
        eta = self.get_eta()

        message_parts = [
            _("Processing {0}").format(self.current_doctype) if self.current_doctype else _("Processing..."),
            _("({0}/{1} records)").format(self.completed_records, self.total_records)
        ]

        if eta is not None and eta > 0:
            eta_str = format_eta(eta)
            message_parts.append(_("ETA: {0}").format(eta_str))

        emit_progress(
            request_id=self.request_id,
            percent=percent,
            message=" ".join(message_parts),
            user=self.user,
            extra_data={
                "phase": "processing",
                "current_doctype": self.current_doctype,
                "completed_doctypes": self.completed_doctypes,
                "total_doctypes": self.total_doctypes,
                "completed_records": self.completed_records,
                "total_records": self.total_records,
                "eta_seconds": eta
            }
        )


def emit_progress(
    request_id: str,
    percent: float,
    message: str,
    user: Optional[str] = None,
    extra_data: Optional[Dict[str, Any]] = None
):
    """
    Emit a general progress event via Frappe realtime.

    This is the main function for emitting progress updates that
    the frontend can subscribe to for live updates.

    Args:
        request_id: The Mock Generation Request ID
        percent: Progress percentage (0-100)
        message: Human-readable progress message
        user: Optional user to emit to (defaults to current user)
        extra_data: Optional additional data to include

    Example:
        emit_progress(
            request_id="MGR-2026-00001",
            percent=50,
            message="Processing Customer DocType..."
        )
    """
    event_data = {
        "request_id": request_id,
        "percent": min(100, max(0, percent)),  # Clamp to 0-100
        "message": message,
        "timestamp": now_datetime().isoformat()
    }

    if extra_data:
        event_data.update(extra_data)

    frappe.publish_realtime(
        event="mock_engine_progress",
        message=event_data,
        user=user or frappe.session.user
    )


def emit_doctype_progress(
    request_id: str,
    doctype: str,
    current: int,
    total: int,
    message: str,
    user: Optional[str] = None,
    completed: bool = False
):
    """
    Emit a DocType-specific progress event.

    This provides more granular progress tracking for individual
    DocTypes being processed during generation.

    Args:
        request_id: The Mock Generation Request ID
        doctype: Name of the DocType being processed
        current: Number of records completed for this DocType
        total: Total records to generate for this DocType
        message: Human-readable progress message
        user: Optional user to emit to
        completed: Whether this DocType is fully completed

    Example:
        emit_doctype_progress(
            request_id="MGR-2026-00001",
            doctype="Customer",
            current=5,
            total=10,
            message="Creating Customer (5/10)"
        )
    """
    percent = (current / total * 100) if total > 0 else 0

    event_data = {
        "request_id": request_id,
        "doctype": doctype,
        "current": current,
        "total": total,
        "percent": min(100, max(0, percent)),
        "message": message,
        "completed": completed,
        "timestamp": now_datetime().isoformat()
    }

    frappe.publish_realtime(
        event="mock_engine_doctype_progress",
        message=event_data,
        user=user or frappe.session.user
    )


def emit_status(
    request_id: str,
    status: str,
    message: str,
    user: Optional[str] = None
):
    """
    Emit a status change event.

    Used to notify the frontend when the generation request
    transitions to a new status (e.g., Processing → Completed).

    Args:
        request_id: The Mock Generation Request ID
        status: New status value
        message: Human-readable status message
        user: Optional user to emit to
    """
    event_data = {
        "request_id": request_id,
        "status": status,
        "message": message,
        "timestamp": now_datetime().isoformat()
    }

    frappe.publish_realtime(
        event="mock_engine_status",
        message=event_data,
        user=user or frappe.session.user
    )


def emit_error(
    request_id: str,
    error: str,
    doctype: Optional[str] = None,
    record_index: Optional[int] = None,
    user: Optional[str] = None
):
    """
    Emit an error event.

    Used to notify the frontend when an error occurs during
    generation. Non-fatal errors can be emitted while
    generation continues.

    Args:
        request_id: The Mock Generation Request ID
        error: Error message
        doctype: Optional DocType where error occurred
        record_index: Optional record index where error occurred
        user: Optional user to emit to
    """
    event_data = {
        "request_id": request_id,
        "error": error,
        "timestamp": now_datetime().isoformat()
    }

    if doctype:
        event_data["doctype"] = doctype
    if record_index is not None:
        event_data["record_index"] = record_index

    frappe.publish_realtime(
        event="mock_engine_error",
        message=event_data,
        user=user or frappe.session.user
    )


def calculate_eta(
    completed: int,
    total: int,
    start_time: Optional[float] = None,
    record_times: Optional[list] = None
) -> Optional[float]:
    """
    Calculate estimated time to completion.

    Uses either a simple linear extrapolation based on elapsed time,
    or a moving average of recent record creation times for more
    accurate estimates.

    Args:
        completed: Number of items completed
        total: Total number of items
        start_time: Start time as Unix timestamp
        record_times: Optional list of per-record times for moving average

    Returns:
        Estimated seconds remaining, or None if not calculable

    Example:
        eta = calculate_eta(
            completed=50,
            total=100,
            start_time=time.time() - 60  # Started 60 seconds ago
        )
        # Returns approximately 60.0 (another minute expected)
    """
    if completed == 0 or total == 0:
        return None

    remaining = total - completed

    if remaining <= 0:
        return 0

    # Use moving average if available
    if record_times and len(record_times) >= 3:
        avg_time_per_record = sum(record_times[-10:]) / len(record_times[-10:])
        return remaining * avg_time_per_record

    # Fall back to linear extrapolation
    if start_time:
        elapsed = time.time() - start_time
        if elapsed > 0:
            rate = completed / elapsed
            if rate > 0:
                return remaining / rate

    return None


def format_eta(eta_seconds: float) -> str:
    """
    Format ETA seconds into a human-readable string.

    Args:
        eta_seconds: ETA in seconds

    Returns:
        Formatted string like "2m 30s" or "1h 5m"
    """
    if eta_seconds < 60:
        return _("{0}s").format(int(eta_seconds))
    elif eta_seconds < 3600:
        minutes = int(eta_seconds // 60)
        seconds = int(eta_seconds % 60)
        return _("{0}m {1}s").format(minutes, seconds)
    else:
        hours = int(eta_seconds // 3600)
        minutes = int((eta_seconds % 3600) // 60)
        return _("{0}h {1}m").format(hours, minutes)


def update_request_progress(
    request_id: str,
    percent: float,
    message: str,
    current_doctype: Optional[str] = None,
    emit_event: bool = True
):
    """
    Update progress on the Mock Generation Request document.

    This combines database updates with realtime event emission
    for convenience when updating progress from the data manager.

    Args:
        request_id: The Mock Generation Request ID
        percent: Progress percentage (0-100)
        message: Progress message
        current_doctype: Current DocType being processed
        emit_event: Whether to also emit a realtime event
    """
    try:
        request_doc = frappe.get_doc("Mock Generation Request", request_id)
        request_doc.update_progress(
            percent=percent,
            message=message,
            current_doctype=current_doctype,
            commit=True
        )

        if emit_event:
            emit_progress(
                request_id=request_id,
                percent=percent,
                message=message,
                extra_data={"current_doctype": current_doctype}
            )
    except Exception as e:
        frappe.log_error(
            message=f"Failed to update progress for {request_id}: {str(e)}",
            title="Progress Tracker Error"
        )


def create_tracker_for_request(request_id: str) -> ProgressTracker:
    """
    Create a ProgressTracker instance for a Mock Generation Request.

    Initializes the tracker with the correct totals from the request
    document's DocType configurations.

    Args:
        request_id: The Mock Generation Request ID

    Returns:
        Configured ProgressTracker instance
    """
    request_doc = frappe.get_doc("Mock Generation Request", request_id)

    # Calculate totals from DocType configs
    enabled_configs = request_doc.get_enabled_doctype_configs()
    total_doctypes = len(enabled_configs)
    total_records = sum(config.record_count or 0 for config in enabled_configs)

    tracker = ProgressTracker(request_id=request_id)
    tracker.total_doctypes = total_doctypes
    tracker.total_records = total_records

    return tracker
