# Copyright (c) 2026, Mock Engine and contributors
# For license information, please see license.txt

"""
Link Resolver Module

Provides classes and functions for managing created records during mock data
generation and resolving Link field values to existing documents.

This module is essential for Phase 4 (Link Resolution) and Phase 5
(Circular Dependency Handling) of the mock engine architecture.

Main Components:
- CreatedRecordsCache: In-memory cache for tracking created records by DocType
- LinkResolver: Resolves Link field values from cache, database, or on-demand creation
- Helper functions for analyzing Link and Dynamic Link fields
"""

import random
from collections import defaultdict
from typing import Any, Dict, List, Optional, Set, Tuple

import frappe
from frappe import _


# =============================================================================
# CREATED RECORDS CACHE
# =============================================================================


class CreatedRecordsCache:
    """
    In-memory cache for tracking records created during mock data generation.

    This cache maintains a mapping of DocType names to lists of created document
    names, enabling efficient Link field resolution without database queries.

    The cache is used by:
    1. The generation loop to track newly created records
    2. LinkResolver to find existing records for Link fields
    3. Circular dependency handler for two-pass creation

    Thread Safety:
        This class is NOT thread-safe. Each generation request should use
        its own cache instance.

    Example:
        >>> cache = CreatedRecordsCache()
        >>> cache.add("Customer", "CUST-001")
        >>> cache.add("Customer", "CUST-002")
        >>> cache.get_random("Customer")  # Returns "CUST-001" or "CUST-002"
        >>> cache.get_all("Customer")  # Returns ["CUST-001", "CUST-002"]
    """

    def __init__(self):
        """Initialize an empty records cache."""
        self._cache: Dict[str, List[str]] = defaultdict(list)
        self._total_count: int = 0

    def add(self, doctype: str, record_name: str) -> None:
        """
        Add a created record to the cache.

        Args:
            doctype: The DocType name (e.g., "Customer", "Item")
            record_name: The document name/ID (e.g., "CUST-001")

        Example:
            >>> cache.add("Customer", "CUST-001")
        """
        if not doctype or not record_name:
            return

        self._cache[doctype].append(record_name)
        self._total_count += 1

    def add_many(self, doctype: str, record_names: List[str]) -> None:
        """
        Add multiple records to the cache at once.

        Args:
            doctype: The DocType name
            record_names: List of document names

        Example:
            >>> cache.add_many("Customer", ["CUST-001", "CUST-002", "CUST-003"])
        """
        if not doctype or not record_names:
            return

        for name in record_names:
            if name:
                self._cache[doctype].append(name)
                self._total_count += 1

    def get_random(self, doctype: str) -> Optional[str]:
        """
        Get a random record name for a DocType.

        This is the primary method used by LinkResolver when populating
        Link fields during mock data generation.

        Args:
            doctype: The DocType name to get a random record for

        Returns:
            A random document name from the cache, or None if no records exist

        Example:
            >>> cache.add("Customer", "CUST-001")
            >>> cache.get_random("Customer")
            'CUST-001'
        """
        records = self._cache.get(doctype, [])
        if not records:
            return None
        return random.choice(records)

    def get_all(self, doctype: str) -> List[str]:
        """
        Get all cached record names for a DocType.

        Args:
            doctype: The DocType name

        Returns:
            List of all document names for the DocType (may be empty)

        Example:
            >>> cache.add("Customer", "CUST-001")
            >>> cache.add("Customer", "CUST-002")
            >>> cache.get_all("Customer")
            ['CUST-001', 'CUST-002']
        """
        return list(self._cache.get(doctype, []))

    def get_first(self, doctype: str) -> Optional[str]:
        """
        Get the first (oldest) record name for a DocType.

        Useful when you need deterministic behavior instead of random selection.

        Args:
            doctype: The DocType name

        Returns:
            The first document name, or None if no records exist
        """
        records = self._cache.get(doctype, [])
        if not records:
            return None
        return records[0]

    def get_last(self, doctype: str) -> Optional[str]:
        """
        Get the last (newest) record name for a DocType.

        Args:
            doctype: The DocType name

        Returns:
            The last document name, or None if no records exist
        """
        records = self._cache.get(doctype, [])
        if not records:
            return None
        return records[-1]

    def has_records(self, doctype: str) -> bool:
        """
        Check if the cache has any records for a DocType.

        Args:
            doctype: The DocType name to check

        Returns:
            True if records exist, False otherwise

        Example:
            >>> cache.has_records("Customer")
            False
            >>> cache.add("Customer", "CUST-001")
            >>> cache.has_records("Customer")
            True
        """
        return len(self._cache.get(doctype, [])) > 0

    def count(self, doctype: Optional[str] = None) -> int:
        """
        Get the count of cached records.

        Args:
            doctype: Optional DocType name. If provided, returns count for
                    that DocType only. If None, returns total count.

        Returns:
            Number of records in cache

        Example:
            >>> cache.add("Customer", "CUST-001")
            >>> cache.add("Item", "ITEM-001")
            >>> cache.count()
            2
            >>> cache.count("Customer")
            1
        """
        if doctype is not None:
            return len(self._cache.get(doctype, []))
        return self._total_count

    def get_doctypes(self) -> List[str]:
        """
        Get list of all DocTypes that have cached records.

        Returns:
            List of DocType names with at least one cached record
        """
        return [dt for dt, records in self._cache.items() if records]

    def clear(self, doctype: Optional[str] = None) -> None:
        """
        Clear cached records.

        Args:
            doctype: Optional DocType name. If provided, clears only that
                    DocType's records. If None, clears entire cache.

        Example:
            >>> cache.clear("Customer")  # Clear only Customer records
            >>> cache.clear()  # Clear all records
        """
        if doctype is not None:
            count_removed = len(self._cache.get(doctype, []))
            self._cache[doctype] = []
            self._total_count -= count_removed
        else:
            self._cache.clear()
            self._total_count = 0

    def to_dict(self) -> Dict[str, List[str]]:
        """
        Export cache contents as a dictionary.

        Useful for serialization, debugging, or passing to other functions
        that expect dict format (like existing_link_values parameter).

        Returns:
            Dict mapping DocType names to lists of document names
        """
        return dict(self._cache)

    def from_dict(self, data: Dict[str, List[str]]) -> None:
        """
        Import records from a dictionary.

        Args:
            data: Dict mapping DocType names to lists of document names

        Example:
            >>> cache.from_dict({"Customer": ["CUST-001", "CUST-002"]})
        """
        if not data:
            return

        for doctype, names in data.items():
            if names:
                self.add_many(doctype, names)

    def __len__(self) -> int:
        """Return total number of cached records."""
        return self._total_count

    def __contains__(self, doctype: str) -> bool:
        """Check if DocType has any cached records."""
        return self.has_records(doctype)

    def __repr__(self) -> str:
        """Return string representation of cache."""
        doctypes = self.get_doctypes()
        return f"CreatedRecordsCache({len(doctypes)} DocTypes, {self._total_count} records)"


# =============================================================================
# LINK RESOLVER
# =============================================================================


class LinkResolver:
    """
    Resolves Link field values for mock data generation.

    This class provides intelligent Link field resolution with multiple
    fallback strategies:

    1. Cache Lookup: Check the CreatedRecordsCache for recently created records
    2. Database Lookup: Query the database for existing records
    3. On-Demand Creation: Create a new record if generator is available

    The resolver also handles:
    - Required vs optional Link fields
    - Dynamic Link fields (link_doctype + link_name pairs)
    - Circular dependency detection and avoidance

    Example:
        >>> cache = CreatedRecordsCache()
        >>> cache.add("Customer", "CUST-001")
        >>> resolver = LinkResolver(cache=cache)
        >>> resolver.resolve_link("Customer", required=True)
        'CUST-001'
    """

    def __init__(
        self,
        cache: Optional[CreatedRecordsCache] = None,
        use_database_fallback: bool = True,
        max_database_records: int = 100,
        excluded_doctypes: Optional[Set[str]] = None,
    ):
        """
        Initialize the LinkResolver.

        Args:
            cache: CreatedRecordsCache instance for cache lookups
            use_database_fallback: Whether to query database if cache misses
            max_database_records: Max records to fetch from database for
                                 random selection
            excluded_doctypes: DocTypes that should not be resolved from
                             database (e.g., currently being generated)
        """
        self._cache = cache or CreatedRecordsCache()
        self._use_database_fallback = use_database_fallback
        self._max_database_records = max_database_records
        self._excluded_doctypes = excluded_doctypes or set()
        self._database_cache: Dict[str, List[str]] = {}

    @property
    def cache(self) -> CreatedRecordsCache:
        """Get the underlying CreatedRecordsCache instance."""
        return self._cache

    def resolve_link(
        self,
        link_doctype: str,
        required: bool = False,
        prefer_cache: bool = True,
        filters: Optional[Dict[str, Any]] = None,
    ) -> Optional[str]:
        """
        Resolve a Link field value.

        Attempts to find a valid document name for the specified DocType
        using the following resolution order (if prefer_cache=True):

        1. Check CreatedRecordsCache for recently created records
        2. If not found and database fallback enabled, query database
        3. Return None if no records found

        Args:
            link_doctype: The DocType to find a record for
            required: Whether the link is required (affects error handling)
            prefer_cache: If True, check cache before database
            filters: Optional Frappe filters for database query

        Returns:
            Document name if found, None otherwise

        Raises:
            ValueError: If required=True and no record can be found

        Example:
            >>> resolver.resolve_link("Customer", required=True)
            'CUST-001'
        """
        if not link_doctype:
            if required:
                raise ValueError(_("Link DocType cannot be empty"))
            return None

        result = None

        # Strategy 1: Check cache first
        if prefer_cache and self._cache.has_records(link_doctype):
            result = self._cache.get_random(link_doctype)

        # Strategy 2: Database fallback
        if result is None and self._use_database_fallback:
            result = self._resolve_from_database(link_doctype, filters)

        # Handle required link with no result
        if result is None and required:
            raise ValueError(
                _("Cannot resolve required Link to {0}: no records found").format(
                    link_doctype
                )
            )

        return result

    def _resolve_from_database(
        self,
        link_doctype: str,
        filters: Optional[Dict[str, Any]] = None,
    ) -> Optional[str]:
        """
        Resolve a link by querying the database.

        Caches database results for efficiency.

        Args:
            link_doctype: DocType to query
            filters: Optional Frappe filters

        Returns:
            Random document name from database, or None
        """
        if link_doctype in self._excluded_doctypes:
            return None

        # Check database cache first
        cache_key = f"{link_doctype}:{str(filters)}"
        if cache_key in self._database_cache:
            records = self._database_cache[cache_key]
            if records:
                return random.choice(records)
            return None

        try:
            # Query database
            query_filters = filters or {}
            records = frappe.get_all(
                link_doctype,
                filters=query_filters,
                pluck="name",
                limit=self._max_database_records,
            )

            # Cache the results
            self._database_cache[cache_key] = records

            if records:
                return random.choice(records)

        except Exception:
            # DocType might not exist or be inaccessible
            self._database_cache[cache_key] = []

        return None

    def resolve_dynamic_link(
        self,
        link_doctype_fieldname: str,
        link_name_fieldname: str,
        current_data: Dict[str, Any],
        allowed_doctypes: Optional[List[str]] = None,
        required: bool = False,
    ) -> Dict[str, Any]:
        """
        Resolve a Dynamic Link field pair.

        Dynamic Links consist of two fields:
        - A link_doctype field that stores the target DocType name
        - A link_name field that stores the target document name

        This method resolves both fields together, selecting an appropriate
        DocType and then finding a valid document.

        Args:
            link_doctype_fieldname: Fieldname for the DocType selector
            link_name_fieldname: Fieldname for the document name
            current_data: Current document data (may contain DocType already)
            allowed_doctypes: List of allowed target DocTypes
            required: Whether the dynamic link is required

        Returns:
            Dict with both field values:
            {
                "link_doctype_fieldname": "DocType",
                "link_name_fieldname": "DOC-001"
            }

        Example:
            >>> resolver.resolve_dynamic_link(
            ...     "reference_doctype",
            ...     "reference_name",
            ...     {},
            ...     allowed_doctypes=["Customer", "Supplier"]
            ... )
            {'reference_doctype': 'Customer', 'reference_name': 'CUST-001'}
        """
        result = {}

        # Check if DocType is already set in current_data
        target_doctype = current_data.get(link_doctype_fieldname)

        if not target_doctype and allowed_doctypes:
            # Select a DocType that has available records
            for dt in allowed_doctypes:
                if self._cache.has_records(dt):
                    target_doctype = dt
                    break

            # Fallback to first allowed if none have cache records
            if not target_doctype and allowed_doctypes:
                target_doctype = allowed_doctypes[0]

        if target_doctype:
            result[link_doctype_fieldname] = target_doctype

            # Resolve the document name
            try:
                doc_name = self.resolve_link(
                    link_doctype=target_doctype,
                    required=required,
                )
                if doc_name:
                    result[link_name_fieldname] = doc_name
            except ValueError:
                if required:
                    raise
                # For optional, leave link_name empty

        return result

    def add_to_cache(self, doctype: str, record_name: str) -> None:
        """
        Add a record to the resolver's cache.

        Convenience method for adding records after creation.

        Args:
            doctype: DocType name
            record_name: Document name
        """
        self._cache.add(doctype, record_name)

    def clear_database_cache(self) -> None:
        """Clear the database query cache."""
        self._database_cache.clear()


# =============================================================================
# HELPER FUNCTIONS
# =============================================================================


def get_link_field_info(doctype_name: str) -> List[Dict[str, Any]]:
    """
    Get detailed information about Link fields in a DocType.

    Analyzes a DocType's metadata to extract information about all Link
    and Dynamic Link fields, which is useful for dependency analysis
    and link resolution planning.

    Args:
        doctype_name: Name of the DocType to analyze

    Returns:
        List of dicts with Link field information:
        [
            {
                "fieldname": "customer",
                "fieldtype": "Link",
                "options": "Customer",
                "reqd": True,
                "label": "Customer",
                "link_doctype": "Customer",
                "is_dynamic": False
            },
            ...
        ]
    """
    try:
        meta = frappe.get_meta(doctype_name)
        if not meta:
            return []

        link_fields = []

        for field in meta.fields:
            # Standard Link field
            if field.fieldtype == "Link" and field.options:
                link_fields.append({
                    "fieldname": field.fieldname,
                    "fieldtype": field.fieldtype,
                    "options": field.options,
                    "reqd": bool(field.reqd),
                    "label": field.label or field.fieldname,
                    "link_doctype": field.options,
                    "is_dynamic": False,
                })

            # Dynamic Link field
            elif field.fieldtype == "Dynamic Link" and field.options:
                # options contains the fieldname of the DocType selector
                link_fields.append({
                    "fieldname": field.fieldname,
                    "fieldtype": field.fieldtype,
                    "options": field.options,
                    "reqd": bool(field.reqd),
                    "label": field.label or field.fieldname,
                    "link_doctype_field": field.options,
                    "is_dynamic": True,
                })

        return link_fields

    except Exception as e:
        frappe.log_error(
            message=str(e),
            title=_("Error getting Link field info: {0}").format(doctype_name)
        )
        return []


def get_child_table_link_fields(child_doctype: str) -> List[Dict[str, Any]]:
    """
    Get Link fields from a child table DocType.

    Analyzes a child table DocType to find Link fields that need resolution.
    Excludes the standard parent/parentfield/parenttype fields.

    Args:
        child_doctype: Name of the child table DocType

    Returns:
        List of dicts with Link field information (same format as
        get_link_field_info)
    """
    try:
        meta = frappe.get_meta(child_doctype)
        if not meta:
            return []

        # Standard child table fields to skip
        skip_fieldnames = {"parent", "parentfield", "parenttype", "name", "idx"}

        link_fields = []

        for field in meta.fields:
            if field.fieldname in skip_fieldnames:
                continue

            if field.fieldtype == "Link" and field.options:
                link_fields.append({
                    "fieldname": field.fieldname,
                    "fieldtype": field.fieldtype,
                    "options": field.options,
                    "reqd": bool(field.reqd),
                    "label": field.label or field.fieldname,
                    "link_doctype": field.options,
                    "is_dynamic": False,
                    "from_child_table": True,
                })

            elif field.fieldtype == "Dynamic Link" and field.options:
                link_fields.append({
                    "fieldname": field.fieldname,
                    "fieldtype": field.fieldtype,
                    "options": field.options,
                    "reqd": bool(field.reqd),
                    "label": field.label or field.fieldname,
                    "link_doctype_field": field.options,
                    "is_dynamic": True,
                    "from_child_table": True,
                })

        return link_fields

    except Exception:
        return []


def get_required_link_doctypes(doctype_name: str) -> List[str]:
    """
    Get list of DocTypes that have required Link fields pointing to them.

    This is useful for determining which DocTypes must have records
    before the specified DocType can be generated.

    Args:
        doctype_name: Name of the DocType to analyze

    Returns:
        List of unique DocType names that are required dependencies
    """
    link_fields = get_link_field_info(doctype_name)
    required_doctypes = set()

    for field in link_fields:
        if field.get("reqd") and not field.get("is_dynamic"):
            link_dt = field.get("link_doctype")
            if link_dt and link_dt != doctype_name:  # Skip self-references
                required_doctypes.add(link_dt)

    return list(required_doctypes)


def resolve_all_links_in_data(
    data: Dict[str, Any],
    doctype_name: str,
    resolver: LinkResolver,
    skip_fields: Optional[Set[str]] = None,
) -> Dict[str, Any]:
    """
    Resolve all Link field values in a generated data dictionary.

    Takes raw generated data and resolves any Link fields that are
    empty or None, using the provided LinkResolver.

    Args:
        data: Generated document data dictionary
        doctype_name: The DocType being generated
        resolver: LinkResolver instance to use
        skip_fields: Optional set of fieldnames to skip

    Returns:
        Updated data dictionary with resolved Link values
    """
    if not data or not doctype_name:
        return data

    skip_fields = skip_fields or set()
    link_fields = get_link_field_info(doctype_name)

    for field in link_fields:
        fieldname = field.get("fieldname")
        if not fieldname or fieldname in skip_fields:
            continue

        # Validate existing value - if it doesn't exist in DB, resolve a new one
        current_value = data.get(fieldname)
        if current_value:
            # Check if the value actually exists in the database
            link_doctype = field.get("link_doctype")
            if link_doctype and not frappe.db.exists(link_doctype, current_value):
                # Value doesn't exist, need to resolve a real one
                data[fieldname] = None
            else:
                continue  # Value exists, skip

        if field.get("is_dynamic"):
            # Handle Dynamic Link
            doctype_field = field.get("link_doctype_field")
            if doctype_field:
                resolved = resolver.resolve_dynamic_link(
                    link_doctype_fieldname=doctype_field,
                    link_name_fieldname=fieldname,
                    current_data=data,
                    required=field.get("reqd", False),
                )
                data.update(resolved)
        else:
            # Handle standard Link
            link_doctype = field.get("link_doctype")
            if link_doctype:
                try:
                    resolved_value = resolver.resolve_link(
                        link_doctype=link_doctype,
                        required=field.get("reqd", False),
                    )
                    if resolved_value:
                        data[fieldname] = resolved_value
                except ValueError:
                    # Required link couldn't be resolved - leave for caller to handle
                    pass

    return data
