# SRI-RES-004 — Physical Android and Print/PDF Acceptance Protocol

Date: 2026-12-20
Candidate branch: `qa/sri-res-004-evidence-studio-v2`
Candidate file: `qa-candidates/sri-res-004-evidence-first-research-deliverable-studio-v2.html`
Candidate file blob SHA: `62d96bcac9aa5e075a4fa2ca1bf6caa0d2d172f3`

## Purpose

Close two release-gate areas not established by the automated Chromium/Firefox/WebKit workflow:
1. real Android-device behaviour; and
2. visual and content integrity of an actual browser-generated PDF.

This protocol is a test plan. It does not claim either test has been performed or passed.

## Test setup and evidence

- Use the exact candidate file blob SHA above, not the production route and not a later unrecorded copy. The SHA is the Git blob identity, not the downloaded file's SHA-256.
- Record Android device model, Android version, browser name/version, date, viewport/orientation and tester.
- Keep test content synthetic; do not enter confidential client or personal information.
- Capture screenshots of the form, generated output, validation state and PDF pages.
- Record any browser console errors, clipped text, missing glyphs, broken downloads or unexpected network activity.
- Preserve the generated test PDF and its SHA-256 only if the tester can safely retain it; do not publish test data.

## Android acceptance cases

| ID | Action | Pass condition |
|---|---|---|
| AND-01 | Open exact candidate on physical Android device | Page loads; title and all sections visible |
| AND-02 | Use portrait at default zoom | No horizontal page scrolling; controls fit screen |
| AND-03 | Rotate to landscape and back | Layout remains usable; entered content is retained |
| AND-04 | Enter Hindi and English text, including मात्रा, संयुक्ताक्षर and punctuation | Text remains legible and unchanged in fields/output |
| AND-05 | Leave Topic empty and build | Clear error appears; focus moves to Topic |
| AND-06 | Enter Topic only and build | Clear error appears; focus moves to Research Question |
| AND-07 | Enter required fields and build | Draft output generated; draft and not-verified warnings remain visible |
| AND-08 | Add a complete five-field source line and an incomplete line | First marked USER-ENTERED — NOT CHECKED; second marked INCOMPLETE ENTRY |
| AND-09 | Enter text containing <, >, &, quotes and script-like text | It appears as literal text; no script executes and no markup is created |
| AND-10 | Edit a field after generating, then export | Export reflects latest values, not stale draft |
| AND-11 | Download TXT and JSON | Both files download, open, and contain current text; JSON parses |
| AND-12 | Deny or disable clipboard permission and press Copy | Honest manual-copy fallback is shown; no false success |
| AND-13 | Use keyboard navigation and Android accessibility controls | Labels, focus and action controls remain understandable and operable |
| AND-14 | Inspect network activity while loading and using tool | No external request is initiated by candidate |

## Print / PDF acceptance cases

| ID | Action | Pass condition |
|---|---|---|
| PDF-01 | Generate a representative Hindi-English draft with 3 sources and long sections | All current content appears in preview |
| PDF-02 | Use browser Print / Save as PDF | PDF is produced without blank or missing pages |
| PDF-03 | Inspect first, middle and final pages | Headings, source IDs, text and section order are intact |
| PDF-04 | Inspect long URLs and long unbroken strings | Text wraps; no content is clipped outside page |
| PDF-05 | Inspect Hindi glyphs, punctuation and symbols | No missing-glyph boxes, corrupted मात्रा or substitution |
| PDF-06 | Inspect page breaks | Headings are not stranded; sections remain readable |
| PDF-07 | Inspect print output for controls | Buttons, form controls and non-print notices are hidden as intended |
| PDF-08 | Compare PDF against on-screen output | No missing sections, stale values or unintended edits |
| PDF-09 | Rebuild after editing and print again | PDF contains latest draft only |
| PDF-10 | Open saved PDF in a second viewer | File opens and text remains selectable/readable |

## Failure handling

- Any failure is recorded with case ID, exact reproduction steps, browser/device version, screenshot and severity.
- Do not patch the production file. Fix only the isolated QA candidate, create a new commit, and rerun the full automated cross-browser suite against the changed candidate.
- A failed case blocks the relevant release gate until fixed and retested.
- If physical Android or PDF testing cannot be performed, record it as NOT TESTED, not PASS.

## Release gate status at protocol creation

| Gate | Status |
|---|---|
| Automated desktop browser suite | PASS — latest run [50602913058](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/50602913058): 84/84 assertions (28/28 each in Chromium, WebKit and Firefox), no failed assertions. Earlier run 50601925985: 75/75. |
| Physical Android | NOT TESTED — user/device evidence required |
| Real PDF visual inspection | NOT TESTED — exported PDF and page screenshots required |
| Human source/claim review of customer sample | OPEN |
| Rights/provenance review | OPEN |
| Customer scope, support and fulfilment | OPEN |
| Owner-approved price and explicit release approval | OPEN |

## Additional automation evidence (2026-12-20)

- Automation Completeness Gate run [50602040094](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/50602040094) completed successfully.
- It enumerated and validated 124 GitHub Actions workflow files and emitted `AUTOMATION_COMPLETENESS=PASS`.
- This is a workflow-file completeness/YAML audit, not proof that all workflows execute, that a persistent worker is continuously running, or that external income sources are connected.


## Expanded cross-browser evidence (2026-12-20)

- Candidate workflow revision: `.github/workflows/sri-res-004-evidence-studio-v2-qa.yml`, blob SHA `a4462ce0b4c51d29342c26d53bfcf49880b5ab90`.
- Tested candidate commit: `27dce0e814b34546289c037856e70249db1f489a`.
- GitHub Actions run [50602913058](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/50602913058) completed with overall conclusion `success`.
- Job logs independently report Chromium 28/28, WebKit 28/28 and Firefox 28/28; each reports an empty failures array. Total: 84/84 automated assertions across the three browser engines.
- Added coverage includes Hindi text retention, literal hostile-looking input handling, and mobile landscape overflow. The network assertion is accurately labelled as no external network requests; it does not prove absence of all possible API/browser-access code paths.
- This automated pass does not replace physical Android testing, PDF visual inspection, human review, rights review, or commercial readiness checks. Those gates remain open/NOT TESTED as above.

## Commercial boundary

Even if all device and PDF tests pass, this candidate remains a browser-local research-pack structure/evidence-ledger worksheet. It does not perform research, browse or verify sources, fact-check claims, or deliver a completed research report. Any customer offer must describe only the actual worksheet capability, unless a separately scoped human research service is genuinely performed and reviewed. No sale, listing, customer contact or production release is authorised by this protocol.

## Latest candidate revision — print layout correction (20 Dec 2026)

- Candidate commit: `6888989d8b23d306313f476100f4105e5acdbf61`
- Candidate Git blob SHA: `62d96bcac9aa5e075a4fa2ca1bf6caa0d2d172f3`
- Change: print stylesheet now suppresses brief/source/analysis form sections, retains the introductory boundary note, draft output and human release checklist, and allows output to flow across printed pages.
- GitHub Actions run #10: `50603676781` — completed successfully.
- Chromium: 28/28 assertions passed; failures 0; external requests 0.
- Firefox: 28/28 assertions passed; failures 0; external requests 0.
- WebKit: 28/28 assertions passed; failures 0; external requests 0.
- Total: 84/84 automated assertions passed across three browser engines.
- The automated print check verifies print CSS visibility/white background and that the print action invokes the browser print function. It does **not** inspect a physical PDF's pagination, font rendering, Hindi glyphs, page breaks or Android Chrome output.
- Physical Android Chrome test: NOT TESTED.
- Actual exported PDF visual inspection: NOT TESTED.
- Independent human reviewer and rights/licensing review: PENDING.
- Commercial status: NOT READY FOR SALE; no customer acceptance or settled income evidenced.
