# Specification: TR-TradeHub B2B/B4B/C2C Marketplace Platform

## Overview

Build **TR-TradeHub (TurkAlibaba)** - a comprehensive hybrid marketplace platform combining Alibaba-style B2B/B4B wholesale trade with eBay-style C2C individual sales features. The platform will be built on **Frappe Framework** with deep integration into the ERPNext ecosystem. The fundamental design principle is to maximize reuse of existing Frappe ecosystem applications (ERPNext, Frappe CRM, Frappe Helpdesk, Frappe HR, Frappe Insights, Frappe Builder, Lending, Print Designer) rather than building from scratch. This approach ensures rapid development, maintainability, and leverages battle-tested enterprise functionality. The platform will implement 22 feature clusters with 262+ features as defined in `frappe_b2b2b.json`, prioritizing visualization, reporting, graphics, and UX-driven dashboard panels.

## Workflow Type

**Type**: feature

**Rationale**: This is a large-scale feature development project that involves building a comprehensive marketplace platform from the ground up. The task requires implementing multiple interconnected feature clusters (identity management, catalog, orders, payments, logistics, etc.) using an iterative approach. Each cluster represents a significant feature set that needs careful planning, implementation, and integration with the Frappe ecosystem.

## Task Scope

### Services Involved
- **frappe-bench** (primary) - Core Frappe Framework installation and custom app development
- **ERPNext** (integration) - Inventory, Sales Orders, Purchase Orders, Accounts, Stock management
- **Frappe CRM** (integration) - Customer relationship management, lead/deal pipelines
- **Frappe Helpdesk** (integration) - Support tickets, SLA management, knowledge base
- **Frappe Insights** (integration) - Analytics, dashboards, business intelligence
- **Frappe Builder** (integration) - Custom page/storefront building
- **MariaDB** (infrastructure) - Database backend
- **Redis** (infrastructure) - Caching and queue management

### This Task Will:
- [ ] Initialize Frappe bench environment with all required dependencies
- [ ] Install and configure ERPNext as the core ERP backbone
- [ ] Create custom marketplace app (`tr_tradehub`) with DocTypes extending Frappe/ERPNext
- [ ] Implement Phase 1 MVP clusters: Identity, Seller Onboarding, Catalog, Search, Orders, Payments, Logistics, Reviews, Admin
- [ ] Build visualization-focused dashboards with charts, graphs, and real-time metrics
- [ ] Integrate premium Frappe apps (CRM, Helpdesk, Insights) as optional paid add-ons
- [ ] Implement multi-tenant architecture for vendor portals
- [ ] Create REST/GraphQL API gateway for external integrations
- [ ] Build Turkish market-specific features (E-Fatura, KVKK compliance, Turkish shipping integrations)

### Out of Scope:
- Mobile native iOS/Android app development (PWA only for MVP)
- AI/ML model training (will use external APIs for AI features in later phases)
- White-label multi-platform deployment (single instance for MVP)

### Payment Gateway Note:
- **iyzico**: Official Python SDK available (`pip install iyzipay`)
- **PayTR**: **No official Python SDK** - requires custom Direct API integration using `requests` library with HMAC authentication (see PayTR Direct API docs)
- **Stripe**: Official SDK available (`pip install stripe`) - for international payments

## Service Context

### Frappe Framework (Primary)

**Tech Stack:**
- Language: Python 3.10+
- Framework: Frappe Framework v15
- Frontend: Frappe UI (Vue.js based), custom dashboards
- Database: MariaDB 10.6.6+
- Cache: Redis 6+
- Package Manager: yarn 1.12+, bench pip

**Entry Point:** `frappe-bench/apps/tr_tradehub`

**How to Run:**
```bash
# Initialize bench
bench init frappe-bench --frappe-branch version-15
cd frappe-bench

# Create site
bench new-site tr-tradehub.local

# Install ERPNext
bench get-app erpnext --branch version-15
bench --site tr-tradehub.local install-app erpnext

# Create and install custom app
bench new-app tr_tradehub
bench --site tr-tradehub.local install-app tr_tradehub

# Start development server
bench start
```

**Port:** 8000 (web), 9000 (socketio)

### ERPNext Integration

**Tech Stack:**
- Core Modules: Item, Customer, Supplier, Sales Order, Purchase Order, Delivery Note, Sales Invoice, Payment Entry, Stock Ledger, Warehouse, Accounts

**Key DocTypes to Extend:**
| ERPNext DocType | Marketplace Extension | Purpose |
|-----------------|----------------------|---------|
| Item | Listing, SKU, Variant | Product catalog with marketplace fields |
| Customer | Buyer, Organization | Multi-tenant buyer accounts |
| Supplier | Seller, SellerProfile | Vendor management with scoring |
| Sales Order | MarketplaceOrder, SubOrder | Multi-seller order splitting |
| Quotation | RFQ, Quote | B2B negotiation workflow |
| Price List | TieredPrice, ContractPrice | B2B pricing tiers |
| Warehouse | FulfillmentCenter | Multi-location inventory |

**Integration Pattern:**
```python
# Marketplace Listing maps to ERPNext Item
class Listing(Document):
    def on_submit(self):
        # Sync to ERPNext Item
        item = frappe.get_doc({
            "doctype": "Item",
            "item_code": self.listing_code,
            "item_name": self.title,
            "item_group": self.category,
            "stock_uom": self.uom
        })
        item.insert()
```

## Files to Modify

| File | Service | What to Change |
|------|---------|---------------|
| `tr_tradehub/tr_tradehub/doctype/` | tr_tradehub | Create all marketplace DocTypes |
| `tr_tradehub/tr_tradehub/api/` | tr_tradehub | REST API endpoints for marketplace |
| `tr_tradehub/tr_tradehub/dashboard/` | tr_tradehub | Custom dashboard components |
| `tr_tradehub/tr_tradehub/hooks.py` | tr_tradehub | App hooks, fixtures, scheduled jobs |
| `tr_tradehub/tr_tradehub/modules.txt` | tr_tradehub | Module definitions |
| `tr_tradehub/setup.py` | tr_tradehub | Package configuration |
| `sites/tr-tradehub.local/site_config.json` | frappe | Site-specific configuration |

## Files to Reference

These files show patterns to follow:

| File | Pattern to Copy |
|------|----------------|
| `frappe_b2b2b.json` | Complete feature specification with 22 clusters and 262+ features |
| `erpnext/stock/doctype/item/item.py` | ERPNext Item DocType for product extension pattern |
| `erpnext/selling/doctype/sales_order/sales_order.py` | Order workflow and status management |
| `erpnext/buying/doctype/request_for_quotation/request_for_quotation.py` | RFQ workflow pattern |
| `frappe/desk/doctype/dashboard/dashboard.py` | Dashboard creation pattern |

## Patterns to Follow

### 1. DocType Inheritance Pattern

When extending ERPNext DocTypes, use the Customize Form approach or create linked child DocTypes:

```python
# tr_tradehub/doctype/listing/listing.py
from frappe.model.document import Document
from erpnext.stock.doctype.item.item import Item

class Listing(Document):
    """Marketplace listing extending ERPNext Item"""

    def before_insert(self):
        # Generate unique listing code
        self.listing_code = f"LST-{frappe.generate_hash(length=8)}"

    def on_submit(self):
        # Create/update linked ERPNext Item
        self.sync_to_erpnext_item()

    def sync_to_erpnext_item(self):
        item_data = {
            "doctype": "Item",
            "item_code": self.listing_code,
            "item_name": self.title,
            "item_group": self.get_erpnext_category(),
            "is_stock_item": 1,
            "stock_uom": self.uom or "Nos"
        }
        # Upsert pattern
        if frappe.db.exists("Item", self.listing_code):
            item = frappe.get_doc("Item", self.listing_code)
            item.update(item_data)
            item.save()
        else:
            item = frappe.get_doc(item_data)
            item.insert()
```

**Key Points:**
- Always link marketplace DocTypes to ERPNext equivalents
- Use hooks for bidirectional sync
- Maintain referential integrity

### 2. Multi-Tenant Isolation Pattern

```python
# tr_tradehub/utils/tenant.py
import frappe

def get_current_tenant():
    """Get tenant context from session or request"""
    return frappe.local.session.tenant_id or frappe.form_dict.get("tenant_id")

def apply_tenant_filter(doctype, conditions):
    """Apply tenant filter to queries"""
    tenant_id = get_current_tenant()
    if tenant_id:
        conditions["tenant_id"] = tenant_id
    return conditions

# In DocType controllers
class SellerProfile(Document):
    def before_insert(self):
        self.tenant_id = get_current_tenant()

    @staticmethod
    def get_list_query(user):
        tenant_id = get_current_tenant()
        return f"`tabSellerProfile`.`tenant_id` = '{tenant_id}'"
```

**Key Points:**
- Every tenant-scoped DocType must have `tenant_id` field
- Apply filters automatically via hooks
- Use Row Level Security patterns

### 3. Dashboard Visualization Pattern

```python
# tr_tradehub/dashboard/sales_dashboard.py
import frappe
from frappe.utils import cint, flt, getdate

@frappe.whitelist()
def get_sales_metrics(filters=None):
    """Get sales dashboard metrics"""
    return {
        "total_gmv": get_gmv(filters),
        "order_count": get_order_count(filters),
        "conversion_rate": get_conversion_rate(filters),
        "chart_data": get_sales_trend_chart(filters)
    }

def get_sales_trend_chart(filters):
    """Generate sales trend chart data"""
    data = frappe.db.sql("""
        SELECT DATE(creation) as date, SUM(grand_total) as total
        FROM `tabMarketplace Order`
        WHERE status != 'Cancelled'
        AND creation >= %(start_date)s
        GROUP BY DATE(creation)
        ORDER BY date
    """, filters, as_dict=True)

    return {
        "labels": [d.date.strftime("%Y-%m-%d") for d in data],
        "datasets": [{
            "name": "Sales",
            "values": [d.total for d in data]
        }]
    }
```

**Key Points:**
- Use `@frappe.whitelist()` for dashboard APIs
- Return chart-ready data structures
- Implement caching for heavy queries

### 4. API Gateway Pattern

```python
# tr_tradehub/api/v1/__init__.py
import frappe
from frappe import _

@frappe.whitelist(allow_guest=False)
def create_listing(**kwargs):
    """
    POST /api/method/tr_tradehub.api.v1.create_listing
    Create a new marketplace listing
    """
    # Validate required fields
    required = ["title", "category", "price", "quantity"]
    for field in required:
        if not kwargs.get(field):
            frappe.throw(_(f"{field} is required"))

    # Rate limiting
    check_rate_limit(frappe.session.user, "listing_create", limit=100)

    # Create listing
    listing = frappe.get_doc({
        "doctype": "Listing",
        **kwargs,
        "seller": get_current_seller()
    })
    listing.insert()

    return {
        "status": "success",
        "listing_id": listing.name,
        "listing_code": listing.listing_code
    }
```

**Key Points:**
- All APIs require authentication (`allow_guest=False`)
- Implement rate limiting
- Return consistent response structures

## Requirements

### Functional Requirements

1. **Multi-Tenant Vendor Portals (F-CORE-01)**
   - Description: Each seller gets an isolated ERPNext-based interface with their own dashboard, products, orders, and analytics
   - Acceptance: Seller A cannot access Seller B's data; each seller sees only their own dashboard

2. **RFQ/Quote System (F-B2B-01, rq_01-05)**
   - Description: Buyers can create Request for Quotation, invite suppliers, receive quotes, negotiate, and award orders
   - Acceptance: Complete RFQ lifecycle from creation to order conversion works; notifications sent at each stage

3. **Multi-Seller Cart & Order Splitting (oc_01)**
   - Description: Buyers can add products from multiple sellers to one cart; order automatically splits by seller
   - Acceptance: Single checkout creates separate sub-orders per seller with individual tracking

4. **Escrow Payment System (pe_02)**
   - Description: Funds held in escrow until delivery confirmation; automatic release after SLA or dispute resolution
   - Acceptance: Payment held until buyer confirms; disputes freeze funds; timeout triggers auto-release

5. **Turkish E-Invoice Integration (oc_03)**
   - Description: E-Fatura/E-Arsiv compliant invoice generation with GIB integration
   - Acceptance: Valid e-invoice generated for each order; VKN/TCKN validation works

6. **Seller Performance Scoring (so_06, rr_02)**
   - Description: Automatic seller KPI calculation (delivery time, return rate, complaints) with tier/badge system
   - Acceptance: Seller scores update daily; badges assigned automatically; low scores trigger restrictions

7. **C2C Auction System (c2c_01-04)**
   - Description: eBay-style bidding with proxy bids, anti-sniping extension, and best-offer negotiation
   - Acceptance: Auction timers work correctly; automatic bid increments; winner notification and payment flow

8. **AI Listing Enrichment (ai_01)**
   - Description: Automatic title/description generation, attribute extraction from images/text
   - Acceptance: One-click enhancement improves listing quality score; suggestions are relevant

### Edge Cases

1. **Concurrent Bidding** - Use database-level locking for auction bid placement to prevent race conditions
2. **Payment Failure After Order** - Implement idempotent payment retries with order hold status
3. **Seller Account Suspension Mid-Order** - Freeze new orders; allow existing order completion; notify buyers
4. **Cross-Tenant Data Leak** - Strict tenant_id filtering on all queries; security audit logs
5. **Currency Conversion at Checkout** - Lock exchange rate at cart creation; show rate warning if >1% change
6. **Partial Shipment Tracking** - Support multiple shipments per sub-order with individual tracking
7. **Escrow Timeout During Dispute** - Extend escrow hold automatically; notify both parties

## Implementation Notes

### DO
- Follow ERPNext naming conventions (`Item`, `Sales Order`, not `items`, `sales_orders`)
- Use `frappe.get_doc()` and `frappe.new_doc()` for all document operations
- Implement `@frappe.whitelist()` for all API endpoints
- Use `bench pip` for Python packages (not system pip)
- Leverage existing ERPNext workflows for orders, invoices, payments
- Use Frappe's built-in role permission system for RBAC
- Create fixtures for default data (categories, roles, workflows)
- Use background jobs (RQ) for heavy operations
- Implement proper error handling with `frappe.throw()` and `frappe.msgprint()`

### DON'T
- Don't create parallel systems when ERPNext modules exist (use Item, not custom Product)
- Don't bypass Frappe ORM with raw SQL for writes
- Don't store sensitive data in client-side code
- Don't use synchronous operations for bulk imports
- Don't hardcode tenant IDs or user references
- Don't skip validation hooks for data integrity
- Don't create new DocTypes when Custom Fields suffice

## Development Environment

### Start Services

```bash
# Navigate to bench directory
cd frappe-bench

# Start all services (web, socketio, redis, worker)
bench start

# Or start individual services
bench serve --port 8000
redis-server
bench worker --queue default
```

### Service URLs
- Frappe Desk: http://localhost:8000
- Socketio: http://localhost:9000
- API Base: http://localhost:8000/api/method/

### Configuration (site_config.json)

**Note**: Frappe Framework uses configuration files, NOT environment variables. All settings are managed through `site_config.json` (site-specific) and `common_site_config.json` (shared).

```json
{
  "db_host": "localhost",
  "db_name": "tr-tradehub.local",
  "db_password": "your_db_password",
  "encryption_key": "auto-generated-on-site-creation",
  "redis_cache": "redis://localhost:13000",
  "redis_queue": "redis://localhost:11000",
  "redis_socketio": "redis://localhost:12000"
}
```

**Location**: `frappe-bench/sites/tr-tradehub.local/site_config.json`

### Database Setup
```bash
# MariaDB configuration
mysql -u root -p
CREATE DATABASE `tr-tradehub.local`;
GRANT ALL PRIVILEGES ON `tr-tradehub.local`.* TO 'frappe'@'localhost';
```

## Success Criteria

The task is complete when:

1. [ ] Frappe bench environment initialized with Python 3.10+, Node.js 18+, MariaDB 10.6.6+
2. [ ] ERPNext v15 installed and configured as ERP backbone
3. [ ] Custom `tr_tradehub` app created with all Phase 1 DocTypes
4. [ ] Multi-tenant isolation working (seller data properly scoped)
5. [ ] Product listing creates linked ERPNext Item
6. [ ] Multi-seller cart checkout creates split sub-orders
7. [ ] RFQ/Quote workflow functional from creation to order
8. [ ] Escrow payment flow with hold/release logic
9. [ ] Dashboard displays real-time GMV, orders, conversion metrics
10. [ ] Turkish E-Invoice (E-Fatura) integration working
11. [ ] Seller scoring calculated and badges assigned
12. [ ] REST API authenticated and rate-limited
13. [ ] No console errors in browser
14. [ ] Existing Frappe/ERPNext tests still pass
15. [ ] All new functionality verified via browser testing

## QA Acceptance Criteria

**CRITICAL**: These criteria must be verified by the QA Agent before sign-off.

### Unit Tests
| Test | File | What to Verify |
|------|------|----------------|
| Listing Creation | `tr_tradehub/tests/test_listing.py` | Listing creates, validates, syncs to ERPNext Item |
| Tenant Isolation | `tr_tradehub/tests/test_tenant.py` | Queries filter by tenant_id correctly |
| Order Splitting | `tr_tradehub/tests/test_order.py` | Multi-seller cart splits into correct sub-orders |
| Escrow Flow | `tr_tradehub/tests/test_escrow.py` | Hold/release/dispute states transition correctly |
| RFQ Workflow | `tr_tradehub/tests/test_rfq.py` | RFQ -> Quote -> Award -> Order flow works |
| Price Tiers | `tr_tradehub/tests/test_pricing.py` | Quantity-based pricing calculates correctly |

### Integration Tests
| Test | Services | What to Verify |
|------|----------|----------------|
| Listing-Item Sync | tr_tradehub ↔ ERPNext | Listing submission creates/updates ERPNext Item |
| Order-Sales Order | tr_tradehub ↔ ERPNext | Marketplace Order creates ERPNext Sales Order |
| Payment-Entry | tr_tradehub ↔ ERPNext | Payment flows create ERPNext Payment Entry |
| Invoice-E-Fatura | tr_tradehub ↔ External | E-Invoice generated and validated |

### End-to-End Tests
| Flow | Steps | Expected Outcome |
|------|-------|------------------|
| Buyer Purchase | 1. Browse listings 2. Add to cart 3. Checkout 4. Pay | Order created, seller notified, payment in escrow |
| Seller Onboarding | 1. Register 2. Submit docs 3. Approval 4. Create listing | Seller active, listing visible on marketplace |
| B2B RFQ | 1. Create RFQ 2. Invite sellers 3. Receive quotes 4. Award | Quote accepted, order created, both parties notified |
| C2C Auction | 1. Create auction 2. Place bids 3. Auction ends 4. Winner pays | Highest bidder wins, payment processed, item ships |
| Dispute Resolution | 1. Open dispute 2. Submit evidence 3. Platform decides | Refund/release per decision, both notified |

### Browser Verification (if frontend)
| Page/Component | URL | Checks |
|----------------|-----|--------|
| Marketplace Home | `http://localhost:8000/marketplace` | Listings load, search works, filters apply |
| Seller Dashboard | `http://localhost:8000/app/seller-dashboard` | Charts render, metrics correct, real-time updates |
| Cart/Checkout | `http://localhost:8000/marketplace/cart` | Multi-seller grouping, totals correct, payment flow |
| RFQ Management | `http://localhost:8000/app/rfq` | Create/edit/submit RFQ, view quotes |
| Admin Panel | `http://localhost:8000/app/marketplace-admin` | All admin functions accessible by role |

### Database Verification (if applicable)
| Check | Query/Command | Expected |
|-------|---------------|----------|
| DocTypes Created | `bench --site tr-tradehub.local list-doctypes tr_tradehub` | All 20+ marketplace DocTypes listed |
| Fixtures Loaded | `SELECT COUNT(*) FROM tabCategory;` | Default categories populated |
| Tenant Data Isolated | `SELECT DISTINCT tenant_id FROM tabListing;` | Each listing has tenant_id |
| ERPNext Items Synced | `SELECT COUNT(*) FROM tabItem WHERE item_code LIKE 'LST-%';` | Count matches Listing count |

### QA Sign-off Requirements
- [ ] All unit tests pass (`bench --site tr-tradehub.local run-tests --app tr_tradehub`)
- [ ] All integration tests pass
- [ ] All E2E tests pass
- [ ] Browser verification complete - all pages functional
- [ ] Database state verified - all DocTypes and data correct
- [ ] No regressions in existing ERPNext functionality
- [ ] Code follows Frappe conventions and patterns
- [ ] No security vulnerabilities introduced (XSS, SQL injection, tenant leak)
- [ ] Performance acceptable (<2s page load, <500ms API response)
- [ ] Turkish localization working (UI, currency, date formats)

## Phase Implementation Roadmap

### Phase 1: MVP (Current Focus)
**Goal**: B2B catalog + multi-seller cart + basic payment + shipping + ratings + admin

**Clusters**:
- `identity_access` - User registration, login, 2FA, KVKK consent
- `seller_onboarding` - Seller application, storefront, commission contracts
- `listing_catalog` - Product listings, variants, bulk upload, media
- `search_discovery` - Full-text search (Elasticsearch recommended), facets, category navigation
- `order_checkout` - Multi-seller cart, order splitting, status pipeline
- `payments_escrow` - Payment methods, basic escrow, commission calculation
- `logistics_fulfillment` - Shipping rates, tracking, Turkish carrier integration
- `ratings_reviews` - Verified reviews, seller ratings, moderation
- `admin_governance` - Role-based admin, rule engine, case management

### Phase 2: B2B Depth
**Goal**: RFQ/quote + contract pricing + company accounts + TR e-document compliance

**Clusters**: `rfq_quotes`, `pricing_promotions`, `saaS_billing_tenant`

### Phase 3: B4B Distribution
**Goal**: Dealer portal + credit limits + approval workflows + field sales

**Clusters**: `b4b_distribution`

### Phase 4: C2C Market
**Goal**: Auctions + best-offer + local meetup + enhanced escrow

**Clusters**: `ebay_style_c2c`, `trust_safety_fraud`

### Phase 5: AI Suite
**Goal**: Listing enrichment + translation + RFQ matching + fraud detection

**Clusters**: `ai_suite`

## Custom DocTypes to Create (Phase 1)

| DocType | Purpose | Key Fields |
|---------|---------|------------|
| `Tenant` | Multi-tenant isolation | name, company_name, subscription_tier |
| `Seller Profile` | Seller account extension | user, tenant_id, verification_status, score |
| `Listing` | Product listing | title, seller, category, price, stock_qty, status |
| `Listing Variant` | Product variants | listing, attributes, sku, price, stock |
| `Category` | Product taxonomy | name, parent, attribute_set, commission_rate |
| `Attribute Set` | Category attributes | category, attributes (child table) |
| `Storefront` | Seller store page | seller, logo, banner, theme, seo_fields |
| `Marketplace Order` | Master order | buyer, grand_total, status, payment_status |
| `Sub Order` | Per-seller split order | marketplace_order, seller, total, shipment |
| `Escrow Account` | Payment holding | order, amount, status, release_date |
| `Review` | Product/seller review | listing, buyer, rating, text, verified |
| `Commission Plan` | Seller agreements | seller, category_rates, effective_date |
| `Shipping Rule` | Delivery pricing | zones, weight_rates, free_threshold |
| `Moderation Case` | Content review | content_type, content_id, reason, status |

## Frappe Ecosystem Integration Map

| Feature Area | Frappe App | Integration Type |
|--------------|-----------|------------------|
| Inventory | ERPNext Stock | Direct (Item, Warehouse, Stock Entry) |
| Orders | ERPNext Selling | Direct (Sales Order, Delivery Note) |
| Invoicing | ERPNext Accounts | Direct (Sales Invoice, Payment Entry) |
| Purchasing | ERPNext Buying | Direct (Supplier, Purchase Order, RFQ) |
| CRM | Frappe CRM | Add-on (Lead, Deal, Activity) |
| Support | Frappe Helpdesk | Add-on (Ticket, SLA, KB Article) |
| Analytics | Frappe Insights | Add-on (Query, Dashboard, Chart) |
| Pages | Frappe Builder | Add-on (Storefront pages) |
| Documents | Print Designer | Add-on (Invoice, Label templates) |
| HR | Frappe HRMS | Add-on (Field sales team management) |
| Financing | Lending | Add-on (B2B credit, BNPL) |

### Ecosystem App Installation Commands

```bash
# Core ERPNext (required)
bench get-app erpnext --branch version-15
bench --site tr-tradehub.local install-app erpnext

# Frappe CRM
bench get-app crm
bench --site tr-tradehub.local install-app crm

# Frappe Helpdesk (use --branch main for latest)
bench get-app helpdesk --branch main
bench --site tr-tradehub.local install-app helpdesk

# Frappe Insights (requires Node.js 18+, use --branch version-3)
bench get-app insights --branch version-3
bench --site tr-tradehub.local install-app insights

# Frappe Builder
bench get-app builder
bench --site tr-tradehub.local install-app builder

# Frappe HRMS
bench get-app hrms
bench --site tr-tradehub.local install-app hrms

# Lending (requires ERPNext)
bench get-app lending
bench --site tr-tradehub.local install-app lending

# Print Designer (⚠️ WARNING: May not be fully production-ready for v15)
bench get-app print_designer
bench --site tr-tradehub.local install-app print_designer

# GraphQL Support (Community App - required for GraphQL API gateway)
bench get-app https://github.com/leam-tech/frappe_graphql
bench --site tr-tradehub.local install-app frappe_graphql
```

### Compatibility Notes

| App | Branch | Node.js Requirement | Notes |
|-----|--------|---------------------|-------|
| ERPNext | version-15 | 18+ | Core ERP backbone |
| Insights | version-3 | 18+ (required) | Analytics dashboards |
| Helpdesk | main | 14.18.0+ | Support tickets |
| Print Designer | develop | - | ⚠️ May not be production-ready for v15 |
| frappe_graphql | latest | - | Community app, not official |

## Search & AI Infrastructure (Optional Enhancement)

### Elasticsearch for Full-Text Search

For production-grade product search, Elasticsearch is recommended:

```bash
# Install Python client
bench pip install elasticsearch

# Docker setup for Elasticsearch
docker run -d --name elasticsearch \
  -p 9200:9200 -p 9300:9300 \
  -e "discovery.type=single-node" \
  -e "xpack.security.enabled=false" \
  docker.elastic.co/elasticsearch/elasticsearch:8.x
```

```python
# tr_tradehub/search/elasticsearch_client.py
from elasticsearch import Elasticsearch

es = Elasticsearch(['http://localhost:9200'])

def index_listing(listing):
    """Index listing for full-text search"""
    es.index(index='listings', id=listing.name, document={
        'title': listing.title,
        'description': listing.description,
        'category': listing.category,
        'seller': listing.seller,
        'price': listing.price
    })

def search_listings(query, filters=None):
    """Search listings with filters"""
    return es.search(index='listings', query={
        'bool': {
            'must': {'multi_match': {'query': query, 'fields': ['title^2', 'description']}},
            'filter': filters or []
        }
    })
```

### AI Listing Enrichment (OpenAI)

For AI-powered listing enhancement:

```bash
bench pip install openai
```

```python
# tr_tradehub/ai/enrichment.py
from openai import OpenAI

client = OpenAI(api_key=frappe.conf.get('openai_api_key'))

@frappe.whitelist()
def enrich_listing(listing_name):
    """AI-enhance listing title and description"""
    listing = frappe.get_doc('Listing', listing_name)

    response = client.chat.completions.create(
        model="gpt-4",
        messages=[{
            "role": "user",
            "content": f"Improve this product title and description for SEO:\nTitle: {listing.title}\nDescription: {listing.description}"
        }]
    )

    return response.choices[0].message.content
```

**Configuration** (add to site_config.json):
```json
{
  "openai_api_key": "sk-your-api-key",
  "elasticsearch_url": "http://localhost:9200"
}
```
