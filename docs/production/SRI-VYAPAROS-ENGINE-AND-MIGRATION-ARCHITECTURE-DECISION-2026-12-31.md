# SRI VyaparOS — Engine and Migration Architecture Decision

Date: 2026-12-31
Status: REVIEW DECISION ONLY — draft branch; not merged or deployed.

## Decision 1 — one canonical accounting domain engine

Use `server/src/accounting/ledger.js` as the canonical domain-engine candidate for subsequent Phase A work.

Reasons visible in the current source:
- Explicit `businessId` on journals and accounts, with cross-business account rejection.
- Integer minor currency units and safe-integer overflow checks.
- Balanced multi-line posting validation.
- Business-scoped idempotency, entry IDs and entry numbers.
- Explicit reversal metadata and separate Trial Balance, Profit & Loss and Balance Sheet builders.
- Required explicit business scope for reports.

Do not add new features to `server/src/vyaparos-ledger.js`. Treat it as a legacy/in-memory prototype pending a repository-wide usage/reference audit. Do not delete it until imports, routes, tests, and external references have been checked.

This decision does not mean the selected engine is complete. Remaining domain gaps include enforcing that a reversal exactly mirrors its original journal (rather than merely naming a valid posted target), period-close controls, currency/exchange-rate policy, account-code uniqueness within a business, authorization/role checks, and persistence concurrency. These need separate tests and design.

## Decision 2 — no migration is safe to apply yet

The current `main` baseline `server/sql/schema.sql` (blob SHA `7243c1a1eccd00b784ab8f046e1969624e37207b`) failed PostgreSQL parsing in an isolated validation branch with SQLSTATE 42601, syntax error near `)`. The source contains incomplete SQL fragments around the previously inspected lines 284 and 431. A full parser pass and exact line-level repair are still required.

The migration directory currently contains:
- `002_platform_hardening.sql`
- `003_private_income_proof.sql`
- `004_delivery_acceptance_evidence.sql`
- `004_yatharth_genesis_account_registry.sql`
- `005_yatharth_public_verification.sql`

There is no visible `001` file, and two distinct migrations share prefix `004`. Do not rename or reorder historical migration files until applied state in every relevant environment is proven. No migration-history table was found in the inspected validation branch; production branch inspection returned no application tables. These observations do not establish the historical deployment sequence.

The 003 migration explicitly depends on the base schema and `orders`; therefore it cannot be treated as independently runnable while the base schema is invalid.

## Required safe migration plan

1. Inventory every deployed database/branch and its migration history using read-only inspection. Do not expose connection strings or secrets.
2. Preserve exact checksums for all existing SQL files and establish which migrations, if any, were applied to each environment.
3. Repair the base schema in a separate review-only change. Validate the complete file with PostgreSQL on a disposable branch/database, not by applying it to production.
4. Resolve duplicate historical numbering through an explicit migration registry/manifest and immutable migration IDs/checksums. Do not infer order from filenames alone.
5. Establish business tenancy before accounting tables: businesses, memberships, role/permission model, business-scoped chart of accounts, and composite foreign keys that prevent cross-business references.
6. Add accounting tables in a new, uniquely named migration only after steps 1–5 pass. Include journal header/lines, immutable posted state, reversal linkage, unique business-scoped entry numbers and idempotency keys, and database-enforced balanced posting in one transaction.
7. Test rollback, duplicate concurrent posting, cross-tenant isolation, reversal integrity, report carry-forward, migration replay, backup/restore and least-privilege access in disposable PostgreSQL.
8. Obtain explicit owner approval before any production migration, deployment, merge, or customer-data operation.

## Evidence boundary

- CI success for the Node test suite is evidence only for the tested in-memory code at that exact commit.
- The isolated PostgreSQL parser failure is evidence that the inspected base schema is not currently executable as a complete script.
- The existing Neon validation branch contains 29 public tables, but no migration-history table and no identified business/journal/ledger tables.
- The inspected Neon production branch returned zero application tables.
- No accounting schema has been applied; no production database was changed.

Commercial readiness, statutory/GST compliance, customer demand, sales and settled income remain NOT VERIFIED.
