# SRI-WRITE-006 — Source-to-Spec Gap & Commercial Hold (Correction)

**Date:** 2026-12-19  
**Branch:** governance/sri-licence-certificate-optimization-v1  
**Internal IP reference:** SRI-COPYRIGHT-2026-0001  
**Status:** Static source comparison only; NOT browser QA, NOT READY FOR SALE.

## Files compared

| File | Blob SHA |
|---|---|
| products/concrete/SRI-WRITE-006-first-client-deliverable-studio.html | 603007c6ac3d420d038b370684f77899050d3fb7 |
| docs/products/SRI-WRITE-006-first-client-deliverable-studio.md | 36f3328840a4335e71b9b79f0cc80a3709111458 |
| showroom/writing-research-sample-portfolio.html | Search result only; exact blob not refetched in this pass |
| showroom-public.html | Search result only; exact blob not refetched in this pass |
| README.md | a4bbcf37dc19bbdf130204cfb1ee9a7f2c94aa2c |

## Critical implementation/specification mismatch

The product specification says the tool creates a structured deliverable pack and outline/source notes/scope checklist; supports copy, TXT download, print/save PDF; and has a human release checklist with dynamic count.

The concrete HTML inspected in this pass actually generates a client enquiry draft, not a structured client deliverable pack; has copy and TXT download controls; has no print button or print handler; has no human release checklist or dynamic checklist count; and has no real LLM, automatic research, server storage, sending, CRM or payment.

Therefore acceptance tests 2, 5 and 6 in the specification cannot be marked as passed against this concrete HTML as currently inspected. The other tests have not been run in a browser. This is a source-level discrepancy, not a claim of a browser runtime failure.

## Pricing conflict — confirmed in repository search

Concrete HTML lists ₹499 / ₹999 / ₹1,499. The sample portfolio lists ₹999 / ₹1,999 / ₹2,999. The README's separate first-paid-pilot description also refers to ₹999 / ₹1,999 / ₹2,999. This is a customer-facing inconsistency. No rate is selected or changed here; owner must approve a single canonical rate card and every surface must be reconciled before quoting.

## Additional claims to reconcile

- README and product specification describe a structured deliverable pack and print/release checklist, while the concrete page is currently an enquiry generator.
- The concrete page's sample deliverable preview is illustrative text, not a generated or researched client deliverable.
- The form contains a contact field but does not submit to a backend; no central lead register or buyer pipeline is created by this page.
- Displayed package prices are proposed starting rates, not evidence of validated market prices or approved quotes.

## Static source checks performed

- Read the complete concrete HTML and product specification from the connected GitHub repository.
- Confirmed source contains a brief form, build() enquiry string builder, copy handler and TXT Blob download handler.
- Confirmed source does not contain a print control/print handler or release checklist.
- Searched repository for SRI-WRITE-006, package prices and related README/showroom records.
- No browser was opened and no click/submit/device tests were run.

## Required correction sequence

1. Decide the actual product definition: (A) enquiry-draft generator only, or (B) complete client deliverable studio.
2. If B, implement structured output, source ledger, deliverable export, release checklist, print/PDF and validation; if A, revise documentation/README/showroom claims to match.
3. Owner approves one canonical price card; reconcile all public pages and internal proposal templates.
4. Run actual mobile and desktop browser acceptance tests and retain results.
5. Verify local-only/no-upload claim using runtime network inspection.
6. Resolve rights/provenance and MIT scope; complete privacy/security/accessibility review.
7. Prepare a real, human-reviewed sample deliverable and customer acceptance checklist.
8. Obtain explicit owner release approval.
9. Only then match existing buyers and draft proposals. Sending still requires owner approval.

## No production action taken

No HTML, README, prices, public showroom, root licence, production branch, deployment, payment account or customer record was changed. No licence/certificate was issued, no buyer contacted, no proposal sent, and no revenue is claimed.
