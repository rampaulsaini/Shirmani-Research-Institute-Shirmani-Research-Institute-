# High-frequency product automation overlap review — 2026-12-01

## Executive finding

The repository has 120 workflow YAML files. A read-only review of six production/catalogue workflows shows multiple overlapping scheduled producers at 5-minute, 10-minute, and hourly cadences. Several write generated catalogues or product artifacts to branches or propose pull requests; one hourly workflow publishes GitHub Pages. These are internal automation components, not sellable products.

The main risk is not simply workflow count. It is that several pipelines can produce large numbers of catalog identities, product-page variants, visuals, passports, screenshots, and dashboards without first establishing a distinct existing-buyer need for each product. Their own source code often preserves the important truth boundary that production is not dispatch, sale, payment, or independent verification.

## Inspected workflows

| Workflow | Trigger observed | Output / side effect | Review |
|---|---|---|---|
| `public-production-automission.yml` | Main push and hourly at minute 17; manual dispatch | Runs production queue, module inventory, real-product factory, materialization, visual/QR generation, QC and Pages deployment | Retain deployment/security gates; validate catalogue admission before public materialization |
| `shirmani-continuous-concrete-production.yml` | Every 5 minutes; manual dispatch | Expands catalog, generates concrete batches, QR/visual/depth assets, writes production state to `automation/production-state` using force-with-lease | High-frequency writer; overlap and incremental output need measurement |
| `shirmani-continuous-product-production.yml` | At minutes 7,12,17,22,27,32,37,42,47,52,57 each hour; manual dispatch | Creates 12 product variants per cycle and pushes to its automation branch | Repeated batch generation; not proof of unique buyer need or commercial readiness |
| `shirmani-real-product-factory.yml` | Every 5 minutes and minute 17 hourly; manual dispatch | Runs real-product factory, concrete modules, visuals and VIP screenshots; creates/updates an automation PR | Overlaps with concrete and hourly public factory paths |
| `real-product-catalog.yml` | Every 10 minutes; manual dispatch; selected main pushes | Materializes product catalogue and creates/updates an automation PR | Catalogue refresh overlaps with other catalogue producers |
| `unique-tool-automission.yml` | Every 5 minutes; manual dispatch | Validates and creates/updates a unique-tool manifest PR | Must be tied to distinct tested tools, not merely new names or metadata |

## Source-code evidence

- `factory/real_product_factory.py` deterministically creates a product list from 25 engine/family labels and a name-prefix list. Its target is at least 1,016 and defaults to 5,000. It assigns family-based prices, offers, guarantees, passports, and `dispatch_no: NO`; it labels entries `CATALOG_READY` / `CONCRETE_PRODUCT_ASSET` before downstream QC.
- `factory/concrete_product_modules.py` maps many engine labels into a much smaller set of generic page engines (calculator, text, SEO, data, visual, game, planner, research, package, quantum). Package output is a structured brief plus fixed stages, not proof of connected external AI/media/commerce execution.
- `factory/continuous_product_factory.py` defines a 5,000-item family of browser-local utility variants and writes product HTML, visual SVG, and demo HTML. Its workflow batch defaults to 12 per cycle. The page itself says FREE PUBLIC TOOL and sale/payment are not claimed.
- `factory/expand_product_catalog.py` deterministically expands existing engine seeds to 5,000 using tier/focus combinations; its docstring explicitly says these are variants built from existing browser engines, not claims of independent scientific proof, external deployment, sales, or payment.
- `factory/product_catalog_materializer.py` generates a public catalogue page and JSON from a product registry; its own page states paid checkout remains external and a catalogue entry is not a sale.
- The public production materializer separately reports dispatch as NO and explicitly keeps sales, payment, and independent verification downstream.

## Why the current design is not yet a buyer-led commercial factory

A product identity, page, passport, price, QR code, screenshot, generated asset, workflow success, or public listing is not a product-market fit proof. Several factories create product names/variants by cycling a finite engine list and tier/focus labels. A single generic engine may support multiple useful variants, but each paid listing must still demonstrate a distinct workflow, concrete output, benchmark, buyer demand, and support/cost model.

## Recommended target architecture

Use one canonical production orchestrator and one buyer-qualified product queue:

1. **Buyer-demand intake:** only needs supported by a documented source, buyer segment, existing substitute, requested outcome, and acceptance criteria enter the candidate queue.
2. **Capability registry:** each executable engine has a stable ID, exact supported inputs/outputs, limitations, dependencies, test suite, security/privacy notes, and cost profile.
3. **Variant gate:** a variant is allowed only when it provides a materially distinct outcome for a defined buyer workflow; changing a name, tier, description, QR, visual, or price alone does not create a new product.
4. **Build and QC:** produce a versioned artifact, run functional/browser/mobile/accessibility/security tests, and review its claims against actual capabilities.
5. **Commercial admission:** set one approved price/scope, delivery terms, cost-to-serve, support/refund policy, and evidence of buyer need.
6. **Release:** publish only admitted items; all other assets remain private or archived. Keep dispatch/payment/customer acceptance separate and evidence-backed.
7. **Cadence:** batch work by verified demand and measured capacity, not a fixed 5-minute target. One orchestrator should own public publication; other workers should submit internal artifacts or PRs without competing deployment paths.

## Safety and next steps

No workflow was disabled, edited, or rerouted in this review. Do not bulk-disable workflows by filename. Before consolidation:
- map every workflow's triggers, permissions, concurrency, generated paths, branch writes, PR creation, deployment, and external network calls;
- identify which factory is authoritative for each output path;
- compare schedules and run history to quantify duplicate work, no-op cycles, PR churn, and Actions-minute consumption;
- add a buyer-evidence and capability gate to the canonical product queue;
- test the consolidated path in a draft PR and disposable environment before any production schedule change.

Preserve security scans, tests, backup/restore, payment reconciliation, privacy, audit, deployment, and rollback controls. Human approval remains required for external contact, public outreach, payment/financial actions, and irreversible/high-impact release actions.
