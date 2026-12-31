# SRI VyaparOS — Ledger engine reference audit

Date: 2026-12-31  
Branch: `review/sri-vyaparos-foundation-2026-12-31`  
Scope: read-only reference scan of all 19 tracked JavaScript source/test files under `server/src` and `server/test` on this branch. No source code was changed.

## 1. Findings

Two independent pure in-memory accounting implementations exist:

| Module | Shape | Direct references found |
|---|---|---|
| `server/src/accounting/ledger.js` | Pure functions: `postJournal`, `createReversal`, `buildTrialBalance`, `buildProfitAndLoss`, `buildBalanceSheet` | Imported by `server/test/accounting-ledger.test.js` only |
| `server/src/vyaparos-ledger.js` | Stateful in-memory `LedgerEngine` class | Imported by `server/test/vyaparos-ledger.test.js` only |

The 19-file scan found no import or runtime call to either engine from `server/src/index.js` or the other inspected API modules/tests. The two implementations are therefore not wired into the current HTTP API based on this scan.

## 2. Recommended canonical boundary

Use `server/src/accounting/ledger.js` as the canonical domain-engine candidate for Phase A, subject to the acceptance gates below.

Reasons:
- Explicit business identifier and account ownership checks on every journal line.
- Report APIs require explicit business scope.
- Uses integer minor units and safe-integer overflow checks.
- Pure functions make validation and deterministic unit testing straightforward.
- Explicit immutable posted result, idempotency payload hash, reversal link and posted-only reports.
- Includes Trial Balance, P&L and Balance Sheet functions, while the legacy class has only a Trial Balance.

This is a review recommendation, not a production architecture approval. The chosen module is still an in-memory pure domain layer; it does not provide durable storage, multi-user concurrency, authorization, atomic database transactions, period locks or tenant isolation at the persistence boundary.

## 3. Legacy module disposition

Do not delete `server/src/vyaparos-ledger.js` or its test in this change. Keep them as a clearly labelled legacy comparison fixture until:
1. the canonical engine contract is signed off;
2. every unique invariant covered by the legacy tests is mapped to the canonical test suite;
3. any missing invariant is added and tested;
4. the API/application service is designed separately around a persistent transaction boundary; and
5. a later review change removes the duplicate implementation and its obsolete test.

No production API integration should be inferred from either test import.

## 4. Acceptance gaps before persistence

- The canonical module accepts `accounts` and `existingEntries` arrays from its caller; it does not load or lock them from a database.
- The caller is responsible for durable idempotency and unique entry-number constraints.
- Account IDs are currently checked for duplicate values across the entire supplied account array, not scoped only to one business. Confirm whether IDs are globally unique by design or change to a composite business/account key before persistence.
- Financial-period closure and backdated-entry rules are not implemented.
- Actor identity is supplied as `postedBy`; authorization is not performed by this module.
- Reversal rules are pure in-memory validation and are not concurrency-safe.
- There is no SQL adapter, transaction wrapper, migration, database integration test or API route for posting.
- The test suite uses synthetic fixtures only; no customer data is present.

## 5. Test evidence boundary

The latest recorded Node CI run [52994410417](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/52994410417) passed 78 tests for its tested code revision. That is unit/syntax CI evidence only. This read-only reference scan is not a new test run and does not prove runtime integration.

## 6. Non-actions

No source code was edited. No legacy module was deleted. No API route was added. No database schema or migration was applied. No production data, customer contact, price, deployment or merge was changed.

**Decision for next review step:** retain `server/src/accounting/ledger.js` as the single canonical Phase A domain candidate; keep `server/src/vyaparos-ledger.js` quarantined as legacy test reference; design the application/persistence adapter only after the migration baseline and tenant model gates are satisfied.
