# SRI continuity checkpoint — 2026-12-17 — workflow run-history evidence

**Type:** Append-only, read-only evidence checkpoint.
**Branch:** `public/sri-work-history-register`
**PR:** #3912, open/draft/unmerged at the last confirmed check before this checkpoint.
**No workflow was dispatched, rerun, enabled, disabled or edited.**

## New run-history evidence

The GitHub Actions API recent sample contained 100 runs:
- 92 completed, 7 in progress, 1 pending.
- Conclusions: 49 success, 22 cancelled, 21 action_required.
- 24 distinct workflow names in the sample.
- API reported total_count=40000; not treated as a verified complete lifetime total.

A completed main-branch run was inspected:
- Workflow: SRI Overall Automission — Master Control Plane.
- Run ID 50038079581; run #635; attempt 1.
- Event workflow_run; branch main; commit 9b93ac48335b325a0e1360b6f0e41cd3299579d4.
- 2026-12-17T11:05:34Z to 2026-12-17T11:06:37Z.
- Job conclusion success. The job's 14 substantive steps passed, including one isolated one-cycle worker smoke test and read-only deployment readiness audit.
- This proves a bounded CI audit/smoke test passed; it does not prove a persistent 24×7 worker, external delivery, live production or income.

PR #3912 generated multiple pull_request-triggered runs on successive commits. The recent sample contains cancellations as newer commits triggered checks; concurrency is a plausible explanation for some, but each cancellation needs run-level classification. The sample also contains 21 action_required conclusions; exact causes remain unclassified.

## New artifact

- `docs/architecture/SRI-WORKFLOW-RUN-HISTORY-AND-EXECUTION-EVIDENCE-2026-12-17.md`
- GitHub create-file commit SHA: `40466b37260363d11cf61705cf3cc17536dd0f74`
- Read-back verification pending in this checkpoint's creation turn.

## Decision

Do not add another frequent orchestrator. Continue with a per-workflow ownership/permission/side-effect/retry matrix. Review elevated permissions and action_required runs first. Preserve fail-closed behavior and do not change production workflows without a separate, evidence-based change plan and approval.
