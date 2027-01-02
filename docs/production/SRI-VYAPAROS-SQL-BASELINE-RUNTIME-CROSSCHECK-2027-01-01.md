# SRI VyaparOS — SQL baseline and runtime dependency cross-check

**Audit date:** 2027-01-01  
**Scope:** Static source inspection of the review branch's PostgreSQL baseline, versioned SQL migrations, and Express API dependencies.  
**Status:** Review evidence only; no SQL parser, PostgreSQL execution, API request, database write, or deployment was performed.

## 1. Correction to prior validation-branch object count

The prior environment reconciliation records **29 public objects: 27 base tables and 2 views**. A later short summary called these "28 tables"; that wording was inaccurate. The correct distinction is 27 base tables + 2 views = 29 objects. This correction does not change the finding that the validation branch lacks a VyaparOS accounting journal schema or a migration-history ledger.

## 2. Baseline source inventory

Audited file: `server/sql/schema.sql`  
Git blob SHA-1: `7243c1a1eccd00b784ab8f046e1969624e37207b`

A static scan found:
- 50 `CREATE TABLE IF NOT EXISTS` declarations.
- 13 table names each declared three times: `follows`, `comments`, `reactions`, `notifications`, `media_assets`, `ai_agents`, `ai_task_events`, `privacy_requests`, `verification_evidence`, `course_enrollments`, `work_orders`, `disputes`, and `verification_reviews`.
- A follow-up normalized-definition comparison found all 13 repeated names have the same table-definition text in all three copies. They are redundant copies, not 13 distinct shape conflicts. PostgreSQL's `IF NOT EXISTS` still does not reconcile an existing database table with source definitions; a later declaration can be skipped without proving the live shape matches.
- Two malformed orphan payment-proof fragments remain around lines 284–287 and 431–444. They contain unmatched closing syntax and payment columns outside a valid `CREATE TABLE paid_orders (...)` statement.
- The baseline must not be applied or labelled valid until a PostgreSQL parser and clean-install test pass.

This is a source-level count, not a database execution result. Existing Node tests inspect SQL source text with regular expressions and string assertions; the inspected workflow does not invoke PostgreSQL or a SQL parser. Therefore those checks do not validate SQL grammar, foreign-key creation, migration order, or runtime query compatibility.

## 3. Runtime dependencies confirmed in `server/src/index.js`

Audited file blob SHA-1: `7ccd5ce96695bfb7be12faa0e8606e4781a49bf2`.

The API contains these payment/income dependencies:

| Endpoint / behavior | Required schema |
|---|---|
| `GET /api/status` | `client_enquiries`, `paid_orders`; counts verified, consented INR rows |
| `GET /api/export-income` | verified, consented rows from `paid_orders` |
| `POST /api/owner/orders/:orderId/payment-proof` | `orders` fields `id,total_amount_minor,currency,status`; inserts into `paid_orders` |
| `POST /api/owner/payment-proofs/:proofId/verify` | updates `paid_orders`, updates `orders.status`, writes `audit_events` |

The payment-proof endpoint requires a private locator matching `private://...` and explicit customer consent. It initially records the proof as `pending`; the response explicitly says this is not verified income. The verification endpoint requires an owner confirmation flag and records the verification method as `owner_bank_statement`, explicitly described by the API as owner-attested and not an independent audit.

## 4. Migration-to-runtime cross-check

- `server/sql/migrations/003_private_income_proof.sql` is the complete `paid_orders` definition found in the audited migration set. Its Git blob SHA-1 is `49fb271ad779c2925796f477e2cabe52133cb48b`.
- The migration includes order FK, positive amount, currency, unique payment and UPI references, private screenshot locator field, consent, verification status/method, verifier and timestamp consistency checks.
- `server/sql/migrations/002_platform_hardening.sql` makes `audit_events.actor_id` nullable for system-originated events; its SHA-1 is `2b0b1f3947d1b784527202c8c49ef4e7bf0703c4`.
- `server/sql/migrations/004_delivery_acceptance_evidence.sql` adds delivery and customer-acceptance references to `orders`; it is not a substitute for payment proof or accounting journals.
- These source files describe expected schema, not proof of execution on any database.

## 5. Readiness implications

1. A valid Node test run cannot validate this SQL baseline unless the workflow explicitly parses/applies the SQL; the previously inspected Node CI jobs ran the server test suite and JavaScript syntax check.
2. The baseline repair proposal must be expanded beyond deleting the two orphan fragments: the 13 triplicated table declarations require a definition-by-definition comparison before a canonical baseline is accepted.
3. The 13 duplicated table definitions have now been compared and found text-identical after whitespace normalization; cleanup can remove duplicate copies while preserving one canonical declaration per table. Migration 003 must be tested after a valid baseline and 002; runtime payment-proof endpoints must then be tested against the exact resulting schema in a disposable database.
4. Payment-proof records are evidence of a payment claim; only a verified, consented row is counted by the status/export code. Owner attestation must not be represented as independent verification.
5. Even after payment schema works, it is not an accounting ledger. VyaparOS still needs tenant/business isolation, chart of accounts, journal headers/lines, accounting periods, atomic posting and concurrency-safe idempotency.

## 6. Safety and current gate

**SQL/API persistence gate: BLOCKED.**

No SQL migration was executed. No baseline or migration file was edited. No API endpoint was called. No database record was read or written. No deployment, merge, customer contact, pricing, or publication occurred.

Next safe work: compare the 13 repeated table definitions and prepare a deterministic baseline-cleanup plan, then validate only in a disposable PostgreSQL database after an approved test environment exists.
