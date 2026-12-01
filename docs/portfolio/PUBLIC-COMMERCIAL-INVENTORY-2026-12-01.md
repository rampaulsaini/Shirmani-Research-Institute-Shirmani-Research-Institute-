# Preliminary public and commercial portfolio inventory — 2026-12-01

## Scope and method

Read-only inventory of the default-branch repository using GitHub repository contents and source-file inspection. Counts below describe repository entries, not customer adoption, revenue, quality certification, or deployed runtime behavior. This is a preliminary pass, not an exhaustive crawl of all 39 root directories or the wider repository network.

## Repository surface snapshot

| Area | Observed count | Interpretation |
|---|---:|---|
| Root | 365 files, 39 directories | Large mixed public, internal, archive, documentation, and production surface |
| GitHub Actions | 120 workflow YAML files | Internal CI/automation infrastructure; not 120 products |
| `showroom/` | 94 HTML files | Mixed demos, sales workbenches, evidence views, product tooling, and internal operations |
| `products/concrete/` | 1,000 HTML files, SP-0001 through SP-1000 | Generated product pages; each needs individual capability and QC proof before commercial listing |
| `products/catalog.json` | 13 entries | Source itself states browser prototypes/planning tools; backend persistence, automated messaging, and checkout require separate implementation |
| `showroom-products.json` | 27 records | Statuses include externally routed items, prototypes, browser demos, pending QC, and one service offer requiring review |
| `products/micro-product-manifest.json` | 8 browser tools | Runnable repository assets, not evidence of paying customers or independent browser acceptance |

## Catalogue status breakdown

The 27 records in `showroom-products.json` currently break down as follows:

| Status | Count | Meaning for commercial admission |
|---|---:|---|
| PRODUCED_PUBLIC | 12 | Repository/public presence only; several explicitly retain QC-pending evidence |
| CATALOG_EXTERNAL | 4 | External store path marked unverified; cannot be treated as proven purchasable/deliverable |
| PROTOTYPE_QC_PENDING | 4 | Not ready for public commercial sale |
| PRODUCED_PUBLIC_PENDING_MERGE | 1 | Not deployed/merged |
| PRODUCED_REVIEW_PENDING | 1 | QC/review pending |
| PROTOTYPE_READY | 1 | Manual review still pending |
| WORKING_BROWSER_DEMO_DRAFT | 2 | Draft demos, not customer products |
| WORKING_BROWSER_DEMO_QC_PENDING | 1 | Manual acceptance pending |
| REVIEW_REQUIRED_SERVICE_OFFER | 1 | SRI-SVC-001 needs scope and price agreement; no automatic dispatch |

The 13 records in `products/catalog.json` comprise 9 `preview`, 2 `built-preview`, 1 `prototype`, and 1 `DEMO_READY`. The source-level note says these are browser prototypes/planning tools; no connected checkout, automated messaging, or persistent backend is implied.

## Commercial evidence interpretation

### External catalogue records — hold from public claims

Four records (two audio works, one certificate entry, and one short-audio entry) point to a common external store URL and carry `EXTERNAL_PATH_UNVERIFIED`. Their prices are catalogue metadata only. The external path, actual asset availability, checkout, payment, fulfilment, licensing, and buyer acceptance have not been independently verified in this inspection. Do not treat these as proven sellable inventory until each individual asset and checkout/delivery route is tested.

### Browser micro-tools — keep as candidate utilities, not proven revenue products

The eight manifest entries are:
- Word & Character Counter
- Percentage Calculator
- Length Unit Converter
- JSON Formatter & Validator
- Color Palette Generator
- Simple Digital Drawing Board
- Markdown Preview
- SEO Meta Draft Generator

The manifest explicitly says repository assets do not prove sales, revenue, external customer use, scientific verification, or completion of a 1,000+ product target. These may remain as private utility candidates; each needs functional/browser/accessibility/security testing, buyer-demand evidence, a differentiation case, and a sustainable commercial model before inclusion in a paid catalogue.

### Generated concrete product pages — major de-duplication / capability audit candidate

The `products/concrete/` directory contains 1,000 numbered pages. A sampled page (SP-0001) shows a simple browser-side calculator, with dispatch explicitly `NO`. Its generic production script emits structured records for multiple engine families (including planning, research/QC, media, commerce, and nature) rather than proving an external AI model, external service execution, independent research, or customer delivery. Sampled pages SP-0001, SP-0500, and SP-1000 share the same broad template and explicit no-dispatch state. This is sufficient to flag the 1,000-page set for detailed capability/duplication review; it is not sufficient to claim every page is identical.

Disposition for the entire set at this stage: **REWORK / PRIVATE**. Keep source and history intact. Do not count generated pages as 1,000 independently validated products. Identify genuinely distinct, executable utilities by tests and source inspection before selecting a small subset for public display.

### SRI-SVC-001 — only candidate service offer, still gated

The 27-record showroom catalogue includes “First Paid Pilot — Hindi/English Writing & Research” (SRI-SVC-001), status `REVIEW_REQUIRED_SERVICE_OFFER`, price null, QC `SCOPE_AND_PRICE_AGREEMENT_REQUIRED`, dispatch `NO_AUTOMATIC_DISPATCH`. It is not a verified paid sale or independently proven service operation. Reconcile price/scope conflicts, enquiry privacy lifecycle, payment reconciliation, actual production workflow, delivery evidence, and customer acceptance before representing it as a ready commercial offer.

## Public navigation cleanup candidates

The current `public-interface-v3.html` links to:
- Social Hub, 156-channel directory, and account area;
- research, education, archive, and platform-charter surfaces;
- multiple production/automission dashboards;
- showroom demos, product tooling, and preview experiences.

These are mixed-purpose destinations, not all products. Social-channel placeholders, research/archive/charter material, education/justice/identity/omniverse sections, progress dashboards, and internal production controls should not be mixed into a buyer-facing product catalogue. Keep necessary internal pages accessible to operators, but remove them from the commercial storefront navigation after route/dependency checks.

## Workflow and automation inventory

The repository currently has 120 workflow files. Treat them as internal infrastructure, not commercial inventory. Some may be overlapping or duplicate production/quality/security pipelines; the next review should classify each by trigger, permissions, external side effects, generated outputs, concurrency, schedule, and owner. Do not bulk-disable or delete workflows by filename. Preserve security, CI, backup, privacy, payment-evidence, and rollback controls. Prioritise identification of workflows that generate large volumes of low-value catalog/demo pages or create public changes without a verified buyer need.

## Immediate disposition register

| Asset group | Preliminary disposition | Next required evidence/action |
|---|---|---|
| 4 external-store catalogue entries | REWORK / PRIVATE | Verify each asset, rights, checkout, payment, fulfilment, and acceptance independently |
| 8 micro browser tools | REWORK / PRIVATE candidates | Run browser/mobile tests; prove buyer need, unique value, pricing, support, and safe data handling |
| 1,000 concrete pages | REWORK / PRIVATE | Sample by engine/category, inspect all distinct modules, deduplicate, test, and retain only distinct utilities |
| 94 showroom pages | MIXED; classify page-by-page | Separate customer deliverables from demos, internal workbenches, and evidence dashboards |
| 120 workflows | KEEP internal pending audit | Map triggers, side effects, permissions, duplication, and outputs before consolidation |
| 13 product catalog entries | Preview/prototype only | Do not market as production products until capability and QC gates pass |
| SRI-SVC-001 | REVIEW_REQUIRED | Reconcile scope/price and prove privacy-safe enquiry-to-payment-to-delivery flow |

## Next safe work

1. Build a page-level navigation map from the public entry point and identify which links are storefront, internal operator tools, archive, or education/research.
2. Inspect the 1,000 concrete pages by distinct engine/category and determine how many genuinely unique executable functions exist.
3. Inspect the 94 showroom pages in groups and mark every page as customer deliverable, demo, internal control, archive, or duplicate.
4. Audit workflow triggers and side effects before changing any schedule or disabling any workflow.
5. Prepare a separate reversible storefront-only change. Keep this PR draft until the complete route map and browser checks are available.

No source files, customer records, workflows, payment systems, production databases, or deployments were changed by this inventory.
