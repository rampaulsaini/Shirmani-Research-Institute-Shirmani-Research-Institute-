# SRI VyaparOS — Phase A API and schema static audit

**Audit date:** 2027-01-01  
**Status:** REVIEW FINDINGS — NO SOURCE FIX APPLIED  
**Scope:** Static read-only review of the current review branch.  
**Safety:** No database writes, SQL execution, customer-data access, source-code changes, merge, or deployment.

## 1. Newly identified financial-reporting defect

**Finding ID:** VYO-API-001  
**Severity:** High for financial reporting correctness  
**File:** `server/src/index.js`  
**Audited Git blob SHA:** `7ccd5ce96695bfb7be12faa0e8606e4781a49bf2`  
**Route:** `GET /api/export-income`, lines 813–823

The route selects every verified and consented `paid_orders` row, without restricting or grouping by currency:

```sql
select ... from paid_orders
where verification_status='verified' and customer_consent=true
order by verified_at asc
```

It then adds every row's `amount_minor` into one `totalMinor` value and formats that sum as rupees, while the JSON report unconditionally says `currency: "INR"`.

This is invalid when verified records contain more than one currency. Minor units are not interchangeable across currencies; e.g. 100 USD minor units plus 100 INR minor units must not be reported as ₹2.00. The route can therefore overstate or misstate the INR total. The CSV also includes all currencies, which is not itself an aggregation error because each row retains its currency field.

### Existing test gap

`server/test/private-income-proof.test.js` (Git blob `ecbf81f09aca500ef77d4d0ee9df4dc880439efb`) checks that the route is owner-protected and only verified/consented proofs are included, but it does not test mixed-currency aggregation. The health test checks that the separate public `/api/status` query filters to INR; that does not protect the owner export route.

### Safe correction options for a separate reviewed source patch

Choose and document one policy before editing:

A. **Single-currency INR export:** add `currency='INR'` to the database filter, ensure the count/total/records all refer to the same INR subset, and decide whether CSV should also be INR-only.

B. **Multi-currency export:** group rows and totals by currency, return a currency-keyed summary with a separate exact minor-unit total for each currency, and never add amounts across currencies. Format each currency using an explicit currency exponent policy rather than assuming every currency has two decimal places.

Add executable tests with at least two different currencies and assert that no cross-currency sum is emitted. Also test empty records and large integer amounts. Do not infer exchange rates or convert currencies without a dated, sourced FX policy.

## 2. Baseline SQL defect reconfirmed

**File:** `server/sql/schema.sql`  
**Git blob SHA:** `7243c1a1eccd00b784ab8f046e1969624e37207b`

The baseline contains malformed fragments after two complete `verification_reviews` table definitions:

- Around lines 284–287: an unmatched `),`, orphan `payment_id` and `upi_ref` columns, and an incomplete `screenshot_url` check expression.
- Around lines 431–448: another unmatched `),`, orphan payment columns and verification fields, followed by indexes that reference `paid_orders` even though this fragment does not create that table.

These are direct source-level parse blockers. The complete payment-proof table definition exists separately in `server/sql/migrations/003_private_income_proof.sql` (Git blob `49fb271ad779c2925796f477e2cabe52133cb48b`).

No attempt was made to repair or execute the baseline.

## 3. Accounting engine integration boundary

The accounting engine in `server/src/accounting/ledger.js` remains a pure in-memory module according to the existing source/test import audit. It is not yet a persistent journal system. The public API currently has payment/order surfaces, but those are not a substitute for double-entry journal headers and lines.

No accounting schema or API route was added by this audit.

## 4. Gate and next actions

1. Review and approve the currency-reporting policy.
2. Prepare a source-only fix on the existing review branch with unit tests; do not merge or deploy.
3. Create a separate corrected baseline candidate, preserving the historical original and comparing all duplicate table declarations.
4. Run PostgreSQL parser and clean-install/upgrade/replay/restore tests only in a disposable local PostgreSQL environment. No PostgreSQL executable was available in the current audit runtime, so SQL parser execution remains NOT RUN.
5. Reconcile the exact Render database target and any operator-applied migration records before any shared database action.
6. Only after those gates, design persistent accounting tables and transactional API integration.

**Current status:** VYO-API-001 CONFIRMED BY STATIC SOURCE REVIEW; FIX NOT APPLIED. Baseline remains BLOCKED. Database migration state remains NOT VERIFIED. No customer income is established by this engineering finding.
