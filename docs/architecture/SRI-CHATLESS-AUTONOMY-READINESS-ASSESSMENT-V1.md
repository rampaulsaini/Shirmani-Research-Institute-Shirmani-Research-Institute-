# SRI Chat-less Autonomy Readiness Assessment — V1

- **Status:** Read-only repository assessment; design evidence, not a live runtime test.
- **Observed:** 2026-12-17 (IST)
- **Repository branch inspected:** `public/sri-work-history-register`
- **PR:** #3912, open and draft; base `main`; head commit observed: `61ec6d8471555b5ad5acb71c4e8d3557b02fe328`.
- **Scope:** Selected governance, income-runtime and GitHub Actions files plus workflow-directory inventory.
- **Important boundary:** A workflow file, desired-state field, scheduled trigger, green syntax check or generated receipt does not prove a persistent worker, end-to-end service, 24×7 availability, autonomous customer delivery or settled income.

## 1. Executive finding

SRI already contains substantial automation configuration. The inspected branch lists **120 workflow files** under `.github/workflows/`. However, configuration count is not an operational-capability count.

The income runtime's own state file explicitly records:
- desired state: `RUNNING_24_7_365`;
- observed state: `CONTROL_PLANE_READY_NO_ACTIVE_WORKERS`;
- last heartbeat: `null`;
- active workers: empty;
- queue depth: `0`;
- verified opportunities: `0`;
- verified income: `0`.

The runtime contract says persistent runtime is required and that the contract does not itself create platform access or guarantee income. The six-hourly GitHub Actions workflow labels its output as contract validation, not a runtime heartbeat. Therefore the repository evidence supports **SPECIFIED / CONTRACT-VALIDATED**, not a verified continuous runtime.

## 2. Evidence inspected

| Artifact | Observed blob SHA | What it establishes | What it does not establish |
|---|---|---|---|
| `income/runtime-contract.json` | `d9077ffaf4fd1665e477ecb56a1c3b714c43fca2` | Desired continuous orchestration, worker names, retry policy and safety contract are specified. | Running workers, external permissions, uptime or completed work. |
| `income/runtime-state.json` | `fca6e7065220609dd366c0c0bcf7626f8aa52671` | Recorded state says no active workers and no heartbeat. | A fresh live query of every external service. |
| `income/master-orchestrator.yml` | `d3ddd19c4a0c4b2aa7b552ba86410be11d804b16` | A proposed pipeline, channel order and human approval gates are described. | That any listed agent or queue is deployed. |
| `income/command-center.json` | `5e164cccfbd1e41b17a3a5e644c307dc518e39d5` | Income-first layers and approval requirements are specified. | Actual opportunity discovery, applications, customer contact or revenue. |
| `income/agent-registry.json` | `997ed5e4c6adc16877ca39aaaed18b578e106a22` | Twelve agent roles/capability descriptions are registered in a file. | Twelve deployed or executing agents. |
| `.github/workflows/income-automission-heartbeat.yml` | `840b62fb4da34a0910d836cc7a5048715b735bd9` | A six-hourly job validates contract files and emits an explicitly non-runtime receipt. | A persistent process or five-minute live heartbeat. |
| `.github/workflows/automation-completeness-gate.yml` | `fd91bd4e9095f3eea178218b50312619b25cad50` | An hourly workflow checks YAML parseability, triggers and non-empty jobs. | Functional correctness, permissions, safety or business outcomes. |
| `.github/workflows/shirmani-resilience-watchdog.yml` | `13bc5a087abeee586dd5354b45189fa5d243c55c` | A ten-minute schedule and one retry on a first-attempt failed workflow are configured. | That retry is safe for every downstream workflow or that recovery succeeds. |
| `.github/workflows/secure-repository-snapshot-backup.yml` | `f0761981f81282dfeaccfebe5ed64f6bcdf8d6fa` | A daily main-branch archive, checksum and extracted file-list check are configured; artifact retention is 14 days. | Independent off-site backup, long-term retention, secret/database backup or a full disaster-recovery drill. |
| `.github/workflows/daily-platform-health-audit.yml` | `40b0e65702c984bfb833223bad28bf166c5fe9ca` | A best-effort scheduled static-path/local-link audit and JSON artifact are configured. | Service availability, API health, checkout, delivery or customer acceptance. |
| `.github/workflows/layered-security-baseline.yml` | `adefa55e879856ad5082cdfe846670dd42950882` | CodeQL analysis is configured for JavaScript/TypeScript and Python. | A completed current scan, zero vulnerabilities or comprehensive security assurance. |

## 3. Key gaps and risks

1. **Runtime gap:** No active worker or heartbeat is recorded in the inspected runtime state. A deployed worker service, durable queue, state store, scheduler ownership and live monitoring remain unverified.
2. **Receipt semantics:** The six-hourly “heartbeat” is correctly named as a contract-validation receipt, but dashboard/report consumers must not mislabel it as a live runtime heartbeat.
3. **Retry safety:** The watchdog automatically retries failed jobs once. Before relying on this for business workflows, each target workflow needs idempotency, duplicate-side-effect protection and explicit retry eligibility. A retry is not automatically a safe recovery.
4. **Backup boundary:** The inspected backup is a Git source archive uploaded as a 14-day Actions artifact. It is not an independent, long-term, encrypted, separately administered recovery copy; it does not show database/object-store/customer-record backup.
5. **Restore boundary:** The workflow compares the restored source file list in the same ephemeral runner. This is useful archive-integrity evidence, not a full service/database restore drill.
6. **Schedule boundary:** GitHub Actions schedules are best-effort and can be delayed or skipped. They are not an uptime SLA or a continuous worker runtime.
7. **Workflow volume:** 120 workflow files create a governance/duplication/permissions review burden. Do not add more orchestration workflows until existing schedules, ownership, overlap and side effects are mapped.
8. **Business boundary:** No inspected artifact proves a qualified buyer, accepted order, delivered service or settled payment.

## 4. Maturity register

| Capability | Current evidence status | Evidence required to advance |
|---|---|---|
| Constitutional governance | SPECIFIED — draft | Independent review, owner adoption and lawful instruments where needed. |
| Agent role registry | SPECIFIED | Runtime registration, least-privilege identity, execution logs and kill/revoke test. |
| Orchestration pipeline | SPECIFIED | Deployed queue/workers, durable job state, end-to-end trace and failure tests. |
| Scheduled contract checks | CONFIGURED; runtime receipt semantics explicit | Inspect actual run history/artifacts and verify truthful labels. |
| Continuous worker runtime | NOT VERIFIED | Live worker heartbeat, queue consumption, persistent state, monitored unattended soak test. |
| Retry/recovery | PARTIALLY CONFIGURED | Per-job idempotency proof, bounded retry tests, dead-letter handling and rollback. |
| Source backup | CONFIGURED | Verify actual successful artifacts, independent retention and access separation. |
| Disaster recovery | NOT VERIFIED | Separate-environment restore of code plus data/secrets/config, timed drill and integrity reconciliation. |
| Security scanning | CONFIGURED | Current successful scan, triage of findings, dependency and secret scanning, permission review. |
| Ecological outcome measurement | NOT INSPECTED in this technical sample | Defined outcome indicators, source provenance, baseline, measured results and independent validation. |
| Customer-to-settled-income cycle | NOT VERIFIED | Traceable buyer evidence → approved scope → payment settlement → delivery → acceptance → reconciliation. |

## 5. Safe implementation sequence

### Stage A — inventory before adding services
- Inventory all 120 workflow files for triggers, permissions, concurrency, secrets, external side effects, owners and overlap.
- Identify which workflows are active, disabled, obsolete, duplicated or merely validation-only from actual GitHub run/config evidence.
- Inspect branch protection, required checks, repository environments and secret use only through authorized, supported views. Do not expose secret values.
- Map all external services and data stores; distinguish source repository, database, object storage, queue and runtime.

### Stage B — one minimal non-production vertical slice
- Select one harmless read-only job, not a customer-facing or financial action.
- Run it in an isolated branch/test environment with a durable job ID, idempotency key, structured receipt and explicit state transitions.
- Test duplicate delivery, worker restart, timeout, rate limit, malformed input, queue outage, stale lease and manual stop.
- Prove that the same job cannot create duplicate side effects and that every result is auditable.
- Do not provision a paid service, new account, production webhook, database migration or public deployment without owner approval.

### Stage C — recovery and governance
- Create independent encrypted backups with a retention policy and separate access custody, after an approved provider/architecture decision.
- Restore into an isolated environment; reconcile row counts, hashes, schema versions and application health.
- Establish multi-party succession and key-recovery procedures through valid legal instruments and independent review.
- Test emergency stop, credential revocation, rollback and successor handover.

### Stage D — measured rollout
- Run an unattended soak test with alerts, bounded retries, dead-letter handling and an on-call/escalation route.
- Begin with read-only work; progress to reversible internal work only after acceptance tests pass.
- Keep money, contracts, legal declarations, customer contact, publishing and destructive production changes approval-gated.
- Report capability as VERIFIED only after repeatable evidence and independent review.

## 6. Immediate next action

Perform a bounded read-only inventory of the 120 workflow files: trigger frequency, permissions, concurrency, external side effects, retry behavior, and duplicate purpose. Produce a deduplicated workflow ownership/schedule map before creating or enabling any new runtime. This reduces overlap and accidental side effects while preserving the existing daily Automission.

## 7. Verification limitation

This assessment is based on reading the listed files and directory metadata from the named review branch. It did not execute workflows, inspect live service processes, inspect secret values, query every external account, run a database restore, or test customer delivery. It is not a security certification, legal opinion, uptime claim or proof of revenue.
