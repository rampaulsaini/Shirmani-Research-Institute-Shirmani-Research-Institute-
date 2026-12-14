# SRI Overall Automission — Unified Control Plane

## Purpose

Connect the existing SRI specialist automation lanes to one evidence-honest control cycle without replacing their established workers or creating duplicate product-generation schedules.

## Integrated lanes

| Lane | Existing execution surface | Control-cycle treatment |
|---|---|---|
| Research and AI/ML/NLP | `.github/workflows/supreme-total-orchestrator.yml`, `factory/supreme_system_orchestrator.py` | Compile, run unified gates and NLP benchmark |
| Income and fulfilment | `.github/workflows/income-command-center.yml`, `automission-runtime/worker.py`, `income/*` | Runtime tests, one-shot smoke, safety-contract checks |
| Product and public showroom | `showroom-products.json`, `scripts/showroom-production-check.py` | Validate catalogue, category, offer and destination integrity |
| Yatharth federation | `.github/workflows/shirmani-inter-repository-automission.yml`, `.github/automission-repositories.json` | Dispatch only to an explicit allowlist and require a source-run-keyed receiver receipt |
| Independent verification | `factory/verification_promotion_gate.py`, verification workflows | Run contract checks; workflow success is never promoted as independent verification |
| Security and governance | Agent governance, runtime safety contracts and security workflows | Fail closed; no secrets in source; irreversible actions require authorization |
| Platform health | `factory/daily_platform_health_audit.py` and health workflow | Preserve separate platform-health evidence |

## Cycle behavior

1. Validate the repository's workflow inventory and core contracts.
2. Run the Supreme AI/ML/NLP gates and benchmark.
3. Run income runtime tests and a disposable one-shot runtime smoke cycle.
4. Validate the public showroom catalogue.
5. Validate the independent-verification contract.
6. Write `generated/overall-automission-status.json` and upload it as a workflow artifact.
7. Report persistent-host status separately from GitHub Actions.

The overall cycle is scheduled every six hours, runs on relevant main-branch changes, and supports manual dispatch. Existing specialist schedules remain in place; the control cycle does not create duplicate product-generation runs.

## Truth and authorization boundaries

- A GitHub Actions run is a temporary CI execution, not a persistent 24/7 worker.
- A one-shot smoke test is not proof of a deployed host.
- A federation `RECEIVED` receipt confirms delivery only; it does not prove creative completion, publication, independent verification, payment or income.
- Payment, contracts, applications, paid campaigns, withdrawals, external publication and other irreversible actions remain subject to explicit authorization.
- Revenue is counted only after independently reviewable payment and delivery evidence.
- Missing adapters, credentials, host heartbeats or external provider permissions are reported as unavailable or unverified, never simulated.

## Known deployment gate

The committed `income/runtime-state.json` currently records `CONTROL_PLANE_READY_NO_ACTIVE_WORKERS`, an empty active-worker list and no last heartbeat. Therefore the repository can validate the runtime contract and execute a one-shot smoke test, but it cannot claim persistent 24/7 operation until an always-on host is provisioned, the Docker worker is started, and a fresh external/host heartbeat is recorded.

## Acceptance

The control cycle is accepted only when its contract checks pass. Full operational readiness additionally requires a fresh persistent-host heartbeat, working authorized adapters, successful federation receipts, production health checks and independently verified customer/payment outcomes. No percentage is invented where evidence is absent.
