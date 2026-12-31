# SRI VyaparOS — canonical engine usage audit

Date: 2026-12-31  
Branch: `review/sri-vyaparos-foundation-2026-12-31`  
Scope: read-only inspection of all tracked `server/src` JavaScript modules and the two ledger test files at the current branch head.

## 1. Runtime import/reference findings

The server source modules inspected were:
- `server/src/index.js`
- `server/src/governance-policy.js`
- `server/src/validation.js`
- `server/src/accounting/ledger.js`
- `server/src/vyaparos-ledger.js`

No import, require, or runtime call to either ledger engine was found in `index.js`, `governance-policy.js`, or `validation.js`. The API server therefore does not currently expose either accounting engine as an application workflow.

Test references:
- `server/test/accounting-ledger.test.js` imports `../src/accounting/ledger.js`.
- `server/test/vyaparos-ledger.test.js` imports `../src/vyaparos-ledger.js`.

Thus both engines are currently exercised as isolated in-memory test implementations. The newer `accounting/ledger.js` is the preferred domain-engine candidate; `vyaparos-ledger.js` is legacy test/prototype code. This audit does not authorize deleting or rewriting the legacy file: before removal, inspect all repository-wide references, documentation, scripts, and external consumers.

## 2. Product boundary

Neither implementation is connected to:
- an HTTP/API route or authenticated user session;
- a persistent database transaction;
- a business/membership tenant boundary;
- a durable chart of accounts or journal-number allocator;
- a customer-facing user interface;
- a verified import/export, backup/restore, or concurrent posting workflow.

The newer engine's `postJournal` is a pure validation/result operation. It returns a journal object; it does not durably commit a journal. Unit tests are not evidence of a deployed accounting application.

## 3. Latest CI evidence at audit time

Current review branch head: `4a99fe25b11ae6cf4909b964fb106b62f17d3718`.

Node.js tests and syntax check:
- workflow run: [53000295261](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/53000295261)
- tests: 84
- pass: 84
- fail: 0
- skipped: 0
- `npm run check`: passed (`node --check src/index.js`)

Other completed checks on the same commit included CodeQL, source safety, static analysis, health, and repository hygiene; Supabase Preview was skipped. These are repository checks, not accounting persistence, usability, security certification, or commercial-readiness evidence.

## 4. Recommended architecture sequence

1. Keep `server/src/accounting/ledger.js` as the single domain-engine candidate.
2. Keep both implementations unchanged until repository-wide reference audit is complete.
3. Define the business/member authorization boundary before adding any accounting endpoint.
4. Implement database-backed posting as a single PostgreSQL transaction: validate tenant-scoped accounts, lock/serialize the idempotency key and journal number, insert header and lines, enforce balanced totals, and commit atomically.
5. Add immutable posted-entry and reversal constraints, period locks, tenant-scoped reports, and audit evidence.
6. Only then add authenticated API routes and a minimal customer-facing workflow.
7. Test concurrent duplicate submissions, cross-tenant access denial, rollback after injected failure, migration replay, backup/restore, and browser/mobile workflows in non-production environments.

## 5. Non-actions and status

No source code was modified by this audit. No legacy implementation was deleted. No SQL was applied. No customer data was accessed or written. No deployment, merge, pricing, publication, or customer communication occurred.

**Status:** one preferred in-memory domain-engine candidate; no accounting runtime integration; no accounting persistence; no commercial readiness; income NOT VERIFIED.
