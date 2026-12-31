# SRI VyaparOS — payment-proof schema cross-check

**Date:** 2026-12-31  
**Scope:** Read-only source cross-check of the malformed payment-proof fragment in `server/sql/schema.sql`.  
**No SQL executed.**

## New corroborating evidence

The orphan fragment in `server/sql/schema.sql` (lines 284–287) contains `payment_id`, `upi_ref`, and `screenshot_url`, but no enclosing `CREATE TABLE`.

Separate source references establish that the application expects a `paid_orders` table:

- `server/src/index.js` selects `payment_id`, `upi_ref`, `screenshot_url`, consent and verification fields from `paid_orders` for the owner-only verified-income export.
- `server/sql/migrations/003_private_income_proof.sql` defines `CREATE TABLE IF NOT EXISTS paid_orders`, with `order_id`, amount/currency, payment identifiers, private screenshot locator, customer consent and verification trail.
- `server/test/private-income-proof.test.js` asserts required fields in migration 003.
- `server/test/income-first-sale-gate.test.js` asserts the versioned payment-proof migration contract.

This strongly suggests the broken baseline fragment is related to the same payment-proof domain, but does **not** prove the exact intended baseline DDL or that the fragment should be converted into a copy of migration 003. The versioned migration is the only complete table definition established by the inspected source. Preserve it as evidence; do not create a competing baseline table from inference.

## Updated decision

- The baseline remains syntactically blocked.
- The intended role of the orphan fragment is better contextualized but still not approved for reconstruction.
- The versioned migration 003 is the complete source definition for `paid_orders` found in this cross-check.
- No change to SQL source, database state, deployment or customer data was made.

## Next safe step

Prepare a minimal review-only baseline correction proposal that removes or safely resolves only the malformed orphan fragment while preserving the versioned migration as the canonical `paid_orders` definition. Before any schema test or eventual migration, inspect the full baseline for additional syntax/semantic defects and validate the proposal against a disposable PostgreSQL instance.
