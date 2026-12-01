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

### External catalogue records — conflicting status; manual verification required

The SRI `showroom-products.json` marks four external records (two audio works, one certificate entry, and one short-audio entry) with `EXTERNAL_PATH_UNVERIFIED`. However, `factory/product-catalog.json` marks four corresponding offers as `VERIFIED_EXTERNAL_STORE_MANIFEST` and supplies external product IDs; the linked external `production-catalog.html` also hardcodes four published-product cards with Drive-folder artifact routes and labels dispatch as manual release. This is stronger static catalogue evidence than a bare URL, but it does not independently verify that each underlying file is accessible, correctly licensed, complete, playable/downloadable, or that checkout/payment reconciliation and fulfilment work end-to-end. Treat these four as **externally listed, manual-dispatch candidates with conflicting repository evidence states**, not as verified autonomous sale/delivery. The remaining audio/creator entries in the factory registry have `NOT_IN_REPOSITORY` or no asset evidence and must remain private/rework.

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


## External store follow-up evidence

A read-only check of the linked `rampaulsaini/my-omniverse-store` repository found:
- `production-catalog.html` hardcodes four published product cards and uses public payment links, with manual dispatch language. It does not demonstrate automated order fulfilment.
- The same page loads the main SRI repository's `generated/1000-digital-products.json` for factory variants, then offers local browser-module links and enquiry links. This is a generated factory catalogue, not a verified paid-order ledger.
- `data/items.json` is malformed as JSON: after an initial array closes, additional standalone objects follow. The visible records also repeat file IDs and include placeholder checkout URLs. This file is not referenced by `production-catalog.html` in the inspected page, so the precise impact on other store routes remains to be mapped. It is a data-quality blocker for any route that consumes it.
- No live checkout transaction, payment credit, actual Drive asset download/playback, dispatch event, or buyer acceptance was performed or verified.

Therefore, retain the four externally listed items only as **manual-dispatch candidates** pending asset-by-asset and payment/delivery tests. Do not claim autonomous checkout, instant delivery, or verified revenue.


## Current admission result

**Verified autonomous commercial products admitted: 0 on the evidence inspected in this pass.** This is not a claim that SRI owns no useful assets; it means no inspected listing currently has the complete combination of an accessible and rights-cleared deliverable, a tested buyer workflow, documented existing-buyer demand, reconciled commercial terms, safe order/payment handling, repeatable delivery, and acceptance evidence.

The four external-store listings remain possible **manual-dispatch candidates**, not verified autonomous offers. The eight micro-tools remain useful free/browser utility candidates but have no demonstrated paying-buyer demand or independent browser acceptance in this audit. SRI-SVC-001 remains a service candidate with scope/price agreement outstanding. No paid order, credited payment, customer-accepted delivery, or repeat purchase was established by the repository inspection.

The first product-admission milestone is therefore not to expand the catalogue. It is to select one genuinely distinct, already-used buyer workflow, verify the deliverable and its rights, agree the exact scope/price, and demonstrate the full order → credited payment → delivery → customer acceptance path with test data and then an explicitly authorized pilot.


## Micro-tool source inspection

The eight micro-tool HTML files were inspected at source level. Each is a self-contained browser page with no detected external URL, network request, local/session storage, or server dependency in its inline script. They are small utilities, not connected AI services or hosted institutional workflow products.

| Tool | Observed function | Readiness issue |
|---|---|---|
| Word & Character Counter | Counts whitespace-delimited words, UTF-16 code units, and punctuation-based sentence marks | No document upload/export or institutional workflow; Unicode grapheme counts need improvement |
| Percentage Calculator | Computes a percentage of a number | Very generic utility; no differentiated buyer workflow |
| Length Unit Converter | Converts metres, km, cm, feet, inches | Limited unit set; no domain-specific standards or batch conversion |
| JSON Formatter & Validator | Parses and pretty-prints JSON | Minimal utility; no schema validation, large-file workflow, or structured error guidance |
| Color Palette Generator | Generates five random hexadecimal colours | No saved palettes/export or brand/accessibility workflow |
| Simple Digital Drawing Board | Pointer-based canvas drawing and clear | No save/export, undo, brush controls, or tested mobile pointer-cancel behavior |
| Markdown Preview | Escaped basic headings, bold text, and bullet markers | Limited Markdown subset; no export, tables, links, code blocks, or formal compatibility tests |
| SEO Meta Draft Generator | Builds title/description/keywords markup as text | Draft-only; no search engine validation, length warnings, SERP preview, or CMS integration |

These pages may be useful as internal building blocks or free lead magnets, but they do not meet the current requirement for a paid institutional product or autonomous AI service. Keep them **REWORK / PRIVATE** until a real buyer workflow, differentiated value, full functional/mobile/accessibility/security test, export/persistence model, support plan, and price/cost case are proven. Do not delete their source during the first cleanup pass.


## Additional finding: generated research drafts contain copied payment identifiers

A targeted sample inspection of `generated/book-001.md`, `generated/book-024.md`, and `generated/research-paper-draft-001.md` found copied external-store content including the UPI VPA `9622254967@ptyes`, PayPal recipient `sainirampaul60@gmail.com`, and generic payment/support claims. These are not product deliverables or evidence of an authorized SRI checkout. The draft documents also include unverified legacy claims such as “sale-ready products” and production counts from the external store.

Source-level trace:
- `factory/build_factory.py` clones configured repositories, extracts text from Markdown/HTML/JSON/YAML, strips scripts/styles/tags/URLs, and writes `generated/source-units.jsonl`. It does not redact payment identifiers or recipient details before extraction.
- `factory/batch_worker.py` uses `source-units.jsonl` to generate `generated/book-*.md` and `generated/research-paper-draft-*.md` without a payment-identifier sanitization step.
- `factory/publish_index.py` indexes every Markdown file in `generated/` and labels the index `INDEXED`, with book entries marked `DRAFT`.
- `factory/publisher.py` creates a separate `INDEXED_NOT_PUBLISHED` publication index with `draft_only: true` for book/research drafts.
- `robots.txt` currently allows all crawlers. No `_config.yml` or `.nojekyll` file was found at the repository root during this inspection.

**Classification:** the books/research papers are generated research drafts, not saleable product offers and not independently verified publications. They must not appear in the commercial catalogue or be treated as revenue-producing SKUs.

**Next required gate:** quarantine these draft Markdown artifacts from the public Pages build, exclude them from the public pages index, and redact UPI/PayPal/email/phone identifiers in future generated source units. Keep the underlying source and historical records intact during the first pass; do not bulk-delete drafts until the generation workflows and archival requirements are reviewed. This is a separate follow-up from the 26-route retirement PR.


## External legacy store: `rampaulsaini/my-omniverse-store`

A direct source audit found a second public storefront with unverified sales/payment controls:

- `production-catalog.html` hardcoded a public UPI VPA, UPI intent, PayPal.me link and UPI QR; dynamically generated amount-prefilled UPI links for factory candidates; and displayed four “sale-ready” products with `MANUAL_RELEASE` dispatch.
- The same page showed 1,016 generated factory modules with hardcoded ₹89/₹193 prices and UPI/PayPal buttons, while describing commercial packaging and dispatch as future work.
- `funding.html` exposed generic UPI/PayPal support payments and readiness/product-count claims.
- `supreme-marking-hub.html` exposed proposed prices, PayPal and WhatsApp actions.
- `data/items.json` was malformed (an array closed before additional object records), included duplicate file IDs and placeholder payment destinations such as `paypal.me/yourid`, `pay.google.com`, and `p.paytm.me/example`.
- `README.md` repeated UPI/PayPal recipient details and a suggested ₹193 support amount.

Draft PR [my-omniverse-store #11](https://github.com/rampaulsaini/my-omniverse-store/pull/11) pauses the public root/store/catalogue/funding/marking-hub/factory routes with noindex notices, replaces the payment QR with a disabled notice, empties the malformed item list, resets heartbeat/queue to `PAUSED` with zero published products and payment/dispatch disabled, and removes payment identifiers from README. It is unmerged and undeployed. Historical repository data is retained.

**Evidence boundary:** source inspection only. Payment recipient ownership, settlement, actual asset delivery, customer acceptance, and live site behavior were not verified. This store must not be counted as an independent SRI revenue source or four verified saleable products.
