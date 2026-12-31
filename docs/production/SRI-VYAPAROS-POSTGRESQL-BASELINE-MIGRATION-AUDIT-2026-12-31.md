# SRI VyaparOS — Read-only PostgreSQL baseline and migration audit

Date: 2026-12-31  
Scope: review branch \`review/sri-vyaparos-foundation-2026-12-31\`  
Audited PR: #4076 (draft; open; unmerged)  
Audit mode: read-only repository inspection plus a read-only Neon catalog inspection. No application SQL, migration, schema write, deployment, merge, or customer-data access was performed.

## Executive result

**Persistence gate: BLOCKED.** The current PostgreSQL baseline cannot safely be used as the foundation for VyaparOS accounting persistence until the malformed SQL fragments and migration ordering are repaired and the deployed database state is independently established.

The pure in-memory ledger work is separate from this database gate. A successful Node test run does not validate PostgreSQL DDL or prove that a database schema is installed.

## Evidence

### 1. Canonical schema file

- Canonical file referenced by \`server/README.md\`: \`server/sql/schema.sql\`.
- Audited content SHA (repository blob): \`7243c1a1eccd00b784ab8f046e1969624e37207b\`.
- File contains 593 lines.

Confirmed structural defects:
- Lines 284–287 contain an orphaned \`),\` and incomplete \`paid_orders\` column fragment. The \`screenshot_url\` regex string is unterminated.
- Lines 431–444 contain another orphaned \`),\` and incomplete \`paid_orders\` column fragment.
- \`disputes\` and \`verification_reviews\` definitions are repeated in the file.
- No canonical \`businesses\` or business-membership table was found in this baseline.
- No accounting journal, journal-line, chart-of-accounts, or accounting-period tables were found.

These are source-level findings. No PostgreSQL parser or live execution of this file was performed; do not treat this audit as a PostgreSQL runtime error log.

### 2. Migration inventory

| File | Blob SHA | Declared dependency / concern |
|---|---|---|
| \`002_platform_hardening.sql\` | \`2b0b1f3947d1b784527202c8c49ef4e7bf0703c4\` | References baseline tables such as \`accounts\`, \`ai_tasks\`, and \`audit_events\`; must follow a valid baseline. |
| \`003_private_income_proof.sql\` | \`49fb271ad779c2925796f477e2cabe52133cb48b\` | Explicitly says apply after \`schema.sql\` and migration 002; depends on \`orders\` and \`accounts\`. |
| \`004_delivery_acceptance_evidence.sql\` | \`f0dd5a03050ca374d9ab8b8b20f591255a99b872\` | Depends on \`orders\`; adds delivery and acceptance evidence. |
| \`004_yatharth_genesis_account_registry.sql\` | \`2ca98f9ff7fe573d550f5ac8e95e93ba1606fa99\` | Shares numeric prefix 004 with the delivery migration. Separate domain, but creates an ambiguous sequence for any migration tracker that keys only on the numeric prefix. |
| \`005_yatharth_public_verification.sql\` | \`29e2e4e517d36b80608e17ba5feb8cef63357e05\` | Creates a separate Yatharth verification registry; no explicit dependency on accounting. |

### 3. Migration execution and CI evidence

- \`server/package.json\` exposes only \`start\`, \`check\`, and \`test\`; no database migration or SQL-validation script is declared.
- \`server/README.md\` describes manual schema setup and explicitly states that provider-backed and other production capabilities are not thereby live.
- \`server/schema.sql\` is a compatibility notice directing tooling to \`server/sql/schema.sql\`; it is not a second usable baseline.
- The inspected Node CI workflow installs Node dependencies, runs \`npm test\`, and runs \`npm run check\`. It does not parse or apply PostgreSQL SQL.
- The service health route's database probe is \`select 1\`; that alone does not establish that the required schema or migrations are present.
- A follow-up Node CI run for PR head \`6e349d488e343b2a648c76010150c3e2a6025604\` completed successfully: [run 52989691106](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/52989691106), 77 tests passed, 0 failed; Node syntax check passed. This does not validate SQL.

### 4. Read-only Neon production-branch check

A read-only catalog inspection was performed on the known Neon project and its \`production\` branch on 2026-12-31:

- Project ID: \`green-fog-86335253\`.
- Branch: \`production\`; branch ID: \`br-round-dust-bnredzq9\`.
- PostgreSQL version: 18.
- Branch state: \`ready\`; it is the primary/default branch.
- Branch protection: \`false\` (not protected).
- Database inspected: \`neondb\`.
- Branch description exposed the \`public\` schema but no application table tree.
- The read-only database table/view listing returned an empty array: **no user tables or views were returned**.

Interpretation:
- The inspected Neon branch currently exposes no application tables through the catalog listing. This is consistent with the application schema/migrations not having been installed there, but does not establish the state of any other database, provider, branch or environment.
- No migration ledger/table was visible in the returned user-table listing. Exact applied migration history therefore remains **NOT VERIFIED**.
- No SQL migration was run and no database data was changed.
- Because this is the primary/default branch and it is not protected, do not use it for experimental schema validation. Any future parser/integration test must use a disposable test database or isolated temporary branch after review.

### 5. Business tenancy gap

The baseline contains an \`accounts\` user table but no canonical business entity or membership/role table. An account/user identity is not a business tenant. VyaparOS must not store accounting records against an assumed single global account or rely on UI-only business filters.

### 6. Duplicate ledger implementation note

The review branch currently contains both \`server/src/accounting/ledger.js\` and \`server/src/vyaparos-ledger.js\`, with separate unit-test files. Both are in-memory prototypes. Before building a persistence adapter, choose and document one canonical domain contract or explicitly define their separate responsibilities; do not build two competing posting paths.

## Required repair sequence — review only

1. Preserve a copy/hash of the current canonical schema and identify every environment that may have received it.
2. Reconstruct one valid baseline: remove or properly relocate orphaned fragments; define each table once; keep private payment proof in a versioned migration rather than partial fragments in the baseline.
3. Establish one canonical migration ledger with unique immutable migration IDs, checksums, ordered dependencies, and explicit applied-state records. Resolve both \`004_*\` files by assigning distinct unique IDs without rewriting already-applied history.
4. Validate the repaired baseline and every migration using a PostgreSQL parser against a disposable test database; then test clean install, upgrade from each known prior version, rerun/idempotency behavior, and rollback/restore strategy.
5. Verify each deployed environment's migration state read-only before proposing any production change.
6. Resolve the two in-memory ledger implementations into one canonical contract.
7. Only after the baseline and tenant model pass review, design accounting persistence: business and membership roles, business-scoped accounts, journal headers/lines, atomic balanced posting, immutable posted entries/reversals, unique idempotency keys, period controls, and tenant-scoped reports.

## Explicit non-actions

No SQL migration was executed. No database was mutated. No accounting persistence was created. No production source schema was edited. PR #4076 remains draft, open, and unmerged. No deployment or customer communication occurred.

## Current readiness boundary

- In-memory ledger: technical prototype; Node CI 77/77 PASS for the current PR snapshot.
- PostgreSQL baseline: **BLOCKED / NOT PARSE-VALIDATED**.
- Inspected Neon production branch: no user tables/views returned; migration ledger **NOT VERIFIED**.
- Multi-business persistence, UI, API accounting routes, tax/statutory compliance, production readiness, commercial readiness, customers, and income: **NOT VERIFIED**.
