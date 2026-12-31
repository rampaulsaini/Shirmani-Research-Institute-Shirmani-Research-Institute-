# SRI VyaparOS — minimal PostgreSQL baseline repair proposal

**Date:** 2026-12-31  
**Status:** PROPOSAL ONLY — NOT EXECUTABLE  
**Source baseline:** `server/sql/schema.sql`  
**Audited baseline Git blob:** `7243c1a1eccd00b784ab8f046e1969624e37207b`  
**Canonical payment-proof migration candidate:** `server/sql/migrations/003_private_income_proof.sql`  
**No SQL was executed. No SQL source was modified.**

## 1. Decision boundary

The current baseline must not be applied. It contains malformed orphan fragments after `verification_reviews` declarations. This document describes a candidate repair for review; it is not a patch and does not authorize a database change.

## 2. Direct source evidence

### Baseline

At lines 274–287, after a complete `CREATE TABLE verification_reviews ... );`, the file contains a second unmatched `),`, then payment columns, then an unterminated `screenshot_url` check expression. There is no enclosing `CREATE TABLE paid_orders (` in this block.

A similar malformed fragment appears after the later duplicate `verification_reviews` declaration around lines 421–448. It includes orphan payment columns and two indexes against `paid_orders`, but no enclosing table definition.

The baseline also repeats many table declarations. This proposal does not attempt to deduplicate those unrelated definitions.

### Versioned payment-proof migration

`server/sql/migrations/003_private_income_proof.sql` contains a complete `CREATE TABLE IF NOT EXISTS paid_orders` definition, including:
- primary key and order foreign key;
- amount and currency;
- unique payment and UPI references;
- private screenshot locator;
- consent and verification state;
- verifier and timestamp;
- a verified-state consistency constraint;
- a partial verified-record index.

Its header explicitly requires the baseline and migration 002 first.

### Runtime dependency

`server/src/index.js` has a payment-proof route that inserts into `paid_orders` and an owner-only export that reads payment-proof fields. This confirms that the application expects the table, but does not establish historical schema application or make the broken baseline valid.

## 3. Candidate minimal correction — subject to review

1. Preserve the original baseline and migration files as immutable historical evidence.
2. In a new review-only baseline candidate, remove the malformed orphan payment-column fragments after both duplicated `verification_reviews` blocks. Do not try to reconstruct a `paid_orders` table from those fragments.
3. Do not create `paid_orders` in the baseline candidate. Keep migration 003 as the only complete table definition found in the audited source.
4. Review the two baseline-only index declarations (`paid_orders_order_idx` and `paid_orders_verified_income_idx`). If they remain required, propose them as explicit additions to migration 003 in a separate reviewed change; do not leave them in the baseline where `paid_orders` does not exist yet.
5. Before accepting the candidate, compare every repeated baseline table definition for column, constraint, index, and foreign-key differences. This minimal repair does not resolve those duplicates.
6. Run parser, clean-install, upgrade, replay, failure-recovery, and restore tests against disposable PostgreSQL only. No production or shared validation database is a test fixture.

## 4. Open questions — do not guess

- Are the two baseline payment fragments historical accidental residue, or were they intended for a prior schema revision?
- Do any deployed environments contain a manually created `paid_orders` table that differs from migration 003?
- Are the two baseline-only indexes relied upon by real query workloads? No performance evidence was found in this source review.
- Does the actual Render `DATABASE_URL` target match either inspected Neon branch? It remains NOT VERIFIED.

## 5. Acceptance checklist

- [ ] Baseline candidate parses in PostgreSQL.
- [ ] All duplicate table declarations compared and differences documented.
- [ ] Migration 002 applies after baseline.
- [ ] Migration 003 applies after baseline and 002.
- [ ] Delivery/acceptance migration 004 applies after 003.
- [ ] Replay and checksum mismatch fail safely.
- [ ] Failure recovery and transaction boundaries tested.
- [ ] Backup and restore verified.
- [ ] Exact deployment database target and operator history reconciled.
- [ ] Separate owner approval obtained before any shared/production database action.

## 6. Current gate

**BLOCKED.** This proposal does not make the baseline executable, prove applied state, create accounting tables, connect the ledger engine to an API, or establish commercial readiness.

No SQL execution, database write, source SQL change, merge, deployment, publication, or customer communication occurred.
