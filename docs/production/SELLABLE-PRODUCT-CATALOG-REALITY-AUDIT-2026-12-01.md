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
