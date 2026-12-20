# SRI-RES-006 Research Delivery Workbench v2 — QA report

Date: 2026-12-20
Main source inspected: `products/concrete/SRI-RES-006-research-delivery-workbench.html` (SHA `c74535b0973c324f919d4555f4777acb3f53ee98`)
Candidate: `qa-candidates/sri-res-006-research-delivery-workbench-v2.html`
Branch: `qa/sri-res-006-delivery-workbench-v2`
Candidate source commit: `f982898691fe3921202531014324cb033a9c8211`
QA workflow commit: `b6a912c326c58e30555ae56c295d31de1143ac47`

## Scope

The existing main-branch product was a small client-brief and proposal prototype with required purpose/topic/fee, TXT export and clipboard copy. It had no explicit JSON export, print/PDF path, structured acceptance criteria or delivery readiness checklist. Its UI used inline event handlers and had limited validation.

The v2 candidate is a browser-local proposal and delivery-plan composer. It adds:
- Required purpose, topic and positive whole-number INR proposed fee.
- Scope, audience, format, included work, exclusions, source references and proposed acceptance criteria.
- Explicitly proposed timeline, revision allowance and payment terms.
- Human checklist for written scope agreement, pricing/terms, rights/provenance, human evidence review, quality checks, customer acceptance and reconciled payment.
- TXT and structured JSON exports, clipboard fallback and print/save-PDF.
- Input/change invalidation of stale draft snapshot and safe `textContent` output.
- Clear disclosure that proposal terms are not agreement, invoice, payment proof, customer acceptance or actual delivery.

It does not browse, generate research, verify sources, transmit messages, accept payments, sign agreements, persist data remotely or dispatch work.

## Automated browser QA

Workflow: `.github/workflows/sri-res-006-delivery-workbench-v2-qa.yml`
- 25 assertions per engine, 75 planned executions total.
- Chromium, Firefox and WebKit.
- Tests required fields and fee validation, output fields, checklist state, draft-only boundaries, TXT/JSON actual contents, stale snapshot invalidation, clipboard failure fallback, print action, mobile overflow, live region and no external requests.

**PENDING** — latest run `50596431776` is executing the corrected 25-assertion suite. An earlier run `50596403285` was cancelled when the assertion count was corrected from 24 to 25; it is not counted as a test result. Wait for the latest run and inspect all three job logs before recording results.

Latest run URL: https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/50596431776

## Remaining release gates

- Successful cross-browser run and log review.
- Physical Android testing and real print/PDF visual inspection.
- Human review of source rights, claim/citation accuracy, output quality and customer acceptance.
- Confirm operational support, fulfilment, privacy, rights and approved price.
- Explicit owner release approval.

## Decision

**NOT READY FOR SALE — NOT APPROVED FOR PRODUCTION.** Candidate is an offline scope/proposal drafting aid, not an autonomous research service, payment/contracting system or customer delivery platform. No main-branch production change, merge, deployment, public listing, outreach or payment has occurred.
