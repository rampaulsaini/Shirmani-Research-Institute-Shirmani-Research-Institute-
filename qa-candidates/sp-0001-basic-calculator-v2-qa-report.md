# SP-0001 Basic Calculator v2 — Isolated QA Candidate Report

Date: 2026-12-20  
Branch: `qa/sp-0001-calculator-v2-candidate`

## Why this candidate was selected

SP-0001 is catalogue family "Counting & Math", engine "calculator". Its production HTML (main blob `9f8c1ec8734efe63384f9e28e699033c8e1b1f1a`) exposes a basic two-number calculator UI, while the same page also contains unrelated generic handlers for text, SEO, JSON, visual briefs, planning, research, packaging, quantum-inspired output and a simple game. Those extra handlers are not evidence of a complete specialist product. The production page also loads QRCode.js from an external CDN and carries `DISPATCH:NO`.

Catalogue metadata describes SP-0001 as `CATALOG_READY` / `READY_FOR_QC`, at ₹99 with ₹79 offer price. These are catalogue declarations, not verified sale readiness, independent QA or customer acceptance. Existing live listing itself tells buyers to confirm the actual demo, deliverables, price, delivery, support and payment terms before ordering.

## Candidate created

File: `qa-candidates/sp-0001-basic-calculator-v2.html`  
This is a separate QA candidate, not a production replacement.

Candidate scope:
- Two finite numeric inputs and five ordinary arithmetic operations.
- Empty-input and divide/remainder-by-zero handling.
- Non-finite result guard.
- Display rounded to 12 significant digits, with IEEE-754 precision limitation disclosed.
- Clear action, recent 10-result history, Enter-key calculation, optional copy with graceful fallback.
- Accessible live result status and textContent-only output.
- No external script or network/API dependency.

## Static source checks

Candidate fetched back from the branch and checked:
- HTML5 document structure: PASS
- No external script tag: PASS
- No fetch/XHR/WebSocket/EventSource references: PASS
- Output uses textContent: PASS
- Empty input guard: PASS
- Divide/remainder by zero guard: PASS
- Finite input/result checks: PASS
- Floating-point precision limitation disclosed: PASS
- Clipboard fallback text present: PASS
- aria-live status present: PASS
- History bounded to 10 items: PASS

Candidate blob SHA: `189a809f970c2361506ee682bb9450ad0a7fd9f8`.

## Runtime acceptance still required

Not run: real browser execution, desktop/mobile layout, keyboard/screen-reader behavior, actual clipboard permission behavior, calculation oracle tests, reload/history behavior, cross-browser tests, and security review. Static source checks are not runtime QA.

Required test cases:
1. 10 + 5 = 15; 10 − 5 = 5; 10 × 5 = 50; 10 ÷ 5 = 2; 10 % 5 = 0.
2. Negative values, decimal values, and zero operands.
3. Blank first or second field; malformed or non-finite input; very large finite inputs whose operation overflows.
4. Divide by zero and remainder by zero produce clear errors and no stale copyable result.
5. Clear resets fields, result, history, copy state and focus.
6. Enter key calculates; focus order and visible focus remain usable.
7. Copy succeeds when permission exists and gives a usable fallback when it does not.
8. History shows newest first and never exceeds 10.
9. Narrow mobile viewport, desktop viewport, zoom and keyboard-only operation.
10. Verify no unexpected network requests and no unsafe HTML injection.

## Commercial decision

**NOT READY FOR SALE. NOT APPROVED FOR PRODUCTION.** This is a basic calculator candidate, not an advanced calculator, financial/tax calculator, scientific calculator or spreadsheet product. No buyer match is claimed. No product price is approved by this QA work.

No production file changed. No PR opened/merged, no deployment, listing, payment action, or customer contact.

## Additional executable logic checks (Node.js + DOM mock)

A Node.js harness exercised a local copy of the candidate's inline script with lightweight DOM element mocks. This tests event wiring and state transitions in a simulated DOM; it is **not a real browser engine** and does not validate layout, rendering, browser number-input behavior, accessibility APIs or actual device behavior.

Results: **16/16 passed**:
1. Addition: 10 + 5 = 15.
2. Subtraction: 10 − 5 = 5.
3. Multiplication: 10 × 5 = 50.
4. Division: 10 ÷ 5 = 2.
5. Remainder: 10 % 5 = 0.
6. Negative operand calculation.
7. Decimal operand calculation.
8. Division by zero guard.
9. Remainder by zero guard.
10. Empty input guard.
11. Overflow result guard.
12. History capped at 10.
13. Clear resets inputs/history/copy state and focuses first input.
14. Enter-key calculation.
15. Clipboard success path.
16. Clipboard-denied fallback path.

A headless Chromium invocation was attempted in this execution environment but did not complete; real Chromium browser/device acceptance therefore remains NOT RUN. The Node harness used a local source copy of the candidate logic and should be rerun against the checked-in file in a proper browser automation environment before commercial qualification.

## Isolated real-browser acceptance workflow

Added `.github/workflows/sp-0001-calculator-browser-qa.yml` on this QA branch. It uses GitHub-hosted Ubuntu + Chromium/Playwright, read-only repository permissions, serves only the candidate from localhost, blocks/records external requests, and checks arithmetic, invalid inputs, history cap, clear, keyboard Enter, live-status semantics and mobile horizontal overflow (18 assertions). It does not publish, deploy, merge, contact customers, or modify production.

Workflow commit: `be822240607f72f88dc64f54a62e3daa268e7bf3`.
Workflow URL: https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/blob/qa/sp-0001-calculator-v2-candidate/.github/workflows/sp-0001-calculator-browser-qa.yml

Execution status at report update: no GitHub Actions run was returned for the workflow commit. Therefore the real Chromium tests are **configured but NOT YET EXECUTED**; no browser pass is claimed.


## Superseding browser acceptance update — 2026-12-20

This section supersedes the earlier statements above that Chromium acceptance was not yet executed.

- Corrected workflow commit: `b06aaa00e299b92bc031038906b700a3e8a66a9c`.
- GitHub Actions workflow run: #3, run ID `50575176637`, conclusion `success`.
- Job: `chromium-acceptance`, job ID `156055833931`, conclusion `success`.
- Actual job log output: `passed: 18`, `total: 18`, `failures: []`, `externalRequests: []`.
- Checks exercised: five arithmetic operations; negative and decimal operands; division/remainder by zero; empty input; overflow; history capped at 10; clear resets history and disables copy; Enter key; aria-live polite status; 360px viewport without horizontal overflow; zero external network requests.
- Workflow run: https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/50575176637

This is a successful headless Chromium acceptance run for the isolated QA candidate only. It does not establish real Android-device testing, assistive-technology validation, all real clipboard permission states, cross-browser coverage, independent human review, rights clearance, customer acceptance, operational payment/fulfilment readiness, or sale readiness. No production file, main branch, deployment, listing, payment setting or customer contact was changed.

Commercial decision remains: **NOT READY FOR SALE. NOT APPROVED FOR PRODUCTION.**
