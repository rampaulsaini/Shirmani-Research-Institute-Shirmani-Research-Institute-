# SRI VyaparOS — Ledger implementation reference audit

Date: 2026-12-31  
Branch: `review/sri-vyaparos-foundation-2026-12-31`  
Audit type: static read-only inspection of the complete tracked server source and test tree. The reference audit did not mutate source code; a separate, documented report-validation hardening change followed it.

## Scope and evidence

Inspected these exact tracked files on the review branch:

- `server/src/accounting/ledger.js`
- `server/src/vyaparos-ledger.js`
- `server/src/index.js`
- `server/test/accounting-ledger.test.js`
- `server/test/vyaparos-ledger.test.js`
- `server/package.json`

The server tree contains 20 JavaScript/JSON files: five source modules, fourteen test files and the package manifest. All five source modules and all fourteen test files were checked for either ledger module path or exported symbol references. The two ledger test files import their respective implementation modules directly; no other server source or test file contains a ledger import/reference.

## Findings

### 1. `server/src/accounting/ledger.js` — preferred domain candidate

- Exports pure functions: `postJournal`, `createReversal`, `buildTrialBalance`, `buildProfitAndLoss`, and `buildBalanceSheet`.
- Accepts explicit business-scoped account/journal inputs and validates cross-business account references.
- Uses integer minor currency units.
- The functions validate and return domain objects; they do not write to PostgreSQL.
- The only direct import found across the complete tracked server tree is `server/test/accounting-ledger.test.js`.

### 2. `server/src/vyaparos-ledger.js` — legacy in-memory engine

- Exports a stateful `LedgerEngine` class with in-memory account and entry collections.
- Its own source explicitly states that it is not a database, multi-user ledger, or statutory accounting product.
- The only direct import found across the complete tracked server tree is `server/test/vyaparos-ledger.test.js`.
- Its behavior and API differ from the pure-function domain module.

### 3. Runtime integration

- `server/src/index.js` imports Express, PostgreSQL Pool and existing platform modules.
- No accounting ledger module import, accounting journal route, trial-balance route, P&L route, or balance-sheet route was found in this runtime entrypoint.
- Therefore neither ledger implementation is established as an application-backed accounting feature in the inspected API runtime.

## Decision

For new accounting work, use `server/src/accounting/ledger.js` as the sole domain-contract candidate. Do not add new functionality to the legacy `LedgerEngine` API.

Do not delete `server/src/vyaparos-ledger.js` or its tests in this step. Before removal, complete a repository-wide reference search (including browser/public assets, scripts, workflows and documentation examples), preserve any still-useful test vectors, and confirm no external consumer depends on the legacy export.

## 31 Dec follow-up — report boundary hardening

After the reference audit, the canonical domain module received a separate review-branch change:

- Report start/end dates must be real ISO calendar dates; reversed date ranges are rejected.
- Report input collections are checked as arrays.
- Trial Balance, P&L and Balance Sheet aggregate totals use safe-integer accumulation and fail closed on overflow.
- Two new automated tests cover invalid/reversed report ranges and aggregate overflow.

Exact code/test evidence:
- Engine blob SHA: `12affa954e78ca2b0e9ebbff8da4502e456e8f60`.
- Test blob SHA: `ef84fc6e038fd9f7d7f43cfc7ffe56ff76989cf4`.
- CI run [52997916867](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/52997916867): 80/80 tests passed, 0 failed; entrypoint syntax check succeeded.

The implementation remains pure/in-memory. Neither engine is connected to the API runtime or PostgreSQL. The complete server-tree reference scan is not a repository-wide or external-consumer proof; the legacy module remains in place.

## What this audit does not prove

- It is a bounded static inspection of the server tree, not a proof that no references exist anywhere in the full repository or external integrations.
- It does not test PostgreSQL persistence, transactions, concurrent posting, tenant authorization, restore, backups, tax rules, statutory reports or real business workflows.
- It does not make VyaparOS commercially ready.

## Next gate

1. Run a repository-wide tracked-file reference search for both module paths and exported symbols.
2. Define the accounting API contract around the pure domain module without exposing it publicly yet.
3. Build the database transaction/persistence adapter only after migration history and disposable PostgreSQL baseline validation are resolved.
4. Add tenant authorization and concurrent-posting tests before any production integration.

**Status:** one preferred domain candidate identified; runtime accounting integration not found in inspected API entrypoint; database persistence absent; no merge, deployment, migration or customer data operation performed.
