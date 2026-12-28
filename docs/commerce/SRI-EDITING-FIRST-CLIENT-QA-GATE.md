# SRI Editing / Proofreading — First-Client QA Gate

**Status:** INTERNAL REVIEW DRAFT — OWNER APPROVED PRICE/CAP; NOT APPROVED FOR PUBLICATION OR SALE  
**Prepared:** 2026-12-27  
**Scope:** First-stage, human-delivered Hindi/English editing and proofreading for micro and small-business buyers.

## 1. Decision

The existing Hindi demonstration shows a plausible small editing improvement, but it does not establish end-to-end service readiness. The owner has selected ₹999 for a maximum of 500 words on 2026-12-27. This resolves the price/word-cap decision only. The service remains **NOT READY** until remaining offer terms and every release gate in this document are evidenced and approved.

Do not describe SRI-WRITE-006 as a connected AI writing product or automated research service. The browser tool is a drafting/enquiry aid; the proposed editing service is human-delivered.

## 2. Existing evidence reviewed

- `editing-proofreading-sample.html`: one self-authored Hindi before/after demonstration. It states that it is not customer work or a testimonial. Its page proposes ₹499 from, up to 700 words.
- `writing-research-services.html`: public service page proposes Editing / Proofreading at ₹999, up to 500 words, one revision, target two working days. It also lists other service prices.
- `services-writing-research.html`: separate service page lists editing, source-based research, and workflow details; prices differ from the other page.
- `revenue/README.md`: internal revenue menu lists editing at ₹499, up to 700 words.
- `income-outreach-kit.md`: says the public service page is canonical, but repeats ₹499 / 700 words and conflicts with the public page's ₹999 / 500 words.
- `SRI-WRITE-006`: prototype / drafting workflow; not proof of a connected AI engine, automated fact-checking, server-backed final delivery, invoicing, or checkout.

## 3. Commercial consistency blocker

Current documents conflict on editing price and scope:

| Source | Proposed price | Word limit |
|---|---:|---:|
| `editing-proofreading-sample.html` | ₹499 from | 700 |
| `revenue/README.md` | ₹499 | 700 |
| `income-outreach-kit.md` | ₹499 from | 700 |
| `writing-research-services.html` | ₹999 | 500 |

Owner approved ₹999 for a maximum of 500 words on 2026-12-27. Turnaround target, revision rule, language handling, file formats, payment/refund/tax terms, capacity, and release remain unconfirmed. Public/internal source alignment and all remaining gates are still required before any quote is issued. All public pages and internal templates must then match exactly.

## 4. Proposed narrow service boundary (for review only)

- Human editing/proofreading of customer-supplied text only.
- One language per order: Hindi or English.
- Maximum word count: **500 words (owner-approved 2026-12-27)**.
- Work: spelling, grammar, sentence clarity, readability, and basic formatting.
- Preserve the customer's meaning; do not add unsupported claims or facts.
- One edited version and one revision limited to the originally agreed brief.
- Delivery target begins only after written scope confirmation and receipt of the complete source material.
- Excludes translation, original article writing, SEO ranking promises, legal/medical/financial advice, academic cheating, fabricated citations, and independent fact verification unless separately scoped and accepted.
- Customer content must be handled privately; do not place confidential material into public samples or unapproved third-party tools.

## 5. Required release gates

A gate is PASS only when evidence is recorded. A plan or a proposed checklist is not a test result.

| Gate | Required evidence | Current state |
|---|---|---|
| G1 Offer consistency | Owner-approved scope and price; every page/template matches | PARTIAL — ₹999 / 500-word cap approved; language and remaining terms pending; public/internal files still conflict |
| G2 Hindi quality | Before/after sample reviewed for grammar, meaning preservation, no invented facts | PARTIAL — existing self-authored demonstration re-reviewed; no independent reviewer |
| G3 English quality | Equivalent English before/after sample reviewed | PARTIAL — one synthetic self-review fixture; no independent reviewer |
| G4 File handoff | Editable DOCX and readable PDF or agreed output format produced and opened successfully | PARTIAL — bilingual DOCX created, reopened, and text-checked; one-page English PDF created and text-extracted; Hindi PDF desktop rendering PASS on 2026-12-28. Android/mobile reader and customer delivery NOT TESTED |
| G5 Delivery process | Brief → written quote/acceptance → source receipt → edit → QC → delivery record tested using dummy material | PARTIAL — intake/scope/edit/QC/local file record simulated; only ₹999 / 500-word price-cap decision is approved, remaining terms are incomplete so quote/acceptance remain on hold; no live backend |
| G6 Capacity/time | A timed dry run demonstrates the promised turnaround is feasible | NOT TESTED |
| G7 Privacy/rights | Intake, retention, deletion, and sample-permission rules documented | PARTIAL — internal draft created; owner approval, transfer/storage controls and dummy deletion test pending |
| G8 Enquiry route | Contact links and form behaviour tested without sending a message or creating a paid order | PARTIAL — source route/safeguards reviewed; Render shows last live deploy 2026-11-09, later deploy attempts failed; no health evidence captured; live health, CORS, persistence, owner inbox and deletion NOT VERIFIED |
| G9 Payment/settlement | Payment instructions and actual settlement verification reviewed; no payment claimed without transaction evidence | NOT TESTED |
| G10 Owner release | Explicit owner approval of offer and publication/release | NOT APPROVED |

## 6. Safe test protocol

A first synthetic content fixture has been added at `docs/commerce/SRI-EDITING-SYNTHETIC-QA-SAMPLES.md`. It contains one short Hindi demonstration re-review and one fictional English editing example. Both are self-reviewed only; neither establishes independent quality, turnaround, file handoff, or sale readiness.

1. Use only invented dummy text or material for which SRI has permission.
2. Create one Hindi and one English editing sample; label both as demonstrations, not customer work.
3. Record original text, edited text, change rationale, word count, time spent, and reviewer checklist.
4. Produce the agreed output file and open it on a desktop-class reader and a mobile reader if available.
5. Simulate the intake and delivery record with dummy details only. Do not submit the live form, contact a prospect, send email/WhatsApp, collect payment, or publish changes.
6. Record PASS / FAIL / NOT TESTED with date and evidence link. Do not turn a missing test into PASS.

### G8 static review record — 2026-12-27

The separate `writing-research-enquiry.html` API-backed form was distinguished from the offline email/WhatsApp draft form and the browser-local SRI-WRITE-006 studio. Source review confirmed the `POST /v1/enquiries` route, consent/contact validation, 8-per-15-minute rate limit, database requirement, lead-only response and owner-only inbox guard. No live POST was made. Production CORS, API health, database persistence, owner inbox access and deletion remain NOT VERIFIED / NOT TESTED. Full record: `SRI-EDITING-G8-ENQUIRY-ROUTE-STATIC-REVIEW.md`.

### G7 draft record — 2026-12-27

An internal privacy/rights handling draft was added at `SRI-EDITING-CLIENT-PRIVACY-RIGHTS-DRAFT.md`. It defines minimum-data intake, sensitive-material exclusions, purpose limitation, rights checks, and proposed deletion handling. This is a draft control design only: storage, access permissions, transfer channel, retention period and deletion have not been operationally tested; owner approval is pending. G7 is PARTIAL, not PASS.

### G5 test record — 2026-12-27

A fictional intake and local dummy delivery workflow was walked through. Intake fields, a draft scope, synthetic editing, limited self-QC, and a local DOCX record were documented. The quote was deliberately placed on HOLD and acceptance was not requested or received because the owner has approved only the ₹999 price and 500-word maximum; the remaining offer terms and release gates are still incomplete. No message was sent and no customer order, payment, delivery or acceptance is claimed. The workflow test is PARTIAL, not PASS. Full record: `SRI-EDITING-G5-DUMMY-WORKFLOW-TEST.md`. SRI-WRITE-006 has no server persistence, messaging, invoicing, checkout or payment processing.

### G4 test record — 2026-12-27

A local dummy-file test was run using only the synthetic examples in `SRI-EDITING-SYNTHETIC-QA-SAMPLES.md`:

- DOCX: created, reopened with a DOCX reader, OOXML document structure parsed, Hindi and English sample text recovered. **PASS for basic DOCX creation/read-back only.**
- PDF: one-page English-only PDF created and text extracted successfully. **PASS for basic English PDF creation/read-back only.**
- Hindi PDF: **PASS for desktop rendering only (2026-12-28)**; LibreOffice 25.2.3.2 exported a one-page PDF using the test host's Devanagari-capable font, and the rendered page image was visually inspected. Hindi text was recovered by `pdftotext`, with a spacing artifact before one danda punctuation mark. Android/mobile reader, other office suites/printers, and customer delivery remain **NOT TESTED**. Full record: `SRI-EDITING-G4-HINDI-PDF-RENDER-TEST-2026-12-28.md`.
- Mobile-reader display, layout fidelity across office suites, tracked changes/comments, attachments, and actual customer delivery: **NOT TESTED**. Hindi PDF desktop rendering is separately evidenced as PASS; Android/mobile-reader display, other office suites/printers and customer delivery remain NOT TESTED, so G4 remains PARTIAL.

These were local synthetic QA files, not customer deliverables and not a test of the public SRI website or SRI-WRITE-006 application. The files were not uploaded, sent, or published.

## 7. Buyer-fit rule

Only consider microbusinesses, sole traders, and small businesses with public evidence of a relevant writing/editing need. Evidence that a business uses email marketing, ecommerce, or AI tools is not by itself evidence that it wants to buy editing. Record separately:
- observed public signal;
- plausible need (inference);
- verified buying intent (only after the business expresses it).

No outreach is authorized by this document.

## 8. Release rule

The offer remains **NOT READY** until G1–G10 pass and the owner gives explicit approval. Creating this internal draft does not change the public website, price, payment setup, or customer communications. No merge, deployment, publication, or outreach is authorized here.


### Take App live-listing audit — 2026-12-27

Read-only inspection of the live SRI storefront found SRI-SVC-001 marked Visible / published / Active at ₹999. The product page publishes maximum 500 words, Hindi or English, one consolidated revision, proposed delivery in 2 working days after complete requirements and payment confirmation, and a broad service description covering writing, editing, translation and research support. Only the ₹999 price and 500-word cap have been approved by the owner. Remaining public terms and broad service scope are NOT CONFIRMED. This is a live publication inconsistency; it is not evidence of a sale. The linked invoice #2 page is dated 02 Nov 2026 and identifies the owner as customer, so it is not evidence of an external customer transaction or settled income.

No Take App change or customer action was taken. Owner approval is required before editing or unpublishing the live listing. G1 remains PARTIAL / release BLOCKED.
