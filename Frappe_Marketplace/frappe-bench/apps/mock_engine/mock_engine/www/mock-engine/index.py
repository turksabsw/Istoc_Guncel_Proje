# Copyright (c) 2026, Mock Engine and contributors
# For license information, please see license.txt

"""
Mock Engine Dashboard Page Controller

This module provides the context for the /mock-engine dashboard page.
It supplies initial data for the app selector and configuration options.
"""

import frappe
from frappe import _


def get_context(context):
    """
    Get context data for the mock-engine dashboard page.

    This function is called by Frappe when rendering the /mock-engine page.
    It provides all the initial data needed by the frontend.

    Args:
        context: Frappe context dict to populate

    Returns:
        dict: Context with page data
    """
    # Check if user has permission
    if frappe.session.user == "Guest":
        frappe.throw(_("Please login to access Mock Engine"), frappe.PermissionError)

    # Get available apps
    try:
        from mock_engine.mock_engine.core.doctype_analyzer import get_installed_apps
        available_apps = get_installed_apps()
    except Exception:
        available_apps = []

    # Get settings
    settings = frappe.get_single("Mock Engine Settings")

    # Industry options (same as spec)
    industry_options = [
        {"value": "Genel", "label": _("Genel (General)")},
        {"value": "Restoran", "label": _("Restoran (Restaurant)")},
        {"value": "Giyim", "label": _("Giyim (Clothing)")},
        {"value": "Kuafor", "label": _("Kuafor (Hair Salon)")},
        {"value": "Insaat", "label": _("Insaat (Construction)")},
        {"value": "Saglik", "label": _("Saglik (Healthcare)")},
        {"value": "Teknoloji", "label": _("Teknoloji (Technology)")},
        {"value": "Egitim", "label": _("Egitim (Education)")},
        {"value": "Finans", "label": _("Finans (Finance)")},
        {"value": "Lojistik", "label": _("Lojistik (Logistics)")},
    ]

    # Locale options
    locale_options = [
        {"value": "tr_TR", "label": _("Turkish (Turkey)")},
        {"value": "en_US", "label": _("English (US)")},
    ]

    # Date range options
    date_range_options = [
        {"value": "Karisik", "label": _("Karisik (Mixed)")},
        {"value": "Gecmis", "label": _("Gecmis (Past)")},
        {"value": "Simdiki", "label": _("Simdiki (Present)")},
        {"value": "Gelecek", "label": _("Gelecek (Future)")},
    ]

    # Get recent generation requests
    recent_requests = frappe.get_all(
        "Mock Generation Request",
        fields=[
            "name",
            "target_app",
            "status",
            "progress_percent",
            "progress_message",
            "total_records_created",
            "creation",
            "modified"
        ],
        order_by="modified desc",
        limit=10
    )

    # Build context
    context.title = _("Mock Data Engine")
    context.available_apps = available_apps
    context.industry_options = industry_options
    context.locale_options = locale_options
    context.date_range_options = date_range_options
    context.recent_requests = recent_requests
    context.default_locale = settings.default_locale or "tr_TR"
    context.default_industry = settings.default_industry or "Genel"
    context.default_batch_size = settings.batch_size or 10
    context.has_gemini_key = bool(settings.get_password("gemini_api_key"))
    context.has_unsplash_key = bool(settings.get_password("unsplash_access_key"))

    # Page metadata
    context.no_cache = 1
    context.show_sidebar = False

    return context
