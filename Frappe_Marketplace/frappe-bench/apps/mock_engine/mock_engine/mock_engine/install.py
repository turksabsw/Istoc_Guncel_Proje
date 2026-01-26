import frappe

def after_install():
    """Run after mock_engine installation"""
    frappe.msgprint("Mock Engine başarıyla kuruldu!")
    
def before_uninstall():
    """Run before mock_engine uninstallation"""
    pass
