# SRI Existing-Buyer Income System v1 — Operating Order

**State:** isolated QA implementation; not merged, deployed, publicly published, or authorised to send messages. This is a system design plus local evidence-matching prototype, not proof of revenue.

## The objective

Sell only a real SRI-made product/service that has passed release gates, to organisations with public evidence that they already use **and** have purchased/contracted a comparable solution. Prepare individually grounded proposal drafts. Do not educate a new market or call generic industry contacts “buyers”.

## What the repository inspection found

- The catalogue JSON declares 5,000 product identities across 25 families, but its own sample records show `commercial_status=CATALOG_READY`, `status=READY_FOR_QC`, `verification=DOWNSTREAM_QC_GATE`, and `dispatch_no=NO`. These are not sale-release proof.
- The source audit has covered SP-0001–SP-0300. Current cumulative finding: 0/300 independently certified READY_FOR_SALE; browser/device tests are not recorded as passed.
- Existing `leadgen-agent` is a local-first Python/SQLite CRM with duplicate handling and draft-only messages. Its old 0–100 score rewards niche, website, contact route and generic need evidence; it does **not** require both proof of actual purchase and proof of current usage of a comparable product. Do not use its generic score as a buyer qualification.
- Existing outreach workbenches are draft/tracker interfaces; no automatic sending or verified customer/payment state is demonstrated.
- Prior research memory records 16 named organisations and 0 qualified buyers, purchase intent, outreach or verified payments. Treat these as research seeds only; revalidate primary sources before any current classification.

## Mandatory operating sequence — do not skip or reverse

### Gate 1 — Product inventory (catalogue first)
For every one of the 5,000 IDs, record:
1. exact product ID/title/category and source path + Git SHA;
2. what the active control really does (not what its title claims);
3. actual output file/data/result and reproducibility;
4. browser and mobile test evidence;
5. linked asset existence, license/rights, demo playback;
6. customer instructions, delivery format, support and revision boundary;
7. price hypothesis and delivery cost/time.

A product stays `NOT_READY` until the evidence is complete. Do not treat SVG/QR/passport, generated metadata, or a generic “READY” label as proof of a working product.

### Gate 2 — Sale-release certificate
A product can be marked `READY_FOR_SALE` only when all are present and independently checked:
- clear customer/problem/outcome statement;
- functional product and reproducible output;
- successful browser + mobile acceptance tests with test date/device/browser and evidence;
- working demo and verified downloadable/deliverable asset;
- license/rights and privacy/security review;
- customer instructions, support terms, revision policy and failure/refund handling;
- price, currency, delivery SLA and fulfilment capacity;
- exact product proof URL, test-report URL and delivery-manifest URL; positive numeric INR price;
- owner approval to offer this exact version and price.

No item in the current 0/300 audited set meets this release certificate on the evidence reviewed.

### Gate 3 — Existing-buyer discovery (only after Gate 2)
Research a public organisation only where a specific released SRI product has an exact comparable category/use case. Use official customer stories, official procurement notices and awards, published contract/award notices, customer statements, vendor case studies, and official product/service documentation. Record the original URL, publication date, retrieval date, short evidence note, and whether the source is the customer, vendor, procurement authority, or third party.

**Two separate proofs are mandatory:**
- Usage proof: recent official evidence that the organisation currently uses the comparable solution.
- Purchase proof: explicit public evidence of a paid subscription, contract, purchase, or award. A tender/RFP, job ad, review, website technology tag, or “uses tool X” mention alone is not proof of a completed purchase.

Classification:
- A — explicit official purchase/contract/subscription + separate recent usage evidence;
- B — official award/vendor/customer case study that clearly establishes paid adoption and current use, with source attribution;
- C — usage/adoption evidence, but spend/purchase not established (research-only);
- D — interest, job requirement, directory listing, review or inference only (not a buyer).

The prototype currently qualifies only explicit A/B-style paired signals. C/D remain research-only. A procurement request is an intent signal, not a completed buyer.

### Gate 4 — Match, deduplicate and qualify
Match only an exact normalised category **and** exact `use_case_key` in v1; do not use fuzzy AI similarity to claim a fit. A qualified match requires:
- product passes Gate 2 and owner approval;
- buyer usage evidence type is approved and dated within the last 730 days;
- buyer purchase evidence type is approved and dated within the last 730 days;
- both evidence URLs are different HTTPS URLs, dated within the last 730 days;
- official organisation website and official contact URL are HTTPS; contact basis is one of `OFFICIAL_WEBSITE_CONTACT_PAGE`, `OFFICIAL_BUSINESS_EMAIL`, or `OFFICIAL_PROCUREMENT_PORTAL`;
- comparable product is named; no opt-out;
- product and comparable product solve the same documented job.

No private-data scraping, paywall/access bypass, bought lists, guessed emails, personal contact details, or bulk extraction. Store only necessary business facts and public evidence.

### Gate 5 — Proposal draft (not sending)
Only the engine may generate a draft after a qualified product/buyer match. Every draft must cite the two buyer evidence URLs and three product proof/test/delivery URLs; state scope, price, SLA, limitations, support and revision policy. Never claim the prospect has a problem unless public evidence says so. Never claim SRI is better/cheaper without a measured comparison.

### Gate 6 — Human approval and contact
Sending is disabled in the prototype. Before any message is sent, owner must approve the exact organisation, official route, subject, body, product version, price and terms. Respect opt-outs and applicable privacy/anti-spam rules. No automated follow-up, bulk send or WhatsApp automation. This repository change does not authorise sending.

### Gate 7 — Customer order and actual income
Enquiry → requirements → written scope/quote → customer acceptance → owner-approved payment instructions → reconciled receipt proof → production → QC → delivery → customer acceptance → support/repeat. Count income only when funds are actually received and reconciled. Quotes, drafts, product prices, clicks, leads and pending payouts are not revenue.

## Existing-buyer engine v1 — local prototype

File: `leadgen-agent/buyer_engine.py`

- SQLite local database; no external network, scraping, email sender or WhatsApp sender.
- Imports product release register and buyer evidence register from CSV.
- Separates usage proof from purchase proof.
- Requires recent, official, source-linked evidence and an official contact route.
- Blocks proposal drafts unless the product is READY_FOR_SALE, owner-approved and evidence-complete, and the buyer passes both purchase and usage gates.
- Generates `DRAFT_ONLY`; no send operation exists.

Commands (from `leadgen-agent/`):
```bash
python buyer_engine.py init
python buyer_engine.py import-products ../income/templates/product-release-register.csv
python buyer_engine.py import-buyers ../income/templates/buyer-evidence-register.csv
python buyer_engine.py match
python buyer_engine.py draft SP-0001 BUYER-0001
```
The CSV templates are headers only. No buyer or product has been inserted or represented as approved by this patch. Set `SRI_BUYER_DB` to a private local path if desired; never commit the SQLite database or sensitive customer files.

## Income priority and commercial proof

1. First product from the 5,000 catalogue that genuinely passes Gate 2; no family gets preference solely due to catalogue price.
2. Then public evidence search for organisations already paying for and using its comparable product.
3. Draft one relevant low-risk pilot proposal with clear value-added scope, not a mass campaign.
4. Owner approves quote/terms and exact outreach.
5. Reconcile first actual payment; then deliver and collect acceptance evidence.
6. Use actual conversion, fulfilment time, support load and realised margin to decide repeat pricing.

Prior FIN-006 Invoice-to-Cash, FIN-007 Project Margin & Job Cost and FIN-001 Bookkeeping Kit remain possible fit hypotheses only; they are not to be called sale-ready until their own current QA, compatibility, limitations and customer delivery evidence pass Gate 2.

## Honest status at setup time

| Measure | Verified state |
|---|---:|
| Catalogue identities declared | 5,000 |
| Source pages audited in current sequence | 300 |
| Independently certified sale-ready among those 300 | 0 |
| Browser/device tests recorded as passed in those audits | 0 |
| Qualified existing buyers in prior research | 0 |
| Proposal drafts sent | 0 |
| Verified customer payments | ₹0 |

The 5,000 catalogue is not fully audited by the 300-page sample. Do not extrapolate 0/300 into a verified full-catalogue 0/5,000 audit; the wider catalogue requires its own inventory and test evidence.

## Release criteria for this prototype

- Unit tests cover: valid paired evidence, missing purchase proof, stale evidence, non-ready product, opt-out, and draft-only/no-sender behavior.
- Import is deterministic and deduplicated by stable IDs.
- All generated matches explain the reason and score.
- No test fixture is a real prospect or real buyer.
- No public deployment or live sending until owner approval.
