# Service offer scope and price reconciliation — 2026-12-01

## Purpose

Internal, evidence-led reconciliation of the existing Writing / Research offer pages. This is a documentation-only audit. It does not authorize a public price change, customer contact, payment, order acceptance, production deployment, or deletion.

## Files inspected

- `factory/product-catalog.json`
- `products.html`
- `first-paid-pilot-offer.html`
- `writing-research-enquiry.html`
- `products/concrete/SRI-WRITE-003-client-brief-quote-studio.html`
- `products/concrete/SR-RESEARCH-BRIEF-STUDIO-0001.html`

## Conflicts found

| Offer | Page A | Page B / tool | Reconciliation status |
|---|---|---|---|
| Short writing / editing | `first-paid-pilot-offer.html`: ₹999, up to 500 words, Hindi OR English, one consolidated revision, target 2 working days after complete brief and confirmed payment | `SRI-WRITE-003`: ₹499+ for a short article/summary up to 500 words; `SR-RESEARCH-BRIEF-STUDIO-0001`: ₹399 for short writing/editing up to 500 words | Conflicting price and service definition |
| Research summary | `first-paid-pilot-offer.html` and `writing-research-enquiry.html`: ₹1,999, about 800–1,200 words, up to 3 agreed sources | `SRI-WRITE-003`: ₹1,499+ for a structured ~1,000-word summary; `SR-RESEARCH-BRIEF-STUDIO-0001`: ₹999 for up to 1,200 words | Conflicting price, length and source scope |
| Website / blog | `first-paid-pilot-offer.html`: ₹2,999, up to 1,000 words | `SRI-WRITE-003`: ₹1,999+ for 1,000–1,500 words | Conflicting price and length |
| Hindi-English adaptation | Not a matching standalone package on the main pilot page | `SR-RESEARCH-BRIEF-STUDIO-0001`: ₹699 up to 800 words | Separate offer; needs its own scope and QC definition |

The main product registry does not resolve these conflicts: it records service categories and routes, not a canonical, approved price-and-scope contract.

## Capability and transaction evidence

- `SRI-WRITE-003` is explicitly a browser-local brief/quote draft builder. Its page states that server storage, AI API, outbound email, payment processing and embedded demo video are not connected.
- `SR-RESEARCH-BRIEF-STUDIO-0001` creates a local brief and copy/email draft. It explicitly does not perform research, automatically send email, or process payment.
- `first-paid-pilot-offer.html` labels its packages as proposed. Its generated enquiry is browser-local and does not itself create an order, process payment, or verify revenue.
- `writing-research-enquiry.html` has a consent-gated enquiry path and says that an enquiry is not an order. A successful enquiry response must not be counted as payment, accepted work, delivery, or income.
- The reviewed pages do not establish a paid customer, settled payment, completed delivery, or customer acceptance.

## Commercial disposition

1. Keep the writing/research pages and tools as **draft enquiry / proposal support**, not as independently verified sale-ready products.
2. Do not advertise or auto-select any of the conflicting rates as the canonical SRI price until one scope-and-price sheet is approved and every public page is reconciled.
3. Do not merge a price-only code change as a substitute for operational evidence. A consistent quote still needs written customer agreement, actual payment reconciliation, deliverable QC, delivery evidence, and customer acceptance.
4. Separate **document preparation / typing / word processing / desktop publishing** from specialist research, factual verification, or general content strategy. The former is the closest operational fit to the stated NIC 82192 activity; do not imply that NIC registration certifies the broader services or their quality.
5. For a first narrow paid pilot, assess a clearly bounded document-preparation job based on customer-supplied material: file format, page/word limit, language, layout rules, source-material responsibility, output format, deadline, revision limit, and exclusions must be stated before a quote is issued. This is a candidate for review, not an approved offer or a claim of current readiness.
6. Keep AI/ML execution claims out of these offers unless a real model connection, data-handling terms, cost control, human verification, and end-to-end tests are configured and evidenced.

## Release gates before any public paid listing

- One canonical offer ID, scope, price, currency, word/page limit, language, deliverable format, revision limit, timeline and exclusions.
- A reproducible sample deliverable and documented quality checklist.
- Mobile and desktop browser QA for the brief tool, including keyboard accessibility and safe text handling.
- Enquiry consent, data minimization, retention and deletion/redaction process tested end-to-end.
- Written quote acceptance and an actual, reconciled payment record.
- Delivery receipt and customer acceptance / issue-resolution record.
- Public page copy matches the approved canonical offer exactly.

## Change boundary

This audit adds no public offer, changes no displayed rate, does not expose payment credentials, does not contact any buyer, and does not touch production data or deployments. It recommends reconciliation and verification before promotion.
