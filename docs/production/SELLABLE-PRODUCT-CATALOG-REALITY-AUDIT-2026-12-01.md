# SRI Sellable Product Catalog — Read-only Reality Audit (2026-12-01)

## Decision

**Do not expose the 5,000-record SP catalogue as 5,000 verified sellable products. Do not mass-delete it.** Keep the records quarantined from the public sales surface until product-specific function, commercial path, quality, and delivery evidence are independently checked. Preserve infrastructure, provenance, QC, and transaction evidence systems.

## Scope and method

Read-only inspection of the `main` tree at `86ea5b0b41fbb9ac16af59a4f6ac2bbe8c681dad`, all ten `catalog/shards/shard-0000.json` through `shard-0009.json`, the production launch centre, sample SP-0001/SP-0002 production and concrete pages, catalog generation scripts, and the generated production-truth/status manifests. No production database, secrets, customer data, payment provider, external contact, deployment, or live publication was accessed.

## Observed counts

| Check | Observed result | Meaning |
|---|---:|---|
| Sharded catalogue records | 5,000 across 10 × 500 | Record count only |
| Families | 25 × 200 records | Broad taxonomy, not proof of 25 finished products |
| Duplicate IDs / duplicate names | 0 / 0 | No exact duplicates detected in these fields |
| Shard status | 5,000 `READY_FOR_QC` | QC still pending in the shard records |
| Commercial status | 5,000 `CATALOG_READY` | Not sale/delivery evidence |
| Verification field | 5,000 `DOWNSTREAM_QC_GATE` | Verification is downstream |
| Dispatch | 5,000 `NO` | No dispatch evidenced |
| Production HTML wrappers | 5,000 | Generated pages exist |
| Product visual SVGs | 5,000 | Identity visuals exist; not functional proof |
| Concrete HTML assets | 4,716 | 284 fewer than the 5,000 wrapper/catalogue count |
| Product-specific module directory | 0 files under `products/modules/` | Shard module paths are not present at that path |
| Product demo video files | 75 | Not 5,000 product-specific videos |
| Source file `generated/1000-digital-products.json` | 0 bytes | Current sharding source is empty/unavailable |
| Independent verified records in `generated/PRODUCTION-TRUTH.json` | 0 | Explicitly no independent verification |
| Sales claimed in that truth manifest | 0 | No sales evidence |

## Product-level findings

1. The 5,000 shard rows share the same commercial/QC state: `CATALOG_READY`, `READY_FOR_QC`, `DOWNSTREAM_QC_GATE`, and `dispatch_no: NO`. Prices and offer prices are metadata, not proof of a checkout, payment, order, or delivery path.
2. The shard rows point to `products/modules/<engine>.html`; the repository tree contains no files under `products/modules/`. The corresponding `products/production/sp-XXXX.html` pages do exist.
3. Sample SP-0001 has a working local arithmetic calculator in its page. Its output is browser-side calculation, not AI inference or cloud execution. Sample SP-0002 exposes a text/word/line analysis interface. These samples do not establish that every record is commercially ready or independently tested.
4. The 4,716 concrete HTML pages are useful candidate assets, but their own page copy states dispatch is `NO`; their presence is not proof of buyer acceptance, payment, or delivery.
5. The catalogue sharder reads `generated/1000-digital-products.json`; the checked-in file is zero bytes. The builder explicitly refuses an empty catalogue. The currently committed 5,000-record shards therefore cannot be reproduced from the checked-in source as-is.
6. `generated/PRODUCTION-TRUTH.json` says `independent_verified_records: 0`, `sales_claimed: 0`, and `delivered_customer_orders_claimed: 0`. Its timestamp is 2026-11-04, so it is a dated repository statement, not a live transaction query.

## Safe classification for the next pass

- **Public sellable list:** only offers with a real, tested user task, accurate scope, buyer-facing price, working checkout/order or explicit quote path, deliverable asset, delivery method, support/limits, and verifiable acceptance evidence.
- **Quarantine / repair:** generated wrappers and concrete assets that lack product-specific functional QA, clear user value, a real commercial path, or delivery evidence.
- **Retain as platform infrastructure:** catalogue schemas, generation scripts, QC/verification logic, provenance, security/privacy controls, enquiry/payment evidence, deployment/health checks, and audit records. They are not sellable products but are necessary operating controls.
- **Remove only after impact review:** exact duplicate or dead assets that have no inbound references, no runtime use, no provenance/evidence role, and no customer dependency. No such deletion was performed in this audit.

## Required gates before any product can be promoted

1. Validate every candidate's asset path and all referenced dependencies.
2. Run product-specific browser tests (mobile and desktop), accessibility checks, and negative/error-path tests.
3. Confirm that the page does the task it advertises; label local-only tools honestly and never imply AI/cloud execution without real invocation evidence.
4. Verify a buyer-facing order/quote, payment reconciliation, delivery and acceptance path. Keep enquiry, order, payment, delivery, and repeat purchase as distinct states.
5. Record independent evidence with timestamps and provenance; only then allow public sale status.
6. Generate a reproducible catalogue from a non-empty canonical source and verify shard checksums/counts.

## Non-actions / safety

This PR adds documentation only. It does not alter or delete catalogue/product assets, change public listings, contact buyers, create orders, access production data, change payment configuration, publish, deploy, merge, or spend money.

## Source files inspected

- `catalog/manifest.json` and all ten `catalog/shards/shard-*.json`
- `factory/catalog_sharder.py`, `factory/build_sharded_catalog.py`
- `products/production-launch-center.html`
- `products/production/sp-0001.html`
- `products/concrete/SP-0001.html`, `products/concrete/SP-0002.html`
- `generated/1000-digital-products.json` (zero-byte file)
- `generated/PRODUCTION-TRUTH.json`
- `generated/concrete-product-asset-status.json`
- `generated/concrete-product-manifest.json`
- `factory/product-catalog.json`, `factory/product_catalog_materializer.py`


## Representative functional inspection — all 25 families

A representative concrete product page, `products/concrete/SP-0001.html` through `SP-0025.html`, was inspected for every one of the 25 families. This is a 25-page representative sample, not an exhaustive runtime test of all 4,716 pages.

### Common implementation pattern

- Each inspected page has one primary action and a small inline JavaScript runner (`emit()` + `run()`).
- The runner reads form fields and emits a JSON object into the page. The product ID, engine label, QC code, gate, and `dispatch_no: "NO"` are metadata in that output.
- Across all 25 inspected pages, the inline runner contains no `fetch()` call, no `/api/` or `/v1/` invocation, and no external AI/model endpoint. The checked page scripts do not demonstrate cloud AI/ML execution.
- These pages do not contain a canvas drawing implementation or file download/Blob export in the inspected inline script.

### What the sampled family engines actually do

| Family / sample | Observed local behavior | What is not evidenced |
|---|---|---|
| Counting & Math / SP-0001 | Basic arithmetic | Broader math product suite |
| Text & Language / SP-0002 | Character, word, line and basic unique-word counts | Translation, language model or advanced NLP |
| SEO & Web / SP-0003 | Builds a small title/description/slug JSON pack | Search-engine validation, crawl or live SEO analysis |
| Data Tools / SP-0004 | Attempts JSON parse and counts lines on invalid input | Spreadsheet/data pipeline, database or file import/export |
| Sketch & Drawing / SP-0005 | Emits a visual production specification | Actual drawing canvas or exported visual asset |
| Painting & Pixel Art / SP-0006 | Emits a visual production specification | Pixel editor, painting engine or exported image |
| Mini Games / SP-0007 | Emits a fixed board representation | Interactive game loop, win/loss rules or scoring |
| Education / SP-0008 | Emits a planning structure | Adaptive learning, assessment or course delivery |
| Research / SP-0009 | Formats user-entered claim/source/evidence as a QC record | Source retrieval, fact-checking or independent research |
| Productivity / SP-0010 | Emits a planning structure | Calendar/task integration or workflow execution |
| Audio & Media / SP-0011 | Emits a generic production package | Audio/video generation or playback workflow |
| Commerce / SP-0012 | Emits a generic production package | Cart, checkout, payment or order fulfillment |
| Accessibility / SP-0013 | Emits a generic structured result | Accessibility audit, assistive-technology test or conformance report |
| Visualization / SP-0014 | Emits a visual production specification | Chart/render/export implementation |
| Security & Quality / SP-0015 | Formats user-entered evidence as a QC record | Security scan, vulnerability detection or independent QA |
| AI Prompt Tools / SP-0016 | Emits a generic production package | Model call, prompt evaluation or AI-generated result |
| ML/NLP Tools / SP-0017 | Basic local text statistics (same family branch as text) | Trained model, inference, classification or language understanding |
| Quantum-Inspired / SP-0018 | Emits a record labelled classical simulation with `hardware: "NONE"` | Quantum hardware, quantum algorithm implementation or validated simulation |
| Engineering / SP-0019 | Basic arithmetic branch | Engineering solver, constraints or domain validation |
| Knowledge / SP-0020 | Basic local text statistics | Knowledge retrieval, indexing or semantic search |
| Calendar & Time / SP-0021 | Emits a planning structure | Calendar/time-zone service or scheduling integration |
| Files & Formats / SP-0022 | JSON inspection branch | File conversion, parsing of uploaded files or downloadable output |
| Marketing / SP-0023 | Small SEO-style title/description/slug pack | Campaign execution, analytics or channel integration |
| Creator Tools / SP-0024 | Generic production package | Media/content creation pipeline |
| Nature & Earth / SP-0025 | Generic production package | Environmental data, measurement or scientific conversion |

### Consequence for product status

These 25 samples are **browser-side prototype utilities / structured-output forms**, not 25 demonstrated full commercial products. In particular:
- AI and ML/NLP catalogue labels must not be represented as live AI/ML services based on these pages.
- Quantum-inspired output explicitly identifies no hardware; describe it only as a metadata stub until an actual classical algorithm and validation are supplied.
- Research and security outputs are user-entered evidence formatting, not independent verification.
- Commerce has no evidenced checkout/payment path in these pages.
- Visual and audio/media families do not demonstrate actual media generation/export in the inspected code.

The 25 samples should remain in **quarantine / repair**, not be advertised as completed specialist products. This conclusion applies to the representative pages and shared engine pattern observed; it is not a claim that every one of the 5,000 generated records has been separately executed in a browser.

### Next safe build priority

Rather than multiplying 200 near-identical pages per family, select only a few high-demand workflows that have an evidenced buyer need and build one genuinely useful, accessible, mobile-tested tool or service per workflow. Promote each only after a real task test, reproducible output, delivery route, buyer-facing scope and price, and end-to-end order/payment/acceptance evidence. Keep AI/ML claims disabled unless a real model integration is configured, tested, cost-controlled and disclosed.


## Separate review of the 8 registered micro-tools

Eight files referenced by the real product registry were inspected: `products/micro/word-counter.html`, `percentage-calculator.html`, `unit-converter.html`, `json-formatter.html`, `color-palette-generator.html`, `drawing-board.html`, `markdown-preview.html`, and `seo-meta-generator.html`.

These are materially more concrete than the 5,000 SP wrappers: each contains a small, local browser-side implementation and describes itself as self-contained/no server required. Static code inspection found no external API or `fetch()` use in these eight pages.

| Tool | Source-level function | Limitations / QA gap |
|---|---|---|
| Word & Character Counter | Live whitespace word count, JS string character count, punctuation-based sentence count | No grapheme-aware count; no labels on textarea; no export |
| Percentage Calculator | Calculates A × B / 100 | No empty/invalid-input messaging or explanatory result |
| Length Unit Converter | Converts m, km, cm, ft, in to a common base and displays conversions | Only five length units; result uses `innerHTML` with numeric-derived values; no validation or labels |
| JSON Formatter & Validator | Parses JSON and pretty-prints valid JSON; shows parse error | No file import/export; no copy/download action |
| Color Palette Generator | Creates five random hex color blocks | No lock/save/copy/export or contrast/accessibility checks |
| Simple Digital Drawing Board | Pointer-event canvas drawing; clear canvas; `touch-action:none` | No undo, brush controls, save/export, or accessibility alternative |
| Markdown Preview | Small safe subset: headings, bold, hyphen bullets, paragraph breaks | Not a full Markdown renderer; no export; requires real browser XSS regression test before broader use |
| SEO Meta Draft Generator | Builds title, description and keyword meta-tag text | No length guidance, validation, SERP preview or copy/download action |

### Commercial conclusion

- **8/8 have a concrete local browser-side task implementation in source.**
- **0/8 demonstrate a paid checkout, quote/order workflow, delivery tracking, or customer acceptance path.**
- These can be retained as **free utility / discovery assets** if they remain useful and pass browser, mobile, accessibility, and security QA. They must not be counted as paid products or income sources without a deliberate commercial offer and an evidenced payment/delivery path.
- No page was executed in a real browser in this audit; findings above are source-level inspection only. Do not call these runtime-tested or independently verified.
- Before release: add visible labels and validation; test keyboard and mobile pointer interactions; add appropriate copy/export features only where useful; run browser tests and XSS checks; confirm analytics/consent/privacy behavior; and decide whether the tool is a free lead-in or a paid deliverable.

## Revised evidence-based disposition

1. **Keep as repair candidates:** 8 micro-tools with real local functionality, not yet proven as revenue-generating.
2. **Quarantine from paid-product claims:** 5,000 SP records and their 25 representative family templates until real product-specific capability and QA exist.
3. **Do not delete automatically:** preserve utility assets until usage, inbound links, dependency and buyer-demand evidence have been checked.
4. **Revenue proof remains separate:** no source-level code review establishes a paying customer, settled payment, delivered order, or accepted customer outcome.


## Cross-repository verification of the 4 audio/certificate showroom listings

The linked public store repository `rampaulsaini/my-omniverse-store` was inspected at its current `main` tree. Its `data/public-production-manifest.json` contains four records marked `PUBLISHED` (SV1001–SV1004), with listed prices and a manual-release dispatch policy. The public `production-catalog.html` repeats these four prices and labels the Drive-folder buttons “Preview / Order route”.

### What is actually evidenced

- The store repository contains one committed audio asset at `assets/audio.mp3`, a bilingual preview PDF, and the four product records point to Google Drive preview folders.
- The repository README describes the material as “Free to read & listen” and says support is optional. This is inconsistent with treating every listed amount as a verified purchase price.
- On the public showroom page, the product buttons open Google Drive preview folders; they do not identify a product-specific checkout, order form, transaction reference, receipt, or delivery acceptance flow.
- A generic UPI/PayPal support panel is present at the top of the showroom, but the inspected product cards do not bind their listed item/price to a unique payment/order record.
- The product manifest sets `dispatch_policy: manual-release`; that is a process declaration, not evidence that any dispatch has occurred.
- A separate legacy `js/buy.js` uses an empty Gumroad URL and a generic PayPal link with a time-modulated displayed amount. It is not referenced by the inspected current product-catalog page and does not establish a product-specific purchase path.

### Revised status of SV1001–SV1004

**Publicly listed with preview/source pointers; commercial transaction and fulfillment are unverified.** Do not classify these four as independently verified sale-ready products or claim that their listed prices are successfully purchasable until each has:
1. A verified product-specific order/checkout or explicit quote workflow;
2. Correct fixed price and currency presented consistently with the order;
3. Reconciled payment evidence before marking paid;
4. A defined delivery/access method and manual-release owner;
5. A delivery record and customer acceptance/issue process.

This is a source-and-flow audit only. No Google Drive contents were accessed, no payment account was opened, no payment was initiated, and no buyer was contacted. The existence of `assets/audio.mp3` does not by itself prove that it is the complete deliverable for SV1001, SV1002, or SV1004.

### Current conservative commercial classification

- SV1001–SV1004: public preview listings; payment/order/delivery unverified.
- M001–M008: eight concrete free browser utilities; no paid conversion path evidenced.
- SP-0001–SP-5000: generated factory catalogue candidates; representative pages are generic browser-side prototypes, not verified specialist products.
- Service offers in `factory/product-catalog.json`: service names are registered, but scope, price, quote/order, delivery and acceptance must be proven per offer before public paid status.
