# SRI-RES-004 Evidence-First Research Pack Builder v2 — QA report

Date: 2026-12-20  
Source: `products/concrete/SRI-RES-004-evidence-first-research-deliverable-studio.html` (main SHA `1aa23f84d27417664d7070add45cccda2918a2e5`)  
Candidate: `qa-candidates/sri-res-004-evidence-first-research-deliverable-studio-v2.html`  
Candidate branch: `qa/sri-res-004-evidence-studio-v2`  
Candidate commit: `6406ce12032d12f83c8c24bea8155539ab20d383`  
Browser QA workflow commit: `b7c5c1a63ab590a00be3b92c0d4a3842730b93b9`

## Changes in the isolated candidate

1. Added mandatory Topic and Research Question validation; missing values block generation and focus the first missing field.
2. Added length limits to user-entered fields.
3. Structured source lines into source IDs, title, reference, access date, claim supported, and limitation. Five complete fields are labelled `USER-ENTERED — NOT CHECKED`; incomplete entries are flagged for human review. No URL is opened or validated.
4. Separated source quotation/paraphrase from claims, interpretation, uncertainty/conflicts, and recommendations.
5. Added an explicit tool-boundary statement and draft-only status throughout the output.
6. Added TXT and JSON downloads, clipboard fallback, print stylesheet, and responsive single-column layout for narrow screens.
7. Output is inserted through `textContent`, not parsed as HTML.
8. Input/change events invalidate the prior generated snapshot so exports rebuild from current inputs.
9. No external scripts, network APIs, remote AI, server storage, or customer transmission are used.

## Static acceptance

- Source review confirms all required controls and event handlers are present.
- No `fetch()`, XMLHttpRequest, WebSocket, `eval()`, `new Function`, localStorage, sessionStorage, or IndexedDB usage in the candidate.
- Output uses textContent; no user content is inserted as HTML.
- Source ledger does not claim URL opening or independent verification.
- Browser QA workflow file added: `.github/workflows/sri-res-004-evidence-studio-v2-qa.yml`.

## Browser QA status

An isolated Chromium acceptance workflow was added on the QA branch with 18 checks covering required fields, source parsing and incomplete-entry flags, source/interpretation separation, draft status, script-like text handling, TXT/JSON download filenames, stale-snapshot invalidation, external requests, mobile overflow and live regions.

**PASS — 18/18 Chromium checks completed successfully**, with 0 failures and 0 external requests. GitHub Actions run ID `50582000586`, job ID `156077005255`, run URL `https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/50582000586`. The output log explicitly records `passed: 18`, `total: 18`, `failures: []`, `externalRequests: []`. The checks covered required-field validation, source parsing/flags, separation of source content from interpretation and analysis, draft status, safe text rendering of script-like input, TXT/JSON download event and filenames, invalidation/rebuild after input changes, 360px viewport overflow, and live-region attributes. The run is an isolated Chromium desktop/headless acceptance test; it does not prove Android device behavior, second-browser compatibility, clipboard permission-denied behavior, or actual visual inspection of the printed PDF.

## Remaining release gates

- Expanded 25-check suite passed independently in Chromium, Firefox and WebKit (75/75 matrix executions; see final run below). Rerun after any candidate code change.
- Test on an actual Android device.
- Manually inspect print/PDF layout on a real browser and device.
- Human reviewer must open and verify sources, check claim-source traceability, quotations, translations, dates and figures.
- Confirm rights/provenance, customer scope, support, owner-approved price, payment and fulfilment process.
- Obtain explicit owner release approval.

## Decision

**NOT READY FOR SALE — NOT APPROVED FOR PRODUCTION.** This is a structured research-pack worksheet, not automated research, fact-checking, source verification, hosted AI, or a completed research service. No main-branch file changed; no deployment, publication, listing, customer contact, payment, or dispatch occurred.


## Cross-browser expansion — final result (2026-12-20)

The isolated QA workflow was expanded to Chromium, Firefox and WebKit. The same 20 functional, safety and responsive checks ran in each engine: **60/60 total checks passed**.

- GitHub Actions run ID: `50582372307`
- Run URL: https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/50582372307
- Workflow head commit: `65b4dcbee83db07da34b5cc0d684f9fa30851cb1`
- Chromium job: `156078142995` — `passed: 20, total: 20, failures: [], externalRequests: []`
- Firefox job: `156078142959` — `passed: 20, total: 20, failures: [], externalRequests: []`
- WebKit job: `156078142838` — `passed: 20, total: 20, failures: [], externalRequests: []`
- Final workflow conclusion: `success`; all three jobs completed successfully.

The matrix includes required-field validation, source parsing/flags, source-versus-analysis separation, draft status, safe text rendering, TXT/JSON downloads, stale-snapshot invalidation, network-request monitoring, clipboard permission-denied fallback, print-action invocation, 360px viewport overflow and live-region checks.

These are isolated automated desktop/headless browser tests. They do **not** prove physical Android behavior, accessibility with assistive technology, real-world print/PDF visual quality, independent research correctness, legal rights, commercial readiness, or customer acceptance.


## Expanded cross-browser suite — final result (2026-12-20)

The workflow was expanded from 20 to 25 checks per engine. **All 75/75 executions passed**: Chromium 25/25, Firefox 25/25 and WebKit 25/25. The GitHub Actions run concluded `success` with all three jobs completed successfully.

- Run ID: `50583823142`
- Run URL: https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/50583823142
- Chromium job: `156082577450` — success
- Firefox job: `156082577466` — success
- WebKit job: `156082577164` — success
- Expanded checks add required Research Question validation, optional-field disclosure, actual TXT export content, structured JSON export content, and print stylesheet computed-style assertions.

GitHub Actions job summaries confirm the functional/safety/responsive check step succeeded in all three engines. The run produced no downloadable workflow artifacts. Treat 75/75 as successful automated browser assertions, not proof of physical-device behavior or a human review of the printed output.

## Current release decision

Still **NOT READY FOR SALE — NOT APPROVED FOR PRODUCTION**. Physical Android testing, real print/PDF visual inspection, independent source/claim review, rights/provenance review, customer support and fulfilment readiness, owner-approved pricing and explicit owner release approval remain open. No production release or customer-facing activity is authorised by these test results.
