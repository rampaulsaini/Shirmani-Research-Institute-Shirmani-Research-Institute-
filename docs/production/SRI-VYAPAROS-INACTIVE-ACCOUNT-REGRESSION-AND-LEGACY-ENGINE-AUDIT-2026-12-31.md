# SRI VyaparOS — inactive-account posting regression and legacy-engine reference audit

Date: 2026-12-31  
PR: #4076 — draft, open, unmerged  
Branch: `review/sri-vyaparos-foundation-2026-12-31`

## 1. Verified regression in the selected domain engine

A source review found that `accountIndex()` rejected the entire chart of accounts if any account had `isActive === false`, even when the journal did not reference that account. This is too broad: an inactive account must be blocked as a posting target, but its presence in the business's chart must not prevent unrelated postings to active accounts.

### Review-branch correction
- Moved the inactive-account rejection from chart indexing into per-journal-line validation.
- The validator now rejects an inactive account only when a journal line actually references it.
- Added a regression test: a journal to active Cash and Sales accounts succeeds while an unused Retired account remains in the chart.
- The existing test that attempts to post to an inactive Cash account continues to require `INACTIVE_ACCOUNT`.

Exact source blob SHAs:
- `server/src/accounting/ledger.js`: `910bb734ab33cd41c455ca9f6973b5e565c38691`
- `server/test/accounting-ledger.test.js`: `14f92cf86e4c0b415aa1708d6007331ef33ac2dc`

Commit containing the regression test: `9b55a62945bb569506d3adc223b1c31238037793`.

## 2. CI result for the corrected code

Node CI run [52999979493](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/52999979493) completed successfully for code commit `9b55a62945bb569506d3adc223b1c31238037793`, tested in the PR merge preview against base commit `aa1e28e34a428716261f75d94612d63d830ebb40`:
- 83 tests, 83 passed, 0 failed, 0 cancelled, 0 skipped.
- `npm run check` completed successfully.
- This is the first passing Node CI evidence that includes the inactive-account regression test and source correction.
- The later branch-head commit `2dffa2bac7a458788fe017a794e62a5cdc2f4bc0` only adds this audit document; it does not change the tested engine or test files.

## 3. Legacy engine usage/reference scan

Read-only scan covered all files in `server/src/` and `server/test/` from the review branch:
- The API entrypoint `server/src/index.js` does not import either ledger engine or expose accounting routes.
- No production module under `server/src/` imports `server/src/vyaparos-ledger.js`.
- `server/test/vyaparos-ledger.test.js` imports `LedgerEngine` solely to exercise its isolated legacy prototype.
- The newer `server/src/accounting/ledger.js` is exercised by `server/test/accounting-ledger.test.js`.
- Other scanned API and test modules contained no references to either engine.

This is a repository-local static reference audit, not proof about external consumers or untracked copies. Keep the legacy file and its tests for now; do not delete it or assume it is a live product API. The API does not yet integrate the new accounting domain engine.

## 4. Correction to an earlier review note

A preliminary concern that `safeSum()` rejected negative P&L values was withdrawn after re-reading the implementation: it checks safe-integer overflow but does not prohibit signed totals. The existing synthetic P&L test demonstrates positive income, expense and net result. No defect was recorded from that preliminary suspicion.

## 5. Current boundary and next gate

- Inactive-account chart regression: code and test updated on the review branch; CI pending.
- Canonical candidate remains `server/src/accounting/ledger.js`.
- Legacy engine remains isolated and not integrated into the API.
- PostgreSQL accounting persistence, tenant membership, accounting routes, concurrent posting and user-facing workflows are not implemented.
- No migration, production database write, merge, deployment, pricing, publication or customer communication was performed.
- Commercial readiness, statutory/GST compliance, customer demand, sales and settled income remain **NOT VERIFIED**.

Next action: continue the separate read-only schema/migration parser and tenant-persistence design gates. The engine regression correction now has passing Node CI evidence, but it remains an in-memory prototype until persistence, authorization and full workflow gates pass.
