# SP-0004 Bounded Processing — Static QA Note

Status: STATIC REVIEW ONLY — NOT READY FOR SALE — NOT PRODUCTION APPROVED.

## Reviewed candidate
- Branch: `qa/sp-0004-json-tool-v1`
- File: `qa-candidates/sp-0004-json-tool-v1.html`
- Candidate file SHA after bounded-processing change: `5c7bfdb3f3056b82439b9f652abab4369dc75724`
- Change commit: `87718b3e067051fe0baf1eb5f56720464de12b0d`

## Changes inspected
- Input is rejected above 2,000,000 JavaScript string code units, with a visible safe-limit error.
- Parsed-value inspection uses an explicit stack, not recursive traversal.
- Structure inspection stops above 100 nesting levels.
- Structure inspection stops above 100,000 parsed values.
- JSON serialization is wrapped so serialization errors become a visible status message.
- Source edits continue to invalidate prior output and summaries.
- Download still appends the anchor, clicks it, removes it, and delays object-URL revocation by 1 second.
- Static source scan found no `eval(`, `.innerHTML`, `fetch(`, `XMLHttpRequest`, or `WebSocket` use in this candidate.

## Limits and caveats
- These are defensive processing bounds, not a promise that every 2 MB JSON document will be fast on every device.
- `JSON.parse` itself runs before the parsed-value depth/node inspection; browser engine behavior for extremely deep inputs must be tested.
- The 100-level / 100,000-value thresholds are provisional QA limits and may need adjustment after real-device measurements.
- Clipboard permissions, file download behavior, keyboard accessibility, mobile layout, and performance have not been runtime-tested.
- No customer data, upload, server processing, storage, or external network request is implemented in this candidate.

## Static checks performed
- Exact candidate file fetched back from GitHub after commit.
- Confirmed the 2,000,000-character input bound.
- Confirmed 100-level nesting bound.
- Confirmed 100,000-value bound.
- Confirmed iterative stack traversal and absence of recursive `walk`.
- Confirmed serialization guard.
- Confirmed input-change invalidation and delayed object-URL revocation.
- Confirmed absence of the listed dynamic-code, HTML injection, and network APIs.

## Runtime status
- Browser tests executed: NONE.
- Desktop/mobile device tests executed: NONE.
- Performance tests executed: NONE.
- Independent reviewer sign-off: NONE.
- READY_FOR_SALE: NOT GRANTED.
- Production merge/deploy/publication: NOT performed.

## Required next tests
- Run acceptance tests J01–J16 in a real browser.
- Include valid 1 MB JSON, input above 2 MB, nesting just below/above 100, and values just below/above 100,000.
- Verify that blocked inputs do not freeze the page and do not leave stale output.
- Verify repeated downloads, clipboard fallback, keyboard navigation, and mobile layout.
