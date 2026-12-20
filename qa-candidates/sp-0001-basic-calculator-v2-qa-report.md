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
