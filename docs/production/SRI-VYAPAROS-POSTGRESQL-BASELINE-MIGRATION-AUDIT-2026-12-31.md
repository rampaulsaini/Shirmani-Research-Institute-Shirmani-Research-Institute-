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


## Follow-up verification — 2026-12-31 (after initial audit)

### Current PR and CI snapshot
- PR #4076 remains open, draft, and unmerged.
- Current tested PR head: `afd31323c7a101546c0ce91e3827d18ec247cda2`.
- GitHub Actions run [52991245433](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/52991245433) completed successfully for that exact head.
- Its job steps confirm dependency installation, server test suite, and server entrypoint syntax check all completed successfully.
- The tool response did not expose the test count for this run; count is therefore NOT VERIFIED here. This is Node-only CI and does not parse or apply PostgreSQL DDL.

### Exact source locations for the baseline defect
The baseline SHA remains `7243c1a1eccd00b784ab8f046e1969624e37207b`.
- Lines 284–287: after the valid `verification_reviews` table ends at line 283, a free-standing `),` begins at line 284, followed by `payment_id`, `upi_ref`, and a truncated `screenshot_url` definition. These lines are not enclosed by a `CREATE TABLE paid_orders (...)` statement.
- Lines 431–444: after the second `verification_reviews` definition ends at line 430, another free-standing `),` starts an orphaned fragment containing `customer_consent` and payment verification fields, again without a containing table declaration.
- The source has two `disputes` declarations (first around line 262 and again around line 409) and two `verification_reviews` declarations (around lines 274 and 421).
- The migration directory contains exactly the five files listed above: 002, 003, two different 004 files, and 005. There is no 001 migration in that directory.

A PostgreSQL transaction-validation attempt using statement extraction reached the orphaned fragment as a standalone statement and PostgreSQL returned `syntax error at or near ")"` (SQLSTATE 42601). Because the extraction path did not execute the complete original file as one script, this is recorded as a parser rejection of the orphaned fragment, **not** as a full-file PostgreSQL validation report. No database write occurred.

### Additional isolated-branch catalog observation
A read-only catalog query was run against the Neon project's existing branch named `sri-schema-validation-2026-12-27` (not production):
- It returned 29 public application tables.
- It returned no table whose name matched migration, business, journal, ledger, or accounting.
- The read-only catalog query on the `production` branch returned zero user tables/views.
- No migration-history table was found by the read-only table-name query on either branch.
- The validation branch's 29 tables do not establish which exact migrations created them; applied migration history remains NOT VERIFIED.

### Updated gate decision
- Baseline: **BLOCKED**; source contains orphaned SQL fragments and duplicate table declarations.
- Full-file PostgreSQL parse/install test: **NOT YET COMPLETED**.
- Existing migrations: contents inspected, but clean-install and upgrade sequence not tested.
- Production branch: read-only inspection only; no tables/views returned.
- Validation branch: read-only inspection only; 29 public tables, no accounting schema or migration ledger identified.
- No migration, schema write, accounting persistence, merge, deployment, pricing change, or customer contact occurred.

### Next bounded action
Prepare a review-only repair proposal that separates the legacy public-platform schema from VyaparOS accounting migrations, assigns unique immutable migration identifiers, and chooses one canonical in-memory ledger contract. Do not apply SQL to the production branch. The repaired baseline and migration chain must first be tested on a disposable database/branch with a real PostgreSQL full-script parser and clean-install/upgrade checks.


## Follow-up domain-contract review — 2026-12-31

### Two in-memory implementations compared

| Concern | `server/src/accounting/ledger.js` | `server/src/vyaparos-ledger.js` |
|---|---|---|
| Business/tenant scope | Explicit `businessId` on entries, account checks, and report options | No business/tenant identifier |
| Posting API | Pure validation operation; returns entry for a future persistence adapter | Mutates private in-memory Maps |
| Reports | Trial Balance, P&L, Balance Sheet | Trial Balance only |
| Reversal checks | Requires a posted same-business target and exact opposite lines | Requires an existing entry and opposite lines |
| Persistence | Explicitly not persistent | Explicitly not persistent |
| Currency | Report metadata; minor-unit values | Single currency per engine instance |

### Recommended canonical contract (proposal, not implementation)
Use `server/src/accounting/ledger.js` as the sole canonical domain contract for future VyaparOS persistence because it already enforces explicit business scope and provides the three core accounting reports. Treat `server/src/vyaparos-ledger.js` as a legacy prototype pending a reference/usage audit; do not delete or change it until all imports, tests, and external consumers have been checked.

The persistence adapter must call the domain validator inside one database transaction, lock or otherwise serialize the relevant business-scoped idempotency/entry-number keys, insert the journal header and all lines atomically, and return the persisted canonical entry only after commit. A JavaScript in-memory check alone cannot guarantee concurrent idempotency or balanced persistence.

### Report semantic issue to resolve before persistence
In `buildBalanceSheet`, the implementation intentionally computes cumulative posted balances through `endDate` and adds cumulative income less expenses to equity. The returned field is currently named `currentPeriodResultMinor`, which can be mistaken for the selected reporting period even though the calculation is cumulative from inception. Before the report contract is frozen, rename/document this field as a cumulative result (for example `cumulativeNetResultMinor`) and add a test with activity before `startDate` proving the balance sheet carries it forward. Keep P&L period-filtered.

This is a code-review finding only; no accounting engine source or test was modified in this follow-up.
