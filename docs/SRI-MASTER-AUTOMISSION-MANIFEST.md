# SRI Master Automission Manifest

**Status:** Draft control specification; not a claim of 100% live autonomy  
**Last audited:** 2026-12-14  
**Canonical continuity tracker:** [Issue #2637](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/issues/2637)  
**Primary repository:** `rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-` (`main`)

## 1. Objective

Bring every Shirmani Research Institute (SRI) workstream and every verified connected Yatharth dependency into one observable, dependency-aware, fail-closed automission cycle. Automation coverage is measured separately from production readiness, live availability, commercial outcomes, and independent verification.

A schedule or green workflow is not proof of a live product, customer, sale, payment, delivery, or independent verification.

## 2. Operating principles

1. Read the source of truth before changing anything.
2. Preserve existing assets, branches, product records, issue history, migrations, and user work.
3. Use one canonical continuity issue (#2637); do not create parallel trackers for the same work.
4. Keep production, persistence, security, deployment, and independent verification as distinct gates.
5. Prefer deterministic checks, idempotent writes, stable IDs, content hashes, bounded batches, timeouts, and bounded retry/backoff.
6. UNKNOWN means preserve and investigate; it never means safe to delete.
7. Never expose secrets or private customer data in chat, logs, Git, or public artifacts.
8. No merge, deployment, production/database mutation, secret rotation, paid plan, purchase, bid fee, outreach, proposal send, listing publication, contract acceptance, invoice, or customer commitment without separate explicit owner approval.

## 3. Workstream register

Every lane must have an owner repository/path, inputs, outputs, trigger, consumers, permission boundary, latest run, freshness timestamp, status, blocker, retry policy, rollback path, and evidence URL.

| Lane | Required coverage |
|---|---|
| Research and knowledge | Source discovery, provenance, fact-checking, Hindi/English summaries |
| Content factory | Writing, editing, translation, website/blog content, versioning |
| Product factory | Catalogues, original assets, product identity, demo and usage guide |
| Quality control | Schema, functional, accessibility, media and regression checks |
| Independent verification | Reviewer identity, evidence, review status, fail-closed promotion |
| Income and customers | Prospects, qualification, scope, proposal drafts, approval and replies |
| Orders and delivery | Agreed price, funded milestone/payment evidence, delivery, acceptance and closeout |
| Public platform | Website, showroom, social experience, navigation, mobile UX and enquiry route |
| API and data | API health/readiness, authentication, database, storage, backups and migrations |
| Yatharth ecosystem | Mail, music, public verification and cross-repository event/receipt contracts |
| Security and governance | Least privilege, dependency scanning, privacy, moderation, audit and incident response |
| Monitoring and recovery | Workflow freshness, queue age, failures, alerts, backup/restore and rollback |
| Documentation and support | Customer instructions, FAQs, support triage, revision and issue closure |

## 4. Cycle lifecycle

`OBSERVE → INVENTORY → MAP DEPENDENCIES → PRIORITIZE → EXECUTE ONE BOUNDED TASK → TEST → VERIFY → REPORT → IMPROVE → REPEAT`

Each cycle must:
- inspect the current main commit, relevant open PRs, workflow runs and exact failure logs;
- inspect generated-state timestamps and label snapshots as stale when appropriate;
- identify one highest-value eligible task and complete its smallest safe unit;
- use an isolated branch and reviewable PR for additive source changes;
- record PASS / FAIL / BLOCKED / NOT VERIFIED with source URL, commit SHA, timestamp and reproduction steps;
- carry forward unfinished tasks and never duplicate a completed change.

## 5. Existing automation surfaces observed on 2026-12-14

| Surface | Configured cadence / behavior | Current interpretation |
|---|---|---|
| `.github/workflows/supreme-total-orchestrator.yml` | GitHub schedule every 5 minutes; control-plane, schema, regression and governance checks; scheduled code mutation blocked | Automation check exists; does not prove production deployment |
| `.github/workflows/shirmani-production-persistence.yml` | GitHub schedule every 15 minutes; queue/result/archive consistency gate and persistence branch writer | Production-state persistence exists; verify each run and output freshness |
| `.github/workflows/shirmani-inter-repository-automission.yml` | Schedule every 6 hours plus push/manual/repository-dispatch; requires explicit non-empty JSON `SHIRMANI_REPOSITORIES` matrix and downstream receipt | Federation must remain NOT VERIFIED until configured receivers and receipts are proven |
| ChatGPT: SRI full-platform automission | Enabled daily, flexible 09:00 IST target | Oversight/control cycle; not a 24/7 daemon |
| ChatGPT: Shirmani Institute daily income pipeline | Enabled daily, flexible 09:00 IST target | Dedicated income lane; coordinate with master cycle |
| ChatGPT: duplicate income task | Paused | Keep paused unless a deliberate deduplication review says otherwise |

GitHub scheduled runs can be delayed. ChatGPT daily tasks do not provide continuous execution. Report the actual last successful run and freshness; do not promise exact timing or uninterrupted 24/7 operation.

## 6. Cross-repository federation contract

Before dispatch:
- validate `SHIRMANI_REPOSITORIES` as non-empty valid JSON;
- require an explicit approved `repository` and `event_type` per enabled target;
- confirm the target repository and receiver workflow exist on the intended branch;
- confirm the target's receipt path and schema;
- dispatch only with approved credentials and least privilege;
- require a receipt with matching source run ID, `status=RECEIVED`, and no false independent-verification claim.

Never infer targets from repository names or dispatch to every repository in the account. Never guess event names, payloads, receipt paths, or secret values. If any prerequisite is absent, fail closed and report the exact blocker.

## 7. Acceptance gates and metrics

Track these gates independently:

`IMPLEMENTED → TESTED → DEPLOYED → LIVE → AUTONOMOUS`

Independent verification is a separate reviewer/evidence gate.

Report counters with numerator, denominator, time window, timestamp and evidence source:
- workstream lanes inventoried / total;
- workflow files mapped / total;
- verified event edges / required event edges;
- scheduled workflows active, recent, healthy, failed and stale;
- queue length, oldest pending age, retry count and no-op ratio;
- products with a real runnable demo / listed products;
- customer leads, qualified leads, proposal drafts, approved proposals, actually sent proposals, replies, accepted orders, verified payments, delivered work and customer-accepted work;
- health/readiness checks, deploy status, backup/restore status and independently verified records.

Use UNKNOWN when evidence or account access is unavailable. Never treat catalogues, prepared review packets, CI success, public static files, or a scheduled task as sales, payments, delivery, live service, or independent verification.

## 8. Income truth and approval boundary

Current supported services: Hindi/English writing and editing, source-linked research summaries, website/blog content, and bounded administrative documentation. A written scope, deliverables, deadline, revision count, price and payment terms must be agreed before work begins.

Keep separate counters for:
`LEAD → QUALIFIED → DRAFTED → OWNER-APPROVED → SENT → REPLY → ORDER-ACCEPTED → PAYMENT-VERIFIED → DELIVERED → CUSTOMER-ACCEPTED`

No lead, draft, listing, proposal, invoice, payment, delivery, or income may be promoted to the next state without evidence. Do not send messages or apply to jobs without approval of the exact recipient and message. Do not spend money or accept contracts automatically.

## 9. Current blockers observed on 2026-12-14

- Render Postgres `shirmani-income-db` is suspended by billing; its listed expiry was 2026-12-02. Reactivation requires owner billing action. No paid upgrade or payment was performed.
- Render web service `shirmani-social-api-node` is not suspended, but auto-deploy is off. Health/readiness endpoints could not be independently fetched in this audit; live API status is NOT VERIFIED.
- Main Render static website is not suspended and auto-deploy is on; public route behavior still requires an actual browser test.
- Inter-repository dispatch configuration and receiver receipts remain NOT VERIFIED.
- The latest available `generated/live-production-state.json` is dated 2026-12-07 09:50 UTC: 5,000 catalogue identities, 9,745 concrete repository assets, 4,716 QC-passed records out of 5,000, and 0 dispatches, claimed sales, claimed payments, or independently verified records.
- `generated/independent-verification-status.json` is dated 2026-11-18 19:57 UTC: 66,950/100,200 prepared review records and 0 verified records. This is a dated snapshot, not a current live count.
- On 2026-12-14, Showroom Production Publisher run #414 failed because `SRI-SVC-001` lacked the required `category` field. A one-field additive fix is proposed separately in draft PR #3923; it is not merged or deployed.

## 10. Definition of 100% automation coverage

Do not declare 100% until every in-scope lane has:
1. a named source of truth and owner;
2. a defined input/output contract;
3. a verified trigger and schedule;
4. an idempotent execution path with bounded retries;
5. tests and failure/rollback handling;
6. observable run status and evidence freshness;
7. verified downstream consumers and event receipts where applicable;
8. human approval gates for financial, legal, customer-contact and irreversible actions;
9. a real production/live check where the lane claims to be live;
10. independent verification where the claim requires it.

Even 100% automation coverage does not mean 100% service availability, 100% sales, or 100% verification. Those are separate measured outcomes.
