# SRI VyaparOS accounting persistence schema — review record

Date: 2027-01-01  
Review branch: `review/sri-vyaparos-foundation-2026-12-31`  
Candidate migration: `server/sql/migrations/010_vyaparos_accounting_core.sql`  
Disposable test: `server/sql/tests/vyaparos_accounting_core.review.sql`  
Workflow: `.github/workflows/vyaparos-accounting-postgres-review.yml`

## Scope delivered

A review-only PostgreSQL schema candidate adds six accounting tables:

- `businesses` — business/tenant root and default currency.
- `business_members` — business membership with OWNER, ADMIN, BOOKKEEPER and VIEWER roles.
- `accounting_periods` — business date windows with OPEN/CLOSED state.
- `chart_of_accounts` — business-scoped account codes, types and currencies.
- `journal_entries` — business journal headers, entry numbering, idempotency key, payload hash, period, status and posting audit fields.
- `journal_lines` — debit/credit rows with composite business/account/currency references.

Database guards currently aim to enforce:
- A journal line cannot reference an account from another business (composite foreign key).
- Journal line currency must equal its journal header currency.
- Inactive accounts cannot receive new lines.
- Posting requires an active OWNER, ADMIN or BOOKKEEPER member.
- A journal can be posted only inside an OPEN period whose date range contains the entry date.
- Deferred constraints require at least two posted lines, non-zero balanced debit/credit sums, and header totals equal to line totals.
- Reversal targets must already be POSTED, use the same currency, and the reversal lines must exactly invert the original lines by line number.
- One reversal per original journal is enforced by a partial unique index.
- Posted headers and lines cannot be updated or deleted.
- A CLOSED accounting period cannot be reopened by this schema.

## Test execution and observed status

The PostgreSQL 16 and 18 workflow first installed the review baseline and prerequisite platform migrations successfully. The accounting migration installed and replayed successfully, and the six-table/five-trigger inventory checks passed.

Initial run `53093446565` failed in the scenario test because the first version of the line guard raised a custom "unknown account" check error before the composite foreign key could report a cross-business reference. This was a test/design issue, not a migration syntax failure. The guard was revised so unknown/cross-business/wrong-currency references fall through to the composite foreign key, while inactive accounts still fail explicitly.

A rerun for the revised migration and expanded scenario file is queued as workflow run `53093560269`:
https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/53093560269

**Do not treat the initial failed run as a pass. The corrected rerun has not yet completed at the time of this record.**

## Important limitations — not ready for live use

1. This is a schema candidate only. No API endpoint, repository/transaction adapter, journal-posting service or accounting reports are connected to it.
2. Application authentication and authorization must validate the caller's active business membership on every read/write. No Row Level Security policies are included in this candidate.
3. Business creation must atomically create the creator's OWNER membership; the schema does not yet provide a controlled creation procedure.
4. Accounting period overlap prevention and a governed period-close/reopen workflow are not implemented.
5. Chart-of-account metadata history and controls against changing account type/currency after historical postings need a separate audit design.
6. Concurrency tests for duplicate idempotency keys, reversal races, membership suspension and period closing are not yet included.
7. The pure JavaScript ledger engine still does not persist journals; its safe-integer and account-scoping rules must be reconciled with PostgreSQL bigint and composite business/account keys.
8. No live Neon or Render database was modified, and the exact Render database target remains unverified.

## Safety and commercial status

The migration is confined to a review branch and disposable GitHub Actions PostgreSQL instances. No shared database migration, merge, deployment, public release, customer contact, pricing or payment action occurred.

**Classification: schema candidate under disposable test; API/persistence integration NOT IMPLEMENTED; commercial readiness NOT VERIFIED; settled SRI income NOT VERIFIED.**
