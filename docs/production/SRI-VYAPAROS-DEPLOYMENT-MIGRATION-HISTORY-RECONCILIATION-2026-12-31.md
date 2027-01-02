# SRI VyaparOS — deployment and migration-history reconciliation

**Audit date:** 2026-12-31  
**Scope:** Read-only evidence review for the VyaparOS Phase A persistence gate.  
**Safety:** No SQL writes, migrations, deploys, environment-variable changes, customer-data reads, merges, or production changes were performed.

## Executive finding

The actual migration-application history is **NOT VERIFIED**. Repository files describe how an operator should apply the baseline and migrations, but the accessible CI/deployment records do not prove that any particular migration was applied to the database used by the running API.

Do not infer applied state from a SQL file existing in Git, a successful Node CI run, a configured `DATABASE_URL` key, or a successful application deploy.

## 1. Repository migration inventory

The default-branch SQL inventory includes:

| File | Git blob SHA | Notes |
|---|---|---|
| `server/sql/schema.sql` | `7243c1a1eccd00b784ab8f046e1969624e37207b` | Canonical baseline named by deployment runbook |
| `server/sql/migrations/002_platform_hardening.sql` | `2b0b1f3947d1b784527202c8c49ef4e7bf0703c4` | Migration 002 |
| `server/sql/migrations/003_private_income_proof.sql` | `49fb271ad779c2925796f477e2cabe52133cb48b` | Explicitly follows baseline + 002 |
| `server/sql/migrations/004_delivery_acceptance_evidence.sql` | `f0dd5a03050ca374d9ab8b8b20f591255a99b872` | Explicitly follows 003 |
| `server/sql/migrations/004_yatharth_genesis_account_registry.sql` | `2ca98f9ff7fe573d550f5ac8e95e93ba1606fa99` | Also labelled 004; creates a numbering collision |
| `server/sql/migrations/005_yatharth_public_verification.sql` | `29e2e4e517d36b80608e17ba5feb8cef63357e05` | Migration 005 |
| `database/migrations/20261102_yatharth_mudra_verification.sql` | `30f27c6f565cc422b69d38aadf7b0604b40755e9` | Separate migration root; ordering relative to server SQL set is not defined here |
| `server/schema.sql` | `45d3d2dc031d319f6105bf2422331d26fddfcb78` | Compatibility notice points to canonical `server/sql/schema.sql`; do not apply as a separate baseline |

The server SQL migration directory has multiple commits in Git history (including 2026-11-06 and 2026-11-09). Git history proves files were committed, not that they were executed against a database.

The repository's deployment runbook documents a manual `psql "$DATABASE_URL" -f server/sql/schema.sql` baseline command. The deployment checklist separately says to apply migrations in order and record deployed state. No checked-in migration-history table or authoritative applied-version record was found in the database inspection below. Repository code search found the manual instructions and SQL files, but no confirmed automated migration-runner invocation.

**Ordering defect:** two different files are named migration 004. A safe registry must give each migration a unique immutable identifier independent of the human-readable sequence number, include checksums and dependencies, and explicitly reconcile the separate `database/migrations/` root.

## 2. Render API service evidence

Read-only Render service inspection:

- Service: `shirmani-social-api-node`
- Service ID: `srv-dbm397k9v7es738ohepg`
- Branch: `main`
- `autoDeploy=no` (left unchanged)
- Environment-variable names include `DATABASE_URL`; secret values and its target were not accessed.
- No Render-managed PostgreSQL instances were listed in the workspace.

Deployment history shows:

- Last successful/live API deployment in the returned history: commit `f61d5ea06f8bf69a6d96d0743f9cd045aff56d32`, deployment `dep-dbopv24s728c73afvlr0`, started 2026-11-09 10:25:12 UTC and finished 10:28:22 UTC.
- The later commit containing the migration inventory changes, `52ac093a8a22d771e23a643c0688af7cefd12d06`, was committed 2026-11-09 16:39:51 UTC — after that live deployment.
- Subsequent deploy attempts in the returned history failed. The 2026-11-21 attempt `dep-dc0gbve1egvs73frpvb0` ended `build_failed`; the associated Render event identifies `pipeline_minutes_exhausted`.
- Render recorded auto-deploy being disabled on 2026-11-13.

This does **not** prove no operator manually applied SQL. It does mean the successful Render deploy record cannot be used as proof that the later migration files were applied.

## 3. Neon branch evidence

Read-only inspection of Neon project `green-fog-86335253`, database `neondb`:

### Primary branch `production`

- Branch ID: `br-round-dust-bnredzq9`
- PostgreSQL 18; branch state `ready`.
- Query of non-system schemas for base tables returned **0 rows** on 2026-12-31.
- Therefore this branch did not show an installed application schema at audit time.

### Validation branch `br-sweet-water-bnqo1p40`

- PostgreSQL 18.
- Query returned 28 public base tables.
- The inspected table inventory did not include a migration-history table, VyaparOS business/accounting-period tables, journal headers, journal lines, or an accounting ledger.
- Prior targeted read-only inspection found generic marketplace/payment/order/audit structures, not double-entry accounting journals.

The Render `DATABASE_URL` target was not revealed or resolved, so this audit cannot assert that Render points to either Neon branch. Do not copy, print, or share the secret to resolve this. An authorized operator can privately compare only the host/project/branch identity against the Neon dashboard without disclosing credentials.

## 4. What this establishes — and what it does not

Established:
- Migration files and their Git blob hashes are known.
- Two separate SQL migration roots exist.
- There is a duplicate 004 identifier.
- The documented baseline application method is manual.
- The accessible Render deployment history does not prove application of the later migration set.
- The Neon primary branch currently has no application base tables.
- The validation branch has no visible migration ledger or VyaparOS journal schema.

Not established:
- Which database target the Render secret currently selects.
- Whether an operator ran SQL manually against another database.
- Which exact migration versions, if any, were applied historically to the API's actual target.
- Whether backups exist or can be restored.

## 5. Gate decision and next safe sequence

**Persistence gate: BLOCKED — applied migration state NOT VERIFIED.**

Before creating VyaparOS tables or changing any schema:

1. Obtain operator/deployment records for any manual SQL application.
2. Privately identify the exact database target referenced by the Render secret; do not reveal the secret.
3. Reconcile the actual target's schema and migration ledger read-only.
4. Create a unique migration manifest with immutable IDs, checksums, dependencies, and explicit ordering across both SQL roots.
5. Repair the baseline only on a review branch.
6. Test clean install, upgrade, replay/idempotency, backup and restore against a disposable PostgreSQL database.
7. Only after passing those gates, design business tenancy, membership/authorization, accounting periods, journal headers/lines, and atomic posting persistence.

No migration or schema change is authorized by this audit. Production deployment, database mutation, merge, and customer-data access remain out of scope.
