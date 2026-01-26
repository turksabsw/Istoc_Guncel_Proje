# Copyright (c) 2026, Mock Engine and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class MockEngineSettings(Document):
    """
    Single DocType for Mock Engine configuration settings.

    Stores API keys, default locale/industry, batch processing settings,
    and lists of excluded apps and DocTypes.
    """

    def validate(self):
        """Validate settings before saving."""
        self.validate_batch_size()
        self.validate_rate_limit_delay()

    def validate_batch_size(self):
        """Ensure batch size is a positive integer."""
        if self.batch_size and self.batch_size < 1:
            frappe.throw(frappe._("Batch Size must be at least 1"))

    def validate_rate_limit_delay(self):
        """Ensure rate limit delay is non-negative."""
        if self.rate_limit_delay and self.rate_limit_delay < 0:
            frappe.throw(frappe._("Rate Limit Delay cannot be negative"))

    @staticmethod
    def get_settings():
        """
        Get the Mock Engine Settings singleton.

        Returns:
            MockEngineSettings: The settings document
        """
        return frappe.get_single("Mock Engine Settings")

    def get_gemini_api_key(self):
        """
        Get the decrypted Gemini API key.

        Returns:
            str: The Gemini API key or None if not set
        """
        return self.get_password("gemini_api_key")

    def get_unsplash_access_key(self):
        """
        Get the decrypted Unsplash access key.

        Returns:
            str: The Unsplash access key or None if not set
        """
        return self.get_password("unsplash_access_key")

    def get_excluded_app_names(self):
        """
        Get list of excluded app names.

        Returns:
            list: List of app names to exclude from mock data generation
        """
        return [row.app_name for row in self.excluded_apps]

    def get_excluded_doctype_names(self):
        """
        Get list of excluded DocType names.

        Returns:
            list: List of DocType names to exclude from mock data generation
        """
        return [row.doctype_name for row in self.excluded_doctypes]
