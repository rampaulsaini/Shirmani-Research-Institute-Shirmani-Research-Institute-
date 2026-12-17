# SRI Product-Audit Workflow Consumer and Write-Side-Effect Review — 2026-12-17

## Scope
Read-only inspection of three workflow definitions and one orchestrator on main. No workflow was run, cancelled, edited, or dispatched.

## Evidence
- `.github/workflows/product-reality-control.yml` SHA `82ddaef740a157fd77b4a57d08a79c3b0b836846`: schedule every 5 minutes; push trigger for factory/products/workflows; `contents: write`; concurrency cancels prior run; runs `factory/product_reality_audit.py`; uploads artifacts. The inspected file contains no git commit/push step.
- `.github/workflows/public-module-production-map.yml` SHA `2fffcc7e49a30ef42dfdd35e85cb847b0352ba1e`: schedule every 5 minutes and on every main push; `contents: read`; produces artifacts only; concurrency does not cancel in-progress runs.
- `.github/workflows/shirmani-continuous-concrete-production.yml` SHA `28455bf4c9e029220778f7f7e4ea93c0db76de00`: schedule every 5 minutes; `contents: write`; declared batch size 1,000, QR batch 1,000, visual batch 5,000, depth-upgrade batch 500; produces product assets and generated state, then commits and pushes generated records plus concrete/visual assets to `automation/production-state` using force-with-lease. This is an automatic write-side-effect path if/when its scheduled workflow executes.
- `factory/four_stage_production_orchestrator.py` SHA `47c36761ebbcbfb80a177c2585d82cce4aaece6a`: invokes module inventory, multiple product factories/materializers, and the QC gate; writes throughput/status/release-map JSON. It is not a read-only audit runner.

## Risk interpretation
1. The product reality audit workflow is frequent and has write permission even though the inspected steps only upload artifacts. Least-privilege review is warranted; do not assume the permission is exercised.
2. The concrete production workflow is not merely an audit: it materializes large batches and publishes them to a persistent branch. Its schedule and write behavior should be treated as production automation, not a harmless inspection job.
3. The four-stage orchestrator is also a production runner, not suitable for a read-only audit cycle.
4. Workflow definitions establish configured triggers and intended actions, not proof that a run completed successfully at a particular time. Runtime state must be checked separately.

## Safe next step
Before changing any schedule or permissions, inspect current workflow runs, branch activity, production-state head and consumers. Then prepare a deduplicated execution/ownership map and a proposed least-privilege/schedule change for owner review. No workflow was disabled or changed in this review.

## Non-actions
No workflow run/cancellation/rerun, branch write, code change on main, production generation, public Pages deployment, customer contact, payment, dispatch, merge or deletion was performed.
