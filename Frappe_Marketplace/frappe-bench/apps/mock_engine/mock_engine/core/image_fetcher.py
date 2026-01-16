# Copyright (c) 2026, Mock Engine and contributors
# For license information, please see license.txt

"""
Image Fetcher Module

This module provides image fetching functionality for mock data generation.
It integrates with Unsplash API to fetch contextual images and generates
placeholder images when Unsplash is unavailable.

Features:
- Context-aware image search based on DocType/field context
- Unsplash API integration with proper attribution tracking
- Local image download (no hotlinking per Unsplash requirements)
- Placeholder image generation for fallback scenarios
- Image attachment to Frappe documents
"""

import base64
import hashlib
import io
import os
import random
import string
import time
from typing import Any, Dict, List, Optional, Tuple, Union

import frappe
from frappe import _
from frappe.utils import now_datetime, get_files_path

import requests


# =============================================================================
# CONSTANTS
# =============================================================================

UNSPLASH_API_URL = "https://api.unsplash.com"
UNSPLASH_SEARCH_ENDPOINT = "/search/photos"
UNSPLASH_RANDOM_ENDPOINT = "/photos/random"

# Default search queries by industry context
INDUSTRY_IMAGE_KEYWORDS = {
    "Genel": ["office", "business", "corporate", "workplace", "professional"],
    "Restoran": ["restaurant", "food", "cuisine", "dining", "chef", "kitchen"],
    "Giyim": ["fashion", "clothing", "apparel", "style", "fabric", "textile"],
    "Kuaför": ["salon", "hairdresser", "beauty", "haircut", "styling"],
    "İnşaat": ["construction", "building", "architecture", "engineering", "worker"],
    "Sağlık": ["healthcare", "medical", "hospital", "doctor", "clinic"],
    "Teknoloji": ["technology", "computer", "software", "digital", "code"],
    "Eğitim": ["education", "school", "learning", "student", "classroom"],
    "Finans": ["finance", "banking", "money", "investment", "stock"],
    "Lojistik": ["logistics", "transportation", "warehouse", "shipping", "delivery"],
}

# Field name patterns and their associated image keywords
FIELD_IMAGE_KEYWORDS = {
    "profile": ["portrait", "person", "face", "headshot"],
    "avatar": ["portrait", "person", "face", "headshot"],
    "photo": ["photography", "image", "picture"],
    "logo": ["logo", "brand", "icon", "company"],
    "banner": ["banner", "header", "wide", "landscape"],
    "cover": ["cover", "background", "landscape"],
    "product": ["product", "item", "merchandise"],
    "image": ["photography", "image", "picture"],
    "thumbnail": ["small", "preview", "thumbnail"],
    "icon": ["icon", "symbol", "small"],
}

# Placeholder colors for generated images
PLACEHOLDER_COLORS = [
    "#3498db",  # Blue
    "#2ecc71",  # Green
    "#e74c3c",  # Red
    "#f39c12",  # Orange
    "#9b59b6",  # Purple
    "#1abc9c",  # Teal
    "#34495e",  # Dark Gray
    "#e67e22",  # Dark Orange
]

# Default image dimensions
DEFAULT_WIDTH = 800
DEFAULT_HEIGHT = 600


# =============================================================================
# MAIN FUNCTIONS
# =============================================================================


def fetch_contextual_image(
    doctype_name: str,
    fieldname: str,
    industry: str = "Genel",
    width: int = DEFAULT_WIDTH,
    height: int = DEFAULT_HEIGHT,
    api_key: Optional[str] = None,
    record_context: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """
    Fetch a contextual image based on DocType, field, and industry context.

    This is the main entry point for getting images for mock data.
    It tries Unsplash first and falls back to placeholder generation.

    Args:
        doctype_name: Name of the DocType the image is for
        fieldname: Name of the field (used to determine image type)
        industry: Industry context for image selection
        width: Desired image width
        height: Desired image height
        api_key: Optional Unsplash API key (uses settings if not provided)
        record_context: Optional dict with document field values for context

    Returns:
        Dict with:
            - success: bool
            - file_url: str (path to downloaded/generated image)
            - source: str ("unsplash" or "placeholder")
            - attribution: Optional dict with photographer info (for Unsplash)
            - error: Optional str (if failed)

    Example:
        result = fetch_contextual_image(
            doctype_name="Item",
            fieldname="image",
            industry="Giyim",
            width=400,
            height=400
        )
        if result["success"]:
            doc.image = result["file_url"]
    """
    # Get API key from settings if not provided
    if not api_key:
        api_key = _get_unsplash_api_key()

    # Build search query from context
    search_query = _build_image_query(
        doctype_name=doctype_name,
        fieldname=fieldname,
        industry=industry,
        record_context=record_context,
    )

    # Try Unsplash if API key is available
    if api_key:
        try:
            unsplash_result = search_unsplash(
                query=search_query,
                api_key=api_key,
                width=width,
                height=height,
            )

            if unsplash_result.get("success"):
                # Download and save the image
                download_result = download_and_attach(
                    image_url=unsplash_result["download_url"],
                    filename=_generate_filename(doctype_name, fieldname),
                    attribution=unsplash_result.get("attribution"),
                )

                if download_result.get("success"):
                    return {
                        "success": True,
                        "file_url": download_result["file_url"],
                        "source": "unsplash",
                        "attribution": unsplash_result.get("attribution"),
                    }

        except Exception as e:
            frappe.log_error(
                message=f"Unsplash fetch failed for {doctype_name}.{fieldname}: {str(e)}",
                title=_("Image Fetcher Error")
            )

    # Fall back to placeholder
    placeholder_result = generate_placeholder(
        width=width,
        height=height,
        text=_get_placeholder_text(doctype_name, fieldname),
        filename=_generate_filename(doctype_name, fieldname, "placeholder"),
    )

    if placeholder_result.get("success"):
        return {
            "success": True,
            "file_url": placeholder_result["file_url"],
            "source": "placeholder",
            "attribution": None,
        }

    return {
        "success": False,
        "file_url": None,
        "source": None,
        "error": _("Failed to fetch or generate image"),
    }


def search_unsplash(
    query: str,
    api_key: str,
    width: int = DEFAULT_WIDTH,
    height: int = DEFAULT_HEIGHT,
    per_page: int = 10,
    orientation: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Search Unsplash for images matching the query.

    Makes a request to api.unsplash.com search endpoint and returns
    a random image from the results.

    Args:
        query: Search query string
        api_key: Unsplash API access key
        width: Desired image width for the download URL
        height: Desired image height for the download URL
        per_page: Number of results to fetch (picks one randomly)
        orientation: Optional orientation filter ("landscape", "portrait", "squarish")

    Returns:
        Dict with:
            - success: bool
            - download_url: str (URL to download the image)
            - preview_url: str (URL for preview/thumbnail)
            - attribution: dict with photographer name, username, profile URL
            - unsplash_id: str (Unsplash photo ID)
            - error: Optional str

    Example:
        result = search_unsplash(
            query="office workspace",
            api_key="your-access-key",
            width=800,
            height=600
        )
    """
    if not api_key:
        return {
            "success": False,
            "error": _("Unsplash API key not provided"),
        }

    if not query:
        return {
            "success": False,
            "error": _("Search query is empty"),
        }

    # Build search URL
    search_url = f"{UNSPLASH_API_URL}{UNSPLASH_SEARCH_ENDPOINT}"

    # Build parameters
    params = {
        "query": query,
        "per_page": min(per_page, 30),  # Unsplash max is 30
    }

    if orientation:
        params["orientation"] = orientation

    # Set headers with API key
    headers = {
        "Authorization": f"Client-ID {api_key}",
        "Accept-Version": "v1",
    }

    try:
        response = requests.get(
            search_url,
            params=params,
            headers=headers,
            timeout=30,
        )

        if response.status_code == 401:
            return {
                "success": False,
                "error": _("Invalid Unsplash API key"),
            }

        if response.status_code == 403:
            return {
                "success": False,
                "error": _("Unsplash API rate limit exceeded"),
            }

        if response.status_code != 200:
            return {
                "success": False,
                "error": _("Unsplash API error: {0}").format(response.status_code),
            }

        data = response.json()
        results = data.get("results", [])

        if not results:
            # Try with a more generic query
            return _try_random_photo(api_key, query)

        # Pick a random image from results
        photo = random.choice(results)

        # Build download URL with dimensions
        # Unsplash allows appending w and h parameters to raw URLs
        download_url = photo.get("urls", {}).get("raw", "")
        if download_url:
            download_url = f"{download_url}&w={width}&h={height}&fit=crop&auto=format"

        # Get attribution info (required by Unsplash API guidelines)
        user = photo.get("user", {})
        attribution = {
            "photographer_name": user.get("name", "Unknown"),
            "photographer_username": user.get("username", ""),
            "photographer_url": user.get("links", {}).get("html", ""),
            "photo_url": photo.get("links", {}).get("html", ""),
            "unsplash_url": "https://unsplash.com",
        }

        return {
            "success": True,
            "download_url": download_url,
            "preview_url": photo.get("urls", {}).get("small", ""),
            "attribution": attribution,
            "unsplash_id": photo.get("id", ""),
            "description": photo.get("description") or photo.get("alt_description", ""),
        }

    except requests.exceptions.Timeout:
        return {
            "success": False,
            "error": _("Unsplash API request timed out"),
        }
    except requests.exceptions.RequestException as e:
        return {
            "success": False,
            "error": _("Network error: {0}").format(str(e)),
        }
    except Exception as e:
        return {
            "success": False,
            "error": _("Unexpected error: {0}").format(str(e)),
        }


def download_and_attach(
    image_url: str,
    filename: str,
    attribution: Optional[Dict[str, str]] = None,
    doctype: Optional[str] = None,
    docname: Optional[str] = None,
    is_private: bool = False,
) -> Dict[str, Any]:
    """
    Download an image from URL and save it to Frappe's file system.

    Downloads the image locally (not hotlinking) and optionally
    attaches it to a document. Stores attribution info if provided.

    Args:
        image_url: URL to download the image from
        filename: Desired filename for the saved image
        attribution: Optional attribution info to store
        doctype: Optional DocType to attach the file to
        docname: Optional document name to attach the file to
        is_private: Whether the file should be private

    Returns:
        Dict with:
            - success: bool
            - file_url: str (Frappe file path)
            - file_name: str (filename)
            - file_doc: str (File document name if created)
            - error: Optional str

    Example:
        result = download_and_attach(
            image_url="https://images.unsplash.com/photo-xxx",
            filename="item_image_001.jpg",
            doctype="Item",
            docname="ITEM-001"
        )
    """
    if not image_url:
        return {
            "success": False,
            "error": _("No image URL provided"),
        }

    try:
        # Download the image
        response = requests.get(
            image_url,
            timeout=60,
            stream=True,
            headers={
                "User-Agent": "Mock Engine/1.0 (Frappe Application)"
            }
        )

        if response.status_code != 200:
            return {
                "success": False,
                "error": _("Failed to download image: HTTP {0}").format(response.status_code),
            }

        # Get content type for proper extension
        content_type = response.headers.get("Content-Type", "image/jpeg")
        extension = _get_extension_from_content_type(content_type)

        # Ensure filename has correct extension
        if not filename.lower().endswith(extension):
            filename = f"{filename.rsplit('.', 1)[0]}{extension}"

        # Read image content
        image_content = response.content

        if not image_content:
            return {
                "success": False,
                "error": _("Downloaded image is empty"),
            }

        # Create Frappe File document
        file_doc = frappe.get_doc({
            "doctype": "File",
            "file_name": filename,
            "is_private": 1 if is_private else 0,
            "content": image_content,
        })

        # Attach to document if specified
        if doctype and docname:
            file_doc.attached_to_doctype = doctype
            file_doc.attached_to_name = docname

        file_doc.insert(ignore_permissions=True)

        # Store attribution as a comment if provided
        if attribution and doctype and docname:
            _save_attribution(doctype, docname, filename, attribution)

        return {
            "success": True,
            "file_url": file_doc.file_url,
            "file_name": file_doc.file_name,
            "file_doc": file_doc.name,
        }

    except requests.exceptions.Timeout:
        return {
            "success": False,
            "error": _("Image download timed out"),
        }
    except requests.exceptions.RequestException as e:
        return {
            "success": False,
            "error": _("Network error downloading image: {0}").format(str(e)),
        }
    except Exception as e:
        frappe.log_error(
            message=f"Error downloading image: {str(e)}",
            title=_("Image Download Error")
        )
        return {
            "success": False,
            "error": _("Error saving image: {0}").format(str(e)),
        }


def generate_placeholder(
    width: int = DEFAULT_WIDTH,
    height: int = DEFAULT_HEIGHT,
    text: Optional[str] = None,
    background_color: Optional[str] = None,
    text_color: str = "#FFFFFF",
    filename: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Generate a placeholder image with text.

    Creates a simple colored rectangle with optional text overlay.
    Uses SVG format for simplicity and converts to PNG if needed.

    Args:
        width: Image width in pixels
        height: Image height in pixels
        text: Optional text to display on the image
        background_color: Background color (hex). Random if not provided.
        text_color: Text color (hex)
        filename: Optional filename for the saved image

    Returns:
        Dict with:
            - success: bool
            - file_url: str (Frappe file path)
            - file_name: str (filename)
            - error: Optional str

    Example:
        result = generate_placeholder(
            width=400,
            height=400,
            text="Product Image",
            background_color="#3498db"
        )
    """
    try:
        # Pick random color if not specified
        if not background_color:
            background_color = random.choice(PLACEHOLDER_COLORS)

        # Generate default text if not provided
        if not text:
            text = f"{width} x {height}"

        # Create SVG placeholder
        svg_content = _create_svg_placeholder(
            width=width,
            height=height,
            text=text,
            background_color=background_color,
            text_color=text_color,
        )

        # Generate filename if not provided
        if not filename:
            random_suffix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
            filename = f"placeholder_{random_suffix}.svg"

        # Ensure .svg extension
        if not filename.lower().endswith('.svg'):
            filename = f"{filename.rsplit('.', 1)[0]}.svg"

        # Create Frappe File document
        file_doc = frappe.get_doc({
            "doctype": "File",
            "file_name": filename,
            "is_private": 0,
            "content": svg_content.encode('utf-8'),
        })

        file_doc.insert(ignore_permissions=True)

        return {
            "success": True,
            "file_url": file_doc.file_url,
            "file_name": file_doc.file_name,
            "file_doc": file_doc.name,
        }

    except Exception as e:
        frappe.log_error(
            message=f"Error generating placeholder: {str(e)}",
            title=_("Placeholder Generation Error")
        )
        return {
            "success": False,
            "error": _("Error generating placeholder: {0}").format(str(e)),
        }


# =============================================================================
# HELPER FUNCTIONS
# =============================================================================


def _get_unsplash_api_key() -> Optional[str]:
    """
    Get the Unsplash API key from Mock Engine Settings.

    Returns:
        str: The Unsplash access key, or None if not configured
    """
    try:
        settings = frappe.get_single("Mock Engine Settings")
        return settings.get_unsplash_access_key()
    except Exception:
        return None


def _build_image_query(
    doctype_name: str,
    fieldname: str,
    industry: str = "Genel",
    record_context: Optional[Dict[str, Any]] = None,
) -> str:
    """
    Build a search query for Unsplash based on context.

    Args:
        doctype_name: DocType name
        fieldname: Field name
        industry: Industry context
        record_context: Optional document data for context

    Returns:
        str: Search query string
    """
    query_parts = []

    # Add field-specific keywords
    fieldname_lower = fieldname.lower()
    for pattern, keywords in FIELD_IMAGE_KEYWORDS.items():
        if pattern in fieldname_lower:
            query_parts.extend(keywords[:2])
            break

    # Add industry keywords if no field-specific ones found
    if not query_parts:
        industry_keywords = INDUSTRY_IMAGE_KEYWORDS.get(
            industry,
            INDUSTRY_IMAGE_KEYWORDS["Genel"]
        )
        query_parts.extend(random.sample(industry_keywords, min(2, len(industry_keywords))))

    # Add DocType context
    doctype_lower = doctype_name.lower().replace("_", " ")
    if "item" in doctype_lower or "product" in doctype_lower:
        query_parts.append("product")
    elif "customer" in doctype_lower or "supplier" in doctype_lower:
        query_parts.append("person business")
    elif "employee" in doctype_lower:
        query_parts.append("professional portrait")

    # Try to extract context from record data
    if record_context:
        # Look for name or title fields that might provide context
        for key in ["item_name", "name", "title", "description", "category"]:
            if key in record_context and record_context[key]:
                value = str(record_context[key])
                # Only use if it's a reasonable search term
                if 3 <= len(value) <= 50 and not value.startswith(doctype_name):
                    query_parts.append(value)
                    break

    # Combine and limit query
    query = " ".join(query_parts[:4])
    return query


def _generate_filename(
    doctype_name: str,
    fieldname: str,
    prefix: str = "mock",
) -> str:
    """
    Generate a unique filename for the image.

    Args:
        doctype_name: DocType name
        fieldname: Field name
        prefix: Filename prefix

    Returns:
        str: Generated filename
    """
    timestamp = now_datetime().strftime("%Y%m%d%H%M%S")
    random_suffix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=6))
    doctype_slug = doctype_name.lower().replace(" ", "_")[:20]
    field_slug = fieldname.lower().replace(" ", "_")[:15]

    return f"{prefix}_{doctype_slug}_{field_slug}_{timestamp}_{random_suffix}.jpg"


def _get_placeholder_text(doctype_name: str, fieldname: str) -> str:
    """
    Generate placeholder text based on context.

    Args:
        doctype_name: DocType name
        fieldname: Field name

    Returns:
        str: Placeholder text
    """
    fieldname_lower = fieldname.lower()

    if "logo" in fieldname_lower:
        return "Logo"
    elif "avatar" in fieldname_lower or "profile" in fieldname_lower:
        return "Profile"
    elif "banner" in fieldname_lower or "cover" in fieldname_lower:
        return "Banner"
    elif "thumbnail" in fieldname_lower:
        return "Thumbnail"
    else:
        # Use DocType name
        return doctype_name.replace("_", " ")


def _create_svg_placeholder(
    width: int,
    height: int,
    text: str,
    background_color: str,
    text_color: str,
) -> str:
    """
    Create an SVG placeholder image.

    Args:
        width: Image width
        height: Image height
        text: Text to display
        background_color: Background color (hex)
        text_color: Text color (hex)

    Returns:
        str: SVG content as string
    """
    # Calculate font size based on image dimensions
    font_size = min(width, height) // 10
    font_size = max(12, min(font_size, 48))  # Clamp between 12 and 48

    # Truncate text if too long
    max_chars = (width // font_size) * 2
    if len(text) > max_chars:
        text = text[:max_chars - 3] + "..."

    svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg width="{width}" height="{height}" xmlns="http://www.w3.org/2000/svg">
  <rect width="100%" height="100%" fill="{background_color}"/>
  <text
    x="50%"
    y="50%"
    dominant-baseline="middle"
    text-anchor="middle"
    font-family="Arial, sans-serif"
    font-size="{font_size}px"
    fill="{text_color}"
  >{text}</text>
</svg>'''

    return svg


def _get_extension_from_content_type(content_type: str) -> str:
    """
    Get file extension from content type.

    Args:
        content_type: MIME content type

    Returns:
        str: File extension including dot
    """
    content_type = content_type.lower().split(";")[0].strip()

    extensions = {
        "image/jpeg": ".jpg",
        "image/jpg": ".jpg",
        "image/png": ".png",
        "image/gif": ".gif",
        "image/webp": ".webp",
        "image/svg+xml": ".svg",
        "image/bmp": ".bmp",
        "image/tiff": ".tiff",
    }

    return extensions.get(content_type, ".jpg")


def _try_random_photo(api_key: str, fallback_query: str) -> Dict[str, Any]:
    """
    Try to get a random photo when search returns no results.

    Args:
        api_key: Unsplash API key
        fallback_query: Original query for context

    Returns:
        Dict with photo info or error
    """
    try:
        random_url = f"{UNSPLASH_API_URL}{UNSPLASH_RANDOM_ENDPOINT}"

        headers = {
            "Authorization": f"Client-ID {api_key}",
            "Accept-Version": "v1",
        }

        # Try random with related query
        params = {"query": fallback_query.split()[0] if fallback_query else "nature"}

        response = requests.get(
            random_url,
            params=params,
            headers=headers,
            timeout=30,
        )

        if response.status_code != 200:
            return {
                "success": False,
                "error": _("No images found for query: {0}").format(fallback_query),
            }

        photo = response.json()

        download_url = photo.get("urls", {}).get("raw", "")
        if download_url:
            download_url = f"{download_url}&w={DEFAULT_WIDTH}&h={DEFAULT_HEIGHT}&fit=crop&auto=format"

        user = photo.get("user", {})
        attribution = {
            "photographer_name": user.get("name", "Unknown"),
            "photographer_username": user.get("username", ""),
            "photographer_url": user.get("links", {}).get("html", ""),
            "photo_url": photo.get("links", {}).get("html", ""),
            "unsplash_url": "https://unsplash.com",
        }

        return {
            "success": True,
            "download_url": download_url,
            "preview_url": photo.get("urls", {}).get("small", ""),
            "attribution": attribution,
            "unsplash_id": photo.get("id", ""),
            "description": photo.get("description") or photo.get("alt_description", ""),
        }

    except Exception as e:
        return {
            "success": False,
            "error": _("Error getting random photo: {0}").format(str(e)),
        }


def _save_attribution(
    doctype: str,
    docname: str,
    filename: str,
    attribution: Dict[str, str],
) -> None:
    """
    Save Unsplash attribution as a comment on the document.

    Per Unsplash API guidelines, we need to attribute the photographer.

    Args:
        doctype: Document type
        docname: Document name
        filename: Attached filename
        attribution: Attribution info dict
    """
    try:
        attribution_text = _(
            "Image '{filename}' provided by {photographer} on Unsplash.\n"
            "Photographer: {photographer_url}\n"
            "Photo: {photo_url}"
        ).format(
            filename=filename,
            photographer=attribution.get("photographer_name", "Unknown"),
            photographer_url=attribution.get("photographer_url", ""),
            photo_url=attribution.get("photo_url", ""),
        )

        frappe.get_doc({
            "doctype": "Comment",
            "comment_type": "Info",
            "reference_doctype": doctype,
            "reference_name": docname,
            "content": attribution_text,
        }).insert(ignore_permissions=True)

    except Exception as e:
        # Don't fail the main operation if attribution saving fails
        frappe.log_error(
            message=f"Failed to save attribution: {str(e)}",
            title=_("Attribution Save Error")
        )


# =============================================================================
# BATCH OPERATIONS
# =============================================================================


def fetch_images_for_document(
    doctype_name: str,
    image_fields: List[str],
    industry: str = "Genel",
    api_key: Optional[str] = None,
) -> Dict[str, Dict[str, Any]]:
    """
    Fetch images for multiple fields of a document.

    Args:
        doctype_name: DocType name
        image_fields: List of image field names
        industry: Industry context
        api_key: Optional Unsplash API key

    Returns:
        Dict mapping fieldname to image result
    """
    results = {}

    for fieldname in image_fields:
        # Add small delay between API calls to respect rate limits
        if results:
            time.sleep(0.5)

        results[fieldname] = fetch_contextual_image(
            doctype_name=doctype_name,
            fieldname=fieldname,
            industry=industry,
            api_key=api_key,
        )

    return results


def test_unsplash_connection(api_key: Optional[str] = None) -> Dict[str, Any]:
    """
    Test the Unsplash API connection.

    Args:
        api_key: Optional API key to test

    Returns:
        Dict with test results
    """
    if not api_key:
        api_key = _get_unsplash_api_key()

    if not api_key:
        return {
            "success": False,
            "error": _("Unsplash API key not configured"),
        }

    result = search_unsplash(
        query="test",
        api_key=api_key,
        per_page=1,
    )

    if result.get("success"):
        return {
            "success": True,
            "message": _("Unsplash API connection successful"),
            "photo_found": True,
        }
    else:
        return {
            "success": False,
            "error": result.get("error", _("Unknown error")),
        }
