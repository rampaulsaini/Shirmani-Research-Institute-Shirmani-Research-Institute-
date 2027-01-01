# SRI VyaparOS — Database Tenant-Isolation Test Plan

Status: DESIGN ONLY — NOT IMPLEMENTED, NOT EXECUTED, NOT A PRODUCTION CHANGE  
Review basis: PR #4076 head `0cfbb6a41932f36671232b3897f2233fa29d7880`  
Date: 2027-01-01

## 1. Verified current facts

- The accounting API uses a shared PostgreSQL pool created from `DATABASE_URL`.
- API service methods check active membership and, for writes, permitted business roles.
- Accounting rows carry `business_id`; journal lines use composite foreign keys to keep journal/account references within a business.
- Migration `005_vyaparos_accounting_core.sql` does not define row-level security policies or enable RLS.
- Existing HTTP integration tests exercise tenant boundaries through the API. They do not establish that direct SQL issued by the application database role is tenant-isolated.
- The PostgreSQL CI service initializes `sri_test`; this test setup does not prove the production database role's attributes, ownership, grants, or bypass privileges.

## 2. Do not implement RLS blindly

The current API uses a shared connection pool. A tenant identity must therefore be bound to each database transaction, not stored as a persistent session setting that could leak when a pooled connection is reused.

Before writing policies, inspect every VyaparOS query path and choose one explicit model:

1. **Transaction-local identity model:** begin a transaction, set a trusted user/business context with transaction-local settings, run all scoped queries, then commit/rollback. Every request path must follow this model; missing context must fail closed.
2. **Database-role-per-tenant model:** use distinct database roles/credentials per tenant only if operationally supportable and compatible with connection pooling.

Do not trust a client-supplied business ID or arbitrary session variable by itself as proof of identity. The server must derive the authenticated account from the verified JWT and validate active membership before setting context.

## 3. Required disposable-database test matrix

Run only against newly created disposable PostgreSQL databases, with a dedicated least-privilege application role (not superuser, not `BYPASSRLS`, and not table owner unless policies are forced and verified).

Create two unrelated tenants, A and B, with separate accounts, memberships, chart accounts, periods, journals, and lines. Verify:

- **No context:** direct SELECT from every tenant-owned relation returns no tenant rows or is denied; direct INSERT/UPDATE/DELETE is denied.
- **Tenant A context:** A can read only A rows; attempts to read or mutate B rows return no rows or fail.
- **Tenant B context:** symmetric isolation.
- **Forged context:** a request cannot select another account/business by supplying a different business ID or untrusted setting.
- **Membership revocation:** after revocation, the next transaction loses access; an already-authorized pooled connection cannot retain old tenant context.
- **Pool reuse:** alternate A, B, and no-context requests on the same small pool; verify no context survives commit, rollback, exceptions, or connection reuse.
- **Cross-tenant references:** composite foreign keys continue to reject B's account/period/journal identifiers when writing under A.
- **Privileged-role audit:** confirm the runtime role is not superuser, does not have `BYPASSRLS`, does not own protected tables, and cannot SET ROLE into a bypass role.
- **Owner/migration separation:** schema migration ownership is separate from the runtime application role; runtime grants are limited to required operations.
- **Trigger/function review:** inspect trigger functions, security-definer functions, foreign-key behavior, and views for unintended bypass paths.

Test both direct SQL using the runtime role and authenticated HTTP requests. Passing API tests alone is insufficient.

## 4. Coverage required

At minimum, evaluate these relations from migration 005:

- `businesses`
- `business_memberships`
- `accounting_periods`
- `accounting_accounts`
- `journal_entries`
- `journal_lines`

Also inspect any dependent platform tables and future accounting tables before claiming complete tenant isolation.

## 5. Acceptance gate

Do not mark database tenant isolation PASS until:

1. The chosen identity-propagation model is documented and implemented across every request/query path.
2. RLS policies (or a separately justified equivalent database-enforced boundary) are active for every tenant-owned relation.
3. The actual runtime role attributes, ownership, grants, and inheritance are verified in CI.
4. The complete direct-SQL, HTTP, and pool-reuse matrix passes on PostgreSQL 16 and 18.
5. Tests prove missing context and cross-tenant access fail closed.
6. The review does not require production credentials or production data.

Until then, report: **API tenant authorization: tested; database-enforced tenant isolation: NOT VERIFIED.**

## 6. Explicit non-actions

This plan does not apply migrations, change database roles, grant/revoke privileges, enable RLS, connect to a shared database, deploy, merge, publish, contact customers, or make commercial-readiness claims.
