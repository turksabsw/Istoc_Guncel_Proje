# Gotchas & Pitfalls

Things to watch out for in this codebase.

## [2026-01-08 12:40]
ERPNext is downloaded but NOT installed on the site. First subtask must run 'bench --site marketplace.local install-app erpnext' BEFORE creating tr_tradehub app.

_Context: Phase 1 Foundation - subtask-1-1 must complete before subtask-1-2_

## [2026-01-08 12:40]
Use 'bench pip' not system pip for package installation. Frappe v15 requires Python 3.10+ which is enforced.

_Context: Package management in Frappe Framework_

## [2026-01-08 12:40]
PayTR payment gateway has NO official Python SDK - requires custom implementation using requests with HMAC authentication. iyzico and Stripe have official SDKs.

_Context: Phase 7 Payment Gateway Integration_

## [2026-01-08 12:40]
All marketplace DocTypes must have tenant_id field and apply tenant filtering via get_list_query hook for multi-tenant isolation.

_Context: Multi-tenant security architecture_
