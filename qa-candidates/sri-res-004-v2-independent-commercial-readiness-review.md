# SRI-RES-004 v2 — independent scope and commercial-readiness review

Date: 2026-12-20
Candidate branch: `qa/sri-res-004-evidence-studio-v2`
Candidate file: `qa-candidates/sri-res-004-evidence-first-research-deliverable-studio-v2.html`
Reviewed source SHA: `00025e6dd754eb9815322ecb26aceaf0792c52f2`
Existing browser QA: 75/75 (Chromium, Firefox, WebKit), run `50583823142`

## 1. What the candidate actually delivers

The candidate is a local, manual-input research-pack structuring worksheet. It:
- Requires a topic and research question.
- Captures intended audience, language, target length, deadline/budget context and constraints.
- Parses user-entered source ledger rows into IDs and flags incomplete rows.
- Separates source quotation/paraphrase, claims, interpretation, uncertainty and recommendations.
- Creates a draft with an explicit tool-boundary statement and human-review release rule.
- Exports TXT/JSON, offers clipboard fallback and invokes browser print.

It does not discover customers, conduct research, open or validate source URLs, authenticate source publishers, check citations, fact-check claims, translate, generate findings, create a polished designed report, or deliver a customer order. The sample report structure is a template, not completed research.

## 2. Static code review findings

- All displayed user-entered output is assigned using `textContent`; no user text is parsed as HTML.
- No `fetch`, XMLHttpRequest, WebSocket, external script, `eval`, `new Function`, localStorage, sessionStorage or IndexedDB use was found.
- TXT and JSON are generated locally using Blob/object URLs.
- Input and change events invalidate the previous generated snapshot.
- Required topic and research question block draft generation.
- Source ledger status is deliberately user-entered/not checked; no false verified state is available.
- The print stylesheet hides controls and the introductory `.note`; the generated output itself retains the tool limitation and draft status.

No blocking code defect was identified in this bounded static review. This is not a penetration test, assistive-technology audit, independent research review or physical-device acceptance.

## 3. Product/service distinction

The software alone is **not** a complete research service. A potentially saleable human-led service would need a separate operating procedure in which SRI staff actually:
1. Agree the customer's research question, jurisdiction, date range, language, intended use and exclusions.
2. Select suitable sources and record provenance/access dates.
3. Open and inspect each source; retain source-to-claim traceability.
4. Distinguish primary evidence, secondary reporting, analysis and uncertainty.
5. Verify material facts, numbers, quotations and translations.
6. Conduct a second-person quality review for consequential claims.
7. Deliver the agreed report and source register, then record customer acceptance and support.

The candidate currently supports only the drafting/organisation portion of that workflow. It cannot substantiate claims such as automated research, verified facts, AI-powered research, source authentication or certified reports.

## 4. Commercial readiness blockers

| Gate | Evidence/status |
|---|---|
| Automated browser QA | PASS 75/75 |
| Static code and tool-boundary review | PASS, bounded |
| Physical Android acceptance | PENDING |
| Actual PDF visual inspection | PENDING |
| Independent sample research pack | NOT EVIDENCED |
| Source-to-claim accuracy / second-person review | NOT EVIDENCED |
| Rights and provenance for any customer-facing samples | PENDING |
| Privacy/confidentiality and retention procedure | PENDING |
| Customer scope, exclusions and acceptance terms | PENDING |
| Support/defect correction procedure | PENDING |
| Owner-approved price and delivery capacity | PENDING |
| Owner release approval | PENDING |

## 5. Recommended next validation (no customer contact)

Create one internal sample research pack using a low-risk public topic and authoritative public sources. Record every URL, publisher, publication date, access date, exact claim supported, limitation and review outcome. A second reviewer must verify all material claims against the original sources. Use synthetic/non-personal content only. Inspect the exported TXT, JSON and PDF. This will test whether the proposed human-led service can produce a defensible deliverable rather than merely a well-structured template.

Do not contact prospective buyers or publish a listing until a matching service has passed these gates and the owner explicitly approves release.

## Decision

**NOT READY FOR SALE — NOT APPROVED FOR PRODUCTION.** The v2 candidate is a useful internal drafting aid, but it is not itself a complete research service and no evidence of customer acceptance, payment or settled income exists.
