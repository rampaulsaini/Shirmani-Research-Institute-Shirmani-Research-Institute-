# SRI VyaparOS — Phase A schema-contract reconciliation

**Audit date:** 2027-01-01  
**Audited review-branch commit:** `54692cfb78a71b3bebeb00333d7da8d4138f338c`  
**PR:** #4076 — open, draft, unmerged  
**Scope:** Read-only comparison of API service SQL, migrations 005/010 and their PostgreSQL workflows. One preceding unit-test fixture correction is recorded separately in the commit history. No database, deployment, or customer data was changed.

## 1. Confirmed source/API contract

The customer-facing Phase A routes in `server/src/index.js` import `server/src/vyaparos/business-service.js`.

That service queries these names:

- `businesses`
- `business_memberships`
- `accounting_accounts`

The business service creates the business and verifies an active `OWNER` membership inside one transaction. It reads Chart of Accounts only after checking active membership and creates chart accounts only for OWNER, ADMIN or BOOKKEEPER.

The matching candidate is `server/sql/migrations/005_vyaparos_accounting_core.sql`, whose schema names are `business_memberships` and `accounting_accounts`.

The workflow `.github/workflows/vyaparos-accounting-persistence-review.yml` installs migration 005 after the review baseline and prerequisite migrations 002–004. It runs `server/sql/tests/005_vyaparos_accounting_core.sql`, checks expected failures for unbalanced posting and posted-record mutation, and replays migration 005.

## 2. Separate competing SQL contract

A second candidate, `server/sql/migrations/010_vyaparos_accounting_core.sql`, uses a different naming contract:

- `business_members` rather than `business_memberships`
- `chart_of_accounts` rather than `accounting_accounts`

Its test `server/sql/tests/vyaparos_accounting_core.review.sql` targets those different names. Its workflow `.github/workflows/vyaparos-accounting-postgres-review.yml` tests that separate schema candidate on PostgreSQL 16 and 18.

Therefore the PostgreSQL 16/18 PASS for migration 010 is **not evidence that the current API service can use migration 010**. The API service as checked at the audited commit expects the migration 005 names. The two candidates must not be combined or treated as interchangeable.

## 3. CI evidence at the audited commit

- Node CI run [53102599178](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/53102599178): **104/104 tests passed**, zero failed; entrypoint syntax check passed.
- Accounting Database Review run [53102599067](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/53102599067): PostgreSQL 16 and 18 disposable accounting validation jobs both completed successfully for migration 010's schema contract.
- PostgreSQL 18 Compatibility run [53102599102](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/53102599102): PASS for its selected review baseline/migration sequence.
- Accounting Persistence Review run [53102599113](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/53102599113): PostgreSQL 16 job completed successfully for migration 005; PostgreSQL 18 job was still in progress at the time of this audit.
- PostgreSQL Review Gate run [53102599181](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/53102599181): manifest-integrity job passed; remaining restore/failure-recovery jobs were still running at the time of this audit.

The completed migration 005 PostgreSQL 16 job verified business/OWNER bootstrap, balanced transactional posting, rejection of unbalanced posting, posted header/line immutability and repeatable migration DDL. This is disposable database evidence, not proof of a live API/database transaction path.

## 4. Security and integration limits

- API-level business scoping is present in the reviewed service, but the migration candidates do not establish PostgreSQL Row Level Security policies. Do not claim database-enforced user-level tenant isolation.
- The journal posting service, journal/reversal/report endpoints and durable API transaction adapter are not wired into the customer-facing routes.
- The database tests invoke SQL directly. They do not exercise authenticated HTTP requests against a running API and PostgreSQL together.
- The current unit-test fixture correction made the VIEWER denial test return the expected BEGIN response before the VIEWER membership response; this was a test fixture repair, not a production-code fix.
- No concurrency proof yet establishes safe duplicate posting, simultaneous reversals, membership revocation races, or period-close races end to end.
- Currency validation, statutory/GST compliance, backup restoration of a real production database, customer usability and commercial acceptance remain separate gates.

## 5. Required decision before expanding accounting API

1. Explicitly select one schema contract as canonical for the API. The current Phase A API source matches migration 005.
2. Either retire migration 010 from active integration or refactor the API and all tests to its contract; do not maintain two competing schemas as if both were one product database.
3. Add a real HTTP-to-PostgreSQL integration suite for business creation, membership authorization, Chart of Accounts, journal draft/post/reversal and reports.
4. Add reviewed tenant isolation at the database boundary (RLS or an equivalently strong, tested mechanism) before any multi-tenant live deployment.
5. Prove concurrency/idempotency and atomicity for journal header, lines, idempotency record and audit event.
6. Only after those gates, assess migration history and target database. No shared migration is authorized by this review.

## 6. Current release classification

- API Phase A Business + OWNER bootstrap and Chart of Accounts routes: source present; unit-tested.
- Migration 005 disposable PostgreSQL persistence: PostgreSQL 16 job PASS; PostgreSQL 18 job pending at audit time.
- Migration 010 disposable schema tests: PostgreSQL 16/18 PASS, but separate, non-matching API contract.
- Full API + durable accounting end-to-end: NOT VERIFIED.
- RLS/database tenant isolation: NOT VERIFIED.
- Full accounting product, TallyPrime parity, statutory/GST compliance: NOT VERIFIED.
- Customers, orders, settled income: NOT VERIFIED.

No production database mutation, merge, deployment, pricing, publication, customer outreach or payment action occurred.
