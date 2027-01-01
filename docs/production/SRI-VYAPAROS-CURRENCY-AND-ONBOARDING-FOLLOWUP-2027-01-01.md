# SRI VyaparOS — Currency and onboarding validation follow-up

**Date:** 2027-01-01  
**Base revision originally reviewed:** `2537f0f4a1259ce32b19021e7a44cab0878f059e`  
**Branch:** `review/sri-vyaparos-foundation-2026-12-31`  
**Scope:** Read-only source/test review plus a status reconciliation against the current review-branch source. No database, deployment, or customer data changed.

## Findings and status reconciliation

### VYO-CUR-002 — Three-letter currency regex was not ISO 4217 validation

The earlier review correctly identified that a three-letter regex alone accepts unknown values such as `XYZ`.

**Current branch status: SOURCE-LEVEL CORRECTION PRESENT; FULL ISO 4217 COVERAGE NOT CERTIFIED.**

The current branch now has `server/src/accounting/currency-code.js`, which:
- normalizes string codes to uppercase;
- requires exactly three letters;
- checks membership in Node's `Intl.supportedValuesOf("currency")` runtime currency registry.

`server/src/accounting/currency-report.js` and the accounting domain engine use this validator. The currency-report tests include rejection of `XYZ`, and also cover invalid amount formats, negative amounts, unsafe JS numbers, and exact large integer aggregation.

**Remaining limitation:** the source itself documents that the runtime ICU/CLDR registry is not guaranteed to provide complete ISO 4217 coverage. Before commercial release, choose and pin a maintained, versioned currency-code dataset or another explicitly governed source of truth, and align API/domain/database validation to it. Do not infer FX rates or convert currencies without a dated, sourced policy.

### VYO-ONB-001 — Business creation does not establish its OWNER membership

**STATUS: NOT IMPLEMENTED / RELEASE BLOCKER.**

The reviewed migration `010_vyaparos_accounting_core.sql` creates `businesses` and `business_members`, but does not provide an atomic business-creation routine or trigger that inserts the creator as the active initial `OWNER`. The journal-posting guard requires an active authorized member. Disposable SQL tests that manually insert a membership row do not prove the real onboarding path.

Required before release:
1. Implement business creation and initial OWNER membership in one database transaction.
2. Enforce exactly one initial owner and prevent unauthorized owner substitution or role escalation.
3. Prove rollback if membership creation fails.
4. Test concurrent business creation and owner membership attempts.

### VYO-API-002 — Domain validation and SQL review are not customer-facing accounting integration

**STATUS: NOT IMPLEMENTED / RELEASE BLOCKER.**

The selected `server/src/accounting/ledger.js` is a pure in-memory domain module. The SQL candidate provides review objects, but no persistent customer-facing accounting API currently calls the domain module through a transactional service.

Required before release:
1. Add authenticated accounting endpoints backed by one transactional persistence service.
2. Derive business scope from the authenticated user's active membership; never trust a client-supplied business ID alone.
3. Enforce tenant isolation at the database boundary (RLS or an equivalently reviewed mechanism).
4. Make journal header, lines, idempotency record and audit event commit atomically.
5. Test concurrent duplicate posting, rollback, cross-tenant reads/writes, immutable posted entries and exact reversals.

## Verification and release boundary

- The previous checkpoint recorded 90/90 Node tests and disposable PostgreSQL review gates; those results cover only the exact tested workflows and code revision.
- The current currency helper is stronger than the earlier regex-only implementation, but full ISO 4217 coverage is not certified.
- OWNER bootstrap and persistent customer-facing accounting API remain unimplemented.
- No accounting migration is approved for a shared database.
- No merge, production deployment, database mutation, pricing, publication, customer outreach, or payment action was performed.

**Classification:** Currency validation — SOURCE-LEVEL IMPROVEMENT PRESENT; FULL STANDARD COVERAGE NOT VERIFIED. OWNER bootstrap — NOT IMPLEMENTED. Persistent accounting API and tenant isolation — NOT IMPLEMENTED. Commercial readiness and settled income — NOT VERIFIED.
