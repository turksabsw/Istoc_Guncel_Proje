# Copyright (c) 2026, Mock Engine and contributors
# For license information, please see license.txt

"""
Gemini Generator Module

Provides AI-powered mock data generation using Google Gemini API.
Uses Pydantic models for structured JSON output and implements
exponential backoff for rate limiting.

Features:
- Context-aware data generation based on industry and locale
- Structured JSON output using Pydantic schemas
- Field-level validation against DocType definitions
- Automatic retry with exponential backoff
- Fallback to field generators on failure
"""

import json
import time
from typing import Any, Dict, List, Optional, Union

import frappe
from frappe import _

from google import genai
from pydantic import BaseModel, Field, field_validator, ValidationError

# =============================================================================
# PYDANTIC MODELS FOR STRUCTURED OUTPUT
# =============================================================================


class MockFieldValue(BaseModel):
    """Pydantic model for a single field's mock value."""
    fieldname: str = Field(description="The field name")
    value: Any = Field(description="The generated value for the field")
    fieldtype: Optional[str] = Field(default=None, description="The field type")


class MockDocumentData(BaseModel):
    """Pydantic model for a complete mock document."""
    doctype: str = Field(description="The DocType name")
    fields: List[MockFieldValue] = Field(description="List of field values")

    def to_dict(self) -> Dict[str, Any]:
        """Convert to a simple dictionary for Frappe document creation."""
        return {fv.fieldname: fv.value for fv in self.fields}


class MockBatchData(BaseModel):
    """Pydantic model for a batch of mock documents."""
    doctype: str = Field(description="The DocType name")
    documents: List[Dict[str, Any]] = Field(description="List of document data dicts")
    count: int = Field(description="Number of documents generated")


class GenerationConfig(BaseModel):
    """Configuration for mock data generation."""
    locale: str = Field(default="tr_TR", description="Locale code (tr_TR, en_US)")
    industry: str = Field(default="Genel", description="Industry context")
    date_range_type: str = Field(default="mixed", description="Date range: past, present, future, mixed")
    custom_prompt: Optional[str] = Field(default=None, description="Additional custom prompt")
    temperature: float = Field(default=0.8, description="Gemini temperature setting")
    max_retries: int = Field(default=3, description="Maximum retry attempts")

    @field_validator('locale')
    @classmethod
    def validate_locale(cls, v: str) -> str:
        valid_locales = ['tr_TR', 'en_US']
        if v not in valid_locales:
            return 'tr_TR'
        return v


# =============================================================================
# INDUSTRY CONTEXT DEFINITIONS
# =============================================================================

INDUSTRY_CONTEXTS = {
    "Genel": "general business operations with typical company data",
    "Restoran": "restaurant and food service industry with menu items, orders, reservations, staff",
    "Giyim": "clothing and apparel retail with products, sizes, colors, collections, customers",
    "Kuaför": "hair salon and beauty services with appointments, stylists, services, products",
    "İnşaat": "construction industry with projects, materials, workers, equipment, contracts",
    "Sağlık": "healthcare industry with patients, appointments, medical records, staff",
    "Teknoloji": "technology and software industry with projects, developers, products, services",
    "Eğitim": "education sector with students, courses, teachers, schedules, grades",
    "Finans": "finance and banking with accounts, transactions, customers, products",
    "Lojistik": "logistics and transportation with shipments, vehicles, routes, warehouses",
}

LOCALE_DESCRIPTIONS = {
    "tr_TR": "Turkish locale - use Turkish names, Turkish cities, Turkish phone format (+90 5XX XXX XX XX), Turkish address format, Turkish currency (TRY)",
    "en_US": "US English locale - use English names, US cities, US phone format, US address format, USD currency",
}


# =============================================================================
# PROMPT BUILDING
# =============================================================================


def build_prompt(
    doctype_name: str,
    fields: List[Dict[str, Any]],
    config: GenerationConfig,
    count: int = 1,
    existing_link_values: Optional[Dict[str, List[str]]] = None,
) -> str:
    """
    Build a prompt for Gemini to generate mock data.

    Creates a detailed prompt that describes the DocType structure,
    field requirements, industry context, and locale specifications.

    Args:
        doctype_name: Name of the DocType to generate data for
        fields: List of field metadata dicts from doctype_analyzer
        config: Generation configuration
        count: Number of records to generate
        existing_link_values: Dict mapping DocType names to existing document names

    Returns:
        str: Complete prompt for Gemini
    """
    # Build field descriptions
    field_descriptions = []
    for field in fields:
        fieldname = field.get("fieldname")
        fieldtype = field.get("fieldtype")
        label = field.get("label", fieldname)
        options = field.get("options", "")
        reqd = field.get("reqd", False)

        # Skip system/internal fields
        if fieldname in ("name", "owner", "creation", "modified", "modified_by",
                         "docstatus", "idx", "parent", "parentfield", "parenttype"):
            continue

        # Skip non-data fieldtypes
        if fieldtype in ("Section Break", "Column Break", "Tab Break", "Fold",
                         "Button", "HTML", "Heading"):
            continue

        # Build field description
        desc = f"- {fieldname} ({fieldtype})"
        if label and label != fieldname:
            desc += f" - {label}"
        if reqd:
            desc += " [REQUIRED]"

        # Add type-specific info
        if fieldtype == "Select" and options:
            select_options = [opt.strip() for opt in options.split("\n") if opt.strip()]
            desc += f" - Options: {', '.join(select_options[:10])}"
            if len(select_options) > 10:
                desc += f" (and {len(select_options) - 10} more)"

        if fieldtype == "Link" and options:
            desc += f" - Links to: {options}"
            if existing_link_values and options in existing_link_values:
                available = existing_link_values[options][:10]
                desc += f" - Available values: {', '.join(available)}"
                if len(existing_link_values.get(options, [])) > 10:
                    desc += f" (and more)"

        if field.get("length"):
            desc += f" - Max length: {field.get('length')}"

        field_descriptions.append(desc)

    # Get industry and locale context
    industry_context = INDUSTRY_CONTEXTS.get(config.industry, INDUSTRY_CONTEXTS["Genel"])
    locale_description = LOCALE_DESCRIPTIONS.get(config.locale, LOCALE_DESCRIPTIONS["tr_TR"])

    # Build the prompt
    prompt = f"""Generate {count} realistic mock data record(s) for a Frappe DocType called "{doctype_name}".

## Context
- Industry: {config.industry} - {industry_context}
- Locale: {locale_description}
- Date preference: {config.date_range_type} dates (past=historical, present=recent, future=upcoming, mixed=any)

## DocType Fields
{chr(10).join(field_descriptions)}

## Instructions
1. Generate {count} complete, realistic record(s) with data appropriate for the {config.industry} industry
2. Use {config.locale} locale conventions for names, addresses, phone numbers, and currency
3. For Link fields, ONLY use values from the "Available values" list if provided
4. For Select fields, choose from the provided options
5. Make the data internally consistent (e.g., dates should make sense together)
6. Required fields MUST have values
7. Dates should align with the "{config.date_range_type}" preference
8. Generate unique values where appropriate

## Output Format
Return a JSON array with {count} object(s). Each object should have field names as keys and generated values.
Example format:
[
  {{"field1": "value1", "field2": 123, "field3": "2024-01-15"}},
  ...
]

Only include fields that can have values (skip Section Break, Button, etc.).
Ensure all JSON values are properly typed (strings, numbers, dates as strings in YYYY-MM-DD format).
"""

    # Add custom prompt if provided
    if config.custom_prompt:
        prompt += f"\n## Additional Requirements\n{config.custom_prompt}\n"

    return prompt


def build_child_table_prompt(
    parent_doctype: str,
    child_doctype: str,
    fields: List[Dict[str, Any]],
    config: GenerationConfig,
    min_rows: int = 1,
    max_rows: int = 5,
    parent_context: Optional[Dict[str, Any]] = None,
    existing_link_values: Optional[Dict[str, List[str]]] = None,
) -> str:
    """
    Build a prompt for generating child table rows.

    Args:
        parent_doctype: Name of the parent DocType
        child_doctype: Name of the child table DocType
        fields: List of field metadata for the child table
        config: Generation configuration
        min_rows: Minimum number of rows to generate
        max_rows: Maximum number of rows to generate
        parent_context: Dict with parent document field values for context
        existing_link_values: Dict mapping DocType names to existing document names

    Returns:
        str: Prompt for generating child table data
    """
    # Build field descriptions (excluding parent fields)
    field_descriptions = []
    for field in fields:
        fieldname = field.get("fieldname")
        fieldtype = field.get("fieldtype")

        # Skip parent-related and system fields
        if fieldname in ("name", "owner", "creation", "modified", "modified_by",
                         "docstatus", "idx", "parent", "parentfield", "parenttype"):
            continue

        if fieldtype in ("Section Break", "Column Break", "Tab Break", "Fold",
                         "Button", "HTML", "Heading"):
            continue

        label = field.get("label", fieldname)
        options = field.get("options", "")
        reqd = field.get("reqd", False)

        desc = f"- {fieldname} ({fieldtype})"
        if label and label != fieldname:
            desc += f" - {label}"
        if reqd:
            desc += " [REQUIRED]"

        if fieldtype == "Select" and options:
            select_options = [opt.strip() for opt in options.split("\n") if opt.strip()]
            desc += f" - Options: {', '.join(select_options[:10])}"

        if fieldtype == "Link" and options:
            desc += f" - Links to: {options}"
            if existing_link_values and options in existing_link_values:
                available = existing_link_values[options][:10]
                desc += f" - Available: {', '.join(available)}"

        field_descriptions.append(desc)

    industry_context = INDUSTRY_CONTEXTS.get(config.industry, INDUSTRY_CONTEXTS["Genel"])
    locale_description = LOCALE_DESCRIPTIONS.get(config.locale, LOCALE_DESCRIPTIONS["tr_TR"])

    prompt = f"""Generate {min_rows} to {max_rows} rows for the child table "{child_doctype}" belonging to parent DocType "{parent_doctype}".

## Context
- Industry: {config.industry} - {industry_context}
- Locale: {locale_description}

## Child Table Fields
{chr(10).join(field_descriptions)}
"""

    if parent_context:
        prompt += f"""
## Parent Document Context
The parent document has these values for context:
{json.dumps(parent_context, indent=2, default=str)}
"""

    prompt += f"""
## Instructions
1. Generate between {min_rows} and {max_rows} row(s) that make sense together
2. Rows should be contextually related to the parent document
3. Use {config.locale} locale conventions
4. For Link fields, ONLY use values from "Available" list if provided
5. Ensure logical consistency between rows (e.g., line items should add up logically)

## Output Format
Return a JSON array of objects, one per row:
[
  {{"field1": "value1", "field2": 123}},
  ...
]
"""

    return prompt


# =============================================================================
# RESPONSE PARSING AND VALIDATION
# =============================================================================


def parse_response(response_text: str, doctype_name: str) -> List[Dict[str, Any]]:
    """
    Parse Gemini's response into structured data.

    Handles various response formats and extracts the JSON data.

    Args:
        response_text: Raw response text from Gemini
        doctype_name: Name of the DocType for error messages

    Returns:
        List[Dict]: List of parsed document data dictionaries

    Raises:
        ValueError: If response cannot be parsed
    """
    if not response_text:
        raise ValueError(_("Empty response from Gemini"))

    # Try to extract JSON from the response
    text = response_text.strip()

    # Handle markdown code blocks
    if "```json" in text:
        start = text.find("```json") + 7
        end = text.find("```", start)
        if end > start:
            text = text[start:end].strip()
    elif "```" in text:
        start = text.find("```") + 3
        end = text.find("```", start)
        if end > start:
            text = text[start:end].strip()

    # Try to find JSON array
    if not text.startswith("["):
        # Look for array start
        array_start = text.find("[")
        if array_start >= 0:
            # Find matching end bracket
            bracket_count = 0
            for i, char in enumerate(text[array_start:], start=array_start):
                if char == "[":
                    bracket_count += 1
                elif char == "]":
                    bracket_count -= 1
                    if bracket_count == 0:
                        text = text[array_start:i+1]
                        break

    # Parse JSON
    try:
        data = json.loads(text)
    except json.JSONDecodeError as e:
        # Try to fix common JSON issues
        fixed_text = _fix_json_issues(text)
        try:
            data = json.loads(fixed_text)
        except json.JSONDecodeError:
            raise ValueError(_(
                "Failed to parse Gemini response as JSON for {0}: {1}"
            ).format(doctype_name, str(e)))

    # Ensure we have a list
    if isinstance(data, dict):
        data = [data]

    if not isinstance(data, list):
        raise ValueError(_(
            "Expected list of documents from Gemini, got {0}"
        ).format(type(data).__name__))

    return data


def _fix_json_issues(text: str) -> str:
    """
    Attempt to fix common JSON formatting issues.

    Args:
        text: Potentially malformed JSON text

    Returns:
        str: Fixed JSON text
    """
    import re

    # Remove trailing commas before ] or }
    text = re.sub(r',\s*([}\]])', r'\1', text)

    # Fix unquoted keys
    text = re.sub(r'([{,]\s*)(\w+)(\s*:)', r'\1"\2"\3', text)

    # Fix single quotes to double quotes (but not within strings)
    # This is a simple approach that may not work for all cases
    text = text.replace("'", '"')

    return text


def validate_generated_data(
    data: Dict[str, Any],
    fields: List[Dict[str, Any]],
    doctype_name: str,
    existing_link_values: Optional[Dict[str, List[str]]] = None,
) -> Dict[str, Any]:
    """
    Validate and clean generated data against DocType field definitions.

    Ensures data types are correct, required fields are present,
    and Link field values exist.

    Args:
        data: Generated data dictionary
        fields: Field metadata from doctype_analyzer
        doctype_name: Name of the DocType
        existing_link_values: Dict of available Link field values

    Returns:
        Dict: Validated and cleaned data

    Raises:
        ValueError: If validation fails for critical issues
    """
    validated = {}
    errors = []

    # Create field lookup
    field_map = {f.get("fieldname"): f for f in fields}

    for fieldname, value in data.items():
        if fieldname not in field_map:
            # Skip unknown fields (might be system fields)
            continue

        field = field_map[fieldname]
        fieldtype = field.get("fieldtype")

        # Skip non-data fields
        if fieldtype in ("Section Break", "Column Break", "Tab Break",
                         "Fold", "Button", "HTML", "Heading"):
            continue

        try:
            validated_value = _validate_field_value(
                fieldname, value, field, existing_link_values
            )
            if validated_value is not None:
                validated[fieldname] = validated_value
        except ValueError as e:
            errors.append(str(e))

    # Check required fields
    for field in fields:
        fieldname = field.get("fieldname")
        if field.get("reqd") and fieldname not in validated:
            fieldtype = field.get("fieldtype")
            # Skip Table fields - they're handled separately
            if fieldtype != "Table":
                errors.append(_(
                    "Required field '{0}' is missing"
                ).format(fieldname))

    if errors:
        frappe.log_error(
            message="\n".join(errors),
            title=_("Validation errors for {0}").format(doctype_name)
        )

    return validated


def _validate_field_value(
    fieldname: str,
    value: Any,
    field: Dict[str, Any],
    existing_link_values: Optional[Dict[str, List[str]]] = None,
) -> Any:
    """
    Validate and convert a single field value.

    Args:
        fieldname: Field name
        value: Value to validate
        field: Field metadata
        existing_link_values: Available Link field values

    Returns:
        Validated value or None

    Raises:
        ValueError: If value is invalid
    """
    fieldtype = field.get("fieldtype")

    if value is None or value == "":
        return None

    # Type-specific validation
    if fieldtype == "Int":
        try:
            return int(value)
        except (ValueError, TypeError):
            return None

    if fieldtype in ("Float", "Currency", "Percent"):
        try:
            return float(value)
        except (ValueError, TypeError):
            return None

    if fieldtype == "Check":
        if isinstance(value, bool):
            return 1 if value else 0
        if isinstance(value, (int, float)):
            return 1 if value else 0
        if isinstance(value, str):
            return 1 if value.lower() in ("true", "yes", "1") else 0
        return 0

    if fieldtype == "Date":
        return _validate_date(value)

    if fieldtype == "Datetime":
        return _validate_datetime(value)

    if fieldtype == "Time":
        return _validate_time(value)

    if fieldtype == "Link":
        options = field.get("options")
        if existing_link_values and options in existing_link_values:
            available = existing_link_values[options]
            if str(value) not in available:
                # Value not in available list - return None to trigger fallback
                return None
        return str(value)

    if fieldtype == "Select":
        select_options = field.get("select_options", [])
        if not select_options and field.get("options"):
            select_options = [
                opt.strip() for opt in field.get("options", "").split("\n")
                if opt.strip()
            ]
        if select_options and str(value) not in select_options:
            # Value not in options - return first option or None
            return select_options[0] if select_options else None
        return str(value)

    if fieldtype == "Rating":
        try:
            rating = float(value)
            # Frappe uses 0-1 scale
            if rating > 1:
                rating = rating / 5.0
            return max(0, min(1, rating))
        except (ValueError, TypeError):
            return None

    if fieldtype in ("Data", "Small Text", "Text", "Long Text", "Text Editor"):
        str_value = str(value)
        max_length = field.get("length")
        if max_length and len(str_value) > max_length:
            return str_value[:max_length]
        return str_value

    # Default: convert to string
    return str(value)


def _validate_date(value: Any) -> Optional[str]:
    """Validate and format a date value."""
    from datetime import datetime, date

    if isinstance(value, date):
        return value.strftime("%Y-%m-%d")

    if isinstance(value, str):
        # Try common date formats
        formats = ["%Y-%m-%d", "%d-%m-%Y", "%m/%d/%Y", "%d/%m/%Y", "%Y/%m/%d"]
        for fmt in formats:
            try:
                return datetime.strptime(value.split()[0], fmt).strftime("%Y-%m-%d")
            except ValueError:
                continue

    return None


def _validate_datetime(value: Any) -> Optional[str]:
    """Validate and format a datetime value."""
    from datetime import datetime

    if isinstance(value, datetime):
        return value.strftime("%Y-%m-%d %H:%M:%S")

    if isinstance(value, str):
        formats = [
            "%Y-%m-%d %H:%M:%S",
            "%Y-%m-%dT%H:%M:%S",
            "%Y-%m-%d %H:%M",
            "%Y-%m-%d",
        ]
        for fmt in formats:
            try:
                return datetime.strptime(value[:19], fmt).strftime("%Y-%m-%d %H:%M:%S")
            except ValueError:
                continue

    return None


def _validate_time(value: Any) -> Optional[str]:
    """Validate and format a time value."""
    from datetime import datetime, time

    if isinstance(value, time):
        return value.strftime("%H:%M:%S")

    if isinstance(value, str):
        formats = ["%H:%M:%S", "%H:%M", "%I:%M %p", "%I:%M:%S %p"]
        for fmt in formats:
            try:
                return datetime.strptime(value, fmt).strftime("%H:%M:%S")
            except ValueError:
                continue

    return None


# =============================================================================
# MAIN GENERATION FUNCTION
# =============================================================================


def generate_mock_data(
    doctype_name: str,
    fields: List[Dict[str, Any]],
    count: int = 1,
    config: Optional[GenerationConfig] = None,
    existing_link_values: Optional[Dict[str, List[str]]] = None,
    api_key: Optional[str] = None,
) -> List[Dict[str, Any]]:
    """
    Generate mock data for a DocType using Gemini AI.

    This is the main entry point for AI-powered mock data generation.
    It builds a prompt, calls Gemini, parses the response, and validates
    the generated data.

    Args:
        doctype_name: Name of the DocType to generate data for
        fields: List of field metadata dicts from doctype_analyzer
        count: Number of records to generate
        config: Generation configuration (locale, industry, etc.)
        existing_link_values: Dict mapping DocType names to existing document names
        api_key: Gemini API key (optional, will use settings if not provided)

    Returns:
        List[Dict]: List of validated mock data dictionaries

    Raises:
        Exception: If generation fails after all retries
    """
    # Use default config if not provided
    if config is None:
        config = GenerationConfig()

    # Get API key from settings if not provided
    if not api_key:
        try:
            settings = frappe.get_single("Mock Engine Settings")
            api_key = settings.get_gemini_api_key()
        except Exception:
            pass

    if not api_key:
        raise ValueError(_("Gemini API key not configured"))

    # Build the prompt
    prompt = build_prompt(
        doctype_name=doctype_name,
        fields=fields,
        config=config,
        count=count,
        existing_link_values=existing_link_values,
    )

    # Call Gemini with retries
    response_text = _call_gemini_with_retry(
        prompt=prompt,
        api_key=api_key,
        config=config,
    )

    # Parse response
    raw_data = parse_response(response_text, doctype_name)

    # Validate each record
    validated_data = []
    for record in raw_data[:count]:  # Ensure we don't exceed requested count
        validated = validate_generated_data(
            data=record,
            fields=fields,
            doctype_name=doctype_name,
            existing_link_values=existing_link_values,
        )
        if validated:
            validated_data.append(validated)

    return validated_data


def generate_child_table_data(
    parent_doctype: str,
    child_doctype: str,
    fields: List[Dict[str, Any]],
    min_rows: int = 1,
    max_rows: int = 5,
    config: Optional[GenerationConfig] = None,
    parent_context: Optional[Dict[str, Any]] = None,
    existing_link_values: Optional[Dict[str, List[str]]] = None,
    api_key: Optional[str] = None,
) -> List[Dict[str, Any]]:
    """
    Generate mock data for a child table.

    Args:
        parent_doctype: Name of the parent DocType
        child_doctype: Name of the child table DocType
        fields: List of field metadata for the child table
        min_rows: Minimum number of rows
        max_rows: Maximum number of rows
        config: Generation configuration
        parent_context: Parent document data for context
        existing_link_values: Available Link field values
        api_key: Gemini API key

    Returns:
        List[Dict]: List of child table row data
    """
    if config is None:
        config = GenerationConfig()

    if not api_key:
        try:
            settings = frappe.get_single("Mock Engine Settings")
            api_key = settings.get_gemini_api_key()
        except Exception:
            pass

    if not api_key:
        raise ValueError(_("Gemini API key not configured"))

    prompt = build_child_table_prompt(
        parent_doctype=parent_doctype,
        child_doctype=child_doctype,
        fields=fields,
        config=config,
        min_rows=min_rows,
        max_rows=max_rows,
        parent_context=parent_context,
        existing_link_values=existing_link_values,
    )

    response_text = _call_gemini_with_retry(
        prompt=prompt,
        api_key=api_key,
        config=config,
    )

    raw_data = parse_response(response_text, child_doctype)

    validated_data = []
    for record in raw_data:
        validated = validate_generated_data(
            data=record,
            fields=fields,
            doctype_name=child_doctype,
            existing_link_values=existing_link_values,
        )
        if validated:
            validated_data.append(validated)

    return validated_data


def _call_gemini_with_retry(
    prompt: str,
    api_key: str,
    config: GenerationConfig,
) -> str:
    """
    Call Gemini API with exponential backoff retry.

    Args:
        prompt: The prompt to send
        api_key: Gemini API key
        config: Generation configuration

    Returns:
        str: Response text from Gemini

    Raises:
        Exception: If all retries fail
    """
    client = genai.Client(api_key=api_key)

    last_error = None
    base_delay = 1.0

    for attempt in range(config.max_retries):
        try:
            response = client.models.generate_content(
                model='gemini-2.5-flash',
                contents=prompt,
                config={
                    'response_mime_type': 'application/json',
                    'temperature': config.temperature,
                }
            )

            if response and response.text:
                return response.text

            raise ValueError(_("Empty response from Gemini"))

        except Exception as e:
            last_error = e
            error_str = str(e).lower()

            # Check if it's a rate limit error
            if "rate" in error_str or "quota" in error_str or "429" in error_str:
                delay = base_delay * (2 ** attempt)
                frappe.log_error(
                    message=f"Gemini rate limit hit. Retrying in {delay}s. Error: {e}",
                    title=_("Gemini Rate Limit")
                )
                time.sleep(delay)
                continue

            # For other errors, log and retry
            if attempt < config.max_retries - 1:
                delay = base_delay * (2 ** attempt)
                frappe.log_error(
                    message=f"Gemini API error (attempt {attempt + 1}): {e}",
                    title=_("Gemini API Error")
                )
                time.sleep(delay)
            else:
                raise

    raise last_error or ValueError(_("Gemini generation failed after all retries"))


# =============================================================================
# UTILITY FUNCTIONS
# =============================================================================


def get_generation_config_from_request(request_doc) -> GenerationConfig:
    """
    Create a GenerationConfig from a Mock Generation Request document.

    Args:
        request_doc: Mock Generation Request document

    Returns:
        GenerationConfig: Configuration for generation
    """
    return GenerationConfig(
        locale=request_doc.locale or "tr_TR",
        industry=request_doc.industry_context or "Genel",
        date_range_type=_map_date_range_type(request_doc.date_range_type),
        custom_prompt=None,
        temperature=0.8,
        max_retries=3,
    )


def _map_date_range_type(turkish_value: Optional[str]) -> str:
    """Map Turkish date range type to English."""
    mapping = {
        "Geçmiş": "past",
        "Şimdiki": "present",
        "Gelecek": "future",
        "Karışık": "mixed",
    }
    return mapping.get(turkish_value, "mixed")


def test_gemini_connection(api_key: Optional[str] = None) -> Dict[str, Any]:
    """
    Test the Gemini API connection.

    Args:
        api_key: Optional API key to test

    Returns:
        Dict with test results
    """
    if not api_key:
        try:
            settings = frappe.get_single("Mock Engine Settings")
            api_key = settings.get_gemini_api_key()
        except Exception:
            return {
                "success": False,
                "error": _("Could not get API key from settings")
            }

    if not api_key:
        return {
            "success": False,
            "error": _("No API key provided")
        }

    try:
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents='Say "Hello, Mock Engine!" and nothing else.',
        )

        if response and response.text:
            return {
                "success": True,
                "message": response.text[:100],
            }
        else:
            return {
                "success": False,
                "error": _("Empty response from API")
            }

    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }
