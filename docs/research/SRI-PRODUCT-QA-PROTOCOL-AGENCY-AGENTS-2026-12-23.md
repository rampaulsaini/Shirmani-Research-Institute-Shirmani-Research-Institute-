# SRI Product QA Protocol — Agency Agents Evaluation (2026-12-23)

**Status:** Review-branch proposal; not merged, published, or deployed.  
**Purpose:** Define a repeatable, evidence-first QA protocol for SRI's existing products. Agency Agents are optional specialist instruction sources, not trusted authorities or an independent runtime.

## 1. Governing rules

This protocol is subordinate to `AGENT-GOVERNANCE.md`.

- The repository owner retains authority for irreversible, financial, legal, account, publication, deployment, and external-service actions.
- A generated claim, agent opinion, catalogue field, QC code, demo asset, or second model's agreement is not proof by itself.
- An agent must not certify its own work. The authoring/test role and the final review role must be distinct where practical.
- Missing evidence means `NOT_VERIFIED`, not PASS.
- Never run destructive, load, write, payment, customer, or production tests against live systems. Use isolated fixtures or an explicitly authorized test environment.
- Do not install or execute third-party agents merely because their Markdown instructions were reviewed.

## 2. Product-level evidence record

Create one record per product ID. Preserve the source revision and test context.

Required fields:
- Product ID, catalogue name, declared engine/module, source file paths.
- Source commit SHA and file blob SHAs.
- Claimed user problem and exact advertised capabilities.
- Observed actual behavior, including what the product does not do.
- Test environment: OS, browser/runtime, version, network state, date/time.
- Test case ID, input/fixture, expected result, actual result, PASS/FAIL/BLOCKED/NOT_RUN.
- Evidence pointer: log, screenshot, output file, reproducible command, or source line reference.
- Known defects, limitations, dependencies, accessibility/security concerns.
- Ownership/rights evidence and dependency/license review status.
- Packaging, installation, compatibility, delivery, support, and commercial approval states.
- Reviewer identity/role and review date.
- Final readiness state and explicit reason.

Never put credentials, private customer data, payment secrets, or access tokens in the evidence record.

## 3. Separate gates — do not collapse them into one PASS

| Gate | Minimum evidence | If missing or failed |
|---|---|---|
| G0 Identity & source | Stable product ID; exact source revision and asset paths | BLOCKED |
| G1 Capability truth | Every advertised feature mapped to observable behavior | NOT_VERIFIED or FAIL |
| G2 Functional behavior | Reproducible positive, negative, boundary, and empty-input tests | NOT_RUN / FAIL |
| G3 Runtime & compatibility | Actual browser/runtime execution on declared supported targets | NOT_RUN / BLOCKED |
| G4 Security & privacy | Input handling, data exposure, permissions, dependencies, safe failure | BLOCKED until checked |
| G5 Accessibility & usability | Keyboard, labels, focus, contrast and relevant assistive checks | NOT_RUN / FAIL |
| G6 Packaging & delivery | Complete artifact, install/use instructions, dependency and offline behavior | NOT_VERIFIED |
| G7 Rights & provenance | SRI ownership or valid permission; third-party licenses and attribution | BLOCKED |
| G8 Commercial readiness | Approved scope, price, terms, channel, support and fulfilment route | NOT_CONFIGURED until approved |
| G9 Customer outcome | Actual authorized order, payment evidence, delivery, acceptance and support record | NOT_VERIFIED until evidence exists |

A gate may be marked PASS only for the specific checks actually performed. A source-code inspection is not a browser test. A successful local test is not customer acceptance. A QC pass is not a sale.

## 4. Required test design

For each real feature, define at least:
1. Normal valid input.
2. Empty input.
3. Invalid or malformed input.
4. Boundary values (minimum, maximum, long text, Unicode, zero, division by zero where relevant).
5. Repeatability (same fixture produces the documented result).
6. Failure/dependency behavior (offline, missing library, unavailable API, malformed response).
7. Data handling (no unintended transmission, persistence, or disclosure).
8. Accessibility checks appropriate to the interface.

Tests must use harmless local fixtures. Do not invent a passing result when a test was not executed. Record the exact command and exit status for automated tests.

## 5. Role separation when using Agency Agents

These are proposed review roles, not proof that the agents are installed or executable:

- **Code Reviewer:** inspect source and report concrete defects with file/line evidence. It does not approve release.
- **Evidence Collector:** execute only approved, non-destructive tests in the stated environment and preserve raw results. It does not decide commercial readiness.
- **Reality Checker:** independently compare claims against source and test evidence; downgrade unsupported claims. It must not merely repeat the prior agent's conclusion.
- **API Tester:** only for isolated test endpoints with test credentials and explicit authorization. Never point sample scripts at production by default.
- **Orchestrator:** maintain queue, dependencies, and blocked states. It cannot override owner approval or waive failed gates.

Where practical, use separate agent runs or a human reviewer for independent review. If the same model/context performed both implementation and review, disclose that limitation.

## 6. State vocabulary

Use these exact states as applicable:

- `NOT_RUN` — no test was executed.
- `NOT_VERIFIED` — evidence is absent or insufficient.
- `PASS` — the named check passed in the recorded environment.
- `FAIL` — the named check failed.
- `BLOCKED` — a prerequisite, permission, environment, or dependency prevents the check.
- `NOT_APPLICABLE` — explain why the gate does not apply.
- `NOT_CONFIGURED` — required commercial or delivery configuration is absent.
- `OWNER_APPROVAL_REQUIRED` — action is prepared but awaits explicit authorization.

Never use a single generic `READY` field to conceal gate-level uncertainty.

## 7. Batch processing of the 5,000-entry catalogue

- Process one product ID at a time, or a small deterministic batch with an explicit ID range.
- Save a checkpoint after each completed product; record the next exact ID.
- Do not infer that neighbouring products work because their pages share code.
- Group products by identical source/module only for prioritization; still verify each product's identity, assets, links, configuration, and advertised claims.
- A shared defect may be recorded once as a common defect, but every affected product must be linked to it.
- Never convert catalogue count, generated assets, QR codes, QC codes, `READY_FOR_QC`, or `PRODUCED` into verified product count.
- If three consecutive cycles produce no new evidence, inspect the blocker and change the method rather than repeating the same checks.

## 8. Current baseline — SP-0001 through SP-0014

Prior source inspections found recurring issues including generic or limited behavior behind broader product names, incorrect relative demo links, declared module paths returning 404, external QR dependencies, and absent dispatch/sale evidence. These are source-inspection findings only; do not present them as a completed browser QA campaign.

For these fourteen products:
- Functional browser status: `NOT_RUN` unless a separate test record proves otherwise.
- Commercial readiness: `NOT_CONFIGURED` / `NOT_VERIFIED` as applicable.
- Dispatch and customer delivery: no proof recorded in the reviewed evidence.
- Sale and customer acceptance: `NOT_VERIFIED`.

The earlier isolated Node assertions for SP-0001 to SP-0004 characterize current function behavior; they do not establish product quality or release readiness.

## 9. Release decision

A product may be proposed for owner review only when:
- its advertised capability matches tested behavior;
- all applicable technical, security, accessibility, rights, packaging, and delivery gates have evidence;
- limitations are visible in customer-facing documentation;
- price, terms, publication, payment and fulfilment have the required owner approval.

This protocol itself does not authorize pricing, publication, outreach, payment collection, deployment, merge, or customer delivery.

## 10. Agency Agents adoption decision

Initial evaluation scope: Code Reviewer, Evidence Collector, Reality Checker. Read their instructions first; adapt only the evidence and review practices that align with SRI governance. Do not install the full agent library or run its installer on Android/Termux without a separate compatibility check and explicit decision.

**Current adoption state:** `REVIEW_ONLY`  
**Installation state:** `NOT_INSTALLED`  
**Execution state:** `NOT_RUN`  
**SRI product QA state:** Existing source-inspection baseline only; browser QA remains `NOT_RUN` unless separately evidenced.
