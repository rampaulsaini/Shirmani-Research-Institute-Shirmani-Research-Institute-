# SRI-RES-004 v2 — Android manual acceptance checklist

Date: 2026-12-20
Candidate branch: `qa/sri-res-004-evidence-studio-v2`
Candidate file: `qa-candidates/sri-res-004-evidence-first-research-deliverable-studio-v2.html`
Automated desktop browser evidence: 75/75 checks passed in Chromium, Firefox and WebKit; run `50583823142`.

## Status

**PENDING — physical Android device test not yet performed.** Desktop viewport emulation is not an Android device test. Do not mark any item passed without testing it on a physical device and recording device model, Android version, browser/version, date and evidence.

## Test procedure

1. Open the candidate HTML from the QA branch on an Android device using a trusted local download/open flow. Do not publish it to the production site just to test it.
2. Record device model, Android version, browser name/version, screen size and orientation.
3. Confirm the page loads without a blank screen, missing controls or console-visible error if developer tools are available.
4. At portrait width, scroll through every section. Confirm no clipped fields, overlapping buttons, sideways page scrolling or unreadable text.
5. Rotate to landscape and back. Confirm controls remain reachable and entered text is retained.
6. Leave Topic and Research Question empty; attempt generation. Confirm generation is blocked and the first missing field is brought into view.
7. Enter a topic and question. Add one complete source line and one incomplete source line. Generate a draft; confirm the incomplete source is visibly flagged and no source is claimed to have been independently checked.
8. Edit a field after generating. Confirm the old draft is invalidated and exports reflect only the latest inputs.
9. Enter harmless script-like text such as `<img src=x onerror=alert(1)>` in a text field. Confirm it appears as literal text and does not execute.
10. Export TXT and JSON. Open each downloaded file with an appropriate Android viewer/editor and verify readable, current content and filenames.
11. Deny clipboard permission if the browser offers that control. Confirm a clear fallback message appears; do not assume clipboard success.
12. Trigger Print / Save as PDF if available. Inspect the saved PDF for cut-off text, missing sections, broken page breaks and legibility.
13. Repeat in a second Android browser if available.
14. Capture screenshots of key results and record any failures. Redact personal data before adding evidence to the public repository.

## Result record

- Device model: PENDING
- Android version: PENDING
- Browser/version: PENDING
- Date/time: PENDING
- Portrait/layout: NOT TESTED
- Landscape/layout: NOT TESTED
- Required-field validation: NOT TESTED
- Source ledger and incomplete flag: NOT TESTED
- Safe literal-text rendering: NOT TESTED
- TXT export: NOT TESTED
- JSON export: NOT TESTED
- Clipboard-denied fallback: NOT TESTED
- Print/PDF visual inspection: NOT TESTED
- Second Android browser: NOT TESTED
- Evidence links: NONE

## Release decision

Physical Android acceptance remains an open release gate. Even after Android checks pass, independent source/claim review, rights/provenance, customer scope, support, owner-approved pricing, payment/fulfilment process and explicit owner release approval remain necessary.

**Current decision: NOT READY FOR SALE — NOT APPROVED FOR PRODUCTION.**
