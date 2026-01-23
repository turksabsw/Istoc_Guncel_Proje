# Copyright (c) 2026, Mock Engine and contributors
# For license information, please see license.txt

"""
Mock Engine Core Modules

This package contains the core functionality for the Mock Data Generator:

- doctype_analyzer: App/DocType discovery and analysis
- dependency_resolver: Topological sort for generation order
- gemini_generator: AI-powered data generation with Gemini API
- field_generators: Field-type specific mock data generators
- data_manager: CRUD orchestration and rollback support
- image_fetcher: Unsplash API integration for images
- progress_tracker: Realtime progress events
"""

# Module exports - import lazily to avoid circular imports
# and allow modules to be imported individually

__all__ = [
    "doctype_analyzer",
    "dependency_resolver",
    "gemini_generator",
    "field_generators",
    "data_manager",
    "image_fetcher",
    "progress_tracker",
]


def __getattr__(name):
    """Lazy import of submodules to avoid import errors before modules exist."""
    if name in __all__:
        import importlib
        module = importlib.import_module(f".{name}", __name__)
        globals()[name] = module
        return module
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
