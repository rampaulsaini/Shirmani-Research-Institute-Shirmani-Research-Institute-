# Database migration ownership audit

**Status:** inspection record only — no SQL migration has been executed or modified.
**Audited branch:** `main`
**Purpose:** establish a safe review baseline before introducing a migration runner or changing production database state.

## 1. Canonical schema

- Canonical baseline: `server/sql/schema.sql`.
- `server/schema.sql` is explicitly a compatibility notice and says not to deploy that reduced legacy schema.
- `server/README.md` instructs maintainers to apply `sql/schema.sql`.
- The deployment runbook also applies `server/sql/schema.sql` and requires restore testing against a disposable environment before production release.

## 2. Migration inventory on main

| File | Declared purpose / dependency |
|---|---|
| `002_platform_hardening.sql` | Adds media metadata, AI agent/task-event, privacy-request and verification-evidence structures; references baseline tables including `accounts` and `ai_tasks`. |
| `003_private_income_proof.sql` | Adds private payment-proof ledger; header says apply after baseline schema and migration 002; references `orders`. |
| `004_delivery_acceptance_evidence.sql` | Adds delivery and customer-acceptance evidence columns to `orders`; header says apply after migration 003. |
| `004_yatharth_genesis_account_registry.sql` | Adds append-only Yatharth account identity/event registry. It independently uses migration number 004. |
| `005_yatharth_public_verification.sql` | Adds a separate `yatharth_accounts` table and inserts the Genesis reservation marker. |

There is no `001_*.sql` file in the current `server/sql/migrations/` directory listing.

## 3. Verified risks and unresolved design questions

1. **Duplicate migration sequence number:** two distinct files are numbered 004. A future ordered runner cannot safely infer a unique sequence from the numeric prefix alone.
2. **No migration ledger or runner found:** repository code search did not find `schema_migrations` or `migration_ledger`; `server/package.json` has no migration script. This is a repository inspection result, not proof that no external/manual process has ever been used.
3. **Baseline overlap:** migration 002 uses `CREATE TABLE IF NOT EXISTS` for structures also present in the canonical baseline schema. This does not reconcile differences in columns, constraints, or indexes when a table already exists.
4. **Two Yatharth registries:** migration 004 creates `yatharth_account_registry` and `yatharth_account_events`; migration 005 creates `yatharth_accounts`. Their intended relationship and source-of-truth ownership are not documented by these migrations.
5. **Production state unknown:** no claim is made about which migrations, if any, have been applied to the Render PostgreSQL database. Do not infer database state from Git files or CI.

## 4. Safe next sequence

1. Obtain a schema-only backup and migration-history evidence from the actual database using a read-only, approved procedure; do not expose credentials or personal data.
2. Define one canonical migration owner and a unique, immutable migration ID for every migration. Preserve existing file history; do not silently renumber already-applied migrations.
3. Decide explicitly whether Yatharth's two registries are separate bounded domains or a duplicated source of truth. Document ownership before changing either table.
4. Build a migration manifest with immutable file checksums and dependency edges; add a ledger only after migration-history reconciliation.
5. Provision a disposable PostgreSQL database, restore the baseline, apply the proposed ordered migrations, and test a second run for idempotency / already-applied handling.
6. Test backup and restore. Only after all checks pass should a separately reviewed production change be considered.

## 5. Explicit safety boundary

- No production database connection or DDL was used for this audit.
- No migration file was edited, renamed, deleted, or executed.
- No Render deploy, PR merge, payment action, or secret change was performed.
- Repository CI success is not evidence of production schema state, live payments, or customer revenue.
