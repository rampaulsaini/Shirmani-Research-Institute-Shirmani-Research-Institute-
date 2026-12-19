# SRI Commercial Readiness, Existing-Buyer Engine & Copyright Register

**Institute:** Shirmani Research Institute (SRI)  
**Record date:** 2026-12-19  
**Document status:** Controlled working specification — NOT a public offer, legal certificate, product release, or evidence of sales.  
**Branch:** `governance/sri-ipr-buyer-engine-v1`

## 0. Permanent SRI internal copyright / IP reference

**SRI-COPYRIGHT-REGISTRY-ID: `SRI-COPYRIGHT-2026-0001`**

This is SRI's internal, stable reference number for its copyright/IP evidence register. Use it consistently in future SRI-owned product passports, provenance records, release manifests, licence records, and internal certificate records when appropriate.

**Legal meaning:** this is an internal identifier only. It is not a government copyright registration number, trademark registration, patent, independent ownership finding, or legal certificate. Do not describe it as one. A record bearing this ID does not by itself prove ownership.

**Standard attribution line (use only on material whose rights have been checked):**  
`© 2026 Shirmani Research Institute (SRI) — SRI-COPYRIGHT-2026-0001`

Do not place this line on third-party or open-source material as if SRI owns it. Preserve upstream notices and required attributions.

## 1. Decision summary and present evidence boundary

The operating order is:

1. Identify the exact existing SRI item and its concrete deliverable.
2. Verify authorship/provenance and every third-party dependency or asset licence.
3. Make the item genuinely usable and complete its functional, security, privacy, accessibility, mobile and delivery tests.
4. Create its product passport, demo, price, support/refund scope and product-specific licence.
5. Only then discover organizations already buying/using a comparable solution.
6. Qualify each buyer from public, lawful evidence; prepare a tailored proposal.
7. Send only after owner approval; record the actual sent-message evidence.
8. Count income only after actual funds are reconciled; then deliver, obtain acceptance, support and pursue repeat work.

**Current known status from the preceding SRI audit work:** the full 5,000-entry catalogue has no independently certified `READY_FOR_SALE` item in the available audit record. A source-level review of 300 production pages found no item certified ready among those 300; this was not a complete browser/device test of all 5,000. Three isolated QA candidates and an acceptance test matrix exist, but browser test results are still pending. Do not claim that those candidates have passed QA.

**Important rights conflict to resolve:** the repository's current root `LICENSE` contains the MIT License and names `Rampaulsaini` as copyright holder for the covered software. MIT grants broad permissions, including use, modification, distribution, sublicensing and sale, subject to its conditions. Do not issue an exclusive SRI-only licence for code covered by that existing MIT grant, or silently replace/revoke that grant. First map which files and commits it covers, verify ownership and third-party rights, and obtain legal review. Future SRI-owned works can receive a separately scoped licence only after rights clearance. This document does not change the root LICENSE.

## 2. Single product readiness register — one row per actual item

Maintain one canonical record for each product/tool/AI service. A catalogue title, generated page, screenshot, QR code, demo link or workflow record is not proof of a completed product.

Required fields:

| Field | Required evidence |
|---|---|
| SRI product ID | Stable unique ID, not reused |
| Name / family / version | Exact catalogue entry and version |
| Concrete deliverable | Working source/build or completed human-delivered service output |
| Customer problem | Specific job the buyer already pays to solve |
| Intended buyer | Role, organization type, use context |
| Functionality | Reproducible input → action → output |
| QA | Test cases, expected/actual result, date, environment, reviewer |
| Security/privacy | Data flow, permissions, retention, secrets scan, risk notes |
| Accessibility/device | Keyboard, screen reader basics, mobile and supported browsers |
| Provenance | Creator, source commit, creation evidence, assets, dependencies |
| Rights status | SRI-owned verified / owner assertion only / third-party licensed / open source / unknown |
| Licence | Exact version, permitted use, limits, attribution, term, support, refund |
| Passport/demo | Product-specific passport, real demo, usage guide and limitations |
| Price | Evidence-based proposed price; final quote only after scope |
| Delivery | File/link, version, manifest/checksum where suitable, acceptance criteria |
| Release decision | BLOCKED / IN TEST / DEMO ONLY / READY FOR OWNER APPROVAL / RELEASED |
| Buyer evidence | Public source, date, signal grade, exact matching need |
| Commercial stage | DISCOVERED / DRAFT READY / SENT / REPLIED / QUALIFIED / QUOTED / ACCEPTED / PAID / DELIVERED / ACCEPTED BY CUSTOMER / REPEAT |

No row may be labelled `READY_FOR_SALE` unless all mandatory evidence is attached and a named human reviewer signs the release decision.

## 3. Product build and certification sequence

Apply this same gate to every SRI product, tool and AI service:

- **Gate A — Identity:** unique ID, name, version, exact deliverable, intended use and buyer.
- **Gate B — Rights:** SRI authorship/ownership evidence; all code, model, dataset, font, image, audio, video and dependency licences checked for commercial use and redistribution. Unknown rights = BLOCKED.
- **Gate C — Completion:** real working deliverable; remove placeholder buttons, mock outputs, generic templates presented as specialist capability, and unimplemented claims.
- **Gate D — Quality:** test normal, boundary, invalid-input, failure and recovery paths; record expected vs actual results. Include browser/device tests where relevant.
- **Gate E — Safety:** privacy/data minimization, no exposed secrets, secure handling, accessibility, supported environment and honest limitations.
- **Gate F — Customer package:** actual demo, setup/use guide, product passport, support route, version history, price and fulfilment/refund terms.
- **Gate G — Commercial/legal:** rights-cleared SRI licence, third-party notices, tax/payment/consumer obligations reviewed for the intended market.
- **Gate H — Release:** reviewer, date, commit, checksums and release decision recorded. No automatic publication or sale.

Allowed public statuses: `SPECIFICATION`, `PROTOTYPE`, `DEMO ONLY`, `IN TEST`, `BLOCKED`, `READY FOR OWNER APPROVAL`, `RELEASED`, `RETIRED`.

## 4. SRI licence and certificate policy

### 4.1 Rights classes

Every component must be assigned one of these classes:

- **SRI-OWNED / VERIFIED:** documentary evidence supports SRI ownership and commercial licensing authority.
- **SRI-OWNER-ASSERTED / UNVERIFIED:** assertion exists, but provenance/rights review is incomplete.
- **THIRD-PARTY COMMERCIAL LICENCE:** use only within the provider's actual terms; retain licence evidence.
- **OPEN-SOURCE COMPONENT:** preserve required licence, notices and attribution; check commercial use, distribution and copyleft obligations.
- **CUSTOMER-SUPPLIED / CUSTOMER-OWNED:** use only within customer authorization and agreed scope.
- **UNKNOWN / DISPUTED:** quarantine from sale until resolved.

A product containing third-party components may be sold only if all relevant licences permit the exact intended commercial use and distribution. The customer-facing certificate must distinguish SRI's original contribution from third-party components.

### 4.2 Licence formats to consider after legal review

Choose per product; do not assume one licence fits all:

- Single-user / personal-use licence.
- Single-organization internal-use licence.
- Commercial-use licence with defined users, sites or seats.
- Subscription/term licence with expiry and renewal conditions.
- Custom enterprise licence.
- Human-delivered service terms and deliverable-use rights (not a software licence unless software is actually included).

Each licence must specify: licensor's legal identity and authority; licensed product/version; licensee; territory; term; permitted users and purposes; installation/use limits; copying, modification and redistribution rights; third-party components; fees/taxes/payment; support/updates; warranty/disclaimer; termination; refunds/cancellations; governing law/dispute process; effective date; and authorized signatory. Have qualified counsel review before issue.

### 4.3 Certificate template — do not issue until every field is verified

`SRI PRODUCT LICENCE & PROVENANCE RECORD`

- Internal reference: `SRI-COPYRIGHT-2026-0001`
- Certificate serial: `SRI-LIC-[PRODUCT-ID]-[VERSION]-[SEQUENCE]`
- Product ID / exact name / version:
- Licence holder (legal name):
- Licensor (verified legal identity and authority):
- Original SRI-owned components:
- Third-party/open-source components and notices:
- Rights review evidence and reviewer:
- Licence name/version and full terms URL or attached terms:
- Permitted use / prohibited use:
- Territory / term / effective date:
- Payment/transaction reference (only after verified payment, if licence is paid):
- Product release commit / checksum:
- Verification method and date:
- Authorized signatory:
- Certificate status: DRAFT / RIGHTS CHECK PENDING / ISSUED / REVOKED.

A certificate must never say "government registered", "exclusive", "patented", "copyright registered", "independently verified" or "SRI owns every component" unless separate evidence proves that exact claim. A certificate is a record of the stated licence grant; it is not a substitute for legal registration or proof of title.

## 5. Existing-buyer discovery engine — find buyers, not people to educate

### 5.1 Matching rule

Do not search broadly for people who might someday need technology. For each released SRI product, search for organizations that already demonstrate a comparable purchase, contract, procurement, subscription, vendor relationship, active use, or explicit renewal/replacement need.

Search only public, lawful sources such as:
- Official procurement/tender portals and award notices.
- Public contract awards, vendor case studies and buyer-published implementation announcements.
- Official organization websites describing current tools/platforms and operational use.
- Public RFPs, requests for quotation, renewal notices, replacement projects and vendor requirements.
- Public job descriptions or technical documentation only as weaker evidence of active use, not proof of purchase.
- Public company/vendor customer stories, cross-checked against the buyer's own publication where possible.

Never bypass access controls, scrape private contact details, buy personal data, infer sensitive attributes, harvest personal phone numbers, or use leaked/private datasets. Respect robots, site terms, privacy law, opt-outs and reasonable contact limits.

### 5.2 Evidence grades

- **A — Purchase confirmed:** official buyer procurement/award/contract or buyer-authored statement that identifies the comparable purchased solution.
- **B — Active procurement:** official current RFP/tender/renewal/replacement notice for the comparable category.
- **C — Use confirmed, purchase unknown:** official buyer source confirms current operational use, but purchasing route or payment is not public.
- **D — Weak signal:** job listing, generic vendor case study, directory entry or unverified third-party claim. Research lead only; not a qualified buyer.

Only A and B are priority proposal candidates. C requires additional public evidence of an active need and careful qualification. D is not proposal-ready.

### 5.3 Buyer fit score (transparent, not a prediction)

Score each factor 0–2 and retain source links:
1. Same job/problem as the SRI product.
2. Evidence of current spend/procurement/use.
3. Product capability and technical fit.
4. SRI rights, quality and security evidence adequate for the buyer.
5. Publicly published official contact route and a legitimate reason to contact.

Maximum 10. Do not calculate a score if evidence is missing; mark UNKNOWN. A high score cannot override a failed product release or rights gate.

### 5.4 Prospect record

- Prospect ID:
- Organization and country:
- Official website/domain:
- Comparable product/category already purchased or used:
- Evidence grade (A/B/C/D):
- Exact public evidence URL, title, publication date and access date:
- Evidence excerpt / what it proves and does not prove:
- Current procurement or replacement need:
- SRI product ID/version matched:
- Feature/price/security/rights gaps:
- Fit score and rationale:
- Official published business contact route:
- Contact restrictions/opt-out:
- Tailored proposal draft:
- Owner approval: PENDING / APPROVED / DECLINED:
- Sent status and timestamp (only if actually sent):
- Reply / qualification / quote / payment / delivery evidence:

Do not create fake prospect rows or fill the register with guessed buyers. Empty is an honest state.

## 6. Tailored proposal — preparation template, never auto-send

**Subject:** Alternative for [specific existing tool/workflow] — [verified SRI product ID]

Hello [officially published recipient/team],

Your public [procurement notice / buyer statement / official implementation page] indicates that your organization currently [specific evidenced purchase, use or procurement need]. I am contacting you on behalf of Shirmani Research Institute to ask whether a comparison with SRI's [exact product/version] would be relevant.

**Relevant match:** [only tested, released capabilities that map to the documented need]  
**Evidence:** [SRI demo, passport, test report, rights/licence summary]  
**Limitations and dependencies:** [plainly state]  
**Proposed scope:** [specific deliverables and exclusions]  
**Price and terms:** [only after scope and owner-approved quote]  
**Evaluation:** [a low-risk, no-obligation evaluation only if actually available and approved]

If this is not the appropriate contact or your organization does not wish to receive further messages, please let us know and we will not follow up.

Regards,  
Shirmani Research Institute

This is a draft template. It has not been sent. Personalize from a verified official source, avoid unsupported competitor claims, and obtain owner approval before sending.

## 7. One auditable customer-to-income pipeline

`PUBLIC BUYER EVIDENCE → PRODUCT MATCH → RIGHTS & RELEASE GATE → PROSPECT QUALIFIED → PROPOSAL DRAFT → OWNER APPROVAL → SENT EVIDENCE → REPLY → SCOPE & QUOTE ACCEPTED → PAYMENT VERIFIED → PRODUCTION → QC → DELIVERY → CUSTOMER ACCEPTANCE → SUPPORT → REPEAT`

Rules:
- A discovered organization is not a lead until its need and evidence are recorded.
- A prepared draft is not a sent proposal.
- A sent proposal is not an accepted order.
- An accepted quote is not payment.
- A payment screenshot alone is not reconciled funds.
- A delivery link is not customer acceptance.
- Revenue = actual funds received minus refunds; report fees separately.
- Record customer consent, minimum necessary personal data, retention/deletion and opt-out.
- Use one unique prospect ID, quote ID, order ID and delivery ID; prevent duplicate or double-counted records.

## 8. Work plan and release priorities

1. **First:** finish selecting and testing the highest-value concrete deliverable among the existing SRI catalogue; do not assume the 5,000 catalogue labels are 5,000 finished products.
2. **Second:** clear ownership/dependency rights and resolve the existing MIT licence scope before offering SRI-only licences.
3. **Third:** issue a complete product passport and evidence-backed licence for that specific cleared item.
4. **Fourth:** run buyer discovery against organizations already buying/using that exact category; prioritize A/B evidence.
5. **Fifth:** prepare individualized proposals and an evidence register. No bulk campaign.
6. **Sixth:** after owner approval, send through official published business channels; record evidence.
7. **Seventh:** convert accepted paid work into a repeatable delivery/QC/support cycle and measure settled income.

Zero-upfront-cost rule: use existing authorized assets and public sources. No paid ads, data lists, subscriptions, API spend, proposal fees or upgrades without explicit approval. No publication, listing, customer contact, payment-account change, deployment, merge or production mutation is authorized by this working document.

## 9. What this commit does and does not do

It creates an internal operating specification and reserves the stable internal reference `SRI-COPYRIGHT-2026-0001` in this branch. It does not modify the production website, root MIT licence, catalogue, product pages, payment settings or customer records. It does not certify ownership, issue a customer licence, complete product QA, identify a qualified buyer, send a proposal, publish an offer, or earn revenue.

**Next evidence gate:** one exact product ID must pass functionality + rights + release review before a matching buyer search can produce a truthful product proposal.


## 10. First public buyer-signal scan (19 December 2026)

This is a small evidence test of the buyer-discovery method, not a qualified SRI prospect list and not permission to bid or contact anyone.

### Signal 1 — National Investigation Agency (India): language translation/transcription rate contract

- Public notice: [Tender ID 2026_NINVA_937387_1, No. 001/2026](https://tenderkart.in/tender/50686a3c-6144-4a38-8d46-973ac89f48c8); official e-procurement portal identified by the notice: https://eprocure.gov.in/nggepnic/#/
- Buyer signal: active open tender published 11 Dec 2026; bid deadline 8 Jan 2027; 365-day rate contract; language translation and transcription, including Hindi/English pairs.
- Evidence grade: **B — active procurement** (third-party tender index mirrors CPPP details; verify the live official notice and corrigenda before any action).
- Material barriers reported in the tender summary: ₹25,000 EMD (exemption may apply only to eligible bidders); legal constitution and GST; minimum 3 years' translation/transcription experience for government/PSU; at least one similar government/PSU contract of ₹10 lakh per annum in the last 3 years; turnover above ₹10 lakh in each of the last 3 financial years. Confirm every condition against the original NIT.
- SRI decision: **NOT QUALIFIED / DO NOT BID on current evidence.** SRI has not established the required entity, GST, government references, turnover, empanelment, EMD capacity or language coverage. Do not spend money or make legal declarations to pursue this.
- Learning: this is a real existing buyer of translation services, but it is not a justified target until SRI's eligibility and delivery capability are independently proven.

### Signal 2 — UNDP Nepal: translation/proofreading/editing titled RFQ

- Official notice: [UNDP/UNGM Notice 325263 — UNDP-NPL-00774](https://www.ungm.org/Public/Notice/325263).
- Published 9 Dec 2026; closing 21 Dec 2026 at 07:15 (GMT-4) as shown on the notice. The notice description says the work is to design and release vacancy/procurement advertisements in national and regional newspapers.
- Evidence grade: **B — active procurement**, but product/service match is weak: the detailed description emphasizes newspaper media placement, not merely proofreading or editing.
- SRI decision: **DO NOT PROPOSE on title alone.** The full solicitation and delivery/registration requirements must be reviewed; do not assume SRI can supply newspaper placement or qualify as a media vendor. Deadline is imminent.

### Signal 3 — Bandhan Bank: translation and proofreading RFP

- Public document copy: [Bandhan Bank RFP document](https://indiatendersregister.com/tender/west-bengal/request-for-proposal-for-translation-and-proofreading-services-know-more-decembe-T614535A3AB43/document/1406450).
- The RFP described active demand for regional-language translation, proofreading and linguistic QA across banking apps, web, UPI, WhatsApp banking, notifications, FAQs and regulatory/customer communications.
- The listed submission deadline was 11 Dec 2026; it is **closed** as of this scan. The RFP also asked for at least two years' experience and BFSI references.
- Evidence grade: **A/B historical buyer procurement evidence**, not an open opportunity.
- SRI decision: **ARCHIVE AS MARKET EVIDENCE; DO NOT CONTACT AS AN OPEN RFP.** Do not claim BFSI experience or references that SRI cannot evidence.

### Scan conclusion

There is genuine public demand for language services, but the three signals do not establish that SRI is currently eligible or ready to fulfil those contracts. The first two have substantial fit/eligibility issues; the third is closed. **No proposal has been sent, no bid has been submitted, and no income is claimed.** Continue with small, directly deliverable SRI offers and A/B public buyer evidence only after a specific SRI product/service passes its own rights, capability and release gates.


## 11. Catalogue audit update — SP-0301 to SP-0350 (19 December 2026)

- Source files fetched and inspected: 50/50.
- Exact range: SP-0301–SP-0350; no ID gaps.
- Batch report: [source-audit-sp-0301-0350.md](../../qa/sp-0301-0350-source-audit/qa-candidates/source-audit-sp-0301-0350.md).
- Batch report blob SHA: `bd4cf12c7838d8175a28eb9a93a93880974ffc49`.
- Batch conclusion: 0/50 independently certified READY_FOR_SALE; browser/device tests NOT RUN.
- Cumulative source-level catalogue pages inspected in recorded batches: **350/5,000 (7%)**. This is inspection coverage only, not completion, quality, saleability or independent verification of 7% of the products.
- Across this batch the same small set of generic handlers recurs: arithmetic, simple text counts, title/description echo, JSON parse, visual brief, basic X/O placement, generic plan, claim/source/evidence echo, generic production package and quantum gate selector with hardware NONE.
- No customer-facing product release, dispatch, buyer contact, bid, proposal send, sale or income resulted from this audit.

## 12. Additional existing-buyer evidence scan — public procurement (19 December 2026)

### Serious Fraud Investigation Office (SFIO), under Ministry of Corporate Affairs — translation/transliteration/transcreation/transcription services

- Public award index: [GeM contract GEMC-511687720239250](https://tenderkart.in/tender/b63d93e0-9410-4f96-8779-424abae413a7). The indexed buyer is the Serious Fraud Investigation Office (SFIO), under the Ministry of Corporate Affairs.
- Index reports a ₹24,500 direct-purchase award dated 26 Oct 2026 to Lingo Solution Private Limited for translation/transliteration/transcreation/transcription services.
- Evidence grade: **B — reported contract award, primary GeM contract PDF should be checked before relying on it as verified procurement evidence.**
- What it proves: an organization in this service category has publicly reported paid procurement.
- What it does not prove: that the buyer is seeking another supplier, that SRI meets eligibility, or that SRI has comparable experience/quality/security capability.
- SRI action: record as market demand evidence only; no contact or proposal.

### Indian Space Research Organisation — ISRO Propulsion Complex translation/transcription procurement

- Public GeM bid mirror: [GEM/2026/B/8193535](https://tenders.infralens.in/gem/translation-and-transcription-services-8193535).
- Published 23 Oct 2026; closed 14 Nov 2026. Reported requirement included 3,000 minutes of translation/transliteration/transcreation/transcription, with an award/contract period described as three years and technical evaluation criteria.
- Evidence grade: **B — closed procurement notice; buyer's official GeM documents should be retained before relying on detailed terms.**
- SRI action: archive as evidence of existing institutional demand, not an open lead. Do not claim qualification.

### Digital India Corporation — Bhashini Division language service provider empanelment

- Official eProcurement result: [Tender ID 2026_DIT_928282_1](https://eprocure.gov.in/eprocure/app?component=%24DirectLink&page=FrontEndViewTender&service=direct&session=T&sp=SELRrC7NlLm9CkTuDmPr34A%3D%3D).
- The official result identifies an EOI for empanelment of language expert service providers; published 30 Sep 2026; bid submission ended 20 Oct 2026.
- Evidence grade: **B — official procurement/empanelment notice, closed.**
- SRI action: archive as evidence that language-service vendor empanelment exists; do not apply retrospectively or imply SRI is empanelled.

### Buyer-engine decision

These records strengthen the evidence that institutional buyers already procure language services. They do **not** make SRI eligible or ready. The current catalogue's generic text handlers are not a substitute for a proven translation service, professional linguists, domain review, confidentiality controls, references, and vendor eligibility. Continue rights-cleared product/service readiness first. Do not send proposals or bids until there is a released matching deliverable and independently documented eligibility.


## 13. Existing manual service lane inspected — Writing & Research (19 December 2026)

Files inspected on `main`:
- `services-writing-research.html` — blob SHA `5201d5d1bb5d6bd3b8d4e99abf24277ad7778489`.
- `writing-research-enquiry.html` — blob SHA `524b1ff4a9e5961821d9745bc97dec6e2506c093`.
- `writing-research-portfolio.html` — blob SHA `07e56f79f3f96193b2f5ac8b54eccb38f34c86ce`.
- `editing-proofreading-sample.html` — blob SHA `a08d3c28352765824c53733a18d397ab652124d2`.
- `writing-research-service-offer.html` — blob SHA `70cc8f75593bd418edcd3034788d3878729ead73`; it explicitly redirects users to the current service page and is marked old/noindex.

### What is concretely present

- A public manual service page with three defined offers: Editing/Proofreading (up to 500 words), Article/Web Copy (up to 1,000 words), and Source-based Research Brief (about 800–1,200 words, up to three agreed public/customer-provided sources).
- An enquiry form and a manual email/WhatsApp enquiry path; links create an enquiry/draft but do not themselves send a message or establish an order.
- An illustrative portfolio with bilingual explainer and a source-organized research structure.
- One Hindi proofreading before/after demonstration sample, clearly labelled as self-created and not customer work/testimonial.
- Clear scope-first, human-reviewed delivery language and no guaranteed SEO ranking claims.

### Blocking inconsistencies and missing proof

1. **Conflicting price references:** current service page proposes ₹999+ editing, ₹2,999+ article/web copy and ₹1,999+ research brief. The linked editing sample says ₹499+ for up to 700 words. The old/noindex offer page also contains superseded ₹499/₹999/₹1,499 references. These are inconsistent and must be reconciled before any customer quotation or campaign.
2. **Word-count mismatch:** current service page editing limit is 500 words; sample page says up to 700 words. Standardize.
3. **Portfolio samples are illustrative:** they are not paid client work, customer references, testimonials or independent quality certification.
4. **No evidence in these files of completed customer orders, accepted quotes, reconciled payment, delivery acceptance, repeat customers, or independent reviewer sign-off.**
5. **Rights:** original SRI authorship and third-party source/image/tool rights still need a per-asset provenance record. A source link in a sample is not by itself a complete licence review.
6. **Service boundary:** these pages describe writing/editing/research briefs, not a qualified institutional translation/transcription vendor, BFSI linguistics provider, newspaper media-placement supplier, or a certified AI product.

### Release decision

**Status: EXISTING MANUAL PILOT SERVICE — READY FOR OWNER REVIEW, NOT INDEPENDENTLY CERTIFIED.**

This is a more credible near-term income candidate than the generic catalogue modules because it defines deliverables and has real enquiry/portfolio pages. It is not labelled READY_FOR_SALE or independently verified. Before any customer approach:
- choose one canonical rate and word limit for each service;
- check and correct all conflicting public price references only after owner approval;
- define actual turnaround, revision, file formats, confidentiality/data deletion, rights transfer/licence, refund/cancellation and acceptance criteria;
- produce one complete sample deliverable for each paid service type and obtain an independent review;
- confirm the enquiry path works and where submissions are stored/accessed;
- prepare buyer qualification evidence for organizations already procuring the same narrowly scoped service.

No public page was modified by this audit. No enquiry was sent and no customer was contacted.


## 14. Additional public procurement signals (19 December 2026)

- **India Brand Equity Foundation (IBEF), Department of Commerce:** public result for GeM bid GEM/2026/B/8162104 reports website content generation/updation procurement, closed 6 Nov 2026, with an awarded vendor. The result summary reports 3 years' experience and ₹1.84 crore turnover requirement. This is a category-level buyer signal, not a qualified SRI opportunity. See https://tenders.infralens.in/gem/content-generation-and-updation-on-website-8162104.
- **Maharashtra DGIPR:** GeM bid GEM/2026/B/8165407 is reported as an active magazine-production contract closing 21 Dec 2026, with ₹60 lakh value and ₹2 lakh EMD. Its combined scope includes writing, editing, translation, design, printing and distribution. This is not a service SRI has proven able to deliver. See https://tenderkart.in/tender/cfb86a92-2fa7-417a-a4f4-33807fdf41d0.

**Decision:** record both as evidence that institutions already procure content services. Do not bid or contact: current SRI evidence does not establish the required turnover, experience, language QA, printing/distribution capacity or institutional references. Prioritize a smaller buyer with a narrow, directly deliverable writing/editing/research requirement.


## 15. Catalogue source-audit checkpoint — SP-0301 to SP-0350 (19 December 2026)

- Inspected and fetched all 50 production HTML files SP-0301–SP-0350; exact source blob SHAs are recorded in the isolated batch report.
- Batch report: https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/blob/qa/sp-0301-0350-source-audit/qa-candidates/source-audit-sp-0301-0350.md
- Report blob SHA: `bd4cf12c7838d8175a28eb9a93a93880974ffc49`.
- Source-level batch result: `READY_FOR_SALE 0/50`; browser/device testing not run.
- Observed implementation families: basic arithmetic; simple character/whitespace/line counts; title + 160-character SEO text; JSON.parse-only inspection; visual brief/spec output; basic 3×3 X/O placement; fixed-stage planning; claim/source/evidence echo with downstream verification; generic brief-to-package; quantum gate selection with hardware NONE.
- Product-specific names, passport/QR/QC fields, prices and demo routes do not establish completed functionality, independent QC, rights clearance or delivery readiness.

### Cumulative reviewed scope

Across SP-0001–SP-0350, **350 production HTML pages have been source-audited** in separate recorded batches. The current evidence supports **0/350 independently certified READY_FOR_SALE**. This is a source-review result, not a claim that 350 browser tests were run or that every catalogue entry is worthless. The remaining SP-0351–SP-5000 pages have not yet been source-audited in this sequence; browser/device acceptance remains pending for the isolated QA candidates.

### Next release and income gate

1. Continue the source audit in the next 50-page block, SP-0351–SP-0400, preserving all source blob SHAs.
2. In parallel, do not generate a buyer pitch for a catalogue item until a specific deliverable is built/confirmed, tested in a real browser, rights/dependency-cleared, and owner-approved for sale.
3. For each eligible item, map only public, lawful evidence of existing procurement or current use of the same product/service category. Keep buyer leads graded A (public award/payment), B (official active procurement), C (usage confirmed/payment unknown), or D (inference); do not call D a customer.
4. Prepare a tailored proposal only after buyer eligibility, scope fit, delivery capacity, pricing and licence terms are evidenced. Sending any proposal/contact remains owner-gated.
5. Keep the SRI internal copyright registry ID `SRI-COPYRIGHT-2026-0001` as an internal reference only. It is not a government registration or legal certificate. Apply SRI attribution and SRI-issued licence certificates only to rights-cleared SRI-owned deliverables; preserve third-party notices and open-source obligations.

No main-branch change, merge, deployment, public listing, customer contact, proposal sending, bid, or sale was performed in this checkpoint.
