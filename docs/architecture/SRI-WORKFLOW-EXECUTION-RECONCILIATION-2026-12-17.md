# SRI Workflow Execution Reconciliation — 2026-12-17

**Status:** Read-only evidence review; draft branch only.  
**Repository:** `rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-`  
**Branch:** `public/sri-work-history-register`  
**Production changes:** None. No workflow was enabled, disabled, edited, rerun, merged, or deployed during this review.

## 1. Repository inventory

The GitHub Contents API returned **120 files** in `.github/workflows/` on the review branch. This is a count of workflow definition files, not a count of active services or running workers.

The inventory contains overlapping-sounding families for product production, product media, production factories, security, verification, income, and public surfaces. Similar names are a reason to compare triggers, code paths, outputs, permissions, run history, and dependencies—not evidence that workflows are duplicates.

An existing read-only audit script, `scripts/workflow_noise_audit.py`, is designed to inspect workflow files, compare exact content hashes and declared names, flag write permissions and `cancel-in-progress: true`, and classify review leads conservatively. It explicitly never deletes or edits workflows. Its tests cover read-only behavior, exact-duplicate reporting, write/cancellation flags, and protected security/production workflows. The script was inspected but not executed in this review.

## 2. Runtime truth — strongest finding

The checked-in `income/runtime-state.json` records:

- desired state: `RUNNING_24_7_365`
- observed state: `CONTROL_PLANE_READY_NO_ACTIVE_WORKERS`
- active workers: empty array
- last heartbeat: null
- queue depth: 0
- verified opportunities: 0
- verified income: 0

The file itself states that desired state is a target, not an observed fact. These are repository-recorded values; they are not an independently probed live infrastructure measurement.

The workflow `.github/workflows/income-automission-heartbeat.yml` is explicitly named **“Contract Validation Receipt (not Runtime Heartbeat)”**. Its receipt status is `CONTRACT_VALIDATED_NO_RUNTIME_HEARTBEAT`, and its scope says contract-check only, not persistent runtime. It validates configuration and uploads a short-lived artifact; it does not keep a worker alive.

The workflow `.github/workflows/income-command-center.yml` runs a one-shot worker smoke test in a GitHub Actions runner and checks local SQLite files. A successful ephemeral CI smoke test proves that the test process worked in that runner; it does not prove a persistent service is running between CI runs.

## 3. Recent Actions evidence

A read of the repository Actions runs endpoint returned the latest **30 run records** in its response:

- 12 completed with success
- 8 completed with cancelled
- 10 in progress at the time returned

These 30 records included a mixture of pull-request validation, scheduled activity, and `workflow_run` events. They are not 30 distinct persistent services and must not be interpreted as 24/7 worker uptime. The run endpoint reported a much larger overall history count, but this report deliberately does not treat that number as a verified count of unique workflows, workers, or successful cycles.

Examples in the returned recent sample:
- PR validation for Income Command Center and Income Funnel Smoke Gate completed successfully.
- Public interface and several security/verification checks completed successfully.
- Some orchestrator and independent-verification `workflow_run` entries were cancelled while other related entries were still in progress.
- The guarded AI code agent had a scheduled run in progress.

A cancelled run is not a success. An in-progress run is not a completed success. Pull-request CI success is not production deployment or customer delivery.

## 4. Workflow behavior inspected

### Supreme total orchestrator
`.github/workflows/supreme-total-orchestrator.yml` declares manual dispatch, a five-minute schedule, and selected pushes to `main`. It has read-only repository permissions and `cancel-in-progress: false`. Its job compiles code, runs tests and gates, and uploads a 14-day artifact. The job is a recurring CI control-plane check, not a persistent daemon.

### Income Command Center
`.github/workflows/income-command-center.yml` declares manual dispatch, pull-request validation, and a six-hour schedule. It validates income/product-factory contracts, queue idempotency/recovery tests, and runs a one-shot runtime smoke cycle. The inspected excerpt also enforces authorization boundaries for payments, publication, and external actions.

### Product-first manual fallback
`.github/workflows/product-first-automission.yml` is explicitly marked manual fallback. It builds a product-factory status artifact from catalog lanes and offers. This file alone does not prove the offers are complete, independently QA-verified, or sale-ready.

### Guarded AI code agent
`.github/workflows/guarded-ai-code-agent.yml` has write permissions for contents and pull requests, plus Actions read. It is gated by an existing API safety PR, allowlists a bounded API/test patch, runs checks, and opens or updates a Draft PR. This elevated permission surface should remain under periodic least-privilege review; it is not permission for unattended merge or deployment.

## 5. PR #3912 status at review

The pull request endpoint reported:
- state: open
- draft: true
- merged: false
- base: `main`
- head: `public/sri-work-history-register`
- commits: 105
- changed files: 55
- updated at: 2026-12-17T11:09:07Z

All new documentation from this review is confined to the existing review branch. No merge or production deployment was performed.

## 6. Conclusions

1. SRI has a substantial workflow-definition inventory (120 files), but file count is not an autonomy or uptime metric.
2. The checked-in runtime state records no active workers and no heartbeat.
3. Existing heartbeat automation is correctly labelled as a contract-validation receipt, not a real runtime heartbeat.
4. GitHub Actions can provide scheduled checks and ephemeral workers, but this evidence does not establish a durable queue consumer, persistent process, external health monitor, or tested disaster recovery.
5. Recent successful CI runs validate selected code paths only. Cancelled and in-progress runs must remain separately classified.
6. The next safe engineering task is to reconcile all workflow definitions against actual run history and code dependencies, then prove one minimal persistent worker and its health/recovery path in a non-production environment before considering any production activation.
7. Workflow retirement, permissions expansion, paid hosting, deployment, customer contact, financial actions, and destructive changes remain gated. No workflow should be removed merely because its name resembles another.

## 7. Evidence limitations

- This is a point-in-time read-only inspection of the PR branch and the latest run records returned by GitHub.
- The 120-file count applies to `.github/workflows/` on the reviewed branch.
- The recent run sample is not a complete historical audit.
- Repository state JSON is self-reported configuration/evidence, not live host telemetry.
- No persistent worker host, database queue, uptime monitor, backup restore, or disaster-recovery drill was exercised here.
- No claim is made that SRI is currently chat-less, human-less, continuously running, or guaranteed to run indefinitely.
