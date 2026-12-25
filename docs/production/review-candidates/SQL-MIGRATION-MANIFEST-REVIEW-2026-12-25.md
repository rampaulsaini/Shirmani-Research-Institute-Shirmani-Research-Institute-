# SQL Migration Manifest — Review Candidate
Date: 2026-12-25
Status: REVIEW ONLY — NOT APPROVED FOR EXECUTION

## Purpose and safety boundary

This document records a provisional dependency manifest for review. It is not a migration runner, deployment instruction, production approval, or proof that the SQL has been parsed or executed successfully.

Do not run this sequence against Render, Neon production, or any customer-facing database. Do not infer that the Neon project inspected on 2026-12-25 is the database used by Render. A disposable PostgreSQL environment and an independently reviewed, corrected baseline are prerequisites.

## Evidence basis

- Historical clean-looking baseline source: `server/sql/schema.sql` at parent commit `6a84c506f93fb2aad17ecc2e59077193b12b0249`, blob SHA `d43708af7ad707acd6dbf5b418c0b46b3368431a`.
- Current baseline observed SHA: `7243c1a1eccd00b784ab8f046e1969624e37207b`. Static inspection found repeated table/index declarations and orphaned fragments; it is HOLD pending correction and PostgreSQL validation.
- Migration 002 SHA: `2b0b1f3947d1b784527202c8c49ef4e7bf0703c4`.
- Migration 003 SHA: `49fb271ad779c2925796f477e2cabe52133cb48b`.
- Migration 004 delivery/acceptance SHA: `f0dd5a03050ca374d9ab8b8b20f591255a99b872`.
- Migration 004 Yatharth registry SHA: `2ca98f9ff7fe573d550f5ac8e95e93ba1606fa99`.
- Migration 005 Yatharth public verification SHA: `29e2e4e517d36b80608e17ba5feb8cef63357e05`.
- API dependency review: `docs/production/review-candidates/API-SCHEMA-DEPENDENCY-REVIEW-2026-12-25.md`, blob SHA `108f40aad2f2f60354f0b4bef74f747e24d90583`.

These hashes identify the inspected revisions only. Re-fetch and verify every hash before any future test or change.

## Provisional migration tracks

### Track A — Core SRI API / order and income-proof schema

| Order | File | Dependency / reason | Gate |
|---|---|---|---|
| A0 | Corrected baseline candidate derived from the historical 24-table baseline | Establishes core relations including `client_enquiries` and `orders`. Current main-branch baseline is not safe to apply because of duplicate declarations and malformed fragments. | HOLD until corrected candidate is reviewed and PostgreSQL-tested. |
| A1 | `server/sql/migrations/002_platform_hardening.sql` | Adds hardening operations, indexes, seed rows, comments, and an audit-events alteration. Five table definitions overlap tables already present in the historical baseline; remove/resolve only those redundant CREATE blocks in a reviewed candidate while preserving distinct operations. | HOLD until overlap and existing-database drift are tested. |
| A2 | `server/sql/migrations/003_private_income_proof.sql` | Explicitly documents application after baseline and 002; creates `paid_orders`, used by `/api/status`. | HOLD until A0/A1 pass and consent/verification constraints are confirmed. |
| A3 | `server/sql/migrations/004_delivery_acceptance_evidence.sql` | Explicitly documents application after 003; extends `orders` with delivery and customer-acceptance evidence. | HOLD until A2 passes and private-reference/timestamp constraints are tested. |

Important semantic conflict: the malformed `paid_orders` fragment in the current baseline appears to encode a different consent default/constraint from migration 003, whose complete definition requires `customer_consent = true`. Do not merge these fragments by assumption. The canonical table definition and privacy/consent semantics require explicit review.

### Track B — Yatharth identity registry and public projection

| Order | File | Dependency / reason | Gate |
|---|---|---|---|
| B1 | `server/sql/migrations/004_yatharth_genesis_account_registry.sql` | Creates an append-only registry, event records, immutable triggers/view, and reserves the Genesis identifier. It appears to be a separate identity track, not an SRI payment or wallet table. | Separate review and isolated test; no inferred dependency on Track A. |
| B2 | `server/sql/migrations/005_yatharth_public_verification.sql` | Creates `yatharth_accounts`, which the API uses for public verification. It inserts a Genesis record separately from the registry migration. | HOLD until the relationship and consistency rules between the two Genesis records are explicitly reconciled and tested. |

The two files prefixed `004_` are distinct migrations. Alphabetical filename order would place delivery/acceptance before the Yatharth registry, but numeric prefixes alone do not establish a global order. Do not rename, renumber, combine, or execute them based on this document.

## API relation coverage observed

- `client_enquiries`: enquiry submission and readiness checks; baseline relation.
- `orders`: order lifecycle and delivery/acceptance routes; baseline plus Track A3 columns.
- `paid_orders`: payment-proof status/summary route; Track A2.
- `yatharth_accounts`: public Yatharth verification route; Track B2.
- `media_assets`, `ai_agents`, `ai_task_events`, `privacy_requests`, `verification_evidence`: platform routes/services; baseline tables with overlapping definitions in 002.

This is a source-to-schema mapping, not evidence that the deployed database contains these relations or that the routes work end-to-end.

## Missing controls before any execution

1. Identify and correct the canonical baseline in an isolated review candidate; retain source hashes and a line-by-line diff.
2. Resolve duplicate table and index declarations, orphaned SQL fragments, and the `paid_orders` consent-definition conflict.
3. Define a migration ledger/runner policy: unique migration identity, checksum, transaction behavior, locking, repeat-run behavior, and failure recovery. No runner or `schema_migrations` table was found in the inspected source.
4. Write a reviewed explicit order for both tracks and document whether they are independent. Reconcile the duplicate Genesis identity records before B2.
5. Produce backup/restore and rollback or forward-fix procedures. Current deployment documentation does not establish a complete migration rollback plan.
6. Test from an empty disposable PostgreSQL database using the exact PostgreSQL version, then test re-application and an upgrade from a representative prior schema.
7. Verify required relations, columns, indexes, constraints, seed rows, API readiness, enquiry path, private payment-proof path, delivery/acceptance path, and Yatharth verification path.
8. Record command output, database version, test database identity, and cleanup evidence. Never include credentials or private payment/customer evidence in the report.

## Current disposition

- Current baseline: HOLD.
- Track A execution: NOT AUTHORIZED / NOT TESTED.
- Track B execution: NOT AUTHORIZED / NOT TESTED.
- PostgreSQL syntax and integration: NOT VERIFIED; no PostgreSQL execution was performed for this review.
- Migration runner: NOT FOUND in inspected repository source.
- Production database mapping between Neon and Render: NOT VERIFIED.
- Production changes, deployment, merge, customer contact, and payment actions: none.

Income remains NOT VERIFIED. Missing or inaccessible records are not evidence of zero income.
