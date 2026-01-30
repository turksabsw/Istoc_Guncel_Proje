// Copyright (c) 2024, TR TradeHub and contributors
// For license information, please see license.txt

frappe.ui.form.on('Seller Profile', {
    refresh: function(frm) {
        // Set up query filter for organization dropdown
        // Only show organizations belonging to the selected tenant
        frm.set_query('organization', function() {
            if (frm.doc.tenant) {
                return {
                    filters: {
                        'tenant': frm.doc.tenant
                    }
                };
            }
            // If no tenant selected, return empty to prevent selection
            // User should select tenant first, or organization will auto-populate tenant
            return {};
        });

        // Make tenant field read-only when organization is selected
        // (since tenant is auto-populated from organization via fetch_from)
        frm.set_df_property('tenant', 'read_only', frm.doc.organization ? 1 : 0);
    },

    tenant: function(frm) {
        // When tenant changes, clear the organization field
        // because the previously selected organization may not belong to the new tenant
        if (frm.doc.organization) {
            // Check if current organization belongs to new tenant
            if (frm.doc.tenant) {
                frappe.db.get_value('Organization', frm.doc.organization, 'tenant', function(r) {
                    if (r && r.tenant !== frm.doc.tenant) {
                        // Organization doesn't belong to new tenant, clear it
                        frm.set_value('organization', null);
                        frappe.show_alert({
                            message: __('Organization cleared because it does not belong to the selected Tenant'),
                            indicator: 'orange'
                        });
                    }
                });
            } else {
                // Tenant was cleared, also clear organization
                frm.set_value('organization', null);
            }
        }
    },

    organization: function(frm) {
        // When organization changes, update read-only state of tenant field
        frm.set_df_property('tenant', 'read_only', frm.doc.organization ? 1 : 0);

        // If organization is cleared, allow tenant to be edited again
        if (!frm.doc.organization) {
            frm.set_df_property('tenant', 'read_only', 0);
        }
    }
});
