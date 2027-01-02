# SRI VyaparOS Phase A — CI Evidence Record

**Evidence date:** 2026-12-31  
**Branch:** \`review/sri-vyaparos-foundation-2026-12-31\`  
**Draft review PR:** [#4076](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/pull/4076)

## Initial engine verification

**Tested head commit:** \`cdcbfb2c2174b15d466f88b501fa446764eef288\`  
**GitHub Actions run:** [52988115750 — Shirmani Social API Node CI](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/52988115750)  
**Runner:** GitHub-hosted Ubuntu 26.04; Node.js 22

- Dependency installation: SUCCESS.
- Full \`npm test\` suite: **75 tests passed, 0 failed**.
- The 15 tests in \`server/test/accounting-ledger.test.js\`: all 15 passed.
- The six-journal synthetic accounting vector reproduced expected Trial Balance, Profit & Loss and Balance Sheet values.
- Negative tests passed for unbalanced entries, invalid amounts/dates, inactive or unknown accounts, cross-business account references, idempotency conflicts and duplicate reversal.
- \`npm run check\` / \`node --check src/index.js\`: SUCCESS.
- Job conclusion: SUCCESS.

This initial PASS applies only to the exact tested head commit above.

## Balance Sheet correction

After the initial PASS, code review found that a Balance Sheet must carry forward opening balances before the selected reporting period. The code was corrected on the review branch and two tests were added:
- Carry forward opening balances before the selected period.
- Require an explicit business scope for report queries.

**Updated code commit:** \`4e95d0cf8a4df43854075738fb208236133eb9c5\`  
**Updated tests commit:** \`c4d429b21f28f8ff40896904cfbec08ed5848908\`

The immediately following run [52988764042](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/52988764042) was **CANCELLED during dependency installation**; its test and syntax-check steps were skipped. It did not establish pass or failure for the correction.

## Follow-up CI verification of the updated PR head

**PR head commit:** \`6e349d488e343b2a648c76010150c3e2a6025604\`  
**GitHub Actions run:** [52989691106 — Shirmani Social API Node CI](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/52989691106)  
**Checked-out PR merge ref:** \`4e9dba430a263145dbf2753cf6230925f2216903\`  
**Runner:** GitHub-hosted Ubuntu 26.04; Node.js \`v22.24.0\`; npm \`10.9.9\`

Actual job log result:
- Dependency installation: SUCCESS.
- \`npm test\`: **77 tests passed, 0 failed, 0 cancelled, 0 skipped**.
- \`npm run check\` / \`node --check src/index.js\`: SUCCESS.
- Workflow job conclusion: SUCCESS.

This run is associated with the current PR head and checks the updated code in GitHub's PR merge ref. It supersedes the cancelled run for the CI status of this review snapshot.

## What this evidence proves

The pure in-memory accounting domain code and repository Node test suite execute successfully under the stated CI environment. The tested synthetic accounting vectors and negative cases pass.

## What this evidence does NOT prove

- PostgreSQL persistence, database transaction atomicity, concurrency control or migration safety.
- Authentication, authorization or tenant isolation at a live API/database boundary.
- A complete accounting product, production reliability or performance at scale.
- GST correctness, statutory compliance, e-invoicing, payroll, bank integration or tax filing.
- Browser UI, accessibility, mobile/physical-device usability, backup/restore or disaster recovery.
- Independent accountant review, customer acceptance, commercial readiness, customer demand, orders, or income.

The pure-domain account/business check is not a substitute for database-level tenant-isolation tests. In-memory idempotency is not a substitute for database unique constraints and transactional race tests.

**Current classification:** PURE DOMAIN IMPLEMENTED / NODE CI PASS (77/77) / DATABASE PERSISTENCE NOT IMPLEMENTED OR VERIFIED / NOT COMMERCIAL-READY.

No production deployment or merge is authorized by this evidence record.

## Final follow-up CI verification of the latest PR head (2026-12-31)

**PR head commit:** `6f1014b4f18836a558f3eaa53fc9322fa35d33c5`  
**GitHub Actions run:** [52994410417 — Shirmani Social API Node CI](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/52994410417)  
**Job:** Node.js tests and syntax check  
**Runner:** GitHub-hosted Ubuntu; Node.js 22

Actual job log and step result:
- Dependency installation: SUCCESS.
- `npm test`: **78 tests passed, 0 failed, 0 cancelled, 0 skipped**.
- The latest log includes the accounting ledger tests and the repository's other test suites.
- `npm run check` / `node --check src/index.js`: SUCCESS.
- Job conclusion: SUCCESS.

This is the latest verified Node CI result for the current PR head at the time of this record. It verifies the repository's Node test suite and server entrypoint syntax only. It does not parse `server/sql/schema.sql`, apply migrations, test PostgreSQL persistence or change the persistence gate decision.

**Updated classification:** PURE DOMAIN / REPOSITORY NODE CI PASS (78/78) / LIVE NEON BRANCH TABLES NOT PRESENT / SQL BASELINE RECONCILIATION REQUIRED / NOT COMMERCIAL-READY.


## Latest PR merge-preview verification (2026-12-31)

**PR head commit:** `09761445e41695c2af85c8293a4f676c5050f48b`  
**Checked-out PR merge-preview commit:** `151627e8a1293fc97e2a4931cd4c31aa50d5389f`  
**GitHub Actions run:** [52998684183 — Shirmani Social API Node CI](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/52998684183)  
**Job:** Node.js tests and syntax check  
**Runner:** GitHub-hosted Ubuntu; Node.js 22

Actual job log:
- Dependency installation: SUCCESS.
- `npm test`: **80 tests passed, 0 failed, 0 cancelled, 0 skipped**.
- `npm run check` / `node --check src/index.js`: SUCCESS.
- Workflow job conclusion: SUCCESS.

This verifies the PR merge-preview snapshot at the stated merge commit. It supersedes the previous 78/78 result for the newer reviewed snapshot. It does not establish PostgreSQL parsing, schema migration, persistence, API integration, tenant authorization, commercial readiness or income.

**Current classification:** PURE DOMAIN CANDIDATE / PR MERGE-PREVIEW NODE CI PASS (80/80) / NO ACCOUNTING API OR PERSISTENCE / SQL BASELINE AND MIGRATION RECONCILIATION REQUIRED / NOT COMMERCIAL-READY.
