# SRI VyaparOS — Ledger implementation reference audit

Date: 2026-12-31  
Branch: `review/sri-vyaparos-foundation-2026-12-31`  
Audit type: static read-only inspection of tracked server source and tests. No source code was changed.

## Scope and evidence

Inspected these exact tracked files on the review branch:

- `server/src/accounting/ledger.js`
- `server/src/vyaparos-ledger.js`
- `server/src/index.js`
- `server/test/accounting-ledger.test.js`
- `server/test/vyaparos-ledger.test.js`
- `server/package.json`

The server source tree contains 20 JavaScript/JSON files at this revision. The two ledger test files import their respective implementation modules directly.

## Findings

### 1. `server/src/accounting/ledger.js` — preferred domain candidate

- Exports pure functions: `postJournal`, `createReversal`, `buildTrialBalance`, `buildProfitAndLoss`, and `buildBalanceSheet`.
- Accepts explicit business-scoped account/journal inputs and validates cross-business account references.
- Uses integer minor currency units.
- The functions validate and return domain objects; they do not write to PostgreSQL.
- The only confirmed direct import found in the inspected server tree is `server/test/accounting-ledger.test.js`.

### 2. `server/src/vyaparos-ledger.js` — legacy in-memory engine

- Exports a stateful `LedgerEngine` class with in-memory account and entry collections.
- Its own source explicitly states that it is not a database, multi-user ledger, or statutory accounting product.
- The only confirmed direct import found in the inspected server tree is `server/test/vyaparos-ledger.test.js`.
- Its behavior and API differ from the pure-function domain module.

### 3. Runtime integration

- `server/src/index.js` imports Express, PostgreSQL Pool and existing platform modules.
- No accounting ledger module import, accounting journal route, trial-balance route, P&L route, or balance-sheet route was found in this runtime entrypoint.
- Therefore neither ledger implementation is established as an application-backed accounting feature in the inspected API runtime.

## Decision

For new accounting work, use `server/src/accounting/ledger.js` as the sole domain-contract candidate. Do not add new functionality to the legacy `LedgerEngine` API.

Do not delete `server/src/vyaparos-ledger.js` or its tests in this step. Before removal, complete a repository-wide reference search (including browser/public assets, scripts, workflows and documentation examples), preserve any still-useful test vectors, and confirm no external consumer depends on the legacy export.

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
