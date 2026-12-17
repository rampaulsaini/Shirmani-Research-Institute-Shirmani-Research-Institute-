# SRI Workflow High-Frequency & Permission Risk Register — 2026-12-17

**Review type:** Read-only targeted sample; not a full 120-file static audit.  
**Branch:** `public/sri-work-history-register`  
**Production changes:** None.

## Scope and method

The workflow directory listing returned 120 YAML workflow files. To move beyond filename-based guesses, this review fetched and inspected 20 selected workflow definitions covering product production, media production, production factories, public production, and security baselines. The selected files and their blob SHAs are recorded below. Trigger and permission summaries were read from their YAML text. This was not a YAML parser execution and did not validate every conditional or effective permission inherited from repository settings.

## Findings from the 20-file sample

### A. Many independent five-minute schedules

The following sampled workflows declare a `*/5 * * * *` schedule:

- `shirmani-product-first-automission.yml` — blob `5e1d6348a7d28f36638bda93185f428bbaa8ecff`
- `product-media-factory.yml` — `921c397b7f8593f2f1ff42037a295070129ee4e7`
- `shirmani-product-media-factory.yml` — `a59da89ba577286695b62f797a7193b212127374`
- `product-media-production.yml` — `041f08aae3f75f382a4dd843aad05b2b89a09ce1`
- `shirmani-product-media-continuous-production.yml` — `5196289efa7a4392591e58f543e00fd8ad044f88`
- `production-first-conveyor.yml` — `52bfe29346dff8f4b9354f911e2c063adbc3672e`
- `shirmani-production-first-continuous-factory.yml` — `3a65851b4a7a8d124ae5d15e3aa6145498c56f14`
- `production-scale-autofactory.yml` — `4596f86f2b47f792b5d69e5fed2c8836a5314478`
- `shirmani-production-scale.yml` — `2919a25d2add58731e86015f55dcb288c0bd09e1`
- `supreme-production-factory.yml` — `99eb177e475c2ca7e395761a0d445e6adbe3edc5`

This is a trigger-frequency observation, not proof that all ten are enabled or running. It is a meaningful overlap/capacity review lead because several call production/materialization or product/media factory scripts. Before any schedule is changed, compare each workflow's exact command graph, outputs, concurrency key, branch, latest run history, artifact, and downstream consumers.

### B. Product and media factory overlap leads

The sampled definitions include multiple similarly scoped product-first, product-media, production-first, and scale factory lanes. In particular, the two files both named `SHIRMANI Product Media Factory` have different paths and different workflow SHAs:
- `product-media-factory.yml` (`921c397b7f8593f2f1ff42037a295070129ee4e7`)
- `shirmani-product-media-factory.yml` (`a59da89ba577286695b62f797a7193b212127374`)

They are not byte-identical based on the differing blob SHAs. The shared display name does not establish equivalent behavior. Their script targets differ (`scripts/product_media_factory.py` versus `factory/product_media_factory.py`), so they require code-level dependency comparison rather than automatic consolidation.

The sampled `product-first-automission.yml` is manual fallback, while `shirmani-product-first-automission.yml` is scheduled every five minutes. This distinction should be preserved when documenting canonical versus fallback lanes.

### C. Write-capable workflow surfaces

The text-level scan found declared `write` permissions in the following sampled workflows:
- `public-production-automission.yml` — deploys GitHub Pages and runs production materialization steps.
- `shirmani-product-first-automission.yml` — scheduled product orchestrator.
- `supreme-product-production-automission.yml` — manual fallback.
- `shirmani-supreme-product-production.yml` — scheduled product production and Draft PR creation.
- `product-media-factory.yml` and `shirmani-product-media-factory.yml` — product media factories; one creates/updates a PR.
- `shirmani-product-media-continuous-production.yml` — scheduled media/catalogue production.
- `production-first-conveyor.yml`, `shirmani-production-first-continuous-factory.yml`, `production-scale-autofactory.yml`, and `shirmani-production-scale.yml` — production/scale factory lanes.
- `layered-security-baseline.yml` — declares write permissions while invoking CodeQL actions.

These are review leads, not findings of abuse. For each, inspect the complete permission map, job-level overrides, token use, branch protection, protected environments, PR scope, and whether writes are restricted to a non-production branch. No token or secret values were accessed.

The guarded AI code agent was previously inspected separately and also has write permissions; it is not included in the 20-file sample count above.

### D. Security schedule overlap

The sampled security workflows include:
- `security-baseline.yml` — weekly Monday schedule at 02:23 UTC, read-only declared permissions.
- `security-baseline-audit.yml` — weekly Monday schedule at 03:23 UTC, read-only declared permissions.
- `layered-security-baseline.yml` — weekly Monday schedule at 02:23 UTC, declared write permission and CodeQL actions.
- `shirmani-security-baseline.yml` — daily schedule at 02:23 UTC, read-only declared permissions.

These may serve different security scopes. Do not disable or consolidate them until their checks, outputs, coverage and run history have been compared.

## Recommended review order

1. **Priority 1 — production mutation:** inspect all scheduled workflows that materialize catalog/public outputs or deploy Pages; confirm branch restrictions, idempotency, approval gates, and rollback.
2. **Priority 2 — write permissions:** review every workflow with declared write permissions; reduce only after a tested least-privilege replacement exists.
3. **Priority 3 — five-minute cadence:** compare the ten named high-frequency workflows' code targets and concurrency behavior; identify duplicate work, resource contention, and stale schedules.
4. **Priority 4 — security coverage:** compare the four security workflows and preserve unique checks.
5. **Priority 5 — canonical/fallback map:** document one canonical lane per capability and retain manual fallbacks only where their purpose is clear.

## Non-actions and limits

No workflow was edited, disabled, deleted, re-run, or merged. No deployment, account modification, external contact, payment, or production data operation occurred. No conclusion is made that any listed workflow is currently enabled or executing. A full audit must fetch all 120 definitions, parse YAML correctly (including the YAML 1.1 `on` key edge case), inspect referenced scripts and repository rules, and reconcile per-workflow run history before any retirement proposal.
