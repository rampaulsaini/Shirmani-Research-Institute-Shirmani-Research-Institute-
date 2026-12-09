# Stage 21 — Canonical Schema Repair and Migration Safety Blueprint

**Status:** Design artifact only. No SQL, API, production database, or deployment changes are made by this document.

## Purpose

Define a safe, testable route to repair the PostgreSQL schema and migration system without losing existing data or silently changing public API meaning.

## Non-negotiable safety rules

1. Never run schema repair against the suspended/production Render database during this stage.
2. Never truncate, drop, or overwrite an existing identity, payment, customer, audit, or evidence record as an automatic repair.
3. Never treat `CREATE TABLE IF NOT EXISTS` or `ON CONFLICT DO NOTHING` as proof that an existing object or row matches the intended definition.
4. Do not merge, force-push, deploy, or promote a change from this branch automatically.
5. Keep the GitHub Pages source of truth and existing no-auto-deploy policy.
6. Any production migration requires a verified backup, restore rehearsal, explicit preflight, reviewed plan, and a separately authorized deployment window.

## Confirmed source-level blockers

- `server/sql/schema.sql` contains malformed/orphan SQL fragments around lines 284–289 and 431–450, including incomplete column fragments and indexes for `paid_orders` before that table is defined by migration 003.
- The baseline repeats multiple table definitions and index statements.
- Migrations 004 have two different files with the same numeric prefix; numeric sorting is therefore ambiguous.
- Migrations 004 (Genesis registry) and 005 (public verification) contain their own `BEGIN`/`COMMIT`, which conflicts with a runner that expects to own the transaction boundary.
- There is no verified migration ledger/runner in the inspected server package.
- The Genesis account number `YTH-0000000001` is inserted into both `yatharth_account_registry` and `yatharth_accounts`, but no FK or synchronization contract joins them.
- The public verifier reads `yatharth_accounts` and compares a fixed literal `GENESIS-2026-11-06-001`. This is a database reservation check, not cryptographic proof or wallet ownership proof.
- Existing tests inspected so far are primarily static/source-pattern checks; real PostgreSQL migration execution has not been demonstrated.

## Target migration architecture

### 1. Baseline repair

- First parse and inventory every statement in the current baseline: tables, columns, constraints, indexes, functions, triggers, views, extensions, seeds, and grants.
- Compare duplicate definitions structurally, not only by table name or whitespace.
- Rebuild a clean canonical baseline from the verified object inventory. Do not assume that retaining a particular line range is sufficient until every object has been reconciled.
- Keep `paid_orders` in its additive migration (003), not as dangling baseline indexes.
- Preserve all unique baseline objects and required seed data.
- Validate the result on a disposable PostgreSQL 18 database using `psql -v ON_ERROR_STOP=1`; record the server version and complete output.

### 2. Explicit migration manifest and ledger

Use stable string IDs and explicit dependencies; never derive execution order from numeric filename prefixes.

Proposed IDs:
- `002_platform_hardening`
- `003_private_income_proof`
- `004_delivery_acceptance_evidence`
- `004_yatharth_genesis_account_registry`
- `005_yatharth_public_verification` (temporary compatibility migration until reconciliation is complete)

The manifest must declare:
- stable migration ID;
- file path;
- SHA-256 checksum;
- ordered dependencies;
- transaction mode;
- minimum supported PostgreSQL major version;
- whether the migration is baseline-only, additive, or compatibility-only.

The ledger should record migration ID, checksum, applied timestamp, duration, runner version, and the baseline fingerprint. A checksum mismatch or missing dependency must stop execution before applying further migrations.

### 3. Transaction and concurrency rules

- The runner owns each migration transaction.
- Remove embedded transaction statements from migration files only after a disposable-DB test proves the runner's transaction and rollback behavior.
- Acquire a transaction-scoped advisory lock before checking the ledger and applying a migration.
- Insert the ledger row in the same transaction as the migration.
- A failed migration must roll back both schema changes and its ledger row.
- Do not automatically run destructive down-migrations.

### 4. Genesis identity reconciliation

Canonical source:
- `yatharth_account_registry` is the authoritative identity row.
- `yatharth_account_events` is the append-only lifecycle history.
- `yatharth_account_current_state` is the read model for current state.

Required safeguards:
- Before any migration, compare the Genesis row's account number, type, owner label, metadata, and event history with the expected record. If any field differs, halt and require manual reconciliation.
- Add a partial unique index allowing at most one `ACCOUNT_RESERVED` event per account number. First detect and report duplicates; never delete duplicates automatically.
- Public verification must read the canonical registry/read model, not an independently seeded shadow table.
- The existing `yatharth_accounts` table must remain untouched until a data comparison and API compatibility test pass. Then retire it through a separate, reviewed migration.
- Public API wording must say `reservation_recorded` or equivalent. Do not call a static database string a cryptographic proof; do not return a generic `verified: true` that could imply wallet ownership, token issuance, funds, or legal status.
- Wallet binding, key ownership, token issuance, and funds must remain separate future capabilities with their own evidence and authorization gates.

PostgreSQL supports partial unique indexes that enforce uniqueness only for rows matching a predicate; use this only after pre-existing duplicates are detected and reconciled. See the official [PostgreSQL partial-index documentation](https://www.postgresql.org/docs/current/indexes-partial.html).

### 5. Disposable PostgreSQL acceptance suite

Run in CI against a clean PostgreSQL 18 service, never against production:

1. Fresh database: baseline installs without syntax errors.
2. Object inventory: expected tables, columns, types, nullability, defaults, constraints, indexes, triggers, functions, and views exist.
3. Migration sequence: all manifest entries apply in declared dependency order.
4. Repeat run: runner reports already-applied migrations and makes no schema changes.
5. Checksum tamper: runner fails closed before executing the changed migration.
6. Missing dependency: runner fails before execution.
7. Forced SQL failure: schema and ledger changes roll back together.
8. Concurrency: two runners cannot apply the same migration twice.
9. Genesis conflict: mismatched pre-existing identity metadata halts without overwriting it.
10. Genesis event uniqueness: duplicate reservation event insert is rejected.
11. API contract: public verifier reports only database reservation state and never claims wallet, token, funds, or cryptographic verification.
12. Backup/restore: restore into a separate disposable database and compare schema/data fingerprints.

## Required schema fingerprint

Fingerprint the normalized definitions of:
- extensions;
- tables and ordered columns (type, nullability, defaults, identity/generated expressions);
- primary/foreign/unique/check constraints;
- indexes and predicates;
- functions and triggers;
- views;
- migration ledger rows and checksums.

Do not publish a trusted fingerprint until the repaired baseline has actually executed on the target PostgreSQL major version.

## Implementation order

1. Build the object inventory and SQL parser/preflight test.
2. Repair baseline in an isolated branch.
3. Add explicit manifest and migration runner.
4. Normalize migration transaction ownership.
5. Reconcile Genesis identity and public API contract.
6. Add disposable PostgreSQL integration tests to CI.
7. Verify repeatability, rollback, concurrency, checksum failure, and backup/restore.
8. Only then prepare a production change plan for separate review and explicit authorization.

## Current evidence status

| Area | Status |
|---|---|
| Source inspection | Complete for the files listed in the audit |
| Repair design | Documented |
| SQL implementation | Not started |
| Migration runner | Not implemented/verified |
| Disposable PostgreSQL execution | Not run |
| CI integration | Not implemented |
| Production database verification | Blocked; no production mutation permitted |

**This document is a plan, not evidence that the schema is repaired or production-ready.**
