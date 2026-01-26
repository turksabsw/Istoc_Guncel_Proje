# Copyright (c) 2026, Mock Engine and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import now_datetime
import uuid


class MockGenerationLog(Document):
    """
    Audit trail DocType for tracking generated mock data.

    Stores information about each document created during mock data generation,
    including the Gemini AI prompts and responses used for generation.

    Fields:
        generation_request: Parent generation request
        doctype: DocType of the generated document
        document_name: Name of the created document
        mock_uuid: Unique identifier for tracking mock data
        is_mock_data: Flag indicating this is mock data
        created_at: Timestamp when the document was created
        gemini_prompt_used: The prompt sent to Gemini AI
        gemini_response: The response received from Gemini AI
        status: Status of the generated document (Created/Deleted/Error)
    """

    def before_insert(self):
        """Set defaults before inserting."""
        if not self.mock_uuid:
            self.mock_uuid = str(uuid.uuid4())
        if not self.created_at:
            self.created_at = now_datetime()
        if not self.status:
            self.status = "Created"

    def mark_deleted(self, commit=True):
        """
        Mark this log entry as deleted.

        Args:
            commit: Whether to commit the transaction
        """
        self.db_set("status", "Deleted")
        if commit:
            frappe.db.commit()

    def mark_error(self, commit=True):
        """
        Mark this log entry as error.

        Args:
            commit: Whether to commit the transaction
        """
        self.db_set("status", "Error")
        if commit:
            frappe.db.commit()


def create_log_entry(
    generation_request,
    doctype,
    document_name,
    mock_uuid=None,
    gemini_prompt_used=None,
    gemini_response=None,
    status="Created"
):
    """
    Create a new mock generation log entry.

    Args:
        generation_request: Name of the parent generation request
        doctype: DocType of the generated document
        document_name: Name of the created document
        mock_uuid: Unique identifier (auto-generated if not provided)
        gemini_prompt_used: The prompt sent to Gemini AI
        gemini_response: The response received from Gemini AI
        status: Status of the generated document

    Returns:
        MockGenerationLog: The created log entry
    """
    log = frappe.new_doc("Mock Generation Log")
    log.generation_request = generation_request
    log.doctype = doctype
    log.document_name = document_name
    log.mock_uuid = mock_uuid or str(uuid.uuid4())
    log.gemini_prompt_used = gemini_prompt_used
    log.gemini_response = gemini_response
    log.status = status
    log.created_at = now_datetime()
    log.is_mock_data = 1
    log.insert(ignore_permissions=True)
    return log


def get_logs_by_request(generation_request, status=None):
    """
    Get all log entries for a generation request.

    Args:
        generation_request: Name of the generation request
        status: Optional status filter

    Returns:
        list: List of log entries
    """
    filters = {"generation_request": generation_request}
    if status:
        filters["status"] = status
    return frappe.get_all(
        "Mock Generation Log",
        filters=filters,
        fields=["name", "doctype", "document_name", "mock_uuid", "status", "created_at"]
    )


def mark_logs_deleted(generation_request, commit=True):
    """
    Mark all log entries for a request as deleted.

    Args:
        generation_request: Name of the generation request
        commit: Whether to commit the transaction
    """
    frappe.db.sql("""
        UPDATE `tabMock Generation Log`
        SET status = 'Deleted'
        WHERE generation_request = %s AND status = 'Created'
    """, (generation_request,))
    if commit:
        frappe.db.commit()


def get_mock_documents(generation_request):
    """
    Get all mock documents created for a generation request.

    Args:
        generation_request: Name of the generation request

    Returns:
        dict: Dictionary mapping doctype to list of document names
    """
    logs = get_logs_by_request(generation_request, status="Created")
    documents = {}
    for log in logs:
        if log.doctype not in documents:
            documents[log.doctype] = []
        documents[log.doctype].append(log.document_name)
    return documents
