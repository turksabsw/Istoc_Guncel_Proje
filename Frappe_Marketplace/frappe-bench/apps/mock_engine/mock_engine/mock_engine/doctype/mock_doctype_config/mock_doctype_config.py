# Copyright (c) 2026, Mock Engine and contributors
# For license information, please see license.txt

from frappe.model.document import Document


class MockDoctypeConfig(Document):
    """Child table for per-DocType mock data generation settings.

    Fields:
        doctype_link: Target DocType to generate mock data for
        enabled: Enable/disable generation for this DocType
        record_count: Number of records to generate
        child_table_min: Minimum child table rows to generate
        child_table_max: Maximum child table rows to generate
        include_attachments: Whether to generate image attachments
        custom_prompt: Additional context for AI generation
        dependency_order: Calculated order based on Link field dependencies (readonly)
    """
    pass
