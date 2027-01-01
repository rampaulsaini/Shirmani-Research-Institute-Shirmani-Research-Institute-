# SRI VyaparOS — Currency and onboarding validation follow-up

**Date:** 2027-01-01  
**Base revision reviewed:** `2537f0f4a1259ce32b19021e7a44cab0878f059e`  
**Branch:** `review/sri-vyaparos-foundation-2026-12-31`  
**Scope:** Read-only source/test review; this note records findings only. No source logic, database, deployment, or customer data changed.

## Findings

### VYO-CUR-002 — Three-letter currency regex is not ISO 4217 validation

The following source files accept any three uppercase letters rather than checking membership in a maintained ISO 4217 currency-code set:

- `server/src/accounting/currency-report.js` — blob `f88cdb23439c5ed2bc9517df6b6575ae8cdfb4df`
- `server/src/accounting/ledger.js` — `postJournal`, `buildTrialBalance`, and related report currency guards
- `server/src/vyaparos-ledger.js` — constructor and journal currency validation
- `server/sql/migrations/010_vyaparos_accounting_core.sql` — `base_currency`, account, journal header and journal-line checks use `^[A-Z]{3}$`

Example: `XYZ` matches the current regex and is accepted by the validation layer, although the regex itself does not establish that it is a recognized ISO 4217 code. The existing unit test rejects `RUPEES` (six letters) but does not test an unknown three-letter code such as `XYZ`.

**Impact:** A typo or unsupported code can enter a ledger/report and be presented as if it were a valid currency. This is a financial-data integrity defect, not proof of an incorrect current customer balance.

**Required correction before release:** Choose one maintained, versioned ISO 4217 source of truth; validate all API/domain inputs against it; enforce the same set at the database boundary (for example, a reference table plus foreign keys); and add tests for known valid codes, unknown three-letter codes, case normalization, and code-list updates. Do not silently convert currencies or infer FX rates.

### VYO-ONB-001 — Business creation does not establish its OWNER membership

Migration `010_vyaparos_accounting_core.sql` creates `businesses` and `business_members`, but the reviewed migration has no business-insert trigger or stored creation routine that inserts the creator as an active `OWNER`. The schema's journal-posting guard later requires an active authorized member.

**Impact:** A business can be created without the membership record needed to authorize its owner. The current disposable SQL tests that explicitly insert membership do not prove the end-to-end business-creation path.

**Required correction before release:** Implement business creation and OWNER membership in one transaction; enforce exactly one initial owner; test rollback if membership creation fails; test prevention of unauthorized owner substitution and membership escalation.

### VYO-API-002 — Domain validation and SQL review are not customer-facing accounting integration

The pure domain ledger module validates journal structures in memory. The SQL candidate provides persistence objects and triggers, but the review checkpoint still classifies durable journal/API integration and per-request tenant authorization as not implemented.

**Required correction before release:** Implement authenticated endpoints that call a single transactional persistence service; enforce business membership/role checks on every operation; add tenant isolation/RLS or an equivalently reviewed database boundary; test concurrent idempotency, rollback, and cross-tenant access attempts.

## Verification and release boundary

- Latest observed PR head at the time of this note: `2537f0f4a1259ce32b19021e7a44cab0878f059e`.
- The 21 workflow runs attached to that head were completed with conclusion `success`. These are CI results for their configured scopes, not a certification of the product.
- No ISO-code adversarial test for `XYZ` was present in the reviewed currency-report test file.
- No source fix is included in this note.
- PR remains review-only; do not apply either competing accounting migration to a shared database.
- No merge, production deployment, database mutation, pricing, publication, customer outreach, or payment action was performed.

**Classification:** Currency-code strictness — NOT VERIFIED / GAP CONFIRMED BY STATIC REVIEW. OWNER bootstrap — NOT IMPLEMENTED IN MIGRATION 010. Persistent customer-facing accounting API — NOT IMPLEMENTED. Commercial readiness and settled income — NOT VERIFIED.
