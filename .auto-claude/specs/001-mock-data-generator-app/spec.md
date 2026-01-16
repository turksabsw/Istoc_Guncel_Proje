# Specification: Frappe Mock Data Engine

## Overview

Build a complete Frappe application (`mock_engine`) that generates realistic mock data for any Frappe DocType using AI (Google Gemini API). The app will analyze DocType structures, resolve dependencies using topological sorting, and generate contextually appropriate test data with Turkish locale support. It includes features for tracking generated data, real-time progress updates, image fetching via Unsplash, and comprehensive cleanup/rollback capabilities.

## Workflow Type

**Type**: feature

**Rationale**: This is a greenfield development of a complete Frappe application with multiple DocTypes, core modules, API endpoints, background jobs, and a workspace UI. It requires creating all components from scratch following Frappe conventions and integrating with external APIs (Gemini, Unsplash).

## Task Scope

### Services Involved
- **mock_engine** (primary) - New Frappe app to be created from scratch
- **Frappe Framework** (integration) - Base framework providing DocType system, background jobs, realtime events
- **Google Gemini API** (external) - AI-powered data generation
- **Unsplash API** (external, optional) - Image fetching for attachments

### This Task Will:
- [ ] Create the `mock_engine` Frappe app structure using `bench new-app`
- [ ] Implement 6 DocTypes: Settings (Single), Excluded App (Child), Excluded DocType (Child), Generation Request (Submittable), DocType Config (Child), Generation Log
- [ ] Build 7 core Python modules for data analysis, dependency resolution, AI generation, and orchestration
- [ ] Create 9 whitelisted API endpoints for frontend integration
- [ ] Implement background job handlers for long-running generation tasks
- [ ] Build a workspace with dashboard page for the UI
- [ ] Add Turkish locale support (names, addresses, phone formats, TC Kimlik)

### Out of Scope:
- Frontend React/Vue components (uses standard Frappe desk UI)
- Database migrations (Frappe handles schema automatically)
- Docker containerization
- CI/CD pipeline configuration
- Unit test suite (basic testing only)

## Service Context

### mock_engine (Primary Service)

**Tech Stack:**
- Language: Python 3.10+
- Framework: Frappe >=15.0.0
- AI: Google Gemini API via `google-genai` package
- Image API: Unsplash (optional, direct `requests`)
- Key directories: `mock_engine/doctype/`, `mock_engine/core/`, `mock_engine/www/`

**Required Dependencies (add to setup.py):**
- `google-genai>=1.0.0` - Gemini AI text generation
- `pydantic>=2.0.0` - Structured JSON schema for Gemini (v2 syntax required)
- `requests>=2.28.0` - HTTP requests for Unsplash API

**Entry Point:** `mock_engine/hooks.py`

**How to Run:**
```bash
# Create the app
bench new-app mock_engine

# Install on site
bench --site [site-name] install-app mock_engine

# Start development server
bench start
```

**Port:** 8000 (default Frappe port)

### Frappe Framework (Integration)

**Tech Stack:**
- Language: Python 3.10+
- Framework: Frappe >=15.0.0
- Database: MariaDB/MySQL
- Cache/Queue: Redis

**Key APIs:**
- Document CRUD: `frappe.get_doc()`, `frappe.new_doc()`, `.insert()`, `.save()`
- Query: `frappe.db.get_all(doctype, filters, fields)`
- Background Jobs: `frappe.enqueue(method, queue='long', timeout=3600)`
- Realtime: `frappe.publish_realtime(event, message, user)`

## Files to Modify

| File | Service | What to Change |
|------|---------|---------------|
| `mock_engine/__init__.py` | mock_engine | App initialization |
| `mock_engine/hooks.py` | mock_engine | App configuration, fixtures, scheduler events |
| `mock_engine/setup.py` | mock_engine | App metadata and dependencies |
| `mock_engine/mock_engine/doctype/mock_engine_settings/mock_engine_settings.json` | mock_engine | Settings DocType schema |
| `mock_engine/mock_engine/doctype/mock_engine_settings/mock_engine_settings.py` | mock_engine | Settings DocType controller |
| `mock_engine/mock_engine/doctype/mock_engine_excluded_app/mock_engine_excluded_app.json` | mock_engine | Excluded App child table schema |
| `mock_engine/mock_engine/doctype/mock_engine_excluded_doctype/mock_engine_excluded_doctype.json` | mock_engine | Excluded DocType child table schema |
| `mock_engine/mock_engine/doctype/mock_generation_request/mock_generation_request.json` | mock_engine | Generation Request DocType schema |
| `mock_engine/mock_engine/doctype/mock_generation_request/mock_generation_request.py` | mock_engine | Generation Request controller with workflow |
| `mock_engine/mock_engine/doctype/mock_doctype_config/mock_doctype_config.json` | mock_engine | DocType Config child table schema |
| `mock_engine/mock_engine/doctype/mock_generation_log/mock_generation_log.json` | mock_engine | Generation Log DocType schema |
| `mock_engine/mock_engine/doctype/mock_generation_log/mock_generation_log.py` | mock_engine | Generation Log controller |
| `mock_engine/mock_engine/core/__init__.py` | mock_engine | Core module exports |
| `mock_engine/mock_engine/core/doctype_analyzer.py` | mock_engine | App/DocType discovery and analysis |
| `mock_engine/mock_engine/core/dependency_resolver.py` | mock_engine | Kahn's topological sort implementation |
| `mock_engine/mock_engine/core/gemini_generator.py` | mock_engine | Gemini API integration |
| `mock_engine/mock_engine/core/field_generators.py` | mock_engine | Field-type specific generators |
| `mock_engine/mock_engine/core/data_manager.py` | mock_engine | CRUD orchestration |
| `mock_engine/mock_engine/core/image_fetcher.py` | mock_engine | Unsplash integration |
| `mock_engine/mock_engine/core/progress_tracker.py` | mock_engine | Realtime progress events |
| `mock_engine/mock_engine/api.py` | mock_engine | Whitelisted API endpoints |
| `mock_engine/mock_engine/workspace/mock_data_engine/mock_data_engine.json` | mock_engine | Workspace configuration |
| `mock_engine/mock_engine/www/mock-engine/index.html` | mock_engine | Dashboard page template |
| `mock_engine/mock_engine/www/mock-engine/index.py` | mock_engine | Dashboard page controller |

## Files to Reference

These files show patterns to follow (from Frappe framework):

| File | Pattern to Copy |
|------|----------------|
| Standard Frappe Single DocType | Settings pattern with Password fields for API keys |
| Standard Frappe Submittable DocType | Status workflow (Draft→Queued→Processing→Completed/Failed) |
| Standard Frappe Child Table | Parent-child relationship pattern |
| Frappe background job pattern | `frappe.enqueue()` with long queue and timeout |
| Frappe realtime pattern | `frappe.publish_realtime()` for progress updates |

## Patterns to Follow

### DocType JSON Schema Pattern

Standard Frappe DocType definition:

```json
{
  "name": "Mock Engine Settings",
  "module": "Mock Engine",
  "doctype": "DocType",
  "issingle": 1,
  "istable": 0,
  "editable_grid": 1,
  "fields": [
    {
      "fieldname": "gemini_api_key",
      "fieldtype": "Password",
      "label": "Gemini API Key",
      "reqd": 1
    }
  ]
}
```

**Key Points:**
- Use `issingle: 1` for settings
- Use `istable: 1` for child tables
- Password fieldtype for API keys
- Use proper `reqd` and `default` attributes

### Background Job Pattern

```python
import frappe
from frappe.utils.background_jobs import enqueue

def start_generation(request_id):
    frappe.enqueue(
        method="mock_engine.mock_engine.core.data_manager.execute_generation",
        queue="long",
        timeout=3600,
        request_id=request_id,
        enqueue_after_commit=True
    )
```

**Key Points:**
- Use "long" queue for jobs > 5 minutes
- Pass explicit timeout (3600s for generation) - NOTE: "long" queue default is only 1500s
- Use `enqueue_after_commit=True` when job depends on DB changes
- Queue defaults: short=300s, default=300s, long=1500s

### Realtime Events Pattern

```python
import frappe

def emit_progress(request_id, percent, message):
    frappe.publish_realtime(
        event="mock_engine_progress",
        message={
            "request_id": request_id,
            "percent": percent,
            "message": message
        },
        user=frappe.session.user
    )
```

**Key Points:**
- Prefix events with app name (`mock_engine_`)
- Include request_id for filtering
- Emit to specific user for targeted updates

### Gemini API Integration Pattern

```python
from google import genai
from pydantic import BaseModel

class MockDataItem(BaseModel):
    field_name: str
    value: str

client = genai.Client(api_key=api_key)
response = client.models.generate_content(
    model='gemini-2.5-flash',
    contents=prompt,
    config={
        'response_mime_type': 'application/json',
        'response_json_schema': MockDataItem.model_json_schema()
    }
)
```

**Key Points:**
- Use `google-genai` package (NOT deprecated `google-generativeai`)
- Use Pydantic models for structured output
- Implement exponential backoff for rate limits

## Requirements

### Functional Requirements

1. **App/DocType Discovery**
   - Description: Discover all installed Frappe apps and their DocTypes, filter out system/virtual/single DocTypes
   - Acceptance: `get_available_apps()` returns list of installed apps excluding Frappe core; `get_app_doctypes(app)` returns generatable DocTypes only

2. **Dependency Resolution**
   - Description: Analyze Link field dependencies and determine correct generation order using topological sort
   - Acceptance: Given `[Sales Order, Customer, Territory, Item]`, returns `[Territory, Customer, Item, Sales Order]`; detects and reports circular dependencies

3. **AI-Powered Data Generation**
   - Description: Use Gemini API to generate contextually appropriate mock data based on DocType structure, industry context, and locale
   - Acceptance: Generated data passes Frappe field validation; data is contextually relevant to selected industry; Turkish locale produces Turkish names/addresses/phone numbers

4. **Field-Specific Generators**
   - Description: Fallback generators for each Frappe fieldtype when AI is unavailable or for specific field types
   - Acceptance: All 15+ fieldtypes have working generators; Turkish phone format (+90 5XX XXX XX XX); valid TC Kimlik numbers; EAN-13 barcodes with valid check digits

5. **Image Attachment Support**
   - Description: Fetch contextual images from Unsplash API or generate placeholders
   - Acceptance: Images downloaded and attached to documents; placeholder generated when Unsplash unavailable; attribution tracked per API requirements

6. **Progress Tracking**
   - Description: Real-time progress updates via Frappe realtime events
   - Acceptance: UI receives progress events; ETA calculation works; per-DocType progress tracked

7. **Data Cleanup/Rollback**
   - Description: Delete mock data by request ID or delete all mock data
   - Acceptance: All generated documents deleted; Generation Log entries updated; child table records cleaned up

8. **Background Job Execution**
   - Description: Long-running generation tasks execute in background without blocking UI
   - Acceptance: Generation starts immediately in background; progress updates received; job can be cancelled

### Edge Cases

1. **Circular Dependencies** - Detect and warn user; provide manual override option to break cycle
2. **Gemini API Rate Limits** - Implement exponential backoff with max 3 retries; fall back to field generators
3. **Unsplash Unavailable** - Generate placeholder images with text
4. **Empty Link Options** - Create dependent record first or skip with warning
5. **Large Record Counts** - Chunk generation into batches; use savepoints for partial rollback
6. **Invalid Gemini Response** - Validate JSON structure; retry with feedback; use fallback generator
7. **Child Table Limits** - Respect min/max settings; handle tables with no child rows gracefully
8. **Queue Full** - Frappe has MAX_QUEUED_JOBS=500 limit; check queue status before enqueue, show user-friendly error if full

## Implementation Notes

### DO
- Follow Frappe naming conventions (`snake_case` for files, module names)
- Use `@frappe.whitelist()` decorator for all API endpoints
- Store API keys in Password fields (encrypted)
- Use `frappe.db.commit()` after batch operations
- Implement proper error handling with `frappe.throw()`
- Use `frappe._()`  for translatable strings
- Follow existing Frappe DocType patterns for JSON schemas

### DON'T
- Don't use `google-generativeai` package (deprecated, use `google-genai`)
- Don't hotlink Unsplash images (download and serve locally)
- Don't generate data for system DocTypes (User, Role, DocType, etc.)
- Don't commit credentials to code (use Settings DocType)
- Don't use `git add -i` or interactive commands
- Don't skip the `@frappe.whitelist()` decorator on API methods

## Development Environment

### Start Services

```bash
# Navigate to bench directory
cd ~/frappe-bench

# Create the app
bench new-app mock_engine

# Install on your site
bench --site your-site.local install-app mock_engine

# Start development server
bench start

# Run Redis workers (in another terminal)
bench worker --queue long
```

### Service URLs
- Frappe Desk: http://localhost:8000
- Mock Engine Workspace: http://localhost:8000/app/mock-data-engine
- Mock Engine Dashboard: http://localhost:8000/mock-engine

### Required Environment Variables
- `GEMINI_API_KEY`: Google Gemini API key (or store in Settings DocType)
- `UNSPLASH_ACCESS_KEY`: Unsplash API access key (optional, store in Settings)

### Infrastructure Requirements
- **Node.js**: Required for Frappe realtime features (socket.io server)
- **Redis Workers**: Run `bench worker --queue long` for background job processing
- **Queue Limit**: Max 500 queued jobs - enqueue will fail if queue is full

## Success Criteria

The task is complete when:

1. [ ] App can be installed via `bench --site [site] install-app mock_engine`
2. [ ] Settings DocType accessible and stores API keys securely
3. [ ] Generation Request creates proper workflow (Draft→Queued→Processing→Completed)
4. [ ] DocType analyzer correctly identifies generatable DocTypes
5. [ ] Dependency resolver returns correct topological order
6. [ ] Gemini API generates realistic mock data
7. [ ] Turkish locale produces valid Turkish names, phones, addresses
8. [ ] Background jobs execute without blocking UI
9. [ ] Realtime progress updates work in browser
10. [ ] Generated data can be tracked and deleted
11. [ ] No console errors during normal operation
12. [ ] All 9 API endpoints respond correctly

## QA Acceptance Criteria

**CRITICAL**: These criteria must be verified by the QA Agent before sign-off.

### Unit Tests
| Test | File | What to Verify |
|------|------|----------------|
| DocType Analyzer | `test_doctype_analyzer.py` | get_installed_apps returns non-empty list; is_generatable filters system types |
| Dependency Resolver | `test_dependency_resolver.py` | topological_sort returns correct order; circular dependencies detected |
| Field Generators | `test_field_generators.py` | Each fieldtype generator produces valid output; Turkish phone format correct |
| Gemini Generator | `test_gemini_generator.py` | Prompt building works; response parsing validates correctly |

### Integration Tests
| Test | Services | What to Verify |
|------|----------|----------------|
| Full Generation Flow | mock_engine ↔ Frappe | Generation Request creates records; logs are created; progress updates emitted |
| Gemini API Integration | mock_engine ↔ Gemini | API calls succeed; structured output parsed correctly; rate limiting handled |
| Unsplash Integration | mock_engine ↔ Unsplash | Images downloaded; fallback to placeholder works |

### End-to-End Tests
| Flow | Steps | Expected Outcome |
|------|-------|------------------|
| Create Settings | 1. Navigate to Settings 2. Enter API keys 3. Save | Settings saved, API key encrypted |
| Generate Mock Data | 1. Create Generation Request 2. Add DocType configs 3. Submit 4. Start generation | Background job starts; progress updates shown; records created |
| Delete Mock Data | 1. Open completed request 2. Click Delete Mock Data | All generated records deleted; logs updated |

### Browser Verification (if frontend)
| Page/Component | URL | Checks |
|----------------|-----|--------|
| Settings Page | `http://localhost:8000/app/mock-engine-settings` | Form renders; API key fields masked |
| Generation Request | `http://localhost:8000/app/mock-generation-request/new` | Form renders; DocType selector works; Submit button available |
| Workspace | `http://localhost:8000/app/mock-data-engine` | Workspace renders; shortcuts work; dashboard accessible |
| Dashboard | `http://localhost:8000/mock-engine` | Page loads; app selector works; realtime progress displays |

### Database Verification (if applicable)
| Check | Query/Command | Expected |
|-------|---------------|----------|
| Settings exists | `bench --site [site] console` → `frappe.get_single('Mock Engine Settings')` | Returns settings doc |
| Request created | `frappe.db.count('Mock Generation Request')` | Count > 0 after generation |
| Log entries | `frappe.db.get_all('Mock Generation Log', filters={'generation_request': [request_name]})` | Returns generated record logs |

### QA Sign-off Requirements
- [ ] All unit tests pass
- [ ] All integration tests pass
- [ ] All E2E tests pass
- [ ] Browser verification complete
- [ ] Database state verified
- [ ] No regressions in existing Frappe functionality
- [ ] Code follows Frappe patterns
- [ ] No security vulnerabilities introduced (API keys encrypted, no credential exposure)
- [ ] Background jobs complete within timeout
- [ ] Realtime events received in browser

## Appendix: DocType Specifications

### Mock Engine Settings (Single DocType)
| Field | Type | Required | Default | Notes |
|-------|------|----------|---------|-------|
| gemini_api_key | Password | Yes | - | Encrypted storage |
| unsplash_access_key | Password | No | - | Optional for images |
| default_locale | Select | No | tr_TR | Options: tr_TR (Turkish), en_US (English) |
| default_industry | Select | No | Genel | Options: Genel, Restoran, Giyim, Kuaför, İnşaat, Sağlık, Teknoloji, Eğitim, Finans, Lojistik |
| batch_size | Int | No | 10 | Records per batch |
| rate_limit_delay | Float | No | 0.5 | Seconds between API calls |
| excluded_apps | Table | No | - | Link to Mock Engine Excluded App |
| excluded_doctypes | Table | No | - | Link to Mock Engine Excluded DocType |

### Mock Generation Request (Submittable)
| Field | Type | Required | Default | Notes |
|-------|------|----------|---------|-------|
| status | Select | No | Draft | Readonly, workflow states |
| target_app | Data | Yes | - | App to generate data for |
| industry_context | Select | Yes | - | Same options as default_industry in Settings |
| locale | Select | No | tr_TR | Locale for generation |
| date_range_type | Select | No | Karışık | Options: Geçmiş, Şimdiki, Gelecek, Karışık |
| date_range_start | Date | No | - | Optional date range |
| date_range_end | Date | No | - | Optional date range |
| doctype_configs | Table | No | - | Link to Mock DocType Config |
| progress_percent | Percent | No | 0 | Readonly |
| progress_message | Small Text | No | - | Readonly |
| current_doctype | Data | No | - | Readonly |
| total_records_created | Int | No | 0 | Readonly |
| total_errors | Int | No | 0 | Readonly |
| execution_time | Float | No | 0 | Readonly, seconds |
| error_log | Long Text | No | - | Readonly |

### Mock DocType Config (Child Table)
| Field | Type | Required | Default | Notes |
|-------|------|----------|---------|-------|
| doctype | Link→DocType | Yes | - | Target DocType |
| enabled | Check | No | 1 | Enable/disable |
| record_count | Int | No | 10 | Records to generate |
| child_table_min | Int | No | 1 | Min child rows |
| child_table_max | Int | No | 5 | Max child rows |
| include_attachments | Check | No | 1 | Generate images |
| custom_prompt | Small Text | No | - | Additional context |
| dependency_order | Int | No | 0 | Readonly, calculated |

### Mock Generation Log
| Field | Type | Required | Default | Notes |
|-------|------|----------|---------|-------|
| generation_request | Link→Mock Generation Request | Yes | - | Parent request |
| doctype | Link→DocType | Yes | - | Generated DocType |
| document_name | Data | Yes | - | Created document name |
| mock_uuid | Data | No | - | Unique tracking ID |
| is_mock_data | Check | No | 1 | Readonly flag |
| created_at | Datetime | No | now | Creation timestamp |
| gemini_prompt_used | Long Text | No | - | Prompt sent to AI |
| gemini_response | Long Text | No | - | AI response |
| status | Select | No | Created | Created/Deleted/Error |

## Appendix: Excluded DocTypes (Default List)

```
User, Role, Role Profile, User Permission, DocType, DocField, DocPerm,
Custom Field, Property Setter, Module Def, Workspace, Page, Report,
Print Format, Web Page, Website Settings, System Settings, Email Account,
Email Domain, Notification, Scheduled Job Type, Error Log, Activity Log,
Version, Comment, Communication, File, Translation
```

## Appendix: API Endpoint Specifications

| Endpoint | Method | Parameters | Returns |
|----------|--------|------------|---------|
| `get_available_apps()` | GET | - | List of app names |
| `get_app_doctypes(app_name)` | GET | app_name: str | List of DocType metadata |
| `analyze_doctype(doctype)` | GET | doctype: str | Full DocType analysis |
| `get_dependency_order(doctypes)` | POST | doctypes: List[str] | Sorted list |
| `start_generation(request_id)` | POST | request_id: str | Job enqueue status |
| `cancel_generation(request_id)` | POST | request_id: str | Cancellation status |
| `delete_mock_data(request_id)` | POST | request_id: str | Deletion result |
| `get_generation_stats(request_id)` | GET | request_id: str | Statistics object |
| `preview_generation(doctype, count, context)` | POST | doctype, count, context | Sample data |
