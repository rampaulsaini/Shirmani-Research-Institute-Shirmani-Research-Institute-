# SRI-RES-002 Claim & Evidence Mapper v2 — QA report

Date: 2026-12-20
Main source inspected: `products/concrete/SRI-RES-002-claim-evidence-mapper.html` (SHA `b283902fb707397c4cd5414c985d24d3738ef5e7`)
Candidate: `qa-candidates/sri-res-002-claim-evidence-mapper-v2.html`
Candidate branch: `qa/sri-res-002-claim-evidence-mapper-v2`
Candidate commit before QA workflow: `66daa4a57c9fc5d32a2676a4395f517ec00c6e0c`
QA workflow: `.github/workflows/sri-res-002-claim-evidence-mapper-v2-qa.yml`
QA workflow commit: `1ffea3777251c13f61622d8004b7e8710ed31af7`

## Why this candidate exists

The existing RES-002 source is a useful browser-local worksheet, but its evidence-state menu includes a user-selectable "VERIFIED — independent review documented" label without capturing reviewer identity, method, date or independent evidence. The candidate removes the VERIFIED option and hardens the tool boundary: no browsing, source authentication, independent verification, truth scoring, hosted AI, external transmission or server storage.

## Candidate behaviour

- Requires a non-empty claim; project and research question remain optional and are explicitly labelled `[Not supplied: ...]` in the output.
- Records source title, reference, date, source support, user-assessed status, limitations/counter-evidence and next review action.
- Defaults to `NOT CHECKED — USER ENTERED`; other statuses remain clearly user-assessed review labels.
- Every generated record states `DRAFT — HUMAN REVIEW REQUIRED` and `NOT VERIFIED BY THIS TOOL`.
- TXT and JSON exports, clipboard fallback and print/save-PDF path.
- Input/change events invalidate the previous snapshot; output uses `textContent`.
- No external scripts, fetch/XHR, local/session storage or remote services are required.

## Static review

The candidate was inspected after creation. It uses a single inline script and CSS, browser-native Blob downloads and print. The source reference is treated as text and never fetched. User-entered text is rendered through `textContent`, not HTML parsing. No evidence is generated from the sample or inferred from a URL.

## Automated browser QA

**PASSED: 84/84 automated browser assertions.** Chromium 28/28, Firefox 28/28 and WebKit 28/28. Each job log reports `failures: []` and `externalRequests: []`. This includes required-claim validation, safe literal rendering, source fields, user-assessed evidence status, draft/not-verified labels, TXT/JSON content and filenames, stale-snapshot invalidation, clipboard-denied fallback, print action and print styles, mobile overflow, live regions and alert semantics.

Run URL: https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/50596150682

## Completed automated browser QA evidence

- Run ID: `50596150682` — conclusion `success`.
- Run URL: https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/50596150682
- Firefox job: `156120528298` — 28/28, success.
- WebKit job: `156120528447` — 28/28, success.
- Chromium job: `156120528483` — 28/28, success.
- All three logs report zero external requests.

## Remaining release gates

- Complete the 28-check cross-browser run and inspect its outcome.
- Test on a physical Android device; desktop viewport emulation is not equivalent.
- Manually inspect real print/PDF output.
- Have a human reviewer verify source authenticity, claim-source support, counter-evidence, dates, quotations and methodology.
- Confirm rights/provenance, dependencies, customer scope, support, owner-approved price and payment/fulfilment.
- Obtain explicit owner release approval.

## Decision

**NOT READY FOR SALE — NOT APPROVED FOR PRODUCTION.** This candidate is a user-entered evidence-recording worksheet, not an independent fact-checker or source-verification engine. No production files were changed, no merge/deployment/publication/listing/customer contact/payment/dispatch occurred.
