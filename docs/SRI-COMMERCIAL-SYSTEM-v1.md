# SRI Commercial System v1.0 — Product-to-Repeat-Income Operating Standard

**Status:** Internal QA specification; NOT approved for public release or customer contact.  
**Branch:** `qa/sri-commercial-system-v1`  
**Mission:** Build SRI's first verified, sustainable income and a repeatable, safe customer-delivery system, in service of human and ecological wellbeing.

## 1. Single operating sequence

No product enters buyer targeting until it passes the release gate. The system runs in this order:

1. **Inventory** — reconcile catalogue ID, concrete source file, dependencies, demo, QR, passport, documentation, price and owner/rights evidence.
2. **Select** — rank by shortest path to a real customer outcome, low completion effort, low risk, and clear existing buyer market. Catalogue price or “ready” label is not proof.
3. **Build** — complete one product to a precise use case; do not multiply near-identical templates.
4. **Verify** — reproducible functional tests, browser/device checks, privacy/security checks, asset/QR/demo checks, independent review, known limitations.
5. **Commercialize** — define exact deliverables, exclusions, prerequisites, support, turnaround, price, revision/refund terms and acceptance criteria.
6. **Rights gate** — confirm SRI owns or is authorized to license every included component; inspect root and third-party licences; create product-specific rights record and certificate only after approval.
7. **Buyer intelligence** — identify organisations already buying/using comparable solutions from lawful public evidence; record source, date, evidence grade and confidence. No private-data scraping or access bypass.
8. **Fit & proposal** — map one verified SRI offer to a documented buyer need; create a tailored proposal with scope, measurable value, price and delivery conditions.
9. **Human approval** — owner reviews and explicitly approves each recipient, message, price and attachment. No automated sending or contact before approval.
10. **Payment & delivery** — written acceptance → invoice/payment instructions approved by owner → reconciled payment evidence → production → QC → delivery → customer acceptance → support → repeat/renewal.
11. **Learning** — record outcomes, objections, defects, repeat usage and version changes; never invent customer, sales or conversion metrics.

**Current gate:** The source audits SP-0001–SP-0300 show 0/300 independently certified READY_FOR_SALE; browser/device tests are not recorded as passed. Therefore the buyer engine can be prepared, but product-specific outreach is blocked until at least one offer passes verification and rights review.

## 2. Product inventory and release register

One row per product/version; never use family-level counts as completed-product counts.

Required fields:
- Product ID, exact name, version, concrete source path, commit SHA, owner/maintainer.
- Primary user, painful task, current alternative, measurable output.
- Functional status: SPECIFICATION / PROTOTYPE / IN TEST / BLOCKED / VERIFIED / RETIRED.
- Test plan, environment/browser/device, test result, evidence link, reviewer and date.
- Dependencies, third-party components and their licences.
- Privacy/data handling, security review, accessibility and known limitations.
- Screenshot, actual demo, instructions, QR scan result, support channel.
- Rights status: OWNED / LICENSED / MIXED / UNKNOWN / BLOCKED.
- Offer price/currency, scope, delivery time, revision count, exclusions, support/refund terms.
- Buyer segment, comparable incumbent solutions and evidence of existing purchase/use.
- Release decision, approving owner, date and decision record.

**Release rule:** A catalogue page, SVG, QR, MP4 filename, QC label, price or generated passport is not test evidence. VERIFIED requires actual working output and reproducible evidence for core cases, failure cases, linked assets, instructions and independent review. Unknown rights or missing critical tests = BLOCKED.

## 3. Prioritisation rule — one product at a time

Score each candidate 0–5 on:
- Customer pain and clarity of outcome (25%)
- Evidence that a comparable buyer market already exists (20%)
- Completion effort and time to first delivery (20%; higher score = lower effort)
- Verifiability and low operational risk (15%)
- Rights/dependency clarity (10%)
- Repeat/retainer potential (10%)

Weighted score = sum(score ÷ 5 × weight). Missing evidence scores 0, not a guess. Tie-breaker: shortest time to a small paid pilot with low delivery risk. Do not choose a product because its family price is higher.

**First candidate to inspect:** SRI-RES-001 Research Brief Studio is an existing concrete asset, but its page is a brief/proposal workflow tool; it is not proof that a writing/research service has been delivered, that the tool is independently tested, or that the underlying service has customer demand. Keep it as a candidate only until full functional and commercial acceptance is evidenced.

## 4. Buyer intelligence engine — existing buyers only

### Allowed public evidence
- Public procurement tender/award/contract notices naming the buyer and purchased category.
- Public company case studies, vendor/customer announcements and annual reports.
- Public job descriptions or role requirements naming deployed tools/workflows (evidence of use, not necessarily purchase).
- Public marketplace reviews or customer stories where the buyer identity and use are openly disclosed.
- Publicly accessible technology/vendor directories, with source date and limitations recorded.

Do not infer an individual person's purchase from a job title, social profile, web visit, email address or general interest. Do not scrape behind logins, buy personal-data lists, circumvent robots/access controls, or collect sensitive personal data. Prefer organisation-level records and business contact channels published for vendor enquiries.

### Evidence grades
- **A — Purchase confirmed:** public contract, procurement award, order or explicit purchase statement.
- **B — Vendor/customer relationship:** named public case study, customer announcement or formal vendor reference; purchase likely/confirmed according to source wording.
- **C — Usage evidence:** public job post, technical documentation or stack disclosure indicates current use; payment/purchase not proven.
- **D — Weak signal:** general category fit, event attendance, generic interest or unverified inference. Do not treat as a qualified lead.

Only A/B may be described as existing purchasers. C is an existing-use lead with purchase status unknown. D is excluded from qualified buyer pipeline.

### Buyer record schema
`buyer_org_id`, organisation name, country/region, sector, public evidence URL, source publisher, publication date, access date, exact excerpt/summary, evidence grade, comparable solution/category, use case, likely decision function (role, not guessed person), public vendor-enquiry channel, SRI offer matched, fit rationale, confidence, data-retention review, next action, reviewer.

### Fit scoring
- Comparable solution already purchased/used: 30
- Match to verified SRI outcome: 25
- Public evidence strength/freshness: 20
- Delivery geography/language fit: 10
- Repeat/ongoing need: 10
- Lawful public business contact route: 5

A high score cannot override missing product verification, unclear rights, or absent owner approval. Keep evidence URL and date beside every lead. Refresh stale evidence before any proposal.

## 5. Proposal and conversion pipeline

Pipeline states:
`DISCOVERED → EVIDENCE_REVIEW → QUALIFIED → OFFER_MATCHED → DRAFT_READY → OWNER_APPROVAL_PENDING → APPROVED_TO_SEND → SENT_BY_OWNER → REPLY_RECEIVED → SCOPE_AGREED → PAYMENT_PENDING → PAYMENT_RECONCILED → IN_PRODUCTION → QC_PENDING → DELIVERED → ACCEPTED → SUPPORT/REPEAT`

Terminal states: `DISQUALIFIED`, `NO_RESPONSE`, `LOST`, `REFUNDED`, `CANCELLED`. Every transition requires timestamp, actor and evidence. No skipped payment, rights or approval gates.

Proposal must state:
- buyer's publicly evidenced current workflow/need (with source, not invasive profiling);
- exact SRI product/service and version;
- deliverables, format, quantity and measurable acceptance tests;
- price, currency, taxes only if legally/owner-verified, payment schedule and validity;
- timeline starting only after scope approval and reconciled payment where applicable;
- buyer prerequisites, exclusions, revision limits, support and refund/cancellation terms;
- data/privacy/security handling;
- rights granted under the applicable SRI certificate and third-party notices;
- named approval and response route.

No fake scarcity, guaranteed savings, fabricated testimonials, unsupported performance claims, or claims that SRI is certified/accredited unless independently documented.

**Approval boundary:** This system may research public organisational evidence and prepare a draft. It must not send email, DM, proposal, quote, invoice, listing, public post or customer communication until the owner explicitly approves the exact recipient, content, offer and channel.

## 6. Licence and certificate system

### Identifier
Reserve master rights-register identifier **SRI-COPY-2026-0001**. This is SRI's internal traceability number, not a government copyright registration number, patent, trademark registration, accreditation, or proof of ownership.

Product-specific certificate numbers must be unique and derived from the master register, e.g. `SRI-COPY-2026-0001-P-SP0001-V1`. Do not reuse a certificate number across products or versions.

### Rights verification before issuance
1. Identify the actual copyright owner/rightsholder for the exact code, text, design, media, data and documentation.
2. Verify author/employee/contractor assignment or written permission where needed.
3. Review root repository licence, each dependency's licence, embedded fonts/icons/images, models/datasets and generated assets.
4. Reconcile conflicting or permissive public licences. A new SRI certificate cannot revoke or override rights already granted under MIT or any other licence.
5. Mark mixed or uncertain components separately; preserve required attribution and notices.
6. Owner/legal reviewer signs the rights schedule.
7. Only then issue a product/version-specific certificate with scope, territory, term, permitted use, restrictions, transfer/sublicensing, support, termination and dispute/contact terms.

### Important current conflict
The repository root `LICENSE` currently contains MIT License text and says `Copyright (c) 2026 Rampaulsaini`. It permits broad use, modification, distribution, sublicensing and sale subject to its terms. Until the owner reviews the repository-wide scope and component-level rights, SRI must NOT advertise exclusive ownership or exclusive SRI-only licensing for all existing repository products. Do not silently replace or remove the MIT licence. Resolve rights product by product and document the decision.

### Certificate states
`DRAFT` → `RIGHTS_REVIEW` → `OWNER_APPROVED` → `ISSUED` → `SUSPENDED/REVOKED/EXPIRED`.
Only ISSUED certificates may be supplied to a customer. A template, serial number or generated PDF is not an issued legal certificate by itself.

## 7. Customer delivery and first-income controls

Before accepting a paid order:
- approved scope/quote and buyer acceptance;
- rights clearance and exact licence grant;
- payment method/account and tax treatment approved by owner;
- payment reconciled to actual funds received (not screenshot alone, pending transfer or invoice);
- delivery date, revision and support capacity confirmed.

Delivery packet:
- product/service ID and version;
- files/output and checksum where practical;
- usage guide, prerequisites and limitations;
- applicable issued licence certificate and third-party notices;
- QC checklist with actual results and evidence;
- acceptance request and support route.

After delivery, record acceptance, defect resolution, repeat need and permission for any testimonial/case study. Never publish buyer identity or work without permission.

## 8. KPI dashboard — evidence-based only

Track:
- `N_inventory_reviewed`, `N_verified_release`, `N_rights_cleared`;
- A/B/C buyer evidence counts, qualified buyer count, source freshness;
- owner-approved proposals, sent proposals, replies, scopes accepted;
- payment pending vs reconciled, gross settled revenue, refunds;
- on-time delivery, acceptance, defects, repeat purchases.

Formulae:
- Verified release rate = verified products ÷ products reviewed.
- Rights clearance rate = rights-cleared products ÷ products proposed for release.
- Qualified buyer rate = A/B/C qualified organisations ÷ organisations reviewed.
- Proposal conversion = accepted scopes ÷ proposals actually sent.
- Settled revenue = payments reconciled to actual received funds minus refunds.
Always show numerator, denominator, period and evidence. No percentage without them.

## 9. Immediate execution order

1. Keep this standard and the rights-number register in the isolated QA branch.
2. Reconcile the root MIT licence and identify one narrow product/service whose rights can be cleared.
3. Finish and independently test that offer; attach real screenshots/demo/instructions and exact deliverable.
4. Set a low-risk pilot price only after costing delivery time, revisions, fees and support.
5. Search public A/B/C evidence for organisations already buying/using the same category.
6. Prepare a ranked buyer register and tailored proposal drafts with citations/source URLs.
7. Obtain owner approval for each exact outreach action; only then send.
8. Reconcile actual first payment; deliver; obtain acceptance; offer repeat service.

**No upfront spend is assumed.** No paid ads, data purchases, paid subscriptions, paid upgrades or platform fees are authorized by this document. It does not itself create revenue or enable automatic sending.

## 10. Current truthful status

- This is an internal operating specification, not a deployed software engine.
- Public research has recorded 7 preliminary B-grade procurement award signals in related content/language categories; these are not yet qualified SRI leads because primary GeM documents, exact scope/eligibility, current need, and SRI offer readiness still require verification. See `docs/sales/public-buyer-evidence-snapshot-2026-12-19.md`.
- No proposal has been sent; no customer has been contacted; no sale or settled revenue is claimed.
- No exclusive licence/certificate has been issued.
- This branch is not merged or published.
