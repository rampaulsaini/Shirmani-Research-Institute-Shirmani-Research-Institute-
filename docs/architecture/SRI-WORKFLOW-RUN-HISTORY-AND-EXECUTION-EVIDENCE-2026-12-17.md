# SRI Workflow Run-History & Execution Evidence — 2026-12-17

- **Status:** Read-only inspection of GitHub Actions run metadata and one completed job.
- **Observed:** 2026-12-17; timestamps below are UTC.
- **Repository:** `rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-`
- **Review PR:** #3912, branch `public/sri-work-history-register`.
- **Boundary:** Run-history evidence is not a 24×7 uptime test, a production transaction, or proof of revenue.

## 1. Recent run sample

The GitHub Actions runs endpoint returned a recent sample of 100 workflow runs. In that sample:
- 92 runs were completed, 7 were in progress and 1 was pending at retrieval.
- Completed-run conclusions across the sample: 49 success, 22 cancelled and 21 action_required.
- 24 distinct workflow names appeared in the 100-run sample.
- The repository Actions API reported `total_count=40000`; this assessment does not treat that API total as a complete independently audited lifetime count.

These are a time-bounded API sample, not a permanent performance baseline. A cancelled run is not automatically a defect; inspect its event, concurrency policy and replacement run before classifying it.

## 2. Verified latest integrated Automission run

- Workflow: `SRI Overall Automission — Master Control Plane`
- Run ID: `50038079581`; run number: `635`; attempt: 1.
- Event: `workflow_run` (not a persistent worker heartbeat).
- Branch: `main`.
- Commit: `9b93ac48335b325a0e1360b6f0e41cd3299579d4`.
- Started: `2026-12-17T11:05:34Z`.
- Completed: `2026-12-17T11:06:37Z`.
- Job: `Audit integrated SRI automation`; conclusion: `success`.
- The job's 14 substantive steps completed successfully, including Python syntax checks, supervisor validation, idempotency/recovery/fulfillment tests, governance and production-readiness contract checks, a read-only deployment-configuration audit, an isolated one-cycle runtime smoke test, a runtime truth report and evidence artifact retention.

This is positive evidence that a bounded, GitHub-hosted audit and an isolated one-cycle runtime smoke test passed on the recorded main commit. It does **not** prove a persistent worker stayed alive between runs, external adapters are enabled, customer delivery occurred, or 24×7 uptime.

## 3. PR-triggered run overlap

For PR #3912, multiple workflows were started by `pull_request` events for successive commits on `public/sri-work-history-register`. The recent sample shows several earlier runs cancelled while newer runs for the updated PR commit started. This is consistent with some workflows using `concurrency.cancel-in-progress: true`; it is not proof that every cancellation was caused by concurrency.

The sample also shows a number of checks in `action_required`. Their precise reason must be checked per run before deciding whether approval, environment policy, permissions or another condition is responsible.

## 4. Architecture observations from workflow definitions

- The main-branch `sri-overall-automission.yml` is an audit/control-plane workflow: it runs on dispatch, pull requests, a 15-minute schedule and selected upstream workflow completions. It explicitly says its GitHub-hosted audit is not proof of continuous host uptime.
- It sets `AUTOMISSION_RUN_ONCE=true`, executes an isolated worker cycle, then writes an audit report that expressly excludes continuous 24/7 host uptime, live production deployment, independent verification, customer sales/received income and external-adapter delivery.
- The six-hourly `income-command-center.yml` validates contracts and runs an isolated one-cycle smoke test; its receipt is a CI health receipt, not an external always-on worker.
- Several other workflows have five-minute or fifteen-minute schedules. A number have `contents: write` and create/update pull requests or generated artifacts. These need ownership, idempotency, and side-effect review before any further expansion.
- The ten-minute resilience watchdog has `actions: write` and can rerun failed jobs once on a qualifying first-attempt failure. Its target workflows must be explicitly reviewed for retry safety.
- The repository has overlapping security checks (for example, layered, security-baseline and supreme-security scan workflows) and multiple product/media/production automation families. Similar names do not alone prove duplication; compare actual scripts, triggers, outputs and ownership before consolidation.

## 5. Immediate controls recommended

1. Do not add another five-minute orchestrator.
2. Do not disable, edit or consolidate existing workflows based only on names or this sample.
3. Build a per-workflow ownership matrix with: trigger, cron, branch filter, permission scope, concurrency key/cancel policy, job purpose, write/deploy/network effects, retry behavior, output artifact, last run and observed conclusion.
4. Review all `contents: write`, `pull-requests: write`, `actions: write`, `pages: write` and `id-token: write` permissions first.
5. Inspect each `action_required` run and classify its actual reason.
6. Test whether concurrent and retried runs are idempotent before allowing automatic recovery on production-writing jobs.
7. Keep runtime status truthful: a successful isolated smoke cycle is not a persistent service heartbeat.

## 6. Non-actions

No workflow was dispatched, rerun, enabled, disabled or edited. No deployment, customer communication, paid service, payment, secret access or production mutation was performed. This document records read-only API observations only.
