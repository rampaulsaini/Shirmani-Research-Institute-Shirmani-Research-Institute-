# SRI VyaparOS — Read-only PostgreSQL baseline and migration audit

Date: 2026-12-31
Scope: review branch only; read-only inspection of the current SQL baseline and migration files.
Repository: `rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-`
Branch: `review/sri-vyaparos-foundation-2026-12-31`

## Executive result

**Persistence gate: BLOCKED. Do not apply any migration or write to a live database.**

The current `server/sql/schema.sql` is structurally malformed in the inspected branch. A lightweight text-level structural scan found:
- 593 lines and 27,219 characters.
- 50 `CREATE TABLE` statements.
- 13 table names declared more than once.
- Parenthesis count is unbalanced (2 more closing than opening parentheses).
- Orphaned SQL fragments at lines 284–286 and 431–433, including standalone `),` and column definitions with no visible owning `CREATE TABLE`.

This is strong evidence that the baseline cannot be treated as a safe canonical bootstrap. A PostgreSQL parser was **not** run in this audit; the report does not claim a server-confirmed parser error.

## Exact baseline evidence

| File | Blob SHA | Observation |
|---|---|---|
| `server/sql/schema.sql` | `7243c1a1eccd00b784ab8f046e1969624e37207b` | malformed fragments, duplicate table declarations |
| `server/sql/migrations/002_platform_hardening.sql` | `2b0b1f3947d1b784527202c8c49ef4e7bf0703c4` | expects baseline tables including `accounts` and `ai_tasks`; no migration registry |
| `server/sql/migrations/003_private_income_proof.sql` | `49fb271ad779c2925796f477e2cabe52133cb48b` | expects `orders` and `accounts`; creates `paid_orders` |
| `server/sql/migrations/004_delivery_acceptance_evidence.sql` | `f0dd5a03050ca374d9ab8b8b20f591255a99b872` | alters `orders`; uses number 004 |
| `server/sql/migrations/004_yatharth_genesis_account_registry.sql` | `2ca98f9ff7fe573d550f5ac8e95e93ba1606fa99` | independent Yatharth identity registry; also uses number 004 |
| `server/sql/migrations/005_yatharth_public_verification.sql` | `29e2e4e517d36b80608e17ba5feb8cef63357e05` | creates separate `yatharth_accounts` registry |

### Duplicate declarations in the baseline

The following table names appear in more than one `CREATE TABLE` statement in `schema.sql`:
`follows`, `comments`, `reactions`, `notifications`, `media_assets`, `ai_agents`, `ai_task_events`, `privacy_requests`, `verification_evidence`, `course_enrollments`, `work_orders`, `disputes`, `verification_reviews`.

Some declarations use `IF NOT EXISTS`, which may conceal schema drift rather than reconcile it. Re-running a baseline is not a safe repair strategy.

### Migration-order concerns

1. Two unrelated migrations share prefix `004`. Filename sorting alone is not a sufficient, explicit dependency model.
2. Migration 003 documents that it must follow baseline + 002; delivery migration 004 documents that it follows 003. The Yatharth 004 is a separate subsystem and has no explicit ordering contract relative to the delivery migration.
3. The inspected directory contains no clear migration runner/registry that records exact applied migration identities and checksums. Actual applied state must be read from each target environment's migration metadata, if present; absence must not be inferred from a failed lookup.
4. Migrations 002, 003 and delivery 004 are not wrapped in explicit transactions in their current files. Before execution, transaction behavior and any PostgreSQL statements that cannot run in a transaction must be reviewed.
5. Migration 003 and the malformed baseline both define payment-proof-related structures. These must be reconciled into one canonical owner, not applied twice.
6. Migration 004 Yatharth and migration 005 introduce separate identity registries. Their purpose and ownership should be documented; they must not be mistaken for business/customer or accounting ledgers.

## Accounting architecture implications

No VyaparOS accounting persistence schema should be drafted against this baseline yet. Before it can safely be designed, the platform needs a canonical business/tenant model with membership and roles, plus business-scoped accounts and journals. The persistence design must enforce:
- composite tenant/business foreign keys so a journal cannot reference another business's account;
- unique business-scoped journal IDs, numbers and idempotency keys;
- balanced debit/credit validation inside a single database transaction;
- posted-journal immutability and append-only reversal records;
- atomic numbering and concurrency-safe posting;
- explicit accounting periods and tenant-scoped reports;
- migration history/checksum tracking, rollback/forward-repair policy, backups and restore tests.

The in-memory ledger currently selected for the VyaparOS prototype remains a domain-validation component only. It is not a database transaction or durable ledger.

## Safe remediation sequence

1. Freeze current SQL files as evidence; do not overwrite them or run them against a live environment.
2. Inventory all schema and migration consumers and identify each environment's exact database identity and applied migration history through read-only queries. Never expose credentials or connection strings.
3. Build a canonical baseline in a separate review-only migration stream, with explicit ordered migration IDs and checksums. Do not renumber or rewrite historical migrations in place.
4. Resolve the malformed baseline and duplicated objects in a clean disposable PostgreSQL database. Run a real PostgreSQL parser/clean-install test and then an upgrade-path test from each supported known starting state.
5. Verify tenant isolation, constraints, transactional rollback, concurrent posting, idempotency, reversal immutability, backup/restore and report totals with synthetic data.
6. Obtain explicit owner approval before any live database write, migration application, deployment, merge or customer-data operation.

## Actions and non-actions in this audit

- Read-only GitHub inspection only.
- No SQL source files changed.
- No migration applied.
- No database connection or live database write made.
- No customer data read or created.
- No merge, deployment, pricing, publication or customer contact.
- PostgreSQL parser validation remains **NOT YET RUN**.
