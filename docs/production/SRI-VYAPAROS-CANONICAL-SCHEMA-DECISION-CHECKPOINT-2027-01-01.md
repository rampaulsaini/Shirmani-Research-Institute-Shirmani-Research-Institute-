# SRI VyaparOS — canonical accounting schema decision checkpoint

**Date:** 2027-01-01  
**PR:** #4076 — OPEN / DRAFT / UNMERGED  
**Reviewed code revision:** `ed08c787e2c375021330456d4a4735fbfa94a14a`  
**Scope:** Read-only source/CI review plus this documentation-only checkpoint. No shared database, deployment, merge, or customer operation was performed.

## Decision for the current review branch

Treat `server/sql/migrations/005_vyaparos_accounting_core.sql` as the **single canonical VyaparOS accounting schema candidate for this PR's API integration tests**. This is a review-branch engineering selection, not approval to apply it to Neon, Render, or any shared database.

Evidence:
- The API services use `business_memberships`, `accounting_accounts`, and period columns `period_name/start_date/end_date`; these match migration 005.
- `server/sql/migrations/005_vyaparos_accounting_core.sql` is registered in `docs/production/SRI-VYAPAROS-MIGRATION-MANIFEST-CANDIDATE-2027-01-01.json` as `sri.vyaparos.accounting-core.005.v1`.
- Migration 005's candidate dependencies are the review baseline B and delivery/acceptance migration 004.
- Migration 010 instead defines `business_members`, `chart_of_accounts`, and `period_code/starts_on/ends_on`. It is incompatible with the current API service SQL contract and is already classified in the candidate manifest as an excluded, competing candidate.

## Quarantine rule for migration 010

Keep `server/sql/migrations/010_vyaparos_accounting_core.sql` and its isolated review fixture/workflow as **non-canonical research artifacts**. Do not run it in the same database as migration 005. Its isolated PostgreSQL test success is useful evidence about that alternative schema only; it does not make it compatible with the 005 API contract. Do not delete or rewrite it in this checkpoint.

## Current CI evidence at this revision

| Gate | Run | Result |
|---|---:|---|
| 005 accounting persistence, PostgreSQL 16 | 53131323222 | PASS |
| 005 accounting persistence, PostgreSQL 18 | 53131323222 | PASS |
| 005 PostgreSQL 18 compatibility | 53131323542 | PASS |
| Non-member HTTP authorization | 53131323162 | PASS |
| Node.js tests and syntax | 53131323163 | PASS |
| CodeQL Actions / JavaScript-TypeScript / Python | 53131323104 | PASS |
| Layered Security static analysis | 53131323209 | IN PROGRESS at checkpoint |
| Alternative migration 010 isolated PG16/18 review | 53131323228 | PASS, alternative schema only |

These runs prove disposable CI scenarios at the reviewed commit. They do not prove historical deployment state, a shared database migration, or production readiness.

## Remaining gates

1. Keep exactly migration 005 as the API-integrated candidate; prevent accidental combined execution with 010.
2. Complete remaining static-analysis/security workflows and review any findings.
3. Reconcile migration history and exact target identity for Neon/Render using read-only evidence; current shared applied state remains NOT VERIFIED.
4. Test business bootstrap, journal posting/list/detail, accounting-period overlap, role denial, non-member isolation, duplicate retries and reversals together against the same clean disposable baseline.
5. Complete restore/recovery and independent accountant review before any customer-facing release.

## Safety and commercial status

No shared SQL was applied. No migration-history record was written. No merge, deployment, public release, pricing, outreach, customer import, or payment was performed. VyaparOS remains a development candidate; GST/statutory compliance, customer acceptance, sale readiness, and settled SRI income remain NOT VERIFIED.
