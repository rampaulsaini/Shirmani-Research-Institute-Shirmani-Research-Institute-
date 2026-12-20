# SRI Product Candidate Shortlist v1 — implementation reality review

Date: 2026-12-20  
Base inspected: `main` at `65aeb0dea93528a475906a6182b1b7009a01d2c8`  
Scope: five concrete/micro implementations located outside the unresolved `products/modules/` pointers. Static source review only; no production changes.

## Decision summary

No candidate is certified READY_FOR_SALE by this review. The repository does contain separate concrete and micro HTML files elsewhere, so the earlier SP-0001–SP-0010 result must be interpreted narrowly: the ten declared module paths are missing, but alternative standalone implementations exist elsewhere.

### Ranked shortlist

| Rank | Candidate | Source SHA | Current useful function | Material blocker |
|---:|---|---|---|---|
| 1 | SRI-RES-004 Evidence-First Research Deliverable Studio | `1aa23f84d27417664d7070add45cccda2918a2e5` | Builds a structured research-pack draft with source ledger, outline, QC reminders; TXT and print/PDF path | No browsing or source verification; no required-field gate; generated pack is a template/draft, not research; browser tests and rights/commercial gates absent |
| 2 | SRI-RES-002 Claim & Evidence Mapper | `1d661b7cc95bfce417c2b5ce5a09e16ace8b6ae1` | Organizes a user-entered claim, source, date, status, confidence, support and limitations; JSON download | Does not verify source or claim; no required-field validation; status/confidence are user assertions; browser tests and commercial package absent |
| 3 | SRI-RES-006 Research Delivery Workbench | `c74535b0973c324f919d4555f4777acb3f53ee98` | Produces a proposal/scope/fee/timeline/revision draft; TXT/copy | Proposal generator only; no research execution or fulfilment; fee is user-entered; no contract, payment or dispatch integration |
| 4 | Micro SEO Meta Draft Generator | `2c75d2cd8b0b3231e225f72f3de4951b2e265847` | Creates title/description/keywords markup text | Output escaping is incomplete: title is inserted unescaped and description/keywords only replace quotes; output can become malformed if input contains HTML-significant characters; no length guidance/preview/tests |
| 5 | Micro Invoice Calculator | `65d703de8f9e828a578add03cf09f523af389f05` | Calculates item subtotal and a hard-coded 18% GST | GST rate is fixed, no tax classification or rounding policy, no invoice output, no validation; not suitable as a general tax/invoice tool |

## Detailed static findings

### SRI-RES-004
- UI requests topic, audience, language, target words, research question, deadline, budget, constraints, sources, and claims/open questions.
- `build()` creates a JSON object with a source ledger where each supplied line is marked `SOURCE-BASED — not independently verified`.
- Includes outline and six QC reminders; states that human review is required and prohibits final VERIFIED status until research and human QC complete.
- TXT download and clipboard fallback exist. The page says Print / Save PDF, but static review only confirms browser print path; no print/browser acceptance was run.
- Missing source links are not fetched; source content, citations, dates and factual claims are not checked. The product must be sold only as a structured worksheet/draft builder unless a separately scoped human research service is delivered.

### SRI-RES-002
- User enters the claim, source reference/date, evidence status, confidence, source support and limitations.
- Creates a JSON record and downloads/copies it.
- It is a useful evidence-recording worksheet, not a verification engine. The labels "source checked" and confidence rely on user selection and are not independently established.

### SRI-RES-006
- Requires purpose/question, topic and proposed fee before building.
- Produces scope, deliverable, fee, timeline, revision, limitations, acceptance and payment terms as a proposal draft.
- It explicitly says no message is sent and draft is not a signed contract or proof of sale.
- It does not produce the research deliverable itself.

### Micro SEO Meta Draft Generator
- `gen()` concatenates the title directly into a `<title>` string and only replaces double quotes in description/keywords.
- This is generated text, not injected into the DOM as HTML, but special characters such as `<`, `>`, and `&` can create malformed markup when the output is pasted into an HTML document. Add context-appropriate escaping and tests before use.

### Micro Invoice Calculator
- Sums quantity × rate and applies a fixed 18% GST.
- No tax-rate selection or determination is provided. This cannot represent every GST category or exempt/zero-rated case and must not be marketed as a tax-compliance tool.

## Next product-first action

Recommended first validation target: **SRI-RES-004**, strictly as a browser-local *research-pack structure and evidence-ledger worksheet*, not as an automated research or fact-checking service.

Required work before release:
1. Add required-field validation for topic and research question; preserve explicit "not supplied" states for optional fields.
2. Validate and normalize source-ledger entries without implying that URLs were opened or sources checked.
3. Add output sections that separate source quotation/paraphrase, interpretation, uncertainty and recommendation; do not invent source content.
4. Add safe plain-text export, print stylesheet and tests for special characters, long input, empty sources, multilingual text and mobile viewport.
5. Run browser acceptance in Chromium and mobile-sized viewport; test clipboard/download/print paths.
6. Verify rights/provenance, dependencies, customer-facing scope/limitations, owner-approved price, delivery/support and payment/fulfilment path.

## Release and buyer-match status

- READY_FOR_SALE candidates established by this review: **0/5**.
- Independently verified research capability established: **0**.
- Buyer matches established: **0**. Existing buyer/procurement signals cannot be matched until a specific SRI offer is complete and approved.
- No public listing, outreach, proposal, customer contact, payment, deployment or production edit was performed.

## Correction to prior audit interpretation

The `products/modules/calculator.html` through `products/modules/productivity.html` pointers for SP-0001–SP-0010 returned 404 at their declared paths. However, separate standalone implementations do exist in `products/concrete/`, `products/micro/`, and `products/research/`. The missing pointers are a catalogue traceability defect, not proof that no alternative implementation exists anywhere in the repository.
