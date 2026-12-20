# SP-0001 route-by-route production source vs isolated QA candidate — corrected gap note

Assessment date: 20 December 2026
Base inspected: `main` at `65aeb0dea93528a475906a6182b1b7009a01d2c8`
Scope: static source inspection only. No production file modified; no browser runtime test performed in this assessment.

## Exact files and identities

- Main concrete catalogue module: `products/concrete/SP-0001.html`
  - Blob SHA: `b99bec681463170013944e822bc5f9b6adfe8cb4`
- Production launch page: `products/production/sp-0001.html`
  - Blob SHA: `9f8c1ec8734efe63384f9e28e699033c8e1b1f1a`
- Public listing page: `products/live/sp-0001/index.html`
  - Blob SHA: `a11a07b043bbf1a881760f8cdba13fc8936c6d3c`
- Isolated QA candidate: `qa-candidates/sp-0001-basic-calculator-v2.html`
  - Branch: `qa/sp-0001-calculator-v2-candidate`
  - Blob SHA: `189a809f970c2361506ee682bb9450ad0a7fd9f8`

## Route-by-route findings

### A. Concrete catalogue module — `products/concrete/SP-0001.html`

- Uses textarea `#in` and operation selector `#op`.
- Handler also reads `#a` and `#b`, but those elements are absent from this file. The fallback to the first two textarea tokens is used.
- No explicit finite-number validation was found.
- Division by zero is specially handled as `DIV0`.
- Remainder by zero is not guarded and can yield `NaN`.

### B. Production launch page — `products/production/sp-0001.html`

Correction to any earlier shorthand: this page DOES contain numeric inputs `#a` and `#b`; its calculator handler's `aEl`, `bEl`, and `op` references are defined. It is inaccurate to say those two input elements are missing from this production launch page.

Remaining static issues:
- No explicit finite-number validation before arithmetic.
- Remainder by zero is not guarded and can yield `NaN`.
- The page loads QRCode.js from a third-party CDN, so it is not fully self-contained/offline and makes an external script request.
- Other handler functions refer to element IDs not present in this page; these do not form part of the calculator UI, but indicate generic handler code has been carried into this page.

### C. Public listing page — `products/live/sp-0001/index.html`

- It is a catalogue/marketing page, not the calculator implementation.
- It explicitly tells buyers to confirm the demo, deliverables, final price, delivery date, support and payment terms before ordering.
- It provides enquiry links; the page itself does not prove a customer order, payment, delivery, or acceptance.

### D. Isolated QA candidate

- It is a separate implementation and does not automatically replace or certify either production route.
- Its earlier recorded Chromium run passed 18/18 assertions.
- Candidate has explicit empty-input, finite-number, divide-by-zero, remainder-by-zero, and non-finite-result checks, plus a 10-entry calculation history and clipboard fallback.
- Those candidate assertions are not tests against the concrete catalogue module or production launch page.

## Commercial disposition

SP-0001 remains **NOT READY FOR SALE / NOT APPROVED FOR PRODUCTION**. Static findings do not prove that the calculator always fails; they identify robustness and dependency issues that need route-specific runtime tests and remediation. A generated catalogue page, price, QC code, QR, demo asset, or isolated candidate test is not proof of a completed saleable product.

## Next safe action

Create a versioned reconciliation candidate that explicitly covers BOTH the concrete module and production launch route, removes generic dead handlers and third-party runtime dependency where feasible, and includes regression tests against the exact customer-facing routes. Keep all changes isolated on a QA branch. Do not merge, deploy, publish, change public price, dispatch, or contact buyers without owner approval.
