"""
Mock Engine Installation Hooks

This module handles app installation and setup tasks including
populating default excluded doctypes and apps.
"""

import frappe
from frappe import _


def after_install():
    """
    Called after the Mock Engine app is installed.
    Populates the Mock Engine Settings with default excluded doctypes and apps.
    """
    try:
        setup_default_excluded_doctypes()
        setup_default_excluded_apps()
        frappe.db.commit()
    except Exception as e:
        frappe.log_error(
            message=str(e),
            title=_("Mock Engine Installation Error")
        )


def setup_default_excluded_doctypes():
    """
    Populate Mock Engine Settings with default excluded DocTypes.
    These are system DocTypes that should not have mock data generated.
    """
    from mock_engine.mock_engine.hooks import default_excluded_doctypes

    settings = frappe.get_single("Mock Engine Settings")

    # Only populate if the excluded_doctypes table is empty
    if not settings.excluded_doctypes:
        for doctype_name in default_excluded_doctypes:
            # Verify the doctype exists before adding
            if frappe.db.exists("DocType", doctype_name):
                settings.append("excluded_doctypes", {
                    "doctype_name": doctype_name
                })

        settings.save(ignore_permissions=True)


def setup_default_excluded_apps():
    """
    Populate Mock Engine Settings with default excluded apps.
    These are system apps that should not have mock data generated.
    """
    from mock_engine.mock_engine.hooks import default_excluded_apps

    settings = frappe.get_single("Mock Engine Settings")

    # Only populate if the excluded_apps table is empty
    if not settings.excluded_apps:
        for app_name in default_excluded_apps:
            # Verify the app is installed before adding
            if app_name in frappe.get_installed_apps():
                settings.append("excluded_apps", {
                    "app_name": app_name
                })

        settings.save(ignore_permissions=True)
