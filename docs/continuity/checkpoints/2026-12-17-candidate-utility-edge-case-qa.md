# Checkpoint — Candidate Utility Product Edge-Case QA
Date: 2026-12-17
Branch: `public/sri-work-history-register`
PR #3912: open, draft, unmerged.

## Reviewed
- SP-0001 Calculator — `products/production/sp-0001.html`, source SHA `9f8c1ec8734efe63384f9e28e699033c8e1b1f1a`
- SP-0002 Text Counter — `products/production/sp-0002.html`, source SHA `76f4d38a67d90c432560a61fbc9a36c6bb09c5b2`
- SP-0004 JSON Inspector — `products/production/sp-0004.html`, source SHA `b563de427f56a4cf9ece949db61007c634f2ed1c`

## Findings
- Calculator: no required-field/finite-number validation; empty inputs silently become zero; remainder by zero and invalid/overflow values serialize as null; no decimal precision policy.
- Text Counter: counts UTF-16 code units rather than user-perceived Unicode graphemes; blank input reports one line; CRLF/trailing-newline semantics are undefined; word count is whitespace-token based.
- JSON Inspector: JSON.parse wrapper only; UI says JSON or CSV but CSV is not parsed; parse diagnostics are discarded; invalid data still labelled PRODUCED; no size/schema/duplicate-key validation.
- Shared: generic JSON output only; no copy/download/history or user guide in sampled source; QR relies on external CDN; product-demo relative link is broken.
- No actual browser/mobile/accessibility/runtime test was performed.

## Release decision
All three remain BLOCKED / NOT RELEASE-READY. They are possible repair candidates, not approved sale items. No source code, catalogue, price, dispatch, payment, deployment or outreach changed.

## Report
`docs/architecture/SRI-CANDIDATE-UTILITY-PRODUCTS-EDGE-CASE-QA-2026-12-17.md`
Report commit: `b136dddb3e84c2004bdcf0b1def996eb2f1b3c66`

## Next
Obtain owner approval before code changes. Then implement fixes in a separate review branch, add unit tests, and perform actual desktop/Android browser and accessibility validation before any commercial offer.
