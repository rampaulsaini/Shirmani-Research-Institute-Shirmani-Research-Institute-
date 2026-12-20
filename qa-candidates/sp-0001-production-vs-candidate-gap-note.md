# SP-0001 production source vs isolated QA candidate — gap note

Assessment date: 20 December 2026
Base inspected: `main` at `65aeb0dea93528a475906a6182b1b7009a01d2c8`
Scope: static comparison only; no production file modified.

## Files and exact source identities

- Main concrete catalogue module: `products/concrete/SP-0001.html`
  - Blob SHA: `b99bec681463170013944e822bc5f9b6adfe8cb4`
- Production launch page: `products/production/sp-0001.html`
  - Blob SHA: `9f8c1ec8734efe63384f9e28e699033c8e1b1f1a`
- Public listing page: `products/live/sp-0001/index.html`
  - Blob SHA: `a11a07b043bbf1a881760f8cdba13fc8936c6d3c`
- Separate isolated QA candidate: `qa-candidates/sp-0001-basic-calculator-v2.html`
  - Branch: `qa/sp-0001-calculator-v2-candidate`
  - Blob SHA: `189a809f970c2361506ee682bb9450ad0a7fd9f8`

## Static findings on the main concrete module

The main concrete module is a browser-local arithmetic calculator. It displays a textarea with id `in`, an operation selector with id `op`, and a Calculate button. Its handler parses the first two whitespace-separated values from the textarea. It also reads element IDs `a` and `b`, but those input elements are not present in this page; the fallback to textarea tokens is what supplies the operands.

Static checks confirmed:
- textarea `in`: present;
- separate inputs `a` and `b`: absent;
- selector `op`: present;
- handler reads `in`, `a`, `b`, and `op`;
- no explicit finite-number validation found;
- division by zero is specially handled as `DIV0`;
- modulo by zero is not specially guarded and can produce `NaN`.

This does not prove all calculator usage fails. It identifies robustness and maintainability gaps in the production catalogue implementation that require runtime regression testing and correction before commercial release.

## Important separation: QA candidate is not production

The separate QA candidate is a rewritten, isolated calculator implementation with its own controls and 18/18 Chromium assertions in the earlier recorded run. It is not the same file as the main catalogue module or production launch page. Its tests do not certify the production files and do not constitute a production deployment.

## Commercial disposition

- Product exists as a public catalogue/listing and browser module.
- Public listing itself tells buyers to confirm the demo, deliverables, final price, delivery date, support and payment terms before ordering.
- Production page says dispatch is `NO`.
- A generated catalogue entry, price, QC code, visual, QR, or successful isolated candidate test does not establish a completed saleable product.
- **SP-0001 remains NOT READY FOR SALE / NOT APPROVED FOR PRODUCTION** pending reconciliation of the production source with the QA candidate, runtime tests against the exact customer-facing route, Android/device acceptance, accessibility checks, rights/dependency review, support/delivery definition, and owner release approval.

## Next safe technical action

Create a versioned production-reconciliation candidate that either replaces the legacy calculator module with the tested implementation or proves equivalence through tests against the exact production route. Keep it isolated on a QA branch. Do not merge, deploy, publish, alter public price, or dispatch without owner approval.
