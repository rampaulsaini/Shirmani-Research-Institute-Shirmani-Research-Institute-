# SRI Editing — G5 Dummy Delivery Workflow Test

**Test date:** 2026-12-27  
**Status:** PARTIAL / COMMERCIAL ACCEPTANCE BLOCKED  
**Environment:** Local/manual simulation using fictional details and synthetic text only. No live form submission, message, email, WhatsApp, payment, customer record, or public change.

## 1. Fictional intake

| Field | Dummy value |
|---|---|
| Reference | QA-DUMMY-2026-12-27-01 |
| Buyer | Maple Note Shop (fictional) |
| Contact | qa-dummy@example.invalid |
| Requested service | English copy editing |
| Material | Three-sentence fictional product description |
| Intended use | Product page |
| Language | English |
| Word count | 31 words |
| Requested output | Editable DOCX |
| Deadline | Not supplied |
| Special constraints | Preserve meaning; do not add product claims |

**Intake check:** Required service, language, purpose, material and output are identified. Real contact details are intentionally absent.

## 2. Scope and quote gate

**Draft scope:** Correct grammar, punctuation and readability in the supplied 31-word English text; preserve all product facts; return one edited DOCX; no translation, research, SEO guarantee or independent fact verification.

**Quote status: HOLD — NOT ISSUED.** The repository contains conflicting proposed editing terms (₹499 / 700 words in some assets versus ₹999 / 500 words on a public service page). No owner-approved price or canonical terms were found. A final quote cannot be responsibly created from conflicting, unapproved terms.

**Acceptance status: NOT REQUESTED / NOT RECEIVED.** No work may be treated as a paid customer order.

## 3. Source receipt and editing simulation

- Source received: synthetic text fixture only; no customer file.
- Source rights: fictional QA text; no third-party content.
- Editing performed: the synthetic English sample in `SRI-EDITING-SYNTHETIC-QA-SAMPLES.md`.
- Changes: subject–verb agreement and punctuation/readability; no additional product claims.
- Reviewer: same test operator; independent review NOT DONE.

## 4. Quality-control record

| Check | Result | Evidence / limitation |
|---|---|---|
| Requested language retained | PASS | English fixture |
| Grammar and punctuation reviewed | PARTIAL PASS | Short synthetic sample; self-review only |
| Meaning preservation | SELF-REVIEW PASS | No independent reviewer |
| Unsupported claims added | NONE OBSERVED | Limited to three fictional sentences |
| Word count recorded | PASS | 31 words in intake fixture |
| File opens and text reads back | PASS — BASIC ONLY | Local DOCX read-back recorded in G4 |
| Mobile/Office-suite layout | NOT TESTED | No device/app matrix |

## 5. Delivery record (not sent)

| Field | Dummy record |
|---|---|
| Delivery reference | QA-DUMMY-2026-12-27-01-D1 |
| File | `/mnt/data/SRI_QA_test/synthetic-editing-delivery.docx` |
| Format | DOCX |
| Package status | Locally created and reopened; not customer-specific |
| Sent to buyer | NO |
| Buyer receipt | NOT APPLICABLE |
| Buyer acceptance | NOT RECEIVED |
| Revision request | NOT APPLICABLE |
| Payment / settlement | NONE; NOT A SALE |

The local DOCX is a general bilingual QA fixture, not a bespoke deliverable for the fictional buyer. It was not uploaded or sent.

## 6. End-to-end result

**G5 = PARTIAL — NOT PASS.** Intake fields, draft scope, synthetic editing/QC and a local file record were walked through. The workflow stops before quote/acceptance because the offer and price are inconsistent and unapproved. No live customer workflow can be completed because SRI-WRITE-006 has no server persistence, email/WhatsApp sending, CRM, invoice, checkout or payment processing.

## 7. Required next evidence

1. Owner approves one canonical price, word limit, turnaround, revision rule, format and payment terms.
2. Public and internal offer assets are reconciled to those approved terms.
3. A controlled, non-customer test validates the actual enquiry route without sending a message or placing an order.
4. A timed larger synthetic editing run and independent bilingual review are completed.
5. Only after explicit owner release approval may any real enquiry or customer work begin.

**Safety boundary:** This test authorizes no outreach, price change, publication, payment collection, merge or deployment.
