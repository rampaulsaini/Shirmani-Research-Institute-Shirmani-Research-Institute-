# SRI VyaparOS — PostgreSQL baseline source audit

**Date:** 2026-12-31  
**Status:** READ-ONLY FINDINGS / REVIEW ONLY  
**Audited ref:** `review/sri-vyaparos-foundation-2026-12-31`  
**Baseline:** `server/sql/schema.sql`  
**Git blob SHA-1:** `7243c1a1eccd00b784ab8f046e1969624e37207b`

## Executive result

**The baseline is not executable as currently committed. Do not apply it to any database.** This is a source-level finding; no SQL was executed and no database was changed.

## Confirmed blockers

1. **Orphan SQL fragment at baseline line 431.** The `verification_reviews` table closes at line 430. Line 431 begins with an unmatched `),`, followed by `customer_consent`, payment-verification columns, and a closing `);`. There is no corresponding `CREATE TABLE paid_orders (` declaration in the baseline. The following two indexes reference `paid_orders`, which is also not created by this baseline. A PostgreSQL parser will reject the unmatched fragment before the baseline can complete.
2. **The payment-proof object is split across files.** The malformed tail appears to be a partial `paid_orders` definition, while `server/sql/migrations/003_private_income_proof.sql` contains a separate complete `CREATE TABLE IF NOT EXISTS paid_orders`. Do not guess how to splice or discard the fragment. Reconcile the intended canonical table definition, constraints, and indexes in a review-only repair proposal first.
3. **Repeated table declarations.** A read-only count found 50 `CREATE TABLE IF NOT EXISTS` statements but only 24 distinct table names. Thirteen names are each declared three times: `follows`, `comments`, `reactions`, `notifications`, `media_assets`, `ai_agents`, `ai_task_events`, `privacy_requests`, `verification_evidence`, `course_enrollments`, `work_orders`, `disputes`, and `verification_reviews`. `IF NOT EXISTS` does not reconcile differing definitions; later copies silently do nothing when an earlier table exists. These repeated blocks need definition-by-definition comparison before any cleanup.
4. **Migration 002 overlaps baseline-owned objects.** The baseline already declares `media_assets`, `ai_agents`, `ai_task_events`, `privacy_requests`, and `verification_evidence` (each repeated). Migration 002 uses `CREATE TABLE IF NOT EXISTS` for these names. On a clean install that runs the baseline first, those migration statements may silently skip rather than validate that the existing table has the expected columns and constraints. The migration's explicit `ALTER TABLE audit_events ... actor_id DROP NOT NULL` and agent seed insert are separate effects.
5. **Dependency ordering is only partially expressible until the baseline is repaired.** Migration 002 requires baseline objects such as `accounts` and `ai_tasks`; migration 003 requires `orders` and `accounts`; delivery/acceptance 004 requires `orders` and follows migration 003 by its own header. This does not establish that any migration was historically applied.

## Registry proposal review

The migration registry proposal correctly marks every entry `NOT_VERIFIED`, preserves the duplicate numeric `004` filenames under distinct IDs, and explicitly says the baseline is not safe to run. The proposal should be supplemented with this concrete parse blocker and duplicate-definition inventory before a baseline-repair design is accepted.

## Safe next gate

1. Produce a review-only baseline repair proposal; do not overwrite the current baseline or historical migrations yet.
2. Compare all repeated table definitions and the intended `paid_orders` definition across baseline and migration 003.
3. Validate the repaired candidate using PostgreSQL parser/clean-install tests in a disposable database only.
4. Test upgrade/replay and failure recovery separately.
5. Keep production/validation databases untouched until the exact target, operator history, backup/restore and explicit approval are established.

**Boundary:** no SQL execution, database read/write, migration rename/reorder, source-code change, merge, deployment, or customer-data access was performed for this audit.
