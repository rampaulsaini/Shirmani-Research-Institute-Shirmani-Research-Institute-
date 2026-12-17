# SRI Existing Product-Assessment Engine Review — 2026-12-17

## Purpose and scope

Read-only source inspection of existing product inventory, public-link, production-status, concrete-page generation, and QC components on `main`. This review was performed to avoid creating a duplicate analyzer before understanding existing tools.

Files inspected:
- `factory/public_module_inventory.py` — blob SHA `534adc25fa9b535f2766c74901f0604507415b9c`
- `factory/public_interface_link_smoke.py` — blob SHA `9a230ba7229c43bc78908de92e4062b003b1c962`
- `factory/production_operations_status.py` — blob SHA `2ff846d2a9640ae6b9a281f47894921f79068b67`
- `factory/concrete_product_depth_upgrade.py` — blob SHA `e0e20d1cd6c15cab11835ffa5eb013751b87d97e`
- `factory/product_qc_gate.py` — blob SHA `25960821bbfd116eb0330fc0b7a57759ca42bbd9`
- `factory/product_catalog_materializer.py` — blob SHA `9bdbf4be5cc2aa95c845498f1b0a763d72831755`
- `factory/production_completion_gate.py` — blob SHA `57d169706caaaba486862006aedf9899e34a948d`
- `tests/test_production_completion_gate.py` — blob SHA `68f64ef38518e8366a0defaf46a6d6e24d32ad95`
- `.github/workflows/public-production-automission.yml` — blob SHA `c7844e9c03317d6cc6a985f844efa57164371231`
- `.github/workflows/public-interface-smoke.yml` — blob SHA `b9a7d14f7a241d2ad188059d74b54e123b59f824`
- `generated/public-module-inventory.json` — blob SHA `0d2334cd58055d4a9824dac9548548c42e60545d`

No script was executed. No workflow was dispatched. No repository source, product, price, dispatch, payment, deployment, or customer record was changed.

## Findings

### 1. An inventory tool already exists, but it is not a product-functionality auditor

`factory/public_module_inventory.py` recursively maps repository files with selected extensions into lanes. Lane classification is keyword-based (path plus an initial text excerpt); status is inferred from status words found in the first 12,000 characters. It does not parse product requirements, inspect executable behavior, invoke products, run tests, or establish customer readiness.

The committed generated snapshot `generated/public-module-inventory.json` says `generated_at=2026-10-06T12:42:23Z` and `module_count=1692`. It is historical and must not be treated as a current count. Its lane/status labels (including READY) are heuristic labels, not release approvals.

### 2. A link checker exists, but it is a scoped local-link smoke test

`factory/public_interface_link_smoke.py` checks `href`, `src`, and `action` values for explicitly supplied HTML pages (or two defaults). It detects missing local targets and paths escaping the repository. It does not crawl all 5,000 product pages automatically, test dynamic JavaScript navigation, verify in-page anchors, exercise browser behavior, or establish that external payment/AI services work.

The public-interface workflow invokes it for a selected list of public entry and income pages. This is useful existing infrastructure, but not full product acceptance testing.

### 3. Production status counts file presence, not completed product capability

`factory/production_operations_status.py` counts catalog entries whose declared asset path resolves inside the repository and points to a non-empty file. This is a useful materialization signal. It does not establish that the asset's promised functions work, that the UI is usable, or that the product is independently verified or sale-ready.

### 4. The generic depth-upgrade generator is not evidence that each product is a distinct finished tool

`factory/concrete_product_depth_upgrade.py` selects a small set of shared templates by engine label. Examples observed directly in source:
- `text`, `nlp`, and `knowledge` share text-count logic; the UI label says “Analyze language”, but no NLP model or language analysis is called.
- `seo` and `marketing` echo a title, truncate description, and make a slug; no keyword research, ranking analysis, or SEO validation is performed.
- `quantum` emits a JSON record with `hardware: NONE`; this does not demonstrate a quantum simulation.
- `ai`, `creator`, `media`, `audio`, `commerce`, and `nature` share a generic production-brief/stage-list template; no AI model, media rendering, checkout, or domain-specific nature tool is invoked.
- `research`, `quality`, and `security` share a claim/source/evidence record; no external research, security scan, or independent verification is performed.
- `calendar`/ `time` and productivity-style engines share a generic planning record rather than actual date/time or task-specific computation.

Thus a generated page, product ID, QR, or `PRODUCED` JSON response cannot by itself qualify a product as complete. These are prototype/template behaviors until domain-specific requirements and tests pass.

### 5. Deterministic QC is metadata/asset/QR validation, not functional product acceptance

`factory/product_qc_gate.py` checks required catalogue fields, whether the declared asset exists, and whether QR payloads contain QC, gate, dispatch, and price tokens. It does not open the browser asset, execute product functions, validate domain-specific outputs, check accessibility, or test checkout/payment integration. `QC_PASS_READY_FOR_DISPATCH` therefore must not be interpreted as proof of functional completeness, independent verification, or a completed sale.

The existing `factory/production_completion_gate.py` has eight unit tests for its stop/continue counter contract. Those tests are useful for preventing duplicate catalogue production when counts and QC metadata meet the configured target, but they do not test the customer-facing functions of the 5,000 products.

### 6. Current public production workflow is not a substitute for product acceptance

The inspected `.github/workflows/public-production-automission.yml` includes catalogue/materialization, visual/QR generation, and deterministic QC steps. The workflow's own generated manifest distinguishes produced assets from QC and independent verification. A successful production run must not be presented as proof that every product has passed real use testing.

## Decision

- Do not create another generic inventory mapper or another duplicate local-link checker.
- Do not promote any sampled product to `COMPLETE` or `SALE_READY` based only on file existence, QR, metadata, generated page, or `PRODUCED` status.
- Keep existing tools for what they actually measure: repository mapping, selected local-link smoke checks, asset materialization, and deterministic metadata/QR QC.
- The next missing capability is a **product-specific functional acceptance matrix and read-only static analyzer** that maps each catalogue ID to: claimed capability, actual handler/function, shared-template fingerprint, missing dependencies, test coverage, browser/runtime evidence, known defects, and release decision.
- The analyzer must classify shared template reuse and marketing-claim mismatches; it must never auto-promote a product to sale-ready.
- After static analysis, run bounded, isolated browser tests on a prioritized candidate subset. No public promotion, pricing change, dispatch, payment, or customer outreach without separate owner approval.

## Quantified scope boundary

This review is a source review of the listed components, not a fresh full-catalogue scan and not a runtime test of all 5,000 product pages. No catalogue-wide completion percentage is asserted.

## Pull request status at review time

PR #3912 was read from GitHub and found `open`, `draft=true`, `merged=false`, base `main`, head `00157bdf79c984cb8e50a8c7c8a5d37fda8768a3`, with 81 changed files at the time of read. This report is intended for the existing review branch only; no merge or deployment was performed.
