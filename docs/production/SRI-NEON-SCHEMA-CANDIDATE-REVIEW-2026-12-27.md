# SRI Neon Schema Candidate Review — 2026-12-27

**Status:** INTERNAL REVIEW ONLY — NOT APPROVED FOR PRODUCTION  
**Selected production target:** Neon `green-fog-86335253` / `production`  
**Production database changes:** NONE  
**PostgreSQL execution test:** NOT RUN  
**Deployment or merge:** NO

## 1. Candidate artifact

A review-only candidate was added at `server/sql/schema.review-candidate.sql`.

It is derived from lines 1–283 of the existing `server/sql/schema.sql` on `main`. The original source file was not changed. The candidate retains the first complete set of 24 table declarations and ends after the complete `verification_reviews` table definition.

Static comparison found that the three repeated social/platform table groups in the source (lines 143–283, 290–430, and 452–592) are byte-for-byte identical after trimming surrounding whitespace. Each group is 6,690 characters. The candidate therefore retains one copy rather than deleting or redesigning any distinct table definition.

Static checks on the candidate:
- 283 source lines retained (plus review-only header).
- 24 `CREATE TABLE IF NOT EXISTS` declarations.
- 24 unique table names; no duplicate table declarations.
- Candidate ends with a complete `);` statement.
- No PostgreSQL parser or disposable PostgreSQL instance was available in this session; SQL syntax is NOT VERIFIED.

## 2. Additional migration-order defect

The migration directory contains two different files with the same numeric prefix `004`:
- `004_delivery_acceptance_evidence.sql`
- `004_yatharth_genesis_account_registry.sql`

Their operations are separate and neither file should be silently discarded. However, a migration runner that sorts only by numeric prefix cannot establish a unique order for both. The migration sequence needs an explicit reviewed ordering or a safe renumbering plan before automated application.

The other inspected files are:
- `002_platform_hardening.sql` — depends on baseline tables such as `accounts` and `ai_tasks`; repeats several baseline tables with `IF NOT EXISTS`.
- `003_private_income_proof.sql` — creates `paid_orders` and expects baseline plus 002.
- `005_yatharth_public_verification.sql` — creates a separate Yatharth account registry table.

Do not assume all numbered files form a verified, linear migration history until the repository's migration contract is reconciled.

## 3. Runtime and migration application boundary

The API source inspected at `server/src/index.js` constructs a PostgreSQL pool from `DATABASE_URL` and runs readiness queries. Its startup/readiness path does not apply `schema.sql` or execute migration files.

The `/api/init-db` route only checks whether `client_enquiries` exists and returns a message directing operators to apply versioned migrations; it does not create the table.

The server README instructs a human operator to apply `sql/schema.sql`, but the migration runner and exact approved sequence were not found in the inspected server source or matching workflow files. This is not proof that no external/manual deployment process exists.

## 4. Required next validation

1. Review this candidate against the complete intended table contract and application queries.
2. Resolve the duplicate `004` migration prefix without dropping either migration's function.
3. Establish a single explicit migration manifest and runner, or document a controlled manual sequence.
4. Run baseline plus every migration against a disposable PostgreSQL 18 database, including a second idempotency pass where supported.
5. Run server tests and verify the enquiry schema and core API contract against that disposable database.
6. Keep the selected Neon production branch untouched until the above tests pass and the owner explicitly approves a production change.

## 5. Release decision

**NOT READY for production.** This candidate is a source-cleanup proposal only. It is not a successful PostgreSQL parse, migration, API connection, deployment, customer delivery, payment, or income verification.
