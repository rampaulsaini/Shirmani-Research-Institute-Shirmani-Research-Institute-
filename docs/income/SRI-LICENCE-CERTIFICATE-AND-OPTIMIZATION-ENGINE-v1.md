# SRI Licence, Certificate & Optimization Services Engine — V1

**Institute:** Shirmani Research Institute (SRI)  
**Date:** 2026-12-19  
**Status:** Controlled implementation specification — NOT a legal opinion, government registration, issued certificate, public offer, or release approval.  
**Branch:** `governance/sri-licence-certificate-optimization-v1`  
**Parent record:** `SRI-COPYRIGHT-2026-0001`

## 1. Permanent SRI identifiers

- Internal IP/copyright register ID: `SRI-COPYRIGHT-2026-0001`
- Certificate serial format: `SRI-CERT-[PRODUCT-ID]-[VERSION]-[000001]`
- Licence record format: `SRI-LIC-[PRODUCT-ID]-[VERSION]-[000001]`
- Service engagement format: `SRI-SVC-[SERVICE-ID]-[YYYYMMDD]-[SEQUENCE]`
- Product IDs must be unique, stable, and never recycled.
- Certificate and licence serials must be append-only. A voided serial is retained with status VOID; it is never reused.

The copyright/IP ID is an internal SRI reference. It is not a government registration number, trademark registration, patent, legal opinion, or proof that SRI owns every item in the repository.

## 2. What the engine is intended to do

One controlled workflow for every SRI-made product, software tool, AI service, research deliverable, and optimization service:

1. Inventory the exact item and its version.
2. Establish provenance and rights for every component.
3. Complete the real deliverable and remove placeholders or unsupported claims.
4. Test function, security, privacy, accessibility, supported devices, and delivery.
5. Approve a product/service passport and honest scope.
6. Select the correct licence or service terms.
7. Create a serialised certificate record only after all required gates pass.
8. Match the released item to organisations already buying, procuring, or using comparable solutions.
9. Prepare a buyer-specific proposal with source evidence.
10. Send only after the SRI owner approves.
11. Record payment only after funds are actually reconciled; then fulfil, obtain acceptance, support, and pursue repeat work.

No stage automatically publishes, lists, sends, charges, signs, or issues a legal certificate.

## 3. Rights and ownership gate — mandatory

Every component is classified separately:

| Class | Meaning | Sale/licensing rule |
|---|---|---|
| SRI-OWNED-VERIFIED | Evidence supports SRI ownership and licensing authority | May proceed to legal/licence review |
| SRI-OWNER-ASSERTED | SRI claims authorship but evidence is incomplete | Hold; do not issue ownership certificate |
| THIRD-PARTY-COMMERCIAL | Vendor licence applies | Use only within exact vendor terms |
| OPEN-SOURCE | Component has an open-source licence | Preserve notices and comply with conditions; no false exclusivity |
| CUSTOMER-SUPPLIED | Customer owns or supplied it | Use only under customer authorisation |
| UNKNOWN / DISPUTED | Rights unclear or contested | BLOCKED; exclude from sale |

Evidence should include author/creator, dated source history, original files, contribution records, dependency/model/dataset/asset manifests, licence copies, and any assignment or permission agreements.

### Existing repository licence conflict

The root repository `LICENSE` on the inspected branch is MIT and names Rampaulsaini as copyright holder for covered software. MIT grants broad rights to use, copy, modify, distribute, sublicense, and sell, subject to its conditions. Do not claim exclusive SRI-only control over material already covered by that grant; do not silently replace or revoke the existing grant. A qualified IP lawyer must map its scope and advise on future separately owned works. This specification does not change the root `LICENSE`.

## 4. Product and AI service certification gates

A product or service may move through these statuses only with evidence:

- `INVENTORY`: exact item, ID, version, owner/creator and intended customer job recorded.
- `RIGHTS-HOLD`: ownership/dependency rights incomplete.
- `BUILD-INCOMPLETE`: placeholder, mock, or promised capability is not delivered.
- `IN-TEST`: reproducible tests are being run.
- `QA-FAILED`: failures documented; no sale.
- `QA-PASSED`: all required tests passed with date, environment, reviewer and evidence.
- `LEGAL-REVIEW`: licence, privacy, consumer, tax and market terms reviewed as applicable.
- `READY-FOR-OWNER-APPROVAL`: evidence pack complete; owner decision pending.
- `RELEASED`: explicit owner approval and release evidence recorded.
- `SUSPENDED` / `RETIRED`: sales/licensing stopped; serial history retained.

Required test classes:
- Functional happy-path, boundary, invalid input, failure and recovery.
- Browser/device compatibility for web tools.
- Security and secrets checks; least privilege; dependency review.
- Privacy and data-flow review; retention/deletion and subprocessors for AI services.
- Accessibility and usability checks.
- AI-specific: model/provider identity and version, model licence/terms, input/output handling, data retention/training terms, human review, hallucination/accuracy limits, safety boundaries, reproducibility limits, rate limits, uptime dependency, and disclosure that output may require human verification.
- Delivery: clean install/use, documentation, checksum/version manifest where appropriate, support route and acceptance criteria.

A test plan is not a test result. A source-code review is not a browser test. A generated catalogue page is not proof of a finished product.

## 5. SRI licence engine

Choose the instrument per product and customer. Do not force one universal licence.

Possible licence families, subject to legal review:
1. Personal/single-user licence.
2. Organisation internal-use licence.
3. Commercial seat/site licence.
4. Subscription or time-limited licence.
5. Enterprise/custom licence.
6. API/service usage terms.
7. Human-delivered service terms and deliverable-use grant.

Each agreement must state:
- Verified licensor legal identity and authority.
- Licensee's legal name.
- Exact product/service, product ID, version and release commit.
- Original SRI-owned material covered.
- Third-party/open-source materials excluded or separately governed.
- Permitted purpose, users, seats, sites, territory and term.
- Copying, modification, resale, redistribution and sublicensing permissions/limits.
- Fees, taxes, payment timing and renewal.
- Support, updates, service levels (if any), exclusions and dependencies.
- Data processing, confidentiality, retention and deletion where applicable.
- Warranty, disclaimers, liability, suspension and termination.
- Refund/cancellation, governing law and dispute resolution.
- Effective date and authorised signatory.

The licence must not promise ownership transfer unless a separate valid assignment says so. A service engagement is not automatically a software licence.

## 6. SRI certificate engine

### Certificate types
- Product provenance record: records identified creator/provenance and component rights; never overstates legal title.
- Product licence certificate: records a specific licence grant after signed terms and required payment/approval.
- Service completion certificate: records the exact service, deliverables, version/date and acceptance evidence; not an academic/professional accreditation.
- AI service disclosure sheet: records model/provider, data practices, limitations, human oversight and version.
- QA report: records tests actually executed and results; no unperformed test may appear as passed.

### Mandatory certificate fields
- Serial number and status: DRAFT / RIGHTS-PENDING / APPROVED / ISSUED / SUSPENDED / REVOKED / VOID.
- SRI internal IP reference `SRI-COPYRIGHT-2026-0001`.
- Product/service ID, exact name, version, release commit and checksum where applicable.
- Licensee/customer legal name (only after verified order and consent).
- Licensor legal identity and authorised signatory.
- Original SRI-owned contribution covered.
- Third-party/open-source components and notices.
- Licence/terms version and effective date.
- Scope, territory, term, permitted use and exclusions.
- QA evidence reference and reviewer.
- Payment reconciliation reference, if paid.
- Issue date, issuer and verification contact/route.
- Revocation/suspension reason and date, if applicable.

### Issuance rule
A certificate is generated only after: rights cleared; product/service gates passed; terms approved; owner approval recorded; customer identity/order verified; payment reconciled if the licence is paid; and authorised issuer signs. No blank, unsigned, pre-numbered certificate may be presented as issued.

The serial number is an index, not a cryptographic signature. Until a signature and public verification mechanism are implemented and independently tested, describe it as a serialised SRI record, not tamper-proof or blockchain-verified.

## 7. Optimization services catalogue — real, bounded deliverables

These are candidate SRI services to build and validate. They are NOT yet declared sale-ready.

### SRI-SEO-001 — Technical & On-Page SEO Audit
Deliverables: crawl/sitemap and indexability checks where access is authorised; title/meta/H1 review; canonical/robots review; broken-link sample; structured-data validation; image alt-text review; page-speed evidence; prioritized issue register; before/after evidence if fixes are authorised.
Not included: guaranteed rankings, guaranteed traffic, paid backlinks, search-engine affiliation, or access to private analytics without customer permission.

### SRI-WEB-OPT-001 — Website Performance & Quality Optimization
Deliverables: baseline and after metrics from named tools/environment; image/font/script recommendations; Core Web Vitals review; mobile layout and accessibility issue list; safe change plan; rollback notes; tested changes only when authorised.
Not included: guaranteed PageSpeed score, guaranteed conversion uplift, or production changes without written approval.

### SRI-CONTENT-OPT-001 — Content & Conversion Clarity
Deliverables: audience/job-to-be-done brief; content structure; readability and metadata recommendations; factual/claim flags; revised copy; change log.
Not included: fabricated expertise, unverified factual claims, or guaranteed search ranking/conversion.

### SRI-AI-WORKFLOW-OPT-001 — AI Workflow Assessment
Deliverables: current-workflow map; task suitability and risk assessment; prompt/workflow prototype; human-review checkpoints; data minimisation plan; evaluation set and measured results; cost/latency observations where measurable.
Not included: autonomous high-impact decisions, guaranteed model accuracy, or uploading customer confidential data to a model without explicit permission and approved data terms.

### SRI-DATA-QUALITY-OPT-001 — Data Quality & Document Automation
Deliverables: agreed input schema; validation rules; exception report; sample transformations; audit trail; user guide; test evidence.
Not included: statutory audit, certified accounting, legal compliance certification, or claims of error-free processing.

### SRI-RESEARCH-QA-001 — Research & Evidence Quality Review
Deliverables: claim/source register; source quality grades; contradiction and uncertainty flags; traceable summary; review log.
Not included: independent scientific certification unless a qualified independent reviewer actually performs it.

Each service needs a scope, sample output, acceptance criteria, data handling statement, time estimate, price basis, revision limit, and customer support terms before release.

## 8. Existing-buyer matching engine

Search only after a specific SRI item has reached RELEASED. For each item, define:
- Exact job-to-be-done and competing category.
- Current buyer types and procurement language.
- Geography/language/sector the released service can actually serve.
- Technical, security, legal and qualification constraints.
- Comparable existing purchases, contracts, subscriptions, active use or current procurement.

Public lawful sources only: official tenders/RFPs/awards, public contracts, buyer-authored vendor/use announcements, public renewal/replacement notices and official procurement portals. Do not bypass access controls, harvest private contacts, buy personal data, or use leaked datasets.

Evidence grades:
- A: official purchase/award/contract confirmed.
- B: active official procurement/RFP/renewal.
- C: official current use confirmed; purchase route unknown.
- D: weak/third-party signal only.

A/B are priority. C requires a further public need signal. D is research only. Each lead stores buyer organisation, exact matching SRI product ID/version, source URL, publication/access date, quote/snippet, evidence grade, procurement status, eligibility gaps, fit score with reasons, next lawful step and review date.

Never send automatically. Prepare a proposal draft only when product fit, buyer evidence, rights, capacity and procurement eligibility are checked. Human owner approves recipient, content and sending.

## 9. Proposal and income controls

Proposal must state the buyer's documented existing need, matching SRI product/service and version, deliverables, exclusions, acceptance tests, schedule, itemised price/tax assumptions, data/security conditions, support, licence scope and expiry of quote.

Stages: DISCOVERED → EVIDENCE-QUALIFIED → FIT-CHECKED → DRAFT-PROPOSAL → OWNER-APPROVED → SENT → REPLIED → QUOTED/NEGOTIATED → ACCEPTED → PAYMENT-RECONCILED → DELIVERY → CUSTOMER-ACCEPTED → SUPPORT/REPEAT.

Do not count leads, clicks, proposals, purchase orders, invoices, payment screenshots or payout-pending balances as settled income. Count only actual reconciled funds, net of reversals/refunds as applicable.

## 10. Append-only audit log and access controls

Every state transition stores: timestamp (UTC and local zone), actor, prior state, new state, product/service ID, version, commit, evidence links, decision reason, reviewer and approval reference. Corrections are appended; prior history is not erased.

Separate roles:
- Creator/maintainer.
- Rights reviewer.
- QA reviewer.
- Commercial/procurement reviewer.
- Certificate issuer.
- SRI owner approver.

One person may perform multiple roles only when disclosed; high-risk releases and rights claims should receive independent review where possible. Never store passwords, API keys, identity documents, bank details or customer confidential data in GitHub.

## 11. Current implementation status

- Internal SRI reference exists: `SRI-COPYRIGHT-2026-0001`.
- Prior controlled record documents the current root MIT licence conflict.
- This file is a workflow/specification; it is not a functioning software engine.
- No licence has been issued by this document.
- No certificate has been issued by this document.
- No product has thereby become READY_FOR_SALE.
- No SEO/optimization service is thereby certified complete or sale-ready.
- No customer proposal has been sent and no income is claimed.
- Main branch, public site, root `LICENSE`, product catalogue, payment accounts and production services remain unchanged.

## 12. Immediate execution order

1. Build the product/service rights inventory and identify what the existing MIT licence covers.
2. Select one genuinely deliverable candidate from existing SRI assets.
3. Complete its rights review and functional/device/security/privacy tests.
4. Create its product passport, sample output, licence terms and certificate record.
5. Have legal/licensing terms reviewed; obtain SRI owner release approval.
6. Only then run the existing-buyer engine for that exact product.
7. Prepare, but do not send, buyer-specific proposals until owner approval.

**Truth rule:** SRI may brand its own verified work and issue its own contractual licence records within its actual legal authority. It must never present an internal serial, self-issued document, automated check, SEO report, AI output, or generated passport as government registration, independent accreditation, guaranteed result, or proof of rights that has not been established.
