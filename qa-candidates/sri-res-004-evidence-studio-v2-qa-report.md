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

- 20 Chromium checks passed; retain run evidence and rerun after any code change.
- Test on an actual Android device and additional desktop browser engines.
- Manually inspect print/PDF layout on a real browser and device.
- Human reviewer must open and verify sources, check claim-source traceability, quotations, translations, dates and figures.
- Confirm rights/provenance, customer scope, support, owner-approved price, payment and fulfilment process.
- Obtain explicit owner release approval.

## Decision

**NOT READY FOR SALE — NOT APPROVED FOR PRODUCTION.** This is a structured research-pack worksheet, not automated research, fact-checking, source verification, hosted AI, or a completed research service. No main-branch file changed; no deployment, publication, listing, customer contact, payment, or dispatch occurred.


## Cross-browser expansion (added 2026-12-20)

The QA workflow has now been expanded from Chromium-only to a three-engine matrix: Chromium, Firefox and WebKit. Each engine runs the same 20 functional/safety/responsive checks (60 check executions total when all three matrix jobs complete). The Chromium 20/20 result above remains valid for the earlier workflow revision. **Firefox and WebKit results are pending; the expanded matrix must complete successfully before cross-browser compatibility is claimed.** At the last inspection, all three matrix jobs were still at the GitHub checkout step and no matrix test results had been produced. The matrix is desktop/headless browser testing and does not replace physical Android-device testing or manual PDF visual inspection.
