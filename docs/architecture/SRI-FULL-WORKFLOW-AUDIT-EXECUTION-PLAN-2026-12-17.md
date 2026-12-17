# SRI Full Workflow Audit — Existing Runner and Execution Plan (2026-12-17)

**Review mode:** Read-only design review.  
**Branch:** `public/sri-work-history-register`  
**Production changes:** None. No workflow was dispatched or changed.

## 1. A full-inventory audit runner already exists

The repository already contains:

- `scripts/workflow_noise_audit.py` — blob SHA `ec777af9ae2e4d9e57a4730bfb9723b494d858aa`
- `tests/test_workflow_noise_audit.py` — blob SHA `e8daaa927e5593c2de80e2b4990756a4b3150cb1`
- `.github/workflows/workflow-noise-audit.yml` — blob SHA `e755d1af3003c9b45cb33a60e9669e5fa18ffecb`

The Python script walks every `.yml` and `.yaml` file under `.github/workflows/` in the checked-out repository. It emits:
- total workflow count;
- per-file SHA-256, declared name and top-level event list;
- declared write-permission flag;
- `cancel-in-progress` flag;
- conservative protected-critical versus review-candidate classification;
- exact byte-identical content groups;
- duplicate declared-name groups;
- human-review reasons.

The script explicitly reports read-only mode and that no automatic deletion is enabled. It does not delete or edit workflow files.

## 2. Existing scheduled CI runner

The existing workflow named **“SHIRMANI Workflow Noise Audit — Read Only”**:
- runs on pull requests affecting workflow/audit files;
- runs on a daily schedule at `17 3 * * *` (03:17 UTC);
- supports manual dispatch;
- declares `contents: read`;
- sets `cancel-in-progress: false`;
- runs the audit unit tests;
- validates the supreme architecture contract;
- generates `workflow-noise-audit.json`;
- uploads that report as an artifact for 14 days.

This is an existing ephemeral GitHub Actions job, not a persistent worker. The artifact is temporary and not a permanent audit ledger. The schedule declaration does not prove that the latest run completed successfully.

## 3. Existing test coverage inspected

Four unit tests cover:
1. read-only/manual-only workflow triage;
2. exact duplicate detection without removal;
3. write-permission and cancellation flags;
4. protection of production/security workflows.

The test file was inspected but not executed during this review. Therefore no claim is made that the current branch passes the tests.

## 4. Limits of the existing audit script

The script is a useful conservative inventory, not a full semantic YAML or runtime dependency analyzer:
- it uses regular expressions rather than a YAML parser;
- it detects exact byte duplicates and same declared names, but not semantically equivalent workflows;
- it does not inspect called scripts, action pinning, secrets, environment protection, repository rules, downstream artifact consumers, or per-workflow run history;
- it does not establish which workflows are enabled or currently executing;
- its protected-critical classification is based on names/paths and is not proof of safety or correctness.

The script's event parser expects a literal top-level `on:` key. YAML 1.1 parsers can interpret `on` as a boolean unless configured for YAML 1.2 or otherwise handled. A future parser improvement should explicitly test this compatibility without changing the existing audit's read-only behavior.

## 5. Next evidence-gathering sequence

1. Obtain the latest completed audit artifact from the existing scheduled/PR run; verify its workflow run ID, commit SHA, conclusion, artifact name, and timestamp.
2. Preserve the generated JSON as an append-only checkpoint in the review branch, with source run metadata and a content checksum.
3. Use the JSON to identify exact duplicates and duplicate names, but manually inspect each candidate's triggers, permissions, concurrency, referenced scripts, branch restrictions, artifacts, consumers, and run history.
4. Extend the static audit in a separate test-first change to capture cron expressions, job-level permissions, external action references, concurrency groups, timeout values, and script targets. Do not parse YAML with unsafe defaults.
5. Build a canonical/fallback map by capability. A workflow can only be proposed for retirement after a replacement has passed branch-only tests, coverage comparison, run-history review, and rollback planning.
6. Keep all production schedules and permissions unchanged until review evidence and required approval exist.

## 6. Safety and status

No audit workflow was manually dispatched. No workflow was enabled, disabled, edited, deleted, rerun, merged, or deployed. No secrets were accessed. No paid service, external contact, customer data, or financial action was involved.

**Conclusion:** SRI does not need another workflow to begin the full static inventory. It already has a read-only daily audit workflow and report generator. The next bottleneck is retrieving and preserving its latest real artifact, then doing dependency-aware human review. This report does not claim that the scheduled audit has run successfully today.
