# SRI VyaparOS — Signed Database Identity Prototype Design

Status: DESIGN CANDIDATE ONLY — NOT IMPLEMENTED, NOT EXECUTED, NOT PRODUCTION-APPROVED
Date: 2027-01-01
Target: PR #4076 review branch
Scope: disposable PostgreSQL 16 and 18 only

## 1. Decision boundary

Do not enable RLS on migration 005 until a database-enforced identity mechanism passes the direct-SQL attacker and connection-pool test matrix. API membership checks remain useful but are not a database security boundary.

Threat model for this prototype: an attacker can issue arbitrary SQL using the application runtime database role, but does not have application-process code execution, the API signing key, migration-owner credentials, database superuser, or access to private verifier material. If application-process compromise is in scope, an API-held signing key is also compromised and this design alone is insufficient.

## 2. Candidate to prototype: short-lived HMAC-SHA256 assertion

Prototype a signed assertion with a canonical UTF-8 payload containing at least:
- version
- issuer
- audience
- authenticated account subject
- selected business ID
- issued-at and expiry timestamps
- unique assertion ID (jti)

The API derives the subject from its already-verified JWT, validates active business membership, then signs the assertion. Do not accept account identity or signature material from request body/query parameters.

PostgreSQL must independently verify the signature and all claims before tenant context is accepted. A raw custom GUC is never proof of identity. If GUCs are used to transport the payload/signature, RLS helper functions must cryptographically verify them or rely on a private transaction-bound verification record; never trust their values directly.

### Possible database implementation shape

- A private schema owned by a non-login verifier owner.
- A private key-material table readable only by the verifier owner/function owner and migration owner; no SELECT/INSERT/UPDATE/DELETE grants to the application runtime role.
- A vetted HMAC implementation, likely pgcrypto if present and approved. Do not assume the extension exists; verify extension availability and schema placement on both PostgreSQL versions before designing around it.
- A narrowly scoped SECURITY DEFINER verification entry point with a fixed safe search_path, schema-qualified references, minimal EXECUTE grants, strict payload parsing, pinned algorithm, constant-time signature comparison where supported, issuer/audience checks, expiry/issued-at bounds, and explicit error handling.
- A private transaction-bound assertion/nonce record to prevent a caller from simply setting an arbitrary identity GUC. Evaluate replay semantics and transaction rollback behavior before choosing the exact mechanism.
- RLS policies on every tenant-owned table, including businesses, memberships, accounting_periods, accounting_accounts, journal_entries, and journal_lines. Membership must be checked against current database state so revocation takes effect on subsequent statements/transactions.
- The runtime role must not own protected tables, be superuser, have BYPASSRLS, inherit or SET ROLE into privileged roles, alter policies/triggers/functions, read signing/verifier secrets, or create objects in trusted schemas.

This is a prototype direction, not a completed implementation specification. Do not copy it into production migrations without security review.

## 3. Required experiments before selecting the design

1. On disposable PostgreSQL 16 and 18, inspect installed extensions and verify whether pgcrypto is available/approved and which schema contains hmac().
2. Create separate migration-owner, verifier-owner (NOLOGIN), and application-runtime roles. Record role attributes, memberships, ownership, schema grants, table grants, function EXECUTE grants, and effective privileges.
3. Demonstrate that runtime role cannot read private key material or access verifier internals directly.
4. Demonstrate valid assertion for tenant A permits only A; valid assertion for tenant B permits only B.
5. Demonstrate missing, malformed, expired, future-issued, wrong-issuer, wrong-audience, altered-payload, invalid-signature, and unsupported-version assertions fail closed.
6. Demonstrate raw client-chosen account/business GUCs without a valid assertion cannot access any tenant rows.
7. Demonstrate assertion for A cannot be altered to B, and membership revocation denies access on the next transaction.
8. Demonstrate replay behavior explicitly. A captured, unexpired assertion must not create a longer-lived or cross-tenant context. Prefer one-time assertion IDs bound to the current transaction if feasible; test retry and rollback semantics.
9. Reuse a pool of one or two connections across A, B, no-context, commit, rollback, thrown exceptions, and failed verification. Prove no identity survives transaction completion.
10. Test direct SQL as runtime role as well as authenticated HTTP. API-only tests are insufficient.
11. Verify cross-tenant composite foreign keys and posted-journal immutability continue to work with RLS enabled.
12. Repeat all security cases on PostgreSQL 16 and 18.

## 4. Alternatives to compare

- Transaction-local GUC + RLS: useful against accidental unscoped application queries, but not arbitrary SQL callers using the shared runtime role.
- HMAC-signed assertion: symmetric key custody and rotation are operational risks; API-process compromise exposes signing authority.
- Asymmetric signed assertion: keeps the private key out of PostgreSQL, but requires a vetted public-key verification primitive/extension and algorithm support in both target PostgreSQL versions.
- Database role per tenant: database-native identity, but connection and tenant-provisioning complexity may be unacceptable at scale.
- Narrow trusted database API: revoke direct table access and expose only audited SECURITY DEFINER functions; larger refactor and function attack-surface review required.

Do not select an alternative based only on conceptual preference. Record actual extension availability, test evidence, operations burden, and threat coverage.

## 5. Known workflow gap to address

The current accounting persistence workflow creates and audits a least-privilege runtime role and runs authenticated HTTP integration tests under it. However, it grants SELECT/INSERT/UPDATE/DELETE on all tables and EXECUTE on all functions, and no RLS direct-SQL A/B/no-context test suite currently exists. Those grants are intentionally broad for the existing API tests and are not an acceptable final RLS privilege design.

The current workflow also does not establish pgcrypto availability. Add explicit extension capability checks only in a separate disposable prototype workflow, not in production.

## 6. Acceptance decision

Until all required experiments pass:
- API tenant authorization: TESTED in disposable CI.
- Least-privilege application runtime role: TESTED in disposable CI (existing role audit scope only).
- Database-enforced tenant isolation: NOT VERIFIED.
- HMAC identity assertion: DESIGN CANDIDATE ONLY.
- Production migration/roles/RLS: NOT CHANGED.

No production database, credentials, customer data, deployment, merge, outreach, or commercial claim is authorized by this document.


## 7. Disposable CI evidence update — 2027-01-01

Review-branch HEAD tested: `d44f322b1bd0d91fed017c412eb25e9cb04687a5`.

### Capability probe

Workflow run `53150982731` — **PASS** on both disposable services:
- PostgreSQL 16.16: pgcrypto 1.3 available; RFC 4231 HMAC-SHA256 known-answer vector passed; `hmac()` resolved in the explicitly selected `sri_crypto_probe` schema.
- PostgreSQL 18.7: pgcrypto 1.4 available; the same known-answer vector passed; `hmac()` resolved in `sri_crypto_probe`.
- Probe confirmed it created no VyaparOS tenant tables and no application roles.

### Identity primitive prototype

Workflow run `53150983047` — **PASS** on PostgreSQL 16 and 18:
- A runtime role was able to verify a valid test HMAC assertion.
- A signature generated with a different key was rejected.
- The runtime role could not directly read the private signing-key table.
- A deliberately caller-set `app.business_id` GUC was shown to expose the selected tenant row under the probe policy. This is an expected negative security demonstration: **a custom GUC alone is not authentication**.
- The workflow used disposable localhost PostgreSQL services only; no shared database, production credential, production migration, or production role was used.

### Updated decision

- pgcrypto/HMAC primitive availability on tested PostgreSQL 16/18 images: **VERIFIED IN DISPOSABLE CI**.
- Basic valid/forged HMAC verification and signing-key table privilege separation: **PROTOTYPE TESTED**.
- Database-enforced tenant isolation for VyaparOS: **NOT VERIFIED**.
- Full signed-claim validation (issuer, audience, subject, business, expiry/future-issued bounds, version), replay protection, membership revocation, RLS across all tenant tables, direct-SQL A/B/no-context coverage, pool reuse/rollback behavior, and complete role-escalation review: **NOT TESTED / NOT VERIFIED**.
- Production migration, roles, RLS, deployments, and shared databases: **UNCHANGED**.

These two successful workflow runs establish a useful cryptographic capability and a narrow primitive prototype only. They do not authorize implementing RLS in migration 005 or claiming tenant isolation is complete.

## 8. Follow-up verifier privilege prototype — 2027-01-01

Review-branch HEAD: `9afe76c8ea7b67d51efd4fc139e7d1c04589be7a`.

Workflow evidence:
- PR run `53157242917`: **PASS** on disposable PostgreSQL 16 and 18.
- Push run `53157237961`: **PASS** on disposable PostgreSQL 16 and 18.
- Both matrix jobs completed all steps successfully, including the verifier privilege test and container cleanup.

The follow-up prototype creates a dedicated `NOLOGIN`, non-superuser verifier-owner role, assigns ownership of the private signing-key table and SECURITY DEFINER verifier function to that role, and grants the runtime role only function execution. The runtime-role test verifies a valid signature, rejects a signature generated with a different key, cannot read the private key table, and cannot `SET ROLE` to the verifier owner.

The workflow also demonstrates that a caller-controlled custom GUC is not authentication. This is a deliberate negative security demonstration, not a tenant-isolation pass.

### Strict limits remain

This prototype still does **not** parse or validate issuer, audience, subject, business ID, issued-at, expiry, version, or jti; it does not implement replay protection, membership-revocation enforcement, RLS policies, A/B tenant isolation, no-context denial, or connection-pool reuse tests. The HMAC key-custody and API-process-compromise threat model remain unresolved. The SECURITY DEFINER function's equality comparison is only a test primitive and has not been approved as a production constant-time verification design.

Decision remains:
- PostgreSQL 16/18 HMAC capability: **VERIFIED IN DISPOSABLE CI**.
- Separate verifier-owner privilege boundary in this narrow prototype: **TESTED IN DISPOSABLE CI**.
- Full signed identity authentication: **NOT IMPLEMENTED**.
- Database-enforced tenant isolation: **NOT VERIFIED**.
- Production migration, roles, RLS, shared database, deployment, merge, and customer-facing release: **UNCHANGED / NOT AUTHORIZED**.
