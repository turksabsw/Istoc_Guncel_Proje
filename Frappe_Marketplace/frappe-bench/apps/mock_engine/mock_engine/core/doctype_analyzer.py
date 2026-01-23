# Copyright (c) 2026, Mock Engine and contributors
# For license information, please see license.txt

"""
DocType Analyzer Module

Provides functions for discovering installed Frappe apps, analyzing DocTypes,
retrieving field information, and determining Link field dependencies.

This module is the foundation for building the dependency graph used
in topological sorting for mock data generation order.
"""

import frappe
from frappe import _

# Default list of system DocTypes that should not have mock data generated
# These are core Frappe DocTypes that manage system functionality
SYSTEM_DOCTYPES = frozenset([
    "User",
    "Role",
    "Role Profile",
    "User Permission",
    "DocType",
    "DocField",
    "DocPerm",
    "Custom Field",
    "Property Setter",
    "Module Def",
    "Workspace",
    "Page",
    "Report",
    "Print Format",
    "Web Page",
    "Website Settings",
    "System Settings",
    "Email Account",
    "Email Domain",
    "Notification",
    "Scheduled Job Type",
    "Error Log",
    "Activity Log",
    "Version",
    "Comment",
    "Communication",
    "File",
    "Translation",
    # Additional system DocTypes
    "Server Script",
    "Client Script",
    "Workflow",
    "Workflow State",
    "Workflow Action",
    "Workflow Action Master",
    "Workflow Transition",
    "Letter Head",
    "Naming Series",
    "Auto Repeat",
    "Document Follow",
    "Event",
    "ToDo",
    "Email Template",
    "Email Queue",
    "Submission Queue",
    "RQ Job",
    "Prepared Report",
    "Access Log",
    "View Log",
    "Route History",
    "Data Import",
    "Data Export",
    "Deleted Document",
    "Domain",
    "Has Domain",
    "Language",
    "Gender",
    "Salutation",
    "Session Default Settings",
    "User Type",
    "User Select DocType Option",
    "User Document Type",
    "DefaultValue",
])

# Core Frappe apps that should be excluded by default
CORE_APPS = frozenset([
    "frappe",
])


def get_installed_apps():
    """
    Get list of installed Frappe apps excluding core Frappe.

    Returns apps that can have mock data generated for their DocTypes.
    Excludes Frappe core as it contains system DocTypes.

    Returns:
        list: List of installed app names (excluding 'frappe')
    """
    try:
        all_apps = frappe.get_installed_apps()

        # Get additional excluded apps from settings
        excluded_apps = set(CORE_APPS)
        try:
            settings = frappe.get_single("Mock Engine Settings")
            if hasattr(settings, 'get_excluded_app_names'):
                excluded_apps.update(settings.get_excluded_app_names())
        except Exception:
            # Settings may not exist yet
            pass

        # Filter out excluded apps
        available_apps = [
            app for app in all_apps
            if app not in excluded_apps
        ]

        return available_apps
    except Exception as e:
        frappe.log_error(
            message=str(e),
            title=_("Error getting installed apps")
        )
        return []


def get_app_doctypes(app_name):
    """
    Get all generatable DocTypes for a specific app.

    Retrieves DocTypes belonging to the app's module(s) that can have
    mock data generated (excludes system, virtual, single, and child table DocTypes).

    Args:
        app_name (str): The name of the app to get DocTypes for

    Returns:
        list: List of dict with DocType metadata:
            - name: DocType name
            - module: Module name
            - is_single: Whether it's a Single DocType
            - istable: Whether it's a Child Table
            - issingle: Whether it's a Single DocType (alias)
            - is_submittable: Whether it's submittable
            - description: DocType description
    """
    try:
        # Get app modules
        app_modules = get_app_modules(app_name)

        if not app_modules:
            return []

        # Get all DocTypes for these modules
        doctypes = frappe.get_all(
            "DocType",
            filters={
                "module": ["in", app_modules],
                "istable": 0,  # Exclude child tables
                "issingle": 0,  # Exclude single DocTypes
                "is_virtual": 0,  # Exclude virtual DocTypes
            },
            fields=[
                "name",
                "module",
                "issingle",
                "istable",
                "is_submittable",
                "description",
            ],
            order_by="name asc"
        )

        # Filter to only generatable DocTypes
        generatable_doctypes = [
            dt for dt in doctypes
            if is_generatable(dt.get("name"))
        ]

        # Enrich with additional metadata
        for dt in generatable_doctypes:
            dt["is_single"] = bool(dt.get("issingle"))
            dt["field_count"] = len(get_doctype_fields(dt.get("name")))
            dt["link_count"] = len(get_link_dependencies(dt.get("name")))

        return generatable_doctypes
    except Exception as e:
        frappe.log_error(
            message=str(e),
            title=_("Error getting DocTypes for app: {0}").format(app_name)
        )
        return []


def get_app_modules(app_name):
    """
    Get all modules belonging to an app.

    Args:
        app_name (str): The name of the app

    Returns:
        list: List of module names belonging to the app
    """
    try:
        # Get modules from Module Def
        modules = frappe.get_all(
            "Module Def",
            filters={"app_name": app_name},
            pluck="name"
        )

        # If no modules found via app_name filter, try reading modules.txt
        if not modules:
            modules = get_modules_from_file(app_name)

        return modules
    except Exception as e:
        frappe.log_error(
            message=str(e),
            title=_("Error getting modules for app: {0}").format(app_name)
        )
        return []


def get_modules_from_file(app_name):
    """
    Read modules from the app's modules.txt file.

    Args:
        app_name (str): The name of the app

    Returns:
        list: List of module names from modules.txt
    """
    import os

    try:
        app_path = frappe.get_app_path(app_name)
        modules_file = os.path.join(app_path, "modules.txt")

        if os.path.exists(modules_file):
            with open(modules_file, "r") as f:
                modules = [
                    line.strip() for line in f.readlines()
                    if line.strip() and not line.startswith("#")
                ]
                return modules
    except Exception:
        pass

    return []


def get_doctype_fields(doctype_name):
    """
    Get all fields for a DocType with their metadata.

    Returns comprehensive field information needed for mock data generation,
    including field type, options (for Link/Select fields), and validation rules.

    Args:
        doctype_name (str): The name of the DocType

    Returns:
        list: List of dict with field metadata:
            - fieldname: Field name
            - fieldtype: Field type (Data, Link, Select, etc.)
            - label: Field label
            - options: Options for Link/Select fields
            - reqd: Whether field is required
            - default: Default value
            - unique: Whether field must be unique
            - in_list_view: Whether shown in list view
            - read_only: Whether field is read-only
            - hidden: Whether field is hidden
            - description: Field description
            - length: Max length for Data fields
    """
    try:
        meta = frappe.get_meta(doctype_name)

        if not meta:
            return []

        fields = []
        for field in meta.fields:
            # Skip internal fields
            if field.fieldname in ("amended_from", "naming_series"):
                continue

            # Skip non-data fieldtypes
            if field.fieldtype in (
                "Section Break",
                "Column Break",
                "Tab Break",
                "Fold",
                "Button",
                "HTML",
            ):
                continue

            field_info = {
                "fieldname": field.fieldname,
                "fieldtype": field.fieldtype,
                "label": field.label or field.fieldname,
                "options": field.options,
                "reqd": bool(field.reqd),
                "default": field.default,
                "unique": bool(field.unique),
                "in_list_view": bool(field.in_list_view),
                "read_only": bool(field.read_only),
                "hidden": bool(field.hidden),
                "description": field.description,
                "length": field.length,
                "mandatory_depends_on": field.mandatory_depends_on,
                "read_only_depends_on": field.read_only_depends_on,
            }

            # Add Link-specific info
            if field.fieldtype == "Link" and field.options:
                field_info["link_doctype"] = field.options
                field_info["is_link"] = True

            # Add Table-specific info
            if field.fieldtype == "Table" and field.options:
                field_info["child_doctype"] = field.options
                field_info["is_table"] = True

            # Add Select options as list
            if field.fieldtype == "Select" and field.options:
                field_info["select_options"] = [
                    opt.strip() for opt in field.options.split("\n")
                    if opt.strip()
                ]

            fields.append(field_info)

        return fields
    except Exception as e:
        frappe.log_error(
            message=str(e),
            title=_("Error getting fields for DocType: {0}").format(doctype_name)
        )
        return []


def get_link_dependencies(doctype_name):
    """
    Get all Link field dependencies for a DocType.

    Identifies which other DocTypes must exist before this DocType
    can have mock data generated (due to required Link fields).

    Args:
        doctype_name (str): The name of the DocType

    Returns:
        list: List of dict with dependency info:
            - fieldname: The Link field name
            - linked_doctype: The DocType being linked to
            - is_required: Whether the link is mandatory
            - is_generatable: Whether the linked DocType can have mock data
    """
    try:
        meta = frappe.get_meta(doctype_name)

        if not meta:
            return []

        dependencies = []
        seen_doctypes = set()

        for field in meta.fields:
            if field.fieldtype == "Link" and field.options:
                linked_doctype = field.options

                # Skip self-references and duplicates
                if linked_doctype == doctype_name:
                    continue
                if linked_doctype in seen_doctypes:
                    continue

                seen_doctypes.add(linked_doctype)

                # Check if the linked DocType is generatable
                linked_is_generatable = is_generatable(linked_doctype)

                dependency = {
                    "fieldname": field.fieldname,
                    "linked_doctype": linked_doctype,
                    "is_required": bool(field.reqd),
                    "is_generatable": linked_is_generatable,
                    "label": field.label or field.fieldname,
                }

                dependencies.append(dependency)

        # Also check child tables for their Link dependencies
        for field in meta.fields:
            if field.fieldtype == "Table" and field.options:
                child_doctype = field.options
                child_links = get_child_table_link_dependencies(child_doctype, doctype_name)

                for child_link in child_links:
                    if child_link["linked_doctype"] not in seen_doctypes:
                        seen_doctypes.add(child_link["linked_doctype"])
                        child_link["from_child_table"] = child_doctype
                        dependencies.append(child_link)

        return dependencies
    except Exception as e:
        frappe.log_error(
            message=str(e),
            title=_("Error getting dependencies for DocType: {0}").format(doctype_name)
        )
        return []


def get_child_table_link_dependencies(child_doctype, parent_doctype):
    """
    Get Link dependencies from a child table DocType.

    Args:
        child_doctype (str): The child table DocType name
        parent_doctype (str): The parent DocType name (to exclude from results)

    Returns:
        list: List of dependency info dicts
    """
    try:
        meta = frappe.get_meta(child_doctype)

        if not meta:
            return []

        dependencies = []

        for field in meta.fields:
            if field.fieldtype == "Link" and field.options:
                linked_doctype = field.options

                # Skip parent reference and self-references
                if linked_doctype in (child_doctype, parent_doctype):
                    continue

                # Skip internal parent/parentfield/parenttype
                if field.fieldname in ("parent", "parentfield", "parenttype"):
                    continue

                dependency = {
                    "fieldname": field.fieldname,
                    "linked_doctype": linked_doctype,
                    "is_required": bool(field.reqd),
                    "is_generatable": is_generatable(linked_doctype),
                    "label": field.label or field.fieldname,
                }

                dependencies.append(dependency)

        return dependencies
    except Exception:
        return []


def is_generatable(doctype_name):
    """
    Check if a DocType can have mock data generated.

    Returns False for:
    - System DocTypes (User, Role, DocType, etc.)
    - Single DocTypes (Settings)
    - Virtual DocTypes
    - Child Table DocTypes
    - DocTypes in excluded list from Settings

    Args:
        doctype_name (str): The name of the DocType to check

    Returns:
        bool: True if mock data can be generated for this DocType
    """
    try:
        # Check against system doctypes list
        if doctype_name in SYSTEM_DOCTYPES:
            return False

        # Check against user-configured exclusions
        excluded_doctypes = get_excluded_doctypes()
        if doctype_name in excluded_doctypes:
            return False

        # Get DocType metadata
        try:
            meta = frappe.get_meta(doctype_name)
        except Exception:
            # DocType doesn't exist or can't be accessed
            return False

        if not meta:
            return False

        # Skip Single DocTypes
        if meta.issingle:
            return False

        # Skip Virtual DocTypes
        if getattr(meta, "is_virtual", False):
            return False

        # Skip Child Table DocTypes
        if meta.istable:
            return False

        # Skip DocTypes without any editable fields
        editable_fields = [
            f for f in meta.fields
            if f.fieldtype not in (
                "Section Break", "Column Break", "Tab Break",
                "Fold", "Button", "HTML"
            )
            and not f.read_only
        ]

        if not editable_fields:
            return False

        return True
    except Exception as e:
        frappe.log_error(
            message=str(e),
            title=_("Error checking if DocType is generatable: {0}").format(doctype_name)
        )
        return False


def get_excluded_doctypes():
    """
    Get the complete list of excluded DocTypes.

    Combines system DocTypes with user-configured exclusions from Settings.

    Returns:
        set: Set of DocType names to exclude from generation
    """
    excluded = set(SYSTEM_DOCTYPES)

    try:
        settings = frappe.get_single("Mock Engine Settings")
        if hasattr(settings, 'get_excluded_doctype_names'):
            excluded.update(settings.get_excluded_doctype_names())
    except Exception:
        # Settings may not exist yet
        pass

    return excluded


def analyze_doctype(doctype_name):
    """
    Get comprehensive analysis of a DocType for mock data generation.

    Combines field information, dependency analysis, and generatability checks
    into a single comprehensive response.

    Args:
        doctype_name (str): The name of the DocType to analyze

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
    """
    try:
        meta = frappe.get_meta(doctype_name)

        if not meta:
            return {
                "name": doctype_name,
                "error": _("DocType not found"),
                "is_generatable": False,
            }

        # Get field and dependency information
        fields = get_doctype_fields(doctype_name)
        dependencies = get_link_dependencies(doctype_name)
        generatable = is_generatable(doctype_name)

        # Get child tables
        child_tables = [
            {
                "fieldname": f["fieldname"],
                "child_doctype": f["child_doctype"],
                "label": f["label"],
            }
            for f in fields
            if f.get("is_table")
        ]

        # Count field types
        required_count = sum(1 for f in fields if f.get("reqd"))
        link_count = sum(1 for f in fields if f.get("is_link"))
        table_count = len(child_tables)

        # Determine reasons if not generatable
        reasons = []
        if not generatable:
            if doctype_name in SYSTEM_DOCTYPES:
                reasons.append(_("System DocType"))
            if doctype_name in get_excluded_doctypes():
                reasons.append(_("In excluded list"))
            if meta.issingle:
                reasons.append(_("Single DocType"))
            if getattr(meta, "is_virtual", False):
                reasons.append(_("Virtual DocType"))
            if meta.istable:
                reasons.append(_("Child Table DocType"))

        analysis = {
            "name": doctype_name,
            "module": meta.module,
            "is_generatable": generatable,
            "is_submittable": bool(meta.is_submittable),
            "is_single": bool(meta.issingle),
            "is_table": bool(meta.istable),
            "autoname": meta.autoname,
            "fields": fields,
            "link_dependencies": dependencies,
            "child_tables": child_tables,
            "required_fields": required_count,
            "link_fields": link_count,
            "table_fields": table_count,
            "total_fields": len(fields),
            "reasons_not_generatable": reasons,
        }

        return analysis
    except Exception as e:
        frappe.log_error(
            message=str(e),
            title=_("Error analyzing DocType: {0}").format(doctype_name)
        )
        return {
            "name": doctype_name,
            "error": str(e),
            "is_generatable": False,
        }


def get_doctype_naming_info(doctype_name):
    """
    Get naming information for a DocType.

    Helps determine how new documents will be named (autoname, naming series, etc.)

    Args:
        doctype_name (str): The name of the DocType

    Returns:
        dict: Naming information:
            - autoname: Autoname pattern
            - naming_rule: Naming rule type
            - has_naming_series: Whether naming series is used
    """
    try:
        meta = frappe.get_meta(doctype_name)

        if not meta:
            return {}

        return {
            "autoname": meta.autoname,
            "naming_rule": getattr(meta, "naming_rule", None),
            "has_naming_series": meta.autoname and "naming_series" in str(meta.autoname).lower(),
        }
    except Exception:
        return {}


def get_all_generatable_doctypes():
    """
    Get all generatable DocTypes across all installed apps.

    Returns:
        list: List of generatable DocType metadata
    """
    all_doctypes = []

    for app_name in get_installed_apps():
        app_doctypes = get_app_doctypes(app_name)
        for dt in app_doctypes:
            dt["app_name"] = app_name
            all_doctypes.append(dt)

    return all_doctypes
