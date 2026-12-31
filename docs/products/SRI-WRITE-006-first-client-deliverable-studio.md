# SRI-WRITE-006 — First Client Deliverable Studio

**Status:** browser-local enquiry-drafting prototype; not commercially ready  
**Source audited:** `products/concrete/SRI-WRITE-006-first-client-deliverable-studio.html`  
**Source blob SHA:** `603007c6ac3d420d038b370684f77899050d3fb7`  
**Audit basis:** source inspection plus Node.js VM tests using a mocked DOM/browser API. Real Chromium/browser tests remain blocked and unverified.

## Verified features in the current HTML

- Service selection with three displayed pilot-package descriptions and a custom-scope option.
- Enquiry form fields for service, goal, topic, language, word limit, preferred deadline, budget, optional contact, and sources / requirements.
- Native required attributes are present on the goal and topic fields; actual browser-native submission behavior has not been browser-tested.
- Generates a plain-text enquiry draft from the entered fields.
- Displays the generated text using `textContent`.
- Copy action attempts the Clipboard API and provides manual-copy guidance if clipboard access is unavailable or fails.
- TXT export uses a browser-generated Blob and temporary object URL.
- Reset clears the form and restores the initial output message.
- Self-contained HTML with inline CSS and JavaScript; no build step is evident in this file.

## Explicit limitations verified by source inspection

- No connected LLM or automatic research.
- No independent fact verification or citation verification.
- No structured research-report generator or completed customer deliverable.
- No audience, constraints, or revision-allowance form fields.
- No release checklist or checklist counter.
- No print / Save PDF control is present in the current HTML.
- No server persistence, CRM, email/WhatsApp sending, invoicing, checkout, or payment processing is present.
- The page does not record orders, payment settlement, delivery acceptance, or customer feedback.
- Displayed pilot prices and package descriptions are not proof of owner-approved final commercial terms. Other SRI materials have shown inconsistent package/price descriptions; do not quote, publish, or alter prices until one canonical owner-approved schedule exists.

## Reproducible test plan and execution record

Fixed synthetic test brief:
- Service: Research Summary
- Goal: Prepare a concise overview of website security for a small business
- Topic: Website Security for Small Businesses
- Language: Hindi
- Word limit: 800 words
- Deadline: leave blank
- Budget: 999
- Contact: qa@example.invalid
- Sources / requirements: one public test URL

**Execution environment:** Node.js VM executing the inline JavaScript extracted from the source HTML, with mocked DOM and browser APIs. The locally reconstructed HTML was checked against the Git blob SHA above. The harness is not a browser and cannot prove browser rendering or real platform permissions.

| ID | Test | Result |
|---|---|---|
| WR006-T01 | Topic field has native required attribute | PASS — static HTML assertion |
| WR006-T02 | Goal field has native required attribute | PASS — static HTML assertion |
| WR006-T03 | Complete brief contains all fields and enquiry disclaimer | PASS — Node VM/mock DOM, 9/9 markers |
| WR006-T04 | Blank optional fields use fallback text | PASS — Node VM/mock DOM |
| WR006-T05 | Clipboard success path calls writeText with generated draft | PASS — mocked Clipboard API |
| WR006-T06 | Clipboard rejection shows manual-copy guidance | PASS — mocked rejected Clipboard API |
| WR006-T07 | TXT export creates text/plain Blob and named download | PASS — mocked Blob and anchor |
| WR006-T07b | Download object URL is revoked after click | PASS — mocked URL API |
| WR006-T08 | Reset handler clears generated output and draft | PASS — mocked form/reset |
| WR006-T09 | HTML-like input is output through textContent, not innerHTML | PASS — Node VM/mock DOM |
| WR006-T10 | No fetch/XHR/WebSocket call or form action found | PASS — static source inspection only |
| WR006-T11 | Responsive auto-fit/minmax grid rule exists | PASS — static CSS assertion; no viewport rendering test |
| WR006-T12 | Labels have matching control IDs | PASS — static HTML assertion; no keyboard/focus test |

**Node VM result:** 13 checks passed, 0 failed. This count includes T07b, the additional object-URL revocation check.

### Browser test status — BLOCKED / NOT VERIFIED

A Playwright attempt using the installed Chromium binary was blocked by the execution environment's administrator policy on both localhost and file navigation. Therefore these have **not** been verified in a real browser:
- Native required-field submission behavior.
- Real clipboard permission success/denial.
- Actual downloaded file content in browser.
- Mobile/desktop rendered layout and horizontal overflow.
- Keyboard focus visibility and complete keyboard operability.
- Browser network traffic.

Do not report the Node VM checks as browser tests or claim mobile/browser compatibility from them.

## Release and commercial-readiness gates

Passing the Node VM checks is not sufficient. Before any commercial-ready claim:
1. Run and record real browser tests on supported desktop/mobile browsers.
2. Confirm a real customer-ready output can be produced with documented human fact-checking and source-rights review.
3. Approve one canonical scope, language, word limit, turnaround, revision policy, exclusions, support/refund terms, and price.
4. Verify a workable enquiry → written quote/approval → payment proof → delivery → acceptance/support process.
5. Complete privacy, security, accessibility, and customer handoff review.
6. Obtain owner approval before publication, pricing changes, customer contact, checkout/payment setup, or production deployment.

**Classification:** PROTOTYPE. The HTML is an enquiry-drafting tool, not a connected sales system or an automated research service.
