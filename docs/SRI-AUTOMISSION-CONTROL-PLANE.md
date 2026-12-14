# SRI Automission Central Control Plane

## Purpose

Create one read-only control-plane snapshot across the repository's existing GitHub Actions workflows. This consolidates observability without replacing the existing product, research, verification, media, showroom, security, continuity, or revenue workflows.

## Cycle

Every 15 minutes, and after relevant changes to the main branch:

1. Inventory every YAML workflow under `.github/workflows/`.
2. Classify workflows into operational lanes.
3. Record declared triggers, cron expressions, concurrency, permissions, and timeout controls.
4. Read the newest 100 repository workflow runs visible through the GitHub Actions API.
5. Attach the latest observed run to matching workflow names and list recent failures/cancellations.
6. Publish a JSON artifact and GitHub Actions job summary.

## Safety boundaries

- Read-only: no dispatch, merge, deploy, production mutation, customer outreach, payment, purchase, or destructive operation.
- No secrets are written to the report or logs.
- Workflow inventory is not proof of runtime health.
- The recent run sample is limited to one API page and is not a complete historical ledger.
- A successful workflow is not a sale, payment, dispatch, delivery, or independent verification.
- External communications, financial actions, irreversible changes, and verification promotion require their existing explicit authorization and evidence gates.

## Acceptance criteria

- The control-plane workflow runs on its 15-minute schedule and can be started manually.
- The inventory includes all workflow YAML files present at runtime.
- The report records the sample size, timestamp, trigger inventory, and run conclusions.
- Missing API access is reported as unavailable, never converted into a healthy status.
- The JSON artifact is uploaded for each successful observation cycle.
- Existing workflow definitions remain independently responsible for their own execution and domain-specific gates.

## Current implementation scope

This is the first central observability layer, not a claim that all SRI work is already fully autonomous. The next engineering phase is to map each operational lane to a single owner workflow, remove duplicate schedules only after dependency analysis, and add tested retry/dead-letter/alert/rollback behavior without bypassing human approval boundaries.
