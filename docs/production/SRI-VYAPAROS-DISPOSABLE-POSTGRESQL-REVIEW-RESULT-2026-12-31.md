# SRI VyaparOS — disposable PostgreSQL review-gate result

**Date:** 2026-12-31  
**Result:** PASS for the bounded clean-install and replay checks only  
**Branch:** `review/sri-vyaparos-foundation-2026-12-31`  
**Tested commit:** `685b9b0fcc5a689f0edccf225a6aeb05df756e62`  
**Workflow run:** [53015481594](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/53015481594)

## 1. What actually ran

GitHub Actions created an ephemeral PostgreSQL 16 service container with test-only credentials and database `sri_vyaparos_test`. The workflow used the review-only candidate `server/sql/schema.review-candidate.sql`; it did not use the production baseline path.

The `disposable-postgres` job completed successfully. Each of these steps is recorded as completed/success:

1. Initialize disposable PostgreSQL service.
2. Install PostgreSQL client.
3. Apply review baseline with `ON_ERROR_STOP=1`.
4. Apply migration 002, migration 003, and delivery/acceptance migration 004 in the declared sequence.
5. Verify `accounts`, `orders`, `paid_orders`, and `ai_agents` exist.
6. Verify all four `orders` delivery/acceptance columns exist.
7. Replay the baseline and the same three migrations to exercise idempotency.

The disposable service was stopped at job completion.

## 2. What this PASS proves

For the exact candidate and migration files at the tested commit, PostgreSQL 16 accepted:
- clean installation of the candidate baseline;
- application of migrations 002, 003 and delivery/acceptance 004;
- required-object and required-column checks;
- replay of the same baseline/migration sequence without an error.

This is materially stronger than static source inspection or JavaScript unit tests.

## 3. What this PASS does not prove

It does not establish:
- correctness of the original `server/sql/schema.sql` deployment baseline;
- correctness or ordering of the separate `004_yatharth_genesis_account_registry.sql` migration;
- ordering of the separate `database/migrations/` lineage;
- upgrade from every historical deployed schema;
- interrupted-migration recovery, rollback semantics, backup/restore, or disaster recovery;
- migration checksum ledger or immutable applied-version tracking;
- tenant isolation, business membership/authorization, or accounting journal persistence;
- API-to-ledger integration, concurrency safety, period locking, or real customer workflows;
- which database target the Render `DATABASE_URL` references;
- production or commercial readiness.

The tested SQL candidate remains a review-only artifact. No production, shared validation, or customer database was touched.

## 4. Security workflow adjustment

The PostgreSQL review workflow declares a minimal `contents: read` token permission. The previously reported CodeQL workflow-permissions review thread was marked resolved. This is a workflow-scope hardening change; it is not a database-security certification.

## 5. Next gate

1. Add a migration-history manifest with immutable migration IDs, checksums and explicit dependencies, resolving the two separate migration-004 files and the second SQL root without guessing.
2. Add upgrade-from-supported-baseline and interrupted-run/recovery tests using disposable databases.
3. Test backup/restore and verify exact expected schema state.
4. Review business tenancy, actor authorization, accounting-period controls and transactional journal posting before designing persistence.
5. Keep the Render target unresolved until an authorized operator privately confirms which project/branch it points to.

**Current decision:** The narrow PostgreSQL clean-install/replay gate is PASS. The overall persistence gate remains BLOCKED, and commercial readiness remains NOT VERIFIED.

No SQL was applied to a shared database. No merge, production deployment, pricing change, customer outreach, or customer-data write occurred.
