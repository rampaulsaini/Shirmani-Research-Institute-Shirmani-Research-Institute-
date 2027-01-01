# SRI VyaparOS — Current Verification Checkpoint

**Checkpoint date:** 2027-01-01 (IST)  
**PR:** #4076 — OPEN / DRAFT / UNMERGED  
**Reviewed code commit:** `5db75b47d8a6cfbc10d40124583596f41c33ba71`  
**Scope:** Read-only review of source and completed GitHub Actions evidence. No shared database, production service, customer record, or deployment was changed.

## 1. Current CI evidence on the reviewed commit

All listed workflows completed successfully:

| Gate | Workflow run | Result | What it establishes |
|---|---:|---|---|
| Node.js tests and syntax | [53135212328](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/53135212328) | PASS | Repository Node test command and syntax check completed |
| PostgreSQL 16/18 accounting validation | [53135212384](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/53135212384) | PASS | Disposable accounting schema and database validation on PG16 and PG18 |
| Accounting persistence integration | [53135212437](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/53135212437) | PASS | Disposable PostgreSQL persistence and HTTP integration jobs on PG16 and PG18 |
| Non-member HTTP authorization | [53135212830](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/53135212830) | PASS | Non-member access denied in disposable PostgreSQL HTTP test |
| PostgreSQL 18 compatibility | [53135212303](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/53135212303) | PASS | Disposable PostgreSQL 18 compatibility workflow |
| PostgreSQL review and manifest integrity | [53135212425](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/53135212425) | PASS | Disposable PostgreSQL, migration manifest integrity, deduplicated candidate, and failure-recovery jobs |
| CodeQL JavaScript/TypeScript, Python, Actions | [53135212340](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/53135212340) | PASS | All three CodeQL jobs completed |
| Layered static security analysis | [53135212305](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/53135212305) | PASS | JavaScript, TypeScript, and Python static analysis completed |
| Public surface security checks | [53135212477](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/53135212477), [53135212486](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/53135212486), [53135212367](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/53135212367) | PASS | HTML smoke, heuristic audit, and public surface audit completed |

The separate `SRI Overall Automission — Master Control Plane` workflow [53135212315](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/53135212315) was **CANCELLED**. This is a GitHub Actions workflow result and does not establish the status of the separate daily 19:00 IST scheduled automation.

## 2. What is now implemented and tested

The reviewed source and integration test cover:
- Business membership and role checks in API services.
- Accounting periods and business-scoped accounting accounts.
- Journal posting with balanced debit/credit validation.
- Transactional journal posting and idempotency handling.
- Journal Register and Detail read endpoints.
- Trial Balance, General Ledger, Profit & Loss, and Balance Sheet report endpoints.
- HTTP checks for unauthenticated, VIEWER, non-member, duplicate request, changed-payload idempotency conflict, and cross-business account-reference attempts.
- Disposable PostgreSQL persistence and integration checks on PostgreSQL 16 and 18.

The latest commit itself is a test-safety change: the HTTP integration test now requires an explicit opt-in flag and a localhost database whose name indicates test/disposable/review use. It does not add a new accounting feature.

## 3. Security boundary still NOT VERIFIED

Migration `005_vyaparos_accounting_core.sql` does not enable PostgreSQL Row Level Security (RLS) or define tenant RLS policies.

The existing HTTP tests establish API-level membership and role enforcement for the tested routes. They do **not** prove that direct SQL executed with the application's runtime database role is tenant-isolated.

Before claiming database-enforced tenant isolation, test a dedicated least-privilege runtime role against disposable PostgreSQL 16 and 18, including:
- no-context direct SQL access;
- tenant A/B read and write isolation;
- forged tenant context;
- membership revocation;
- pooled-connection reuse after commit, rollback, and exceptions;
- runtime role ownership, superuser, BYPASSRLS, grants, and role inheritance;
- cross-tenant foreign-key references.

Do not add RLS policies blindly. The current application uses a shared connection pool; any transaction-local tenant identity design must be bound to the authenticated JWT subject and active membership inside each transaction, and must fail closed when context is absent.

**Current security classification:** API tenant authorization tested; database-enforced tenant isolation NOT VERIFIED.

## 4. Product and commercial classification

- PR #4076 remains OPEN / DRAFT / UNMERGED.
- CI success is not a production deployment or customer acceptance.
- No shared Neon/Render database migration or production deployment was performed.
- Full GST/statutory compliance, inventory, banking, payroll, complete customer UI/mobile usability, accountant acceptance, and TallyPrime feature parity remain NOT VERIFIED or NOT BUILT.
- VyaparOS is a development candidate, not yet commercially ready.
- Verified SRI customers: 0.
- Verified customer enquiries: 0.
- Settled income attributable to VyaparOS: NOT VERIFIED.

## 5. Explicit non-actions

No PR merge, production deployment, shared database change, customer contact, offer, payment collection, or customer-data import was performed.
