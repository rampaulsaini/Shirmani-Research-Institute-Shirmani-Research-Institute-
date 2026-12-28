# SRI G4 Hindi PDF Rendering Test — 2026-12-28

**Status:** PARTIAL PASS — desktop-rendered Hindi PDF visually legible; mobile-reader and cross-device tests NOT TESTED.
**Purpose:** Close the previously untested Hindi/Devanagari PDF rendering check using only the existing fictional QA fixture.

## Test fixture and environment

- Source: existing internal synthetic Hindi/English sample; no customer or confidential content.
- DOCX created with python-docx 1.2.0.
- PDF conversion: LibreOffice Writer 25.2.3.2 (headless export).
- PDF inspection: Poppler `pdfinfo`, `pdftotext`, and `pdftoppm`.
- Available font: Noto Sans Devanagari installed on the test host; Writer's rendered page visually showed correctly shaped Devanagari glyphs.
- Output: one-page Letter PDF, tagged, unencrypted.

## Results

| Check | Result | Evidence / limit |
|---|---|---|
| DOCX creation | PASS | File created from synthetic fixture. |
| DOCX reopen/read-back | PASS | Prior G4 check; content parsed. |
| PDF export | PASS | LibreOffice exported a one-page PDF without error. |
| Hindi glyph rendering | PASS (desktop render only) | Rendered page image visually inspected; Devanagari conjuncts and vowel marks appear legible, with no missing-glyph boxes. |
| Hindi text extraction | PASS with formatting caveat | `pdftotext` recovered Hindi text; extraction inserted a spacing artifact before one danda punctuation mark. Visual page itself appeared correct. |
| English text extraction | PASS | English sample recovered. |
| Page count / encryption | PASS | One page; not encrypted. |
| Android/mobile PDF reader | NOT TESTED | No device/app test performed. |
| Other office suites/printers | NOT TESTED | No compatibility claim. |
| Customer delivery | NOT TESTED | No file sent or published. |

## Decision

This test upgrades only the Hindi PDF desktop-rendering sub-check from NOT TESTED to PASS (desktop render only). G4 remains PARTIAL overall because mobile-reader display, cross-suite fidelity, tracked changes/comments, and actual customer delivery remain untested. G2/G3 language quality and independent review are separate gates and are not upgraded by this file-format test.

No public page, Take App listing, price, payment configuration, customer communication, deployment, or production data was changed.
