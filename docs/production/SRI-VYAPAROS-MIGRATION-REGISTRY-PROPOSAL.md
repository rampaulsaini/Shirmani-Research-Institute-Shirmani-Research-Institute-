# SRI VyaparOS — Migration Registry Proposal

**Date:** 2026-12-31  
**Status:** PROPOSAL ONLY — review branch documentation; not an applied migration ledger.  
**Change boundary:** No SQL was executed. No database, deployment, production schema, customer record, or existing migration filename was changed.

## 1. Purpose

Create a stable identity and checksum inventory for the SQL files before any schema repair or accounting persistence work. The registry must not infer that a file was applied merely because it exists in Git, and must not infer execution order from a numeric filename prefix alone.

The identifiers below are proposed registry keys. They are not evidence of deployment, and must not be inserted into any live database until the owner approves a separate implementation and the deployment history is reconciled.

## 2. Baseline identity (not a migration)

| Registry key | File | Repository blob SHA-1 | Current assessment |
|---|---|---|---|
| `sri.platform.baseline.schema-v1` | `server/sql/schema.sql` | `7243c1a1eccd00b784ab8f046e1969624e37207b` | **BLOCKED** — malformed/orphaned SQL fragments and duplicate table declarations; full PostgreSQL validation not complete |

The SHA shown is Git's blob object SHA-1, not a SHA-256 digest and not a deployment checksum. Preserve this exact blob identity as an audit reference. A future registry implementation should calculate and store a content SHA-256 separately.

## 3. Proposed immutable migration identities

| Proposed immutable ID | Existing file (do not rename) | Repository blob SHA-1 | Declared dependency / ordering evidence | Applied state |
|---|---|---|---|---|
| `sri.platform.hardening.v002` | `server/sql/migrations/002_platform_hardening.sql` | `2b0b1f3947d1b784527202c8c49ef4e7bf0703c4` | Requires a valid baseline: references baseline tables including `accounts`, `ai_tasks`, and `audit_events`. | **NOT VERIFIED** |
| `sri.income.private-proof.v003` | `server/sql/migrations/003_private_income_proof.sql` | `49fb271ad779c2925796f477e2cabe52133cb48b` | File comment explicitly requires baseline and migration 002; references `orders` and `accounts`. | **NOT VERIFIED** |
| `sri.delivery.acceptance-evidence.v004` | `server/sql/migrations/004_delivery_acceptance_evidence.sql` | `f0dd5a03050ca374d9ab8b8b20f591255a99b872` | File comment explicitly requires `003_private_income_proof.sql`; alters `orders`. | **NOT VERIFIED** |
| `sri.yatharth.genesis-account-registry.v004` | `server/sql/migrations/004_yatharth_genesis_account_registry.sql` | `2ca98f9ff7fe573d550f5ac8e95e93ba1606fa99` | Separate Yatharth registry domain. No dependency on the delivery-evidence migration is declared in the inspected file. | **NOT VERIFIED** |
| `sri.yatharth.public-verification.v005` | `server/sql/migrations/005_yatharth_public_verification.sql` | `29e2e4e517d36b80608e17ba5feb8cef63357e05` | Creates `yatharth_accounts`; no dependency on either `004` file is declared in the inspected SQL. | **NOT VERIFIED** |
| `sri.yatharth.mudra-honour-verification.v20261102` | `database/migrations/20261102_yatharth_mudra_verification.sql` | `30f27c6f565cc422b69d38aadf7b0604b40755e9` | Separate Yatharth honour-verification subsystem; declares `pgcrypto`, creates case/evidence/review/audit/certificate tables and triggers. No dependency on `server/sql` baseline is declared in the inspected file; access-policy review is explicitly required by its header. | **NOT VERIFIED** |

### Ordering rules supported by current evidence

1. A valid platform baseline must exist before migrations that reference its tables.
2. `sri.platform.hardening.v002` precedes `sri.income.private-proof.v003`.
3. `sri.income.private-proof.v003` precedes `sri.delivery.acceptance-evidence.v004`.
4. The two distinct `004` migrations are separate migration identities. Their shared numeric prefix does **not** establish an order between them.
5. The inspected `005` file has no declared dependency on either `004` file. Do not invent one.
6. `database/migrations/20261102_yatharth_mudra_verification.sql` is a second migration stream outside `server/sql/migrations`; no cross-stream dependency is declared. Do not assume it was deployed by the same runner or to the same database.
7. These are source-level dependency observations, not proof of historical execution order.

## 4. Applied-state ledger — deliberately unresolved

No authoritative migration-history table was identified in the inspected Neon branches. The production branch inspection returned no user tables/views; the isolated validation branch contained 29 public tables but no identified migration ledger. Neither observation identifies which SQL files were executed.

| Environment / target | Baseline state | Migration states | Evidence status |
|---|---|---|---|
| Neon project `green-fog-86335253`, production branch `br-round-dust-bnredzq9` | No user tables/views returned by read-only catalog inspection | All six identified migration states unknown | **NOT VERIFIED** |
| Neon project `green-fog-86335253`, validation branch `br-sweet-water-bnqo1p40` | 29 public tables observed; exact baseline not identified | All six identified migration states unknown | **NOT VERIFIED** |
| Render-hosted database target(s) | Exact database target and schema state not established | Unknown | **ACCESS / DEPLOYMENT EVIDENCE REQUIRED** |
| Local, backup, or other provider environments | Not exhaustively inspected | Unknown | **NOT VERIFIED** |

An additional SQL entry point exists at `database/migrations/20261102_yatharth_mudra_verification.sql`, separate from `server/sql/migrations`; its target environment and runner are also unknown. `server/schema.sql` is only a compatibility notice pointing to `server/sql/schema.sql`, not a second deployable baseline. Never translate an unknown applied state into “not applied”. Reconcile each environment from deployment logs, operator records, backup/restore history, and read-only database catalog evidence. Do not retrieve, print, or commit credentials.

## 5. Required registry record contract (future implementation only)

A future migration runner/ledger should record at least:

- `migration_id`: immutable unique text ID from the registry.
- `source_path`: original repository path at the time of review.
- `content_sha256`: SHA-256 of exact SQL bytes.
- `repository_blob_sha1`: Git blob identity for traceability.
- `depends_on`: explicit immutable migration IDs.
- `applied_at`, `applied_by`, `runner_version`, and execution result.
- `environment_id`: non-secret stable identifier for the target environment.
- `execution_id`: unique attempt ID, with failed attempts retained separately from successful application records.

Required safeguards: reject an already-applied ID whose content hash changes; reject missing dependencies; serialize concurrent migration runners; run each migration with a documented transaction policy; never mark a migration applied before successful commit; retain append-only audit history. A failed attempt must not be recorded as successfully applied.

Do not implement this table or runner as part of this proposal. First establish actual deployment history and validate the repaired SQL on a disposable PostgreSQL database.

## 6. Gates before accounting DDL

1. Reconcile applied history for every reachable environment without writing to it.
2. Repair the malformed baseline in a separate review-only change while preserving the original blob and a line-by-line repair map.
3. Parse and execute the complete repaired baseline and every migration on a disposable PostgreSQL instance.
4. Test clean install, each known upgrade path, replay/idempotency, failure recovery, backup/restore, and rollback/forward strategy.
5. Resolve the canonical business and membership/role model, including tenant isolation at the database boundary.
6. Only then draft separate VyaparOS accounting DDL for business-scoped accounts, journal headers/lines, atomic balanced posting, idempotency, immutable reversals, periods, and tenant-scoped reports.
7. Obtain explicit owner approval before any production migration, merge, deployment, or customer-data operation.

## 7. Current readiness decision

- In-memory accounting engine: **TECHNICAL PROTOTYPE / NODE-CI TESTED**.
- API integration and durable accounting persistence: **NOT IMPLEMENTED / NOT VERIFIED**.
- Existing PostgreSQL baseline: **BLOCKED / NOT FULLY PARSE-VALIDATED**.
- Migration application history: **NOT VERIFIED**.
- Business tenancy and database-enforced accounting isolation: **NOT DESIGNED TO ACCEPTANCE**.
- Commercial readiness, statutory/GST compliance, customer demand, sales, and settled income: **NOT VERIFIED**.

**No migration was run, no SQL was changed, no database was written, and no customer was contacted.**
