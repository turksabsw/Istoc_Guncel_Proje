app_name = "mock_engine"
app_title = "Mock Engine"
app_publisher = "Mock Engine"
app_description = "Frappe Mock Data Generator using AI (Google Gemini API)"
app_email = "info@mock-engine.com"
app_license = "MIT"
app_icon = "octicon octicon-database"
app_color = "#9c27b0"
app_version = "0.0.1"

# Required Apps
required_apps = ["frappe"]

# Fixtures
# --------
# Fixtures are data records exported from the database as JSON and loaded during
# app installation. Order matters - parent DocTypes should be loaded before children.
fixtures = [
    {
        "doctype": "Mock Generation Log",
        "filters": [["status", "=", "Created"]]
    },
]

# Default Excluded DocTypes
# -------------------------
# These system DocTypes should not have mock data generated for them.
# This list is used by the install script to populate the Mock Engine Settings.
default_excluded_doctypes = [
    "User", "Role", "Role Profile", "User Permission",
    "DocType", "DocField", "DocPerm", "Custom Field", "Property Setter",
    "Module Def", "Workspace", "Page", "Report", "Print Format",
    "Web Page", "Website Settings", "System Settings",
    "Email Account", "Email Domain", "Notification",
    "Scheduled Job Type", "Error Log", "Activity Log",
    "Version", "Comment", "Communication", "File", "Translation",
    "Prepared Report", "Webhook", "Webhook Request Log",
    "Server Script", "Client Script", "Custom DocPerm",
    "Number Card", "Dashboard", "Dashboard Chart",
    "Letter Head", "Email Template", "Address Template",
    "ToDo", "Event", "Session Default Settings",
    "Mock Engine Settings", "Mock Engine Excluded App",
    "Mock Engine Excluded DocType", "Mock DocType Config",
    "Mock Generation Request", "Mock Generation Log"
]

# Default Excluded Apps
# ---------------------
# These system apps should not have mock data generated for them.
default_excluded_apps = [
    "frappe"
]

# Module Definitions
# ------------------
# Define the modules that will be created in this app.
# Modules provide groupings for DocTypes in the Frappe Desk.

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/mock_engine/css/mock_engine.css"
# app_include_js = "/assets/mock_engine/js/mock_engine.js"

# include js, css files in header of web template
# web_include_css = "/assets/mock_engine/css/mock_engine.css"
# web_include_js = "/assets/mock_engine/js/mock_engine.js"

# include custom scss in every website theme (without signing in)
# website_theme_scss = "mock_engine/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page": "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype": "public/js/doctype.js"}
# doctype_list_js = {"doctype": "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype": "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype": "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "mock_engine/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
#     "Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
#     "methods": "mock_engine.utils.jinja_methods",
#     "filters": "mock_engine.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "mock_engine.mock_engine.install.before_install"
after_install = "mock_engine.mock_engine.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "mock_engine.uninstall.before_uninstall"
# after_uninstall = "mock_engine.uninstall.after_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "mock_engine.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
#     "Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
#     "Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
#     "ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
#     "*": {
#         "on_update": "method",
#         "on_cancel": "method",
#         "on_trash": "method"
#     }
# }

# Scheduled Tasks
# ---------------

scheduler_events = {
    "daily": [
        "mock_engine.mock_engine.tasks.cleanup_old_generation_logs"
    ],
    "weekly": [
        "mock_engine.mock_engine.tasks.cleanup_orphan_logs"
    ],
}

# Testing
# -------

# before_tests = "mock_engine.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
#     "frappe.desk.doctype.event.event.get_events": "mock_engine.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
#     "Task": "mock_engine.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["mock_engine.utils.before_request"]
# after_request = ["mock_engine.utils.after_request"]

# Job Events
# ----------
# before_job = ["mock_engine.utils.before_job"]
# after_job = ["mock_engine.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
#     {
#         "doctype": "{doctype_1}",
#         "filter_by": "{filter_by}",
#         "redact_fields": ["{field_1}", "{field_2}"],
#         "partial": 1,
#     },
#     {
#         "doctype": "{doctype_2}",
#         "filter_by": "{filter_by}",
#         "partial": 1,
#     },
#     {
#         "doctype": "{doctype_3}",
#         "strict": False,
#     },
#     {
#         "doctype": "{doctype_4}"
#     }
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
#     "mock_engine.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
#     "Logging DocType Name": 30  # days to retain logs
# }
