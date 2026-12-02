# SRI Operating Reset — Revenue, Delivery & Trust First
**Version:** 1.0  
**Date:** 29 November 2026  
**Status:** Proposed operating policy for review; not a claim of legal registration, certification, customer traction, or production readiness.

## 1. Purpose
Make Shirmani Research Institute (SRI) a dependable, evidence-led delivery partner that can win appropriately scoped work, deliver it to an agreed standard, receive payment, and earn repeat business. The objective is not to maximize catalogue size or automation activity.

## 2. Non-negotiable truth rules
1. A product listing, generated asset, workflow run, test fixture, review packet, or catalogue identity is not a sale, customer, payment, delivery, or independent verification.
2. Distinguish **designed**, **prototype**, **implemented**, **tested**, **released**, **customer-used**, **paid**, **accepted**, and **independently verified** states.
3. Never claim a registration, licence, certification, tender eligibility, staff qualification, customer, reference, turnover, or prior contract unless supported by current primary evidence.
4. Do not borrow a partner's credentials or experience as SRI's own. Partner credentials may be represented only with accurate attribution and permission.
5. Keep public aggregate reporting free of customer personal data, private evidence, secrets, bearer tokens, and internal infrastructure details.

## 3. Market-entry policy
Until SRI's legal entity, registrations, statutory obligations, financial eligibility, and relevant experience are verified, prioritize:
- approved subcontracting and delivery-resource work;
- technology or implementation partnerships;
- narrowly scoped private-sector pilots;
- direct small engagements only where contracting, invoicing, tax, and consumer obligations are satisfied.

For every public procurement or prime-contractor opportunity, inspect the original tender, corrigenda, eligibility, EMD/performance security, subcontracting clauses, prior-experience rules, conflict rules, and written approval requirements. A directory listing or aggregator summary is discovery evidence, not legal authority. Never assume subcontracting is allowed.

## 4. Build / Integrate / Partner
- **BUILD** only when SRI can demonstrate a differentiated capability and own its quality, support, security, and maintenance.
- **INTEGRATE** mature external services for commodity infrastructure and capabilities where integration is safer or cheaper than rebuilding.
- **PARTNER** where eligibility, specialist skills, delivery capacity, certification, or field presence is missing.
- Do not clone a large competitor's entire product catalogue. Validate a paying buyer and a bounded use case before expanding scope.

## 5. Initial work-package candidates (not yet certified offers)
Each candidate must pass a capability demonstration and delivery-cost review before it is advertised as available:
1. Software QA: test plans, reproducible defects, regression results, release notes.
2. Data operations: data cleaning, validation rules, quality reports, controlled exports.
3. Technical documentation: user guides, SOPs, API documentation, bilingual content.
4. AI evaluation: test datasets, rubric-based output evaluation, failure analysis, human review.
5. API/workflow integration support: integration mapping, test evidence, runbooks, handover.

Do not promise regulated, safety-critical, security-certified, or high-availability work without qualified personnel, documented controls, and appropriate insurance/approvals.

## 6. Customer-to-cash delivery lifecycle
1. **Discover:** identify a real buyer, problem, budget owner, procurement route, and decision date.
2. **Qualify:** confirm legal contracting route, eligibility, scope, data sensitivity, dependencies, and acceptance authority.
3. **Propose:** provide deliverables, exclusions, milestones, price/tax treatment, assumptions, revision limits, support period, IP terms, confidentiality, and payment schedule.
4. **Contract:** begin only after written authorization and required advance/payment terms.
5. **Deliver:** maintain versioned artefacts, work logs, test evidence, and change approvals.
6. **Accept:** obtain written acceptance or record specific unresolved defects and the agreed remedy.
7. **Invoice and reconcile:** issue lawful invoice/receipt; mark paid only after matching actual bank/provider settlement evidence.
8. **Close and learn:** archive permitted evidence, capture customer feedback with consent, calculate actual margin, and request a reference only with permission.

## 7. Minimum release gates
No customer-facing service may be labelled ready until:
- scope and exclusions are explicit;
- sample output is inspectable;
- repeatable test/QC checklist exists;
- security, privacy, access, retention, and deletion handling are documented;
- pricing and delivery capacity are costed;
- support and failure handling are defined;
- a named human owner approves release.

For software releases, require automated tests plus browser/device testing appropriate to the target users. CI success alone is not proof of usability or production readiness.

## 8. Evidence and revenue states
Use separate states:
- **Enquiry received**
- **Qualified**
- **Proposal sent**
- **Written authorization/contract received**
- **Work in progress**
- **Delivered**
- **Customer accepted**
- **Invoice issued**
- **Payment received and reconciled**
- **Repeat engagement**

A stage may advance only with its corresponding evidence. Payment proof must not expose bank statements or customer identifiers publicly. Customer acceptance must not be represented as identity-verified unless identity authentication is actually implemented.

## 9. Operating metrics
Report only source-backed counts:
- qualified buyer conversations;
- proposals sent and value quoted;
- authorized work orders;
- work delivered on time;
- customer-accepted deliverables;
- invoices issued;
- cash received and reconciled;
- refunds/disputes;
- repeat customers;
- delivery cost and gross margin;
- defects and rework.

Catalogue size, workflow runs, generated media, and review-packet counts belong in separate operational metrics, never in revenue or customer-success totals.

## 10. Architecture and change-control principles
- Keep the public static website as the low-cost information and discovery layer until a proven need justifies more.
- Keep production data, secrets, private evidence, authentication, and payment records behind appropriately secured services.
- Use least privilege, server-side authorization, input validation, rate limits, audit logs, encrypted transport, backups, and tested restore procedures.
- Payment webhooks remain fail-closed until signature validation, replay protection, idempotency, reconciliation, and negative tests pass.
- Never run migrations against production without a verified backup, tested restore path, migration review, and explicit change window.
- Avoid automatic deployment and noisy automation where they create cost, risk, or unreviewed public changes. Prefer bounded, deterministic, manually approved releases.
- Do not introduce paid infrastructure or new vendors without a measured business case and explicit cost approval.

## 11. First execution sequence
**Priority A — protect continuity:** inventory databases and services; verify backups and restore; identify expiry, access, and deployment risks. No destructive changes during discovery.

**Priority B — finish one honest revenue path:** audit the enquiry → written scope → order → payment reconciliation → delivery → customer acceptance path. Close the private-evidence, authorization, privacy, and identity limitations before calling it production-ready.

**Priority C — prove one offer:** select at most two work packages after capability tests; prepare sample deliverables, costed pricing, contract templates, and a partner dossier with truthful legal status.

**Priority D — partner-led market entry:** build a list of qualified prime contractors and technology partners; verify each partner's real work, procurement route, and written subcontracting permission before approaching or accepting work.

**Priority E — scale only from evidence:** expand products, automation, staffing, and infrastructure only after paid demand, delivery quality, repeatability, and margin are demonstrated.

## 12. Governance
This document is an operating proposal, not legal advice and not a statement that the controls above have already been implemented. Any legal filing, contract signature, customer contact, payment, production database change, credential rotation, service deletion, or irreversible infrastructure change requires its own specific authorization and verification.
