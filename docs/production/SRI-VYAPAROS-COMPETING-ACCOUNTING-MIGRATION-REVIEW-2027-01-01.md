# SRI VyaparOS — Competing Accounting Migration Review

**Date:** 2027-01-01  
**Review ref:** `96b8a0abe4b0e2761394d0b944b649281f7bc542`  
**Scope:** Static source review only; no shared database was accessed or changed by this review.

## Findings

### 1. Two independent accounting-core migrations now exist

| Candidate | Git blob SHA | Tables | Current manifest state |
|---|---|---|---|
| `server/sql/migrations/005_vyaparos_accounting_core.sql` | `ce4f3bf30a3aeb3fa017e8e1e9d67fcc96ef2975` | `businesses`, `business_memberships`, `accounting_periods`, `accounting_accounts`, `journal_entries`, `journal_lines` | Registered as `sri.vyaparos.accounting-core.005.v1`; review pending |
| `server/sql/migrations/010_vyaparos_accounting_core.sql` | `2d588b0517f8748fd340cfc2f684bfb0da643d12` | `businesses`, `business_members`, `accounting_periods`, `chart_of_accounts`, `journal_entries`, `journal_lines` | Not present in the candidate manifest |

These are not alternate filenames for the same schema. They disagree on table and column contracts:
- Membership table: `business_memberships` versus `business_members`.
- Chart table: `accounting_accounts` versus `chart_of_accounts`.
- Period fields: `period_name/start_date/end_date` versus `period_code/starts_on/ends_on`.
- Journal header totals are absent in 005 and explicit in 010.
- Journal line currency is absent in 005 and explicit in 010.

Both migrations use `CREATE TABLE IF NOT EXISTS` for overlapping table names. Applying one after the other does not migrate or reconcile the first schema into the second. It can leave the first table definitions in place while the second candidate's functions/triggers expect different columns or related tables. Their separate disposable tests do not establish safe combined execution.

### 2. Migration manifest inventory no longer matches the source tree

At this review ref:
- Recursive Git tree contains **17 tracked `.sql` files**.
- Candidate manifest declares **15**.
- Manifest has one registered VyaparOS accounting migration (005); migration 010 and the newer `server/sql/tests/vyaparos_accounting_core.review.sql` are not represented in the manifest inventory/exclusions.

The manifest-integrity workflow explicitly compares the tracked SQL count and excluded-file inventory against the manifest. The current static mismatch is therefore an expected gate failure unless the manifest/inventory or source tree is reconciled. This is a static prediction, not a claim that the workflow has already failed.

### 3. Test workflows are isolated, not a migration-selection decision

- `vyaparos-accounting-persistence-review.yml` tests migration 005 on disposable PostgreSQL 16 and 18.
- `vyaparos-accounting-postgres-review.yml` tests migration 010 on disposable PostgreSQL 16 and 18.
- Each workflow tests its own candidate independently. Neither proves that both can be installed together or that one has been selected as the canonical production schema.

At the time of this review, the 010 workflow run `53093560269` was in progress and the 005 workflow run `53093565115` was queued. No result is inferred from these states.

## Decision gate

**Do not apply either accounting migration to Neon, Render, or another shared environment. Do not merge or deploy this PR on the strength of isolated disposable tests.**

Before any shared persistence work:
1. Select exactly one canonical accounting schema and migration identity.
2. Quarantine the other candidate as a non-executable reference, or write and test a deliberate forward migration if an existing shared schema ever requires it.
3. Rebuild the migration manifest from the complete tracked SQL inventory; include or explicitly classify every SQL file and recompute exact-byte checksums.
4. Add a disposable test proving the selected path from a clean baseline, replay, rollback/failure recovery, and restore.
5. Keep the API integration gate separate: a passing SQL schema test does not wire the Node API to the ledger or prove tenant authorization at every endpoint.

## Safety and commercial boundary

This is review-only evidence. No production database migration, data write, merge, deployment, customer communication, pricing change, or publication was performed. VyaparOS remains a development candidate, not a verified sale-ready accounting product. No statutory, tax, GST, or audit-compliance claim is made.
