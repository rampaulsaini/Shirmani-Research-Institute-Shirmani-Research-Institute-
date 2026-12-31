# SRI VyaparOS Phase A — CI Evidence Record

**Evidence date:** 2026-12-31  
**Branch:** `review/sri-vyaparos-foundation-2026-12-31`  
**Tested head commit:** `cdcbfb2c2174b15d466f88b501fa446764eef288`  
**Draft review PR:** [#4076](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/pull/4076)  
**GitHub Actions run:** [52988115750 — Shirmani Social API Node CI](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/52988115750)  
**Job:** Node.js tests and syntax check  
**Runner:** GitHub-hosted Ubuntu 26.04  
**Node version requested by workflow:** 22

## Actual result

- Dependency installation: SUCCESS.
- Full `npm test` suite: **75 tests passed, 0 failed**.
- The 15 tests in `server/test/accounting-ledger.test.js`: all 15 passed.
- The six-journal synthetic accounting vector reproduced expected Trial Balance, Profit & Loss and Balance Sheet values.
- Negative tests passed for unbalanced entries, invalid amounts/dates, inactive or unknown accounts, cross-business account references, idempotency conflicts and duplicate reversal.
- Existing repository test suite also passed.
- `npm run check` / `node --check src/index.js`: SUCCESS.
- Job conclusion: SUCCESS.

## What this evidence proves

The pure in-memory accounting domain module and its current unit tests execute successfully under the repository's Node CI workflow at the exact head commit above. The six-entry deterministic test vector balances, and the tested report calculations match the expected synthetic values.

## What this evidence does NOT prove

- PostgreSQL persistence, database transaction atomicity, concurrency control or migration safety.
- Authentication, authorization or tenant isolation at a live API/database boundary.
- A complete accounting product, production reliability or performance at scale.
- GST correctness, statutory compliance, e-invoicing, payroll, bank integration or tax filing.
- Browser UI, accessibility, mobile/physical-device usability, backup/restore or disaster recovery.
- Independent accountant review, customer acceptance, commercial readiness, customer demand, orders, or income.

The pure domain test that checks account business IDs is not a substitute for database-level tenant-isolation tests. The idempotency test using an in-memory prior-entry list is not a substitute for a database unique constraint and transactional race test.

## Next technical gate

Design a separate, review-only persistence adapter and database contract with:
1. Unique constraints for business-scoped entry IDs, entry numbers and idempotency keys.
2. Foreign keys that enforce account/business ownership.
3. A single database transaction for journal header and all journal lines.
4. Concurrency tests proving simultaneous duplicate requests create exactly one posting.
5. Rollback tests proving failed line inserts leave no journal header or partial lines.
6. Migration and restore rehearsal on disposable test data.

Do not apply migrations to a production database or import customer records. No production deployment or merge is authorized by this evidence record.

**Current classification:** PURE DOMAIN IMPLEMENTED / UNIT TESTED (CI PASS) / DATABASE PERSISTENCE NOT IMPLEMENTED OR VERIFIED / NOT COMMERCIAL-READY.
