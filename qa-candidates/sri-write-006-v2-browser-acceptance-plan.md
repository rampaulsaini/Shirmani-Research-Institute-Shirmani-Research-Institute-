# SRI-WRITE-006 v2 — Browser Acceptance Plan

**Candidate:** qa-candidates/sri-write-006-deliverable-studio-v2.html  
**Candidate commit:** 5154fb0f7ed4996bb77f8909d9abb4a7b9ab2eea  
**Candidate blob SHA:** 684ca4c6682d52ed36c08eed1233804a5633c2bf  
**Status:** TEST PLAN ONLY — no browser tests executed; not a release approval.

## Manual test matrix

| ID | Test | Input / action | Expected result | Evidence to retain |
|---|---|---|---|---|
| T01 | Required fields | Leave objective, scope and summary blank; Generate | Draft blocked with clear missing-field message | Screenshot + browser/version |
| T02 | Basic draft | Fill objective, scope and summary; Generate | Structured output includes entered fields and disclaimer | Screenshot + exported TXT |
| T03 | Source ledger | Add source, enter title, URL, date, grade, note; Generate | Source appears in generated output with all fields | Screenshot + JSON export |
| T04 | Multiple sources | Add at least 3 sources; fill; Generate | All non-empty source rows appear in order | JSON export |
| T05 | Empty source row | Leave all source fields blank; Generate | Empty row omitted from source ledger | JSON export |
| T06 | QA checklist | Toggle each of 8 boxes | Counter updates from 0/8 to 8/8 and selected labels appear in output | Screenshots at 0, 1, 8 |
| T07 | Copy | Generate, then Copy with clipboard permission | Text copied; fallback guidance if permission denied | Manual paste verification |
| T08 | TXT export | Generate, Download TXT | UTF-8 text file downloads and contains all entered content | Downloaded file + SHA256 |
| T09 | JSON export | Generate, Download JSON | Valid JSON parses and includes source rows, QA count and disclaimer | JSON parse result + file |
| T10 | Print / PDF | Generate, Print / Save PDF | Browser print dialog opens; preview is readable | PDF or screenshot + browser/version |
| T11 | Mobile layout | Test narrow viewport and Android browser | Fields/buttons usable; no horizontal overflow | Screenshot + viewport/device |
| T12 | Desktop layout | Test current desktop browser | Responsive grid and controls usable | Screenshot + browser/version |
| T13 | No network transmission | Open DevTools Network, interact with form, generate/copy/export | No requests carrying form data; document any browser-generated non-app traffic separately | HAR or Network screenshot |
| T14 | XSS resilience | Enter HTML/script-like text into objective/source fields | Output renders as plain text; no script executes | Screenshot + console log |
| T15 | Reset / reload behavior | Reload after entry | No server persistence; entered content is not silently claimed saved | Screenshot |

## Static checks already performed

After creating the candidate, the repository file was fetched again and checked for: source ledger, findings, exactly 8 QA checkbox inputs, TXT export, JSON export, print handler, explicit no-AI/no-web-verification disclaimer, textContent-based output rendering, and absence of fetch/XMLHttpRequest/WebSocket calls. All these source-presence checks returned true. These are static source checks, not runtime/browser test results.

## Release gate

- T01–T15 executed on at least one desktop and one Android/mobile browser; record exact versions.
- No critical defects; all exported files open and parse correctly.
- Network inspection supports the local-only claim.
- Human review confirms every customer-facing claim and source attribution.
- Owner approves canonical price, final scope, terms, privacy notice and release.
- Rights/provenance and MIT licence scope reviewed.
- Only after all gates pass may the candidate be considered for a controlled production integration. No merge/deploy/publication is authorised by this test plan.
