# SQL Migration Order Review — 2026-12-25

Status: REVIEW NOTE ONLY — NOT AN EXECUTION PLAN OR PRODUCTION APPROVAL.

## Evidence reviewed

- `server/sql/schema.sql` current main blob: `7243c1a1eccd00b784ab8f046e1969624e37207b`.
- Historical baseline copied unchanged into this review branch from commit `6a84c506f93fb2aad17ecc2e59077193b12b0249`; historical blob SHA `d43708af7ad707acd6dbf5b418c0b46b3368431a`.
- `002_platform_hardening.sql`: `2b0b1f3947d1b784527202c8c49ef4e7bf0703c4`.
- `003_private_income_proof.sql`: `49fb271ad779c2925796f477e2cabe52133cb48b`.
- `004_delivery_acceptance_evidence.sql`: `f0dd5a03050ca374d9ab8b8b20f591255a99b872`.
- `004_yatharth_genesis_account_registry.sql`: `2ca98f9ff7fe573d550f5ac8e95e93ba1606fa99`.
- `005_yatharth_public_verification.sql`: `29e2e4e517d36b80608e17ba5feb8cef63357e05`.
- Deployment runbook: `docs/public-platform/deployment-runbook.md`, SHA `b66e0e23af1c5e520fb1ace9d56b87302dd8b623`.

## Dependency findings

1. Baseline first: the historical 284-line baseline declares 24 distinct tables, including `accounts`, `ai_tasks`, `audit_events`, and `orders`. It does not declare `paid_orders`.
2. Migration 002: its five `CREATE TABLE IF NOT EXISTS` targets (`media_assets`, `ai_agents`, `ai_task_events`, `privacy_requests`, `verification_evidence`) already exist in the historical baseline with matching definitions. Migration 002 still contributes distinct indexes, four idempotent `ai_agents` seed rows, comments, and the nullable `audit_events.actor_id` alteration. The IF NOT EXISTS clauses do not reconcile schema drift on a database where a table already exists with a different definition.
3. Migration 003: creates `paid_orders`, references baseline `orders` and `accounts`, and explicitly says to apply after baseline and migration 002. It requires explicit customer consent and a recorded verification method before verified status.
4. Migration 004 delivery evidence: adds paired private delivery/acceptance evidence fields and constraints to `orders`. Its own header explicitly says apply after migration 003. It does not itself reference `paid_orders`; preserve the documented order unless a maintainer formally revises it.
5. Migration 004 Yatharth registry: creates a separate append-only identity registry, events, sequence, functions, triggers, and view, then reserves `YTH-0000000001`. No SQL dependency on the SRI order/payment tables was found. This is identity registration, not payment or proof of funds.
6. Migration 005 public verification: creates a separate `yatharth_accounts` table and inserts the same Genesis identifier. It has no foreign key to the registry created by the other 004 file. Treat it as a separate identity projection and reconcile consistency before running; do not infer financial meaning.

## Provisional sequencing (not approved for execution)

- Core SRI data path: historical baseline candidate → 002 → 003 → 004_delivery_acceptance_evidence.
- Yatharth identity path: 004_yatharth_genesis_account_registry as a separately reviewed migration; then consider 005 only after checking whether the two Genesis records and their proof semantics are intended to stay synchronized.
- Do not sort solely by numeric filename prefix: two different files share prefix 004.
- Do not combine, rename, renumber, or execute migrations based on this note.

## Blocking gaps

- No migration ledger/runner or complete migration-order section was found in the inspected runbook and fetched server package metadata; this is NOT proof none exists elsewhere.
- Runbook currently documents only baseline application, not the complete sequence or recovery/rollback procedure.
- No PostgreSQL parser, disposable database execution, backup-restore test, or migration replay was performed in this review.
- Existing database schema state is unknown; IF NOT EXISTS cannot prove that its tables match these definitions.
- The two Yatharth Genesis representations need an explicit owner decision on source of truth and consistency checks.

## Required next validation

1. Locate and inspect every migration invocation in repository workflows, deployment configuration, and server startup code.
2. Establish a disposable PostgreSQL instance and record its exact version.
3. Apply baseline and each migration in the proposed sequence to a clean disposable database; capture failures and catalog state.
4. Separately test re-application/idempotency only where the SQL is designed for it.
5. Compare the disposable result with any accessible existing database catalog before proposing a production plan.
6. Keep all production database writes, deployment, merge, and customer-facing actions blocked pending explicit approval.

No production database was queried or changed for this note. No migrations were executed. Income remains NOT VERIFIED.
