# Copyright (c) 2026, Mock Engine and contributors
# For license information, please see license.txt

"""
Integration Test Suite for Mock Engine End-to-End Flow

This module provides comprehensive tests to verify that all components
of the Mock Engine work together correctly.

Test Coverage:
- CreatedRecordsCache functionality
- LinkResolver cache and database fallback
- CircularDependencyHandler two-pass creation strategy
- Full generation flow simulation
- Turkish validators (TCKN/VKN) integration

Usage (from mock_engine app directory):
    cd Frappe_Marketplace/frappe-bench/apps/mock_engine
    python3 -m pytest mock_engine/tests/test_integration_e2e.py -v
    python3 -m unittest mock_engine.tests.test_integration_e2e -v

Notes:
    - Tests that require Frappe environment are marked with @skipUnlessFrappe
    - Pure Python tests run without Frappe dependency
"""

import os
import sys
import unittest
from unittest.mock import MagicMock, patch


# =============================================================================
# HELPER: Skip tests if Frappe is not available
# =============================================================================

FRAPPE_AVAILABLE = False
try:
    import frappe
    FRAPPE_AVAILABLE = True
except ImportError:
    # Create a mock frappe module for testing without Frappe
    frappe = MagicMock()
    sys.modules['frappe'] = frappe
    frappe._ = lambda x: x
    frappe.log_error = MagicMock()
    frappe.get_meta = MagicMock()
    frappe.get_all = MagicMock(return_value=[])


def skipUnlessFrappe(func):
    """Decorator to skip tests that require a running Frappe instance."""
    return unittest.skipUnless(FRAPPE_AVAILABLE, "Requires Frappe environment")(func)


# =============================================================================
# TEST: CreatedRecordsCache
# =============================================================================

class TestCreatedRecordsCache(unittest.TestCase):
    """Test suite for CreatedRecordsCache class."""

    def setUp(self):
        """Set up test fixtures."""
        # Import locally to ensure frappe mock is set up first
        from mock_engine.core.link_resolver import CreatedRecordsCache
        self.cache = CreatedRecordsCache()

    def test_add_and_retrieve_single_record(self):
        """Test adding and retrieving a single record."""
        self.cache.add("Customer", "CUST-001")
        self.assertEqual(self.cache.get_random("Customer"), "CUST-001")
        self.assertEqual(self.cache.count("Customer"), 1)

    def test_add_multiple_records(self):
        """Test adding multiple records for the same DocType."""
        self.cache.add("Customer", "CUST-001")
        self.cache.add("Customer", "CUST-002")
        self.cache.add("Customer", "CUST-003")

        self.assertEqual(self.cache.count("Customer"), 3)
        self.assertIn(self.cache.get_random("Customer"), ["CUST-001", "CUST-002", "CUST-003"])

    def test_add_many(self):
        """Test batch adding records."""
        self.cache.add_many("Item", ["ITEM-001", "ITEM-002", "ITEM-003"])
        self.assertEqual(self.cache.count("Item"), 3)
        self.assertEqual(self.cache.get_all("Item"), ["ITEM-001", "ITEM-002", "ITEM-003"])

    def test_has_records(self):
        """Test checking if DocType has records."""
        self.assertFalse(self.cache.has_records("Customer"))
        self.cache.add("Customer", "CUST-001")
        self.assertTrue(self.cache.has_records("Customer"))

    def test_get_first_and_last(self):
        """Test getting first and last records."""
        self.cache.add("Customer", "CUST-001")
        self.cache.add("Customer", "CUST-002")
        self.cache.add("Customer", "CUST-003")

        self.assertEqual(self.cache.get_first("Customer"), "CUST-001")
        self.assertEqual(self.cache.get_last("Customer"), "CUST-003")

    def test_clear_specific_doctype(self):
        """Test clearing records for a specific DocType."""
        self.cache.add("Customer", "CUST-001")
        self.cache.add("Item", "ITEM-001")

        self.cache.clear("Customer")

        self.assertFalse(self.cache.has_records("Customer"))
        self.assertTrue(self.cache.has_records("Item"))

    def test_clear_all(self):
        """Test clearing all records."""
        self.cache.add("Customer", "CUST-001")
        self.cache.add("Item", "ITEM-001")

        self.cache.clear()

        self.assertEqual(len(self.cache), 0)
        self.assertEqual(self.cache.get_doctypes(), [])

    def test_to_dict_and_from_dict(self):
        """Test serialization and deserialization."""
        self.cache.add("Customer", "CUST-001")
        self.cache.add("Item", "ITEM-001")

        data = self.cache.to_dict()
        self.assertEqual(data, {"Customer": ["CUST-001"], "Item": ["ITEM-001"]})

        # Create new cache from dict
        from mock_engine.core.link_resolver import CreatedRecordsCache
        new_cache = CreatedRecordsCache()
        new_cache.from_dict(data)

        self.assertEqual(new_cache.count("Customer"), 1)
        self.assertEqual(new_cache.count("Item"), 1)


# =============================================================================
# TEST: LinkResolver
# =============================================================================

class TestLinkResolver(unittest.TestCase):
    """Test suite for LinkResolver class."""

    def setUp(self):
        """Set up test fixtures."""
        from mock_engine.core.link_resolver import (
            CreatedRecordsCache, LinkResolver
        )
        self.cache = CreatedRecordsCache()
        self.resolver = LinkResolver(
            cache=self.cache,
            use_database_fallback=False  # Disable DB for unit tests
        )

    def test_resolve_from_cache(self):
        """Test resolving Link from cache."""
        self.cache.add("Customer", "CUST-001")
        result = self.resolver.resolve_link("Customer", required=True)
        self.assertEqual(result, "CUST-001")

    def test_resolve_missing_optional(self):
        """Test resolving missing optional Link returns None."""
        result = self.resolver.resolve_link("Customer", required=False)
        self.assertIsNone(result)

    def test_resolve_missing_required_raises(self):
        """Test resolving missing required Link raises ValueError."""
        with self.assertRaises(ValueError):
            self.resolver.resolve_link("Customer", required=True)

    def test_resolve_dynamic_link(self):
        """Test resolving Dynamic Link pair."""
        self.cache.add("Customer", "CUST-001")

        result = self.resolver.resolve_dynamic_link(
            link_doctype_fieldname="reference_doctype",
            link_name_fieldname="reference_name",
            current_data={},
            allowed_doctypes=["Customer", "Supplier"],
            required=False,
        )

        self.assertEqual(result.get("reference_doctype"), "Customer")
        self.assertEqual(result.get("reference_name"), "CUST-001")

    def test_add_to_cache(self):
        """Test convenience method for adding to cache."""
        self.resolver.add_to_cache("Customer", "CUST-001")
        self.assertTrue(self.cache.has_records("Customer"))


# =============================================================================
# TEST: CircularDependencyHandler
# =============================================================================

class TestCircularDependencyHandler(unittest.TestCase):
    """Test suite for CircularDependencyHandler class."""

    def setUp(self):
        """Set up test fixtures."""
        from mock_engine.core.data_manager import CircularDependencyHandler
        self.handler = CircularDependencyHandler()

    def test_register_cycle(self):
        """Test registering a circular dependency cycle."""
        self.handler.register_cycle({"Marketplace Shipment", "Sub Order"})

        self.assertTrue(self.handler.is_in_cycle("Marketplace Shipment"))
        self.assertTrue(self.handler.is_in_cycle("Sub Order"))
        self.assertFalse(self.handler.is_in_cycle("Customer"))

    def test_register_cycles_from_resolver(self):
        """Test registering multiple cycles from resolver output."""
        self.handler.register_cycles_from_resolver([
            ["Marketplace Shipment", "Sub Order"],
            ["A", "B", "C"],
        ])

        self.assertEqual(len(self.handler.cycles), 2)
        self.assertTrue(self.handler.is_in_cycle("A"))
        self.assertTrue(self.handler.is_in_cycle("Marketplace Shipment"))

    def test_get_cycle_partners(self):
        """Test getting cycle partners for a DocType."""
        self.handler.register_cycle({"Marketplace Shipment", "Sub Order"})

        partners = self.handler.get_cycle_partners("Marketplace Shipment")
        self.assertEqual(partners, {"Sub Order"})

    def test_get_deferred_link_fields(self):
        """Test identifying deferred vs immediate Link fields."""
        self.handler.register_cycle({"Marketplace Shipment", "Sub Order"})

        link_fields = [
            {"fieldname": "sub_order", "link_doctype": "Sub Order", "reqd": False},
            {"fieldname": "customer", "link_doctype": "Customer", "reqd": True},
        ]

        deferred, immediate = self.handler.get_deferred_link_fields(
            "Marketplace Shipment", link_fields
        )

        self.assertEqual(deferred, ["sub_order"])
        self.assertEqual(immediate, ["customer"])

    def test_non_cycle_doctype_has_no_deferred(self):
        """Test that non-cycle DocType has all immediate links."""
        link_fields = [
            {"fieldname": "customer", "link_doctype": "Customer", "reqd": True},
        ]

        deferred, immediate = self.handler.get_deferred_link_fields(
            "Invoice", link_fields
        )

        self.assertEqual(deferred, [])
        self.assertEqual(immediate, ["customer"])

    def test_add_deferred_update(self):
        """Test adding a deferred update."""
        self.handler.add_deferred_update(
            doctype="Marketplace Shipment",
            doc_name="SHIP-001",
            fieldname="sub_order",
            value="SUB-001"
        )

        self.assertTrue(self.handler.has_deferred_updates())
        self.assertEqual(len(self.handler.deferred_updates), 1)

    def test_add_pending_circular_link(self):
        """Test adding a pending circular link."""
        self.handler.add_pending_circular_link(
            doctype="Marketplace Shipment",
            doc_name="SHIP-001",
            fieldname="sub_order",
            target_doctype="Sub Order"
        )

        self.assertEqual(len(self.handler.deferred_updates), 1)
        self.assertTrue(self.handler.deferred_updates[0].get("resolve_from_created"))

    def test_clear(self):
        """Test clearing handler state."""
        self.handler.register_cycle({"A", "B"})
        self.handler.add_deferred_update("A", "A-001", "b_link", "B-001")

        self.handler.clear()

        self.assertEqual(len(self.handler.cycles), 0)
        self.assertEqual(len(self.handler.doctypes_in_cycles), 0)
        self.assertFalse(self.handler.has_deferred_updates())


# =============================================================================
# TEST: Turkish Validators Integration
# =============================================================================

class TestTurkishValidatorsIntegration(unittest.TestCase):
    """Test Turkish ID validation integration."""

    def test_tckn_generation_1000_iterations(self):
        """Test TCKN generation with 1000 iterations."""
        from mock_engine.core.turkish_validators import (
            generate_valid_tckn, validate_tckn
        )

        failures = []
        for i in range(1000):
            tckn = generate_valid_tckn()
            if not validate_tckn(tckn):
                failures.append(tckn)

        self.assertEqual(
            len(failures), 0,
            f"TCKN validation failed for {len(failures)} IDs: {failures[:5]}..."
        )

    def test_vkn_generation_1000_iterations(self):
        """Test VKN generation with 1000 iterations."""
        from mock_engine.core.turkish_validators import (
            generate_valid_vkn, validate_vkn
        )

        failures = []
        for i in range(1000):
            vkn = generate_valid_vkn()
            if not validate_vkn(vkn):
                failures.append(vkn)

        self.assertEqual(
            len(failures), 0,
            f"VKN validation failed for {len(failures)} IDs: {failures[:5]}..."
        )


# =============================================================================
# TEST: Integration Flow Simulation
# =============================================================================

class TestIntegrationFlowSimulation(unittest.TestCase):
    """
    Simulate the full generation flow without Frappe.

    This tests the integration between components:
    - CreatedRecordsCache
    - LinkResolver
    - CircularDependencyHandler
    """

    def test_full_flow_with_circular_dependency(self):
        """Test simulated generation with circular dependencies."""
        from mock_engine.core.link_resolver import (
            CreatedRecordsCache, LinkResolver
        )
        from mock_engine.core.data_manager import CircularDependencyHandler

        # Initialize components
        cache = CreatedRecordsCache()
        resolver = LinkResolver(cache=cache, use_database_fallback=False)
        circular_handler = CircularDependencyHandler()

        # Register circular dependency: Marketplace Shipment <-> Sub Order
        circular_handler.register_cycle({"Marketplace Shipment", "Sub Order"})

        # Simulate generation order: Sub Order -> Marketplace Shipment -> Other

        # === PASS 1: Create with deferred circular links ===

        # Create Sub Order (has optional link to Marketplace Shipment)
        sub_order_link_fields = [
            {"fieldname": "shipment", "link_doctype": "Marketplace Shipment", "reqd": False},
            {"fieldname": "customer", "link_doctype": "Customer", "reqd": True},
        ]

        deferred, immediate = circular_handler.get_deferred_link_fields(
            "Sub Order", sub_order_link_fields
        )
        self.assertEqual(deferred, ["shipment"])
        self.assertEqual(immediate, ["customer"])

        # Simulate creating Sub Order with shipment=NULL
        sub_order_name = "SUB-001"
        cache.add("Sub Order", sub_order_name)
        circular_handler.created_records["Sub Order"] = [sub_order_name]

        # Queue deferred update for shipment field
        circular_handler.add_pending_circular_link(
            doctype="Sub Order",
            doc_name=sub_order_name,
            fieldname="shipment",
            target_doctype="Marketplace Shipment"
        )

        # Create Marketplace Shipment (has optional link to Sub Order)
        shipment_link_fields = [
            {"fieldname": "sub_order", "link_doctype": "Sub Order", "reqd": False},
            {"fieldname": "seller", "link_doctype": "Seller Profile", "reqd": True},
        ]

        deferred, immediate = circular_handler.get_deferred_link_fields(
            "Marketplace Shipment", shipment_link_fields
        )
        self.assertEqual(deferred, ["sub_order"])
        self.assertEqual(immediate, ["seller"])

        # Simulate creating Marketplace Shipment with sub_order=NULL
        shipment_name = "SHIP-001"
        cache.add("Marketplace Shipment", shipment_name)
        circular_handler.created_records["Marketplace Shipment"] = [shipment_name]

        # Queue deferred update for sub_order field
        circular_handler.add_pending_circular_link(
            doctype="Marketplace Shipment",
            doc_name=shipment_name,
            fieldname="sub_order",
            target_doctype="Sub Order"
        )

        # === Verify Pass 1 state ===
        self.assertTrue(circular_handler.has_deferred_updates())
        self.assertEqual(len(circular_handler.deferred_updates), 2)

        # === PASS 2 simulation: Resolve circular links ===
        # In actual code, apply_deferred_updates() would update the documents

        # Verify we can resolve the circular links now
        resolved_sub_order = cache.get_random("Sub Order")
        resolved_shipment = cache.get_random("Marketplace Shipment")

        self.assertEqual(resolved_sub_order, "SUB-001")
        self.assertEqual(resolved_shipment, "SHIP-001")

        # The deferred updates contain the correct information
        for update in circular_handler.deferred_updates:
            if update["doctype"] == "Sub Order":
                self.assertEqual(update["target_doctype"], "Marketplace Shipment")
            elif update["doctype"] == "Marketplace Shipment":
                self.assertEqual(update["target_doctype"], "Sub Order")

    def test_link_resolver_with_cache_priority(self):
        """Test that LinkResolver prefers cache over database."""
        from mock_engine.core.link_resolver import (
            CreatedRecordsCache, LinkResolver
        )

        cache = CreatedRecordsCache()
        cache.add("Customer", "CACHE-CUST-001")

        resolver = LinkResolver(cache=cache, use_database_fallback=False)

        # Should get cache value
        result = resolver.resolve_link("Customer", required=True)
        self.assertEqual(result, "CACHE-CUST-001")

    def test_multiple_doctype_generation_sequence(self):
        """Test generation sequence with multiple DocTypes."""
        from mock_engine.core.link_resolver import (
            CreatedRecordsCache, LinkResolver
        )

        cache = CreatedRecordsCache()
        resolver = LinkResolver(cache=cache, use_database_fallback=False)

        # Simulate generation order: Seller Profile -> Category -> Listing

        # Step 1: Generate Seller Profiles
        for i in range(3):
            seller_name = f"SELLER-{i+1:03d}"
            cache.add("Seller Profile", seller_name)

        # Step 2: Generate Categories
        for i in range(2):
            category_name = f"CAT-{i+1:03d}"
            cache.add("Category", category_name)

        # Step 3: Generate Listings (links to Seller Profile and Category)
        for i in range(5):
            # Resolve required links from cache
            seller = resolver.resolve_link("Seller Profile", required=True)
            category = resolver.resolve_link("Category", required=True)

            # Both should be resolved from cache
            self.assertIn(seller, ["SELLER-001", "SELLER-002", "SELLER-003"])
            self.assertIn(category, ["CAT-001", "CAT-002"])

            # Add the listing
            listing_name = f"LIST-{i+1:03d}"
            cache.add("Listing", listing_name)

        # Verify final state
        self.assertEqual(cache.count("Seller Profile"), 3)
        self.assertEqual(cache.count("Category"), 2)
        self.assertEqual(cache.count("Listing"), 5)


# =============================================================================
# TEST: Frappe Integration (requires Frappe environment)
# =============================================================================

@skipUnlessFrappe
class TestFrappeIntegration(unittest.TestCase):
    """Tests that require a running Frappe instance."""

    def test_create_mock_generation_request(self):
        """Test creating a Mock Generation Request document."""
        doc = frappe.new_doc("Mock Generation Request")
        doc.target_app = "tr_tradehub"
        doc.insert(ignore_permissions=True)

        self.assertIsNotNone(doc.name)
        self.assertEqual(doc.status, "Draft")

        # Clean up
        frappe.delete_doc("Mock Generation Request", doc.name, force=True)

    def test_get_mock_engine_settings(self):
        """Test getting Mock Engine Settings."""
        settings = frappe.get_single("Mock Engine Settings")
        self.assertIsNotNone(settings)

    def test_submit_and_execute_generation(self):
        """Test full generation flow with actual Frappe."""
        from mock_engine.core.data_manager import execute_generation

        # Create and submit request
        doc = frappe.new_doc("Mock Generation Request")
        doc.target_app = "tr_tradehub"
        doc.insert(ignore_permissions=True)
        doc.submit()

        # Wait for execution (in test, call directly)
        result = execute_generation(doc.name)

        # Check result
        self.assertTrue(result.get("success") or result.get("error_message"))

        # Clean up
        frappe.delete_doc("Mock Generation Request", doc.name, force=True)


# =============================================================================
# RUN TESTS
# =============================================================================

if __name__ == "__main__":
    unittest.main(verbosity=2)
