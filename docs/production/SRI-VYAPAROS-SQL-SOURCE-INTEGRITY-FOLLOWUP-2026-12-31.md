# SRI VyaparOS — SQL source integrity follow-up

**Date:** 2026-12-31  
**Branch:** `review/sri-vyaparos-foundation-2026-12-31`  
**Status:** REVIEW ONLY — no SQL executed

## Finding F-001 — baseline contains a syntactically broken orphan fragment

**Severity:** BLOCKER  
**File:** `server/sql/schema.sql`  
**Audited Git blob:** `7243c1a1eccd00b784ab8f046e1969624e37207b`  
**Observed source range:** lines 284–287

Immediately after the valid closing `);` for `verification_reviews`, the file contains:

- an unmatched `),`
- orphan column declarations `payment_id` and `upi_ref`
- a `screenshot_url` CHECK expression whose quoted regular expression is not closed
- no enclosing `CREATE TABLE` declaration or valid completion of the fragment

This is a source-level SQL syntax defect, not merely an unknown applied state. The baseline must be treated as non-executable until a separately reviewed correction is made and validated against a disposable PostgreSQL instance.

The same baseline also repeats the social-interaction DDL block after the broken fragment. Most repeated objects use `IF NOT EXISTS`, so duplication is a maintainability/inventory issue; it does not make the malformed fragment safe.

## Migration dependency review

The proposal's core platform dependency chain is supported by the inspected source:

1. `server/sql/schema.sql` defines `accounts`, `ai_tasks`, `audit_events`, and `orders`.
2. `002_platform_hardening.sql` references baseline objects `accounts`, `ai_tasks`, and `audit_events`; it does not independently establish those prerequisites.
3. `003_private_income_proof.sql` references `orders` and `accounts`; its header explicitly requires the baseline and migration 002.
4. `004_delivery_acceptance_evidence.sql` alters `orders`; its header explicitly places it after migration 003.

The two files named `004` are separate domain changes and must retain distinct immutable registry IDs. The Yatharth account-registry migration uses its own tables/sequence/functions and does not establish the accounting ledger. The Yatharth public-verification migration creates a separate `yatharth_accounts` table; source inspection shows no FK dependency on the account-registry table. The dated Mudra migration creates its own domain tables and enables `pgcrypto`.

## Gate decision

- Baseline syntax: **FAIL / BLOCKED by source inspection**.
- Migration execution history: **NOT VERIFIED**.
- Render service database target: **NOT VERIFIED**.
- Applied migration ledger: **NOT VERIFIED**.
- Clean-install / upgrade / replay / rollback / restore tests: **NOT RUN**.
- Accounting persistence or VyaparOS API wiring: **NOT IMPLEMENTED / NOT VERIFIED**.

## Required next safe work

1. Prepare a minimal repair proposal on this review branch only; do not overwrite historical baseline evidence.
2. Determine whether the orphan fragment was intended to be a missing `paid_orders` table or is accidental residue. Do not infer the intended schema from column names alone.
3. Test the proposed corrected baseline from an empty disposable PostgreSQL database.
4. Test baseline → 002 → 003 → delivery/acceptance 004, plus replay and failure recovery, on disposable databases.
5. Reconcile the exact Render database target privately and obtain operator records before classifying any historical migration as applied.

**No production database was queried or modified in this follow-up. No SQL was executed. No merge, deployment, publication, or customer communication occurred.**
