# SRI Writing & Research — Asset QC Register (29 Dec 2026)

**Branch:** `review/sri-research-sample-2026-12-29`  
**Status:** Internal evidence register only. Not a public offer, owner-approved price list, client acceptance, or release authorization.  
**Decision:** HOLD — no current writing/research package is proven end-to-end sale-ready.

## Executive finding

SRI has several useful fragments: an enquiry brief builder, a quote-drafting tool, a public service/portfolio page, and illustrative writing/research samples. These are not yet a verified production service. No single inspected asset proves the complete path from a qualified enquiry through approved scope and payment, capable production, independent quality review, delivery, customer acceptance, and settled income.

## Asset-by-asset QC

| Asset | What exists in the inspected source | What it does not prove / gap | QC decision |
|---|---|---|---|
| `products/writing-research-brief-builder.html` (SRI-WR-01) | Browser form collects topic, purpose, language, scope, deadline, source links, budget and contact; creates/copies/downloads a brief. | Local draft only. No central lead storage, owner assignment, response SLA, approved quote, order, payment, research production, delivery or acceptance. | **Useful internal intake helper; not a paid deliverable.** |
| `products/client-scope-quote-desk.html` (SRI-SALES-001) | Creates a copyable/downloadable proposal with scope, fee, urgency, revisions and payment wording. | Default ₹799, 2 revisions, 50% advance option and 14-day validity are editable demo assumptions; they are not reconciled with the public service page or approved commercial terms. No sending, approval tracking, invoice, payment verification or order record. | **Internal drafting tool; pricing defaults must not be treated as approved.** |
| `services-writing-research.html` (main branch) | Public page displays proposed prices: proofreading ₹999, web copy ₹2,999, research brief ₹1,999; describes scope and enquiry routes. | These published indicative prices differ from the quote tool's ₹799 default and older sample-pack / pilot price references. Page headline says “Human-reviewed delivery”, but no named, available, qualified human reviewer or signed QC record was found in the inspected evidence. | **Public commercial copy needs owner review; human-review claim NOT VERIFIED.** |
| `writing-research-enquiry.html` (main branch) | Browser form posts consented enquiries to `https://shirmani-social-api-node.onrender.com/v1/enquiries`; it displays a reference only after an HTTP success response and offers email/WhatsApp drafts as fallback. | Render service `shirmani-social-api-node` is configured with autoDeploy=NO. Latest deploy returned by Render was **build_failed on 21 Nov 2026**; prior listed deploys also failed. The current POST endpoint was not successfully exercised in this review. A configured URL and client-side fetch do not prove a working enquiry backend. | **Server-backed intake NOT VERIFIED / likely blocked pending deployment and live POST test. Manual draft fallback exists.** |
| `writing-research-portfolio.html` (main branch) | Four illustrative sample areas; clear notice that examples are not paid client work; enquiry/email/WhatsApp links. | Sample 1 is generic explanatory copy; Sample 2 is a research workflow outline rather than a completed topic-specific research brief; Sample 3 is generic service copy; Sample 4 links to the biodiversity sample. No independently reviewed, client-ready paid-work case study is evidenced. | **Honest demonstration portfolio, but thin evidence of delivery capability.** |
| `docs/income/FIRST-CLIENT-SAMPLE-PACK.md` | Hindi/English website copy sample, digital-inclusion summary, QC checklist and service framing. | Its own scope note says the links are starting points and not every page/program detail was independently audited. It is not a full source-led report with claim-by-claim source ledger. | **Illustrative draft; not a fully verified research sample.** |
| `docs/income/samples/bilingual-biodiversity-mini-explainer-sample.md` | Self-initiated bilingual explainer; CBD definition references; safety note; explicit non-client-work disclosure. | A short learner explainer/activity, not evidence of broader professional research, paid delivery, independent editorial review or client acceptance. | **Best current bilingual educational writing sample; narrow scope only.** |
| `docs/samples/SRI-SAMPLE-UPI-PAYMENT-VERIFICATION-HI.md` | AI-assisted Hindi explainer; identifies NPCI/RBI sources, practical steps, privacy cautions and explicit AI disclosure. | Not human-written; no completed human editorial review. Not eligible for a buyer who requires manual human-authored final prose. Source references still require independent page-level review before external use. | **Internal AI-assisted draft only; do not present as human-written or independently verified.** |

## Commercial and capability conflicts

1. Public main-branch page says proposed prices are ₹999 / ₹2,999 / ₹1,999.
2. Quote Desk defaults to ₹799 and preselects two revisions, 50% advance and 14-day validity.
3. Earlier pilot / sample materials contain other indicative price and scope references. No single owner-approved commercial schedule is evidenced.
4. Public page says “Human-reviewed delivery”; actual human author/reviewer availability and credentials remain **NOT VERIFIED**.
5. A buyer request checked on 29 Dec 2026 explicitly required manually written final content. The AI-assisted UPI draft is not eligible for that requirement. No proposal was submitted.
6. No verified SRI enquiry, customer, approved order, invoice, received payment, delivery acceptance, refund, platform fee or settled income record was found in the inspected evidence.

## Backend evidence

Render service `shirmani-social-api-node`:
- Service ID: `srv-dbm397k9v7es738ohepg`
- URL: `https://shirmani-social-api-node.onrender.com`
- `autoDeploy=no`
- Latest deploy in the service's returned deployment list: `dep-dc0gbve1egvs73frpvb0`, status `build_failed`, finished 21 Nov 2026.
- Earlier returned deployments on 11–13 Nov also showed `build_failed`.
- No successful live POST test to `/v1/enquiries` was completed in this review. Do not tell visitors that server-backed enquiry is operational until a real test returns a valid saved record and reference.

## Release gates — minimum proof required

| Gate | Evidence needed | Current status |
|---|---|---|
| Human capability | Named available writer/reviewer, truthful skill/experience evidence, and independently written sample where buyer requires human authorship | **NOT VERIFIED** |
| AI-permitted capability | Buyer accepts AI use in writing; disclosure included; source ledger and human editorial review completed | **NOT VERIFIED** |
| Sample quality | Topic-specific brief with opened primary sources, claim-to-source ledger, date checks, limitations, language review and rights check | **PARTIAL / HOLD** |
| Commercial terms | One owner-approved scope, price, delivery commitment, revision rule, payment/refund and support terms; reconcile all public/internal figures | **NOT APPROVED** |
| Enquiry intake | Successful live POST, persisted record, unique reference, consent handling, failure handling and owner notification tested | **NOT VERIFIED** |
| Delivery/acceptance | Final file, source ledger, version record, delivery proof and written customer acceptance | **NO VERIFIED RECORD** |
| Income | Authorized payment-account evidence, fees/costs/refunds and net settled amount | **NOT VERIFIED** |

## Next practical sequence

1. Keep all current indicative prices and the “human-reviewed” claim under owner review; do not issue a quote from the conflicting defaults.
2. Restore and test the existing enquiry API only after inspecting the failed build reason and confirming the intended backend/database schema. Do not create a new paid service or alter production settings without approval.
3. Establish actual writer/reviewer availability and produce one independently reviewed sample with a complete source ledger. Do not fabricate a human-authored sample.
4. Choose one narrowly scoped service that can actually be delivered; publish one consistent scope and commercial schedule only after owner approval.
5. Run a real, consented enquiry test, then separately test quote approval, payment evidence, delivery and acceptance. A test enquiry is not a customer or income.

## Work boundaries for this review

No customer message, bid, proposal, price offer, merge, deployment, production database write, payment or public-page change was made. This register is committed only to the existing review branch for inspection.
