# SP-0001 production-route reconciliation — acceptance and regression plan

Date: 20 December 2026
Status: TEST PLAN ONLY — tests not yet executed
Branch: `qa/sp-0001-calculator-v2-candidate`
Production files remain unchanged.

## Objective

Validate the two actual SRI calculator implementations separately before any release decision:
1. `products/concrete/SP-0001.html`
2. `products/production/sp-0001.html`

The isolated candidate `qa-candidates/sp-0001-basic-calculator-v2.html` is a reference implementation only. Passing tests against it do not count as tests of either production route.

## Baseline source identities

- Concrete module SHA: `b99bec681463170013944e822bc5f9b6adfe8cb4`
- Production launch page SHA: `9f8c1ec8734efe63384f9e28e699033c8e1b1f1a`
- Public listing SHA: `a11a07b043bbf1a881760f8cdba13fc8936c6d3c`
- Isolated candidate SHA: `189a809f970c2361506ee682bb9450ad0a7fd9f8`

## Required automated regression cases — each production route separately

| ID | Input / action | Expected result |
|---|---|---|
| R01 | 10 + 5 | 15 |
| R02 | 10 - 5 | 5 |
| R03 | 10 * 5 | 50 |
| R04 | 10 / 5 | 2 |
| R05 | 10 % 5 | 0 |
| R06 | denominator 0 for division | clear validation error; never NaN/Infinity |
| R07 | denominator 0 for remainder | clear validation error; never NaN/Infinity |
| R08 | empty first operand | clear validation error |
| R09 | empty second operand | clear validation error |
| R10 | whitespace-only operand | clear validation error |
| R11 | non-numeric text | clear validation error |
| R12 | Infinity / NaN-like input | reject as non-finite |
| R13 | extremely large operands causing overflow | reject non-finite result |
| R14 | negative operands | mathematically correct result |
| R15 | decimal operands | correct floating-point result with documented display precision |
| R16 | unknown operation value | reject unsupported operation |
| R17 | repeated calculations | each result updates correctly; no stale result |
| R18 | keyboard activation / Enter where supported | same result as button activation |
| R19 | reload | page remains functional; no persistent user data claimed |
| R20 | 320px mobile viewport | controls/results remain visible and usable |
| R21 | 200% zoom / large text | no clipped controls or inaccessible result |
| R22 | keyboard-only navigation | visible focus and logical order |
| R23 | screen-reader status announcement | result/error announced accessibly |
| R24 | offline/network inspection | calculator works without external runtime script |
| R25 | console inspection | no uncaught runtime errors |

## Route-specific structural assertions

### Concrete module
- Verify actual DOM IDs and event wiring match the handler.
- Verify textarea input contract is explicit and user-visible.
- Remove or repair references to absent `#a` / `#b` controls.
- Verify output is inserted as text, not interpreted HTML.

### Production launch page
- Verify `#a`, `#b`, and `#op` wiring.
- Remove or guard unrelated generic handlers that reference absent controls.
- Remove the QRCode.js CDN runtime dependency or document and approve the dependency, licence, integrity and offline limitation.
- Ensure calculator behavior does not depend on the QR code script loading.

## Test evidence rules

- Run tests against the exact two production source files copied into an isolated test fixture; do not silently substitute the QA candidate.
- Record exact source SHA, browser/version, viewport, test count, pass/fail, console errors, and external requests.
- Chromium, Firefox, and WebKit are required for automated browser coverage if available.
- Physical Android testing remains a separate manual gate; emulator/browser tests do not equal physical-device acceptance.
- Accessibility automation does not replace keyboard and assistive-technology review.
- PDF/print is not applicable to the calculator's core function unless a customer deliverable is later defined.

## Release gates (all required)

1. Both production routes pass the applicable regression tests.
2. No unresolved critical/high defects.
3. Third-party dependency and licence review completed.
4. Rights/provenance review completed.
5. Physical Android and accessibility checks recorded.
6. Customer deliverable, scope, support, correction window and final price approved by owner.
7. Human release approval recorded.

Until every gate is evidenced, status remains **NOT READY FOR SALE / NOT APPROVED FOR PRODUCTION**. No merge, production deployment, listing change, buyer contact, payment, or dispatch is authorised by this test plan.
