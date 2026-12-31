# SRI VyaparOS — Canonical Ledger Selection & Integration Gate

Date: 2026-12-31  
Branch: `review/sri-vyaparos-foundation-2026-12-31`  
Decision scope: compare the two existing in-memory implementations and inspect the current API entrypoint. Review-only; no source module was deleted or modified.

## 1. Decision

Select `server/src/accounting/ledger.js` as the **canonical Phase A domain-engine candidate**.

Keep `server/src/vyaparos-ledger.js` as a legacy reference/prototype for now. Do not delete or merge it until a full reference/import audit and compatibility decision are complete.

This is a source-architecture decision only. It does not mean the chosen module is integrated into the running API or ready for production.

## 2. Evidence-based comparison

| Capability | `accounting/ledger.js` | `vyaparos-ledger.js` |
|---|---|---|
| Monetary representation | Integer minor units | Integer minor units |
| Calendar date validation | Real ISO date | Real ISO date |
| Journal balancing | Yes | Yes |
| Explicit business/tenant on posting | Yes | No |
| Account ownership validation | Yes, checks account business | No tenant model |
| Inactive-account rejection | Yes | No active flag |
| Entry number | Required | Not implemented |
| Actor and posted timestamp | Required, timestamp validated | `postedAt: null` |
| Payload hash | SHA-256 | JSON string held in memory |
| Idempotency | Business-scoped key + payload conflict | Ledger-local key |
| Reversal exact inverse validation | Yes | Builds inverse from stored original |
| Second reversal prevention | Yes | Yes, within process memory |
| Trial balance | Business-scoped, date filters | Whole in-memory ledger only |
| Profit & Loss | Yes | No |
| Balance Sheet | Yes, cumulative through end date | No |
| Durable storage / DB transaction | No | No |
| Multi-user / tenant isolation | No, domain checks only | No |

The selected module is closer to the reviewed accounting contract, especially for business scope, account ownership, entry metadata, exact reversal checks and financial reports.

## 3. API integration status

The current `server/src/index.js` entrypoint imports Express, PostgreSQL, auth, validation and governance modules. It does not import either ledger implementation. The current server package runs `src/index.js` as its API start command and runs tests separately via `node --test test/*.test.js`.

Therefore:
- The new ledger module is not reachable through a customer-facing accounting API route.
- The 80-test CI result proves automated repository tests, not an API workflow.
- No chart-of-accounts, journal, posting, reversal, trial-balance, P&L or balance-sheet API has been exposed.
- No SQL accounting schema or transaction layer exists.

## 4. Important limits / follow-up tests before integration

The selected module remains a pure in-memory domain candidate. Before API integration, add tests or explicit contract decisions for:
1. Duplicate account codes within one business.
2. Malformed account objects and missing/invalid account business IDs.
3. Payload canonicalization and idempotency behavior when entry IDs/numbers or posting metadata differ but the financial payload is identical.
4. Closed-period and financial-year enforcement (currently specified but not implemented).
5. Report behavior for contra balances and abnormal account-side balances.
6. Reversal date/period policy and reversal actor metadata.
7. Currency precision and decimal-string parsing at the API boundary.
8. Authorization: caller's authenticated membership must determine business scope; never trust a client-supplied business ID alone.
9. Database transaction tests proving header + lines + idempotency + audit event commit atomically.
10. Concurrent duplicate requests and tenant isolation at SQL constraint level.

Do not add accounting routes until the tenant/membership model and database migration history are reconciled, and do not allow the API to accept arbitrary caller-selected `postedBy` values.

## 5. Next safe work

1. Preserve the selected domain module and legacy module unchanged.
2. Add targeted domain tests for the gaps above, on the review branch only.
3. Inspect all server source and test references before any legacy deletion.
4. Complete SQL baseline/migration reconciliation on a disposable PostgreSQL environment.
5. Design business membership, chart of accounts, journal header/lines, period controls and append-only accounting audit constraints.
6. Add transaction and concurrency integration tests before any production consideration.

## 6. Non-actions

No source module was changed or removed. No accounting API route was added. No SQL was executed or applied. No production database, deployment, merge, price, public listing or customer data was changed. PR #4076 remains draft and unmerged.

**Status:** Canonical domain-engine candidate selected; legacy prototype retained; customer-facing accounting integration NOT IMPLEMENTED; persistence NOT IMPLEMENTED; commercial readiness and income NOT VERIFIED.


## 7. Latest CI snapshot

The latest verified PR merge-preview run is [52998684183](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/52998684183): **80/80 tests passed**, 0 failed, 0 cancelled, 0 skipped; `npm run check` succeeded. PR head: `09761445e41695c2af85c8293a4f676c5050f48b`; checked-out merge-preview commit: `151627e8a1293fc97e2a4931cd4c31aa50d5389f`.

This remains Node repository CI only. It does not change the decision that accounting API integration and PostgreSQL persistence are not implemented.
