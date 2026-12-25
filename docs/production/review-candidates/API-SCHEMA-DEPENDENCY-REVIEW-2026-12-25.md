# API-to-Schema Dependency Review — 2026-12-25

Status: READ-ONLY REVIEW / NOT A MIGRATION APPROVAL

## Scope

Compared the current server entrypoint's SQL relation references with the main-branch base schema and the versioned SQL migrations. No database was changed and no SQL was executed.

Repository: `rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-`

## Source evidence

- `server/src/index.js` — inspected current main-branch source; Node PostgreSQL driver is imported as `pg`, and a `Pool` is created only when `DATABASE_URL` is present.
- `server/package.json` — scripts are `start`, `check`, and `test`; no migration command is declared.
- `server/sql/schema.sql` — baseline declarations include `accounts`, `profiles`, `posts`, `client_enquiries`, `self_interviews`, `marketplace_listings`, `ai_tasks`, `reports`, `audit_events`, `transactions`, `orders`, and other platform tables.
- `server/sql/migrations/003_private_income_proof.sql` — creates `paid_orders`.
- `server/sql/migrations/005_yatharth_public_verification.sql` — creates `yatharth_accounts`.

## Confirmed code-to-schema dependencies

| Relation | Runtime use | Source of table definition |
|---|---|---|
| `client_enquiries` | Public enquiry insert; readiness and count checks | Base schema |
| `paid_orders` | `/api/status` checks for the table and sums verified, consented INR proof rows | Migration 003 |
| `yatharth_accounts` | Yatharth public verification lookup by account ID | Migration 005 |
| `orders` | Marketplace order lifecycle and delivery/acceptance flow | Base schema, extended by migration 004 delivery evidence |
| `media_assets`, `ai_agents`, `ai_task_events`, `privacy_requests`, `verification_evidence` | Platform routes / platform services | Base schema; migration 002 repeats definitions and adds distinct hardening operations |

A regex-based relation scan also produced the token `process`; that is a false positive from JavaScript/process context, not a database relation.

## Operational implications

1. Applying only `server/sql/schema.sql` does not install every table referenced by the runtime. At minimum, the income status endpoint depends on migration 003 and the Yatharth verification route depends on migration 005.
2. The base schema's broken `paid_orders` fragments remain a blocker. The clean table definition belongs in migration 003; do not copy or reconcile fragments by guess.
3. Migration 004 delivery acceptance adds columns to `orders`; it is distinct from the Yatharth identity migrations.
4. `/api/init-db` checks whether `client_enquiries` exists and returns a message to apply versioned migrations. It is not a migration runner.
5. `/v1/platform/readiness` checks database connectivity and whether `client_enquiries` exists. It does not certify that all route dependencies or migrations are installed.
6. `/api/status` reports income unavailable if its database/table checks fail; a missing `paid_orders` table must not be interpreted as zero income.
7. The Neon project `sri-global-income-engine`, default branch `production` (`br-round-dust-bnredzq9`), was inspected read-only on 2026-12-25. The `neondb` database showed only the `public` schema and no user tables. This is a branch-state observation, not proof that Render's deployed `DATABASE_URL` points to this Neon project.

## Migration readiness

- No repository migration runner or `schema_migrations` ledger was identified in the inspected source and workflows.
- Node CI runs npm tests and a syntax check; it does not start PostgreSQL or apply SQL.
- The deployment runbook documents baseline application but not a complete, ordered migration ledger with rollback.
- Two separate files use the `004_` prefix; sequence must be explicit and not inferred solely from filenames.
- The current SQL is **HOLD** pending a disposable PostgreSQL execution test, a documented migration order, repeat-run/idempotency checks, and a rollback/restore procedure.

## Next safe validation steps

1. Resolve the canonical baseline and remove duplicate / orphaned fragments only in a review candidate.
2. Define a reviewed, explicit migration manifest with dependencies (including the separate Yatharth identity path).
3. Execute baseline and migrations on a disposable isolated PostgreSQL branch/database, not the production branch.
4. Verify required tables, columns, indexes, constraints, route readiness queries, and a second application attempt.
5. Record exact test environment, PostgreSQL version, SQL output, and cleanup evidence.

## Actions not taken

- No SQL was executed against Neon or Render.
- No branch, table, migration, credential, or production setting was changed.
- No deployment, merge, customer contact, offer, or payment action was performed.

Income status remains `NOT VERIFIED`. Missing or inaccessible evidence must not be represented as zero.
