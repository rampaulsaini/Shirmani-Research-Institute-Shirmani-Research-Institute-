# SRI VyaparOS — PostgreSQL disposable-gate results and candidate comparison

**Audit date:** 2027-01-01 (IST)  
**Test commit:** `ff7d510f2c2eaca06e062156de2f5f440c08648c`  
**Workflow:** `.github/workflows/vyaparos-postgres-review.yml`  
**Run:** [53017427697](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/53017427697)  
**Status:** Two disposable PostgreSQL 16 jobs passed. This is not production or deployment approval.

## 1. Observed CI result

Both jobs completed successfully:

1. `disposable-postgres` applied `server/sql/schema.review-candidate.sql`, then migrations 002, 003, and 004_delivery_acceptance_evidence; checked required relations and four order-delivery/acceptance columns; replayed the same baseline and migrations successfully.
2. `disposable-postgres-deduplicated-candidate` repeated the same checks using `server/sql/review-candidates/schema.review-candidate.sql`.

Both used a temporary PostgreSQL 16 service container inside GitHub Actions. The job steps explicitly report successful setup, database initialization, baseline application, migration application, object checks, replay, and container cleanup.

This proves these two specific SQL sequences execute and replay on clean disposable PostgreSQL 16 databases in this workflow. It does not prove the schema is applied to Neon/Render, that all repository migrations are covered, or that a deployed API is compatible.

## 2. Candidate comparison

Source baseline:
- `server/sql/schema.sql`
- Blob SHA: `7243c1a1eccd00b784ab8f046e1969624e37207b`

Candidate A:
- `server/sql/schema.review-candidate.sql`
- Blob SHA: `c83944e40adfbdb694b8d24a2b86bd9a875f8c1c`
- Removes the two malformed orphan payment-proof fragments.
- Retains repeated table declarations. The replay succeeds because declarations use `CREATE TABLE IF NOT EXISTS`.

Candidate B:
- `server/sql/review-candidates/schema.review-candidate.sql`
- Blob SHA: `37efe301603b824f38aaf1e99049d4e7c869fc5b`
- Retains one occurrence of each of 24 distinct table definitions.
- Source had 50 table declaration occurrences; 13 table names appeared three times each.
- A normalized block comparison found all three definitions for each repeated table were identical. No distinct table definition was lost by retaining one copy.
- Removes the malformed orphan payment fragments and repeated index declarations.

**Review preference:** Candidate B is the cleaner baseline candidate for further review because it avoids redundant table declarations while retaining all 24 distinct table definitions. It remains review-only and is not the deployment baseline.

## 3. Index follow-up

The original baseline had two indexes attached to the malformed payment-proof fragments:
- `paid_orders_order_idx`
- `paid_orders_verified_income_idx`

Migration 003 already declares `paid_orders_verified_idx`. The `order_id` column is also UNIQUE in the `paid_orders` table, which creates its own unique index; the extra order_id index may be redundant.

The composite `paid_orders_verified_income_idx` is not included in migration 003 or the tested candidate sequence. The API has verified/consented income aggregation and export queries, but no representative production data or query-plan benchmark was available. Do not add/drop performance indexes on production based on guesswork. If required, test with synthetic data and `EXPLAIN (ANALYZE, BUFFERS)` in a disposable database, then make a separate reviewed migration.

## 4. Exact test coverage boundary

The successful workflow applies only:
- baseline candidate A or B;
- `002_platform_hardening.sql`;
- `003_private_income_proof.sql`;
- `004_delivery_acceptance_evidence.sql`.

It does **not** test:
- `004_yatharth_genesis_account_registry.sql` (duplicate human-readable migration number);
- `005_yatharth_public_verification.sql`;
- `database/migrations/20261102_yatharth_mudra_verification.sql`;
- migration registry/checksum enforcement;
- upgrade from a real historical database snapshot;
- failure injection/recovery, backup/restore, or data-preserving upgrade;
- Render API connection to a known database target;
- VyaparOS accounting tables, journal persistence, tenant isolation, or API posting routes.

The duplicate `004` identifier and separate migration root remain unresolved. Do not treat this successful subset as a complete migration history.

## 5. Gate status and next safe action

**Disposable PostgreSQL clean-install + selected migration replay: PASS.**  
**Full migration inventory and deployment-state reconciliation: BLOCKED / NOT VERIFIED.**  
**VyaparOS accounting persistence and API integration: NOT IMPLEMENTED.**  
**Commercial readiness and settled SRI income: NOT VERIFIED.**

Next: prepare a uniquely identified, checksum-pinned migration manifest that explicitly resolves the duplicate 004 and the separate Yatharth migration root; then extend disposable CI to cover those migrations and failure/recovery/restore scenarios. Keep all work on the review branch.

No shared Neon database, Render database, production source, deployment, customer record, or payment record was changed or accessed for this test.
