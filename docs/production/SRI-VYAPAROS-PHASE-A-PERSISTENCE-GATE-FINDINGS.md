# SRI VyaparOS — Phase A Persistence Gate Findings

**Date:** 2026-12-31  
**Scope:** Read-only review of the existing PostgreSQL baseline and migration naming.  
**Status:** DATABASE IMPLEMENTATION BLOCKED PENDING SCHEMA RECONCILIATION. No SQL migration has been added or applied.

## 1. Existing baseline inspected

- `server/sql/schema.sql` — blob SHA `7243c1a1eccd00b784ab8f046e1969624e37207b`, 27,219 characters.
- `server/sql/migrations/002_platform_hardening.sql` — blob SHA `2b0b1f3947d1b784527202c8c49ef4e7bf0703c4`.
- `server/sql/migrations/003_private_income_proof.sql` — blob SHA `49fb271ad779c2925796f477e2cabe52133cb48b`.
- `server/sql/migrations/004_delivery_acceptance_evidence.sql` — blob SHA `f0dd5a03050ca374d9ab8b8b20f591255a99b872`.
- The migration directory also contains `004_yatharth_genesis_account_registry.sql`; two distinct migrations therefore share the 004 prefix.

## 2. Blockers before an accounting migration

### A. Baseline SQL requires a parse and reconciliation audit

The inspected baseline has repeated table-definition blocks and visible orphan-looking fragments. For example, the section after `verification_reviews` around line 284 begins with a standalone `),` followed by payment-related column fragments; another orphan-looking fragment appears around line 431. These are structural warning signs, not a successful SQL parser result. No PostgreSQL parser or disposable-database migration test has been run in this task.

Do not layer an accounting migration on top of a baseline whose exact executable validity has not been established.

### B. Migration ordering is ambiguous

Two files begin with migration prefix `004`. Before adding another migration, the project needs one canonical migration ledger and a reviewed ordering / checksum policy. Do not rename or reorder existing migrations casually; deployed environments may already have applied them.

### C. No explicit business / tenant entity was identified in the inspected baseline

The baseline has a user `accounts` table, but the reviewed schema does not define a canonical `businesses` table or a business-membership model. A ledger must not assume that a login account and a legal/business entity are the same thing. Business ownership, membership, roles and account isolation need an explicit model before journal tables are designed.

### D. Existing `audit_events` is generic

It has actor, event type, target and JSON metadata. It is not by itself proof of append-only accounting audit integrity, immutable journal lines, or a transactionally coupled ledger audit record.

## 3. Required persistence design (not yet implemented)

The eventual schema proposal should include:
- A business entity and membership/role model, with explicit ownership and authorization rules.
- Business-scoped chart-of-accounts records, with immutable stable IDs and controlled account types.
- Journal headers and journal lines, with exact integer minor-unit amounts and database checks that each line has exactly one positive side.
- A deferred/transactional balancing mechanism so a journal cannot be committed with unequal debit and credit totals.
- Unique constraints scoped by business for entry number, entry ID and idempotency key.
- Foreign keys or composite keys that make cross-business journal-to-account references impossible at the database boundary.
- Immutable posted journals; corrections through linked reversal entries.
- Transaction-level atomicity: header and all lines commit together or none commit.
- Explicit open/closed accounting periods and date policy.
- Tenant-scoped report queries and authorization tests.
- Migration rollback/forward rehearsal on a disposable PostgreSQL instance, including concurrency and restore tests.

## 4. Evidence boundary

- Pure in-memory accounting domain code and its unit tests passed GitHub Actions Node CI at commit `cdcbfb2c2174b15d466f88b501fa446764eef288` (run `52988115750`: 75 repository tests passed, 0 failed).
- That CI run does not parse or apply the PostgreSQL schema.
- No VyaparOS accounting tables, migration, production database mutation, customer data import or deployment has been made.
- No claim of persistent accounting records, production multi-tenant safety, or commercial readiness is supported.

## 5. Next single technical action

Perform a read-only structural and PostgreSQL parse audit of the existing baseline and every migration, establish which migrations have actually been applied in each environment without exposing credentials or mutating data, then propose a canonical migration-order repair plan for owner review. Only after that should the accounting persistence schema be drafted.

**Current classification:** PURE DOMAIN UNIT TESTED / PERSISTENCE DESIGN BLOCKED BY BASELINE AND TENANT-MODEL UNCERTAINTY / NOT COMMERCIAL-READY.


## 6. Follow-up read-only verification (2026-12-31 21:28 IST)

### A. Concrete malformed fragments confirmed in the checked-in baseline

A focused reread of `server/sql/schema.sql` confirms that the concern is not merely repeated definitions:

- Immediately after the complete `verification_reviews` table, the file continues with a standalone `),` followed by payment columns such as `payment_id`, `upi_ref` and a partial `screenshot_url` CHECK expression, without a visible opening `CREATE TABLE` statement.
- A second standalone `),` appears after the later repeated `verification_reviews` definition, followed by orphaned `customer_consent` / verification columns and closing syntax.

These fragments are visibly not a complete SQL statement. No PostgreSQL parser was executed, so this record does not claim a parser-produced diagnostic or identify every downstream syntax/dependency error. The baseline must be repaired and validated on a disposable PostgreSQL database before it can be considered a migration base.

### B. Live Neon branch read-only check

Read-only inspection of Neon project `green-fog-86335253`, branch `br-round-dust-bnredzq9` (branch name `production`), database `neondb` returned:

- Branch state: `ready`; PostgreSQL 18.
- Database table listing: empty array (no user tables or views returned).
- Branch structure showed only database `neondb` and schema `public`.
- No migration ledger/table was visible because no user tables were returned.

This proves only that this specific Neon branch had no user tables at inspection time. It does not establish the state of any other Render, Neon, local or third-party database. Applied migration history across all environments remains **NOT VERIFIED**.

### C. Migration numbering

Both `004_delivery_acceptance_evidence.sql` and `004_yatharth_genesis_account_registry.sql` exist. The two files have different purposes and cannot safely be assumed to have a deterministic applied order from their numeric prefixes alone. No migration has been renamed, reordered or applied.

## 7. Updated gate decision

**BLOCKED:** Do not draft or apply accounting persistence DDL against the current baseline. First reconcile the broken baseline SQL, establish the actual migration ledger/order for each environment, and define the business/membership tenant model. Any schema repair proposal must be separately reviewed and tested against a disposable PostgreSQL instance; the live Neon branch remains unchanged.
