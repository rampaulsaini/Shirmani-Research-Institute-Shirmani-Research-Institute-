# Migration execution and PostgreSQL test-environment audit

Date: 2026-12-01
Status: read-only repository audit. No migration was applied and no database was contacted.

## Repository inventory

The default-branch migration directory contains these five files:

- `002_platform_hardening.sql`
- `003_private_income_proof.sql`
- `004_delivery_acceptance_evidence.sql`
- `004_yatharth_genesis_account_registry.sql`
- `005_yatharth_public_verification.sql`

The duplicate `004_` prefix is confirmed. It is a naming/order hazard for any future lexicographic migration runner, but this audit found no such runner and does not establish the order in which any file has been applied to a deployed database.

## Declared manual application sequence and dependencies

- `server/sql/schema.sql` documents a manual baseline command: `psql "$DATABASE_URL" -f server/sql/schema.sql`.
- Migration 002 says it is deployment-gated and should be applied to managed PostgreSQL after review; it references baseline tables such as `accounts` and `ai_tasks`.
- Migration 003 explicitly says to apply after the baseline schema and migration 002; it adds the private payment-proof ledger and references `orders` and `accounts`.
- `004_delivery_acceptance_evidence.sql` explicitly says to apply after migration 003 and alters `orders`.
- `004_yatharth_genesis_account_registry.sql` is a separate transactional identity-registry migration with its own review-gated manual command. Its SQL does not declare a dependency on the delivery migration.
- Migration 005 creates a separate Yatharth public-verification table and includes a transaction, but does not declare a formal migration-ledger dependency.

The deployment runbook currently documents the baseline schema command only. The README does not provide a complete numbered migration sequence, migration ledger, or status command. No deployed migration state was queried, so applied-state remains unknown.

## Automated test environment

The workflow `.github/workflows/shirmani-social-api-node-ci.yml`:

1. runs on pull requests and pushes affecting `server/**`;
2. sets up Node.js 22;
3. installs dependencies with `npm install --no-package-lock --ignore-scripts --no-audit --no-fund`;
4. runs `npm test`;
5. runs `npm run check`.

The workflow defines no PostgreSQL service container, test database, schema-application step, migration step, or database integration-test command.

`server/package.json` exposes only `start`, `check`, and `test`. The test command is Node's built-in test runner over `test/*.test.js`; the package has `pg` as a runtime dependency but no declared test database harness or migration tool.

The inspected tests include:
- source-text assertions for routes, SQL fragments, and fail-closed payment behavior;
- regular-expression/schema-contract assertions;
- pure contact-email validation tests.

For example, the health and public-platform contract tests read `src/index.js` and `schema.sql` as text. The enquiry-validation test calls a pure validation helper. These are useful repository contract checks, but they do not connect to PostgreSQL or prove durable writes, transaction rollback, owner isolation, migration idempotency against an actual server, or privacy-request lifecycle behavior.

## Evidence classification

| Area | Evidence level | What is not established |
|---|---|---|
| Migration file inventory | Repository source inspected | Deployed application history |
| Declared dependencies | SQL comments and deployment runbook inspected | Applied migration order |
| Migration runner | No runner/ledger found in inspected scripts and repository search | Whether an external operator applied SQL manually |
| Node CI | Workflow definition inspected | PostgreSQL integration coverage |
| Existing tests | Test source inspected | Live DB persistence/security behavior |


## Supabase Preview check boundary

The Supabase Preview check on the audit pull request reported **skipped** with the message that this Git branch is not associated with a Supabase Branch. The repository root inventory inspected for this audit contains no `supabase/` directory or `config.toml`. This does not establish whether a separate Supabase project exists, nor does it establish that Supabase migrations are being used for this API. The skipped check is not a database preview, migration execution, or database test result.

## Safe next engineering step

Before implementing a migration runner or renaming either `004_` file:

1. obtain an authorized, read-only inventory of the deployed database's schema and migration history;
2. confirm whether migrations are manually applied or managed outside this repository;
3. build a disposable PostgreSQL CI test target, isolated from all production credentials and customer data;
4. add integration tests for the baseline and each migration in the verified dependency order;
5. only then propose a canonical immutable migration ledger and runner, with dry-run/status support and checksums.

Do not rename or reorder a migration that may already have been applied. Do not connect CI to production. Do not infer successful migration application from Node CI success.

## Current decision

**No production migration change is authorized by this audit.** Keep the existing manual, review-gated process until deployed state and a disposable integration environment are verified.