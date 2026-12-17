# SRI 5,000 Product Source and Readiness Audit — 2026-12-17

## Scope and method

Read-only inspection of the public `main` branch using the Git tree, catalogue JSON, QC artifacts, QC implementation, and representative product HTML pages. One product page from each of the 25 catalogue families was inspected (SP-0001 through SP-0025). Five pages (SP-0001, SP-0009, SP-0016, SP-0018, SP-5000) received deeper source inspection. This is a source review, not a live browser interaction test, accessibility audit, or independent certification.

No product source, catalogue, QC output, dispatch state, payment state, or live deployment was changed.

## Repository facts

At the inspected `main` tree SHA `9b93ac48335b325a0e1360b6f0e41cd3299579d4` (recursive tree was not truncated; 31,451 entries):

- `products/production/`: 5,000 HTML product pages (`sp-0001.html` through `sp-5000.html`).
- All 5,000 production HTML paths have distinct Git blob SHAs; sizes range from 6,894 to 7,219 bytes, median 7,033 bytes.
- `products/visuals/`: 10,001 files: one manifest, 5,000 product SVG visuals and 5,000 QR SVGs.
- `products/modules/`: zero files. The catalogue's module paths (e.g. `products/modules/calculator.html`, `text.html`, `nature.html`) do not resolve in the current tree.
- The root `product-demo.html` exists, but sampled product pages link to `../product-demo.html`, which resolves to missing `products/product-demo.html`. This is a broken relative link.
- The product-specific visual paths and QR SVG paths sampled do exist.

## Catalogue and QC evidence

Source artifacts and inspected blob SHAs:

- `generated/1000-digital-products.json`: `68a3e643f6aee701b9bd4025dfaea60acf75feda`; 5,000 products, 25 families, 200 entries per family.
- `catalog/manifest.json`: `445e8d6fc63d3488089982f98501f99ccf04c8bb`; 10 shards of 500; capacity 150,000.
- `generated/product-qc-gate.json`: `038e6b8b1dbded36e671d2354f7b642a442a9bf2`; catalog_count 5,000; produced_count 4,716; qc_passed 4,716; qc_failed 0; dispatch_default NO; independent_scientific_verification false; sale_claim false.
- `generated/live-production-state.json`: `dd5fee6ef9e0cd3624652ea33170146f1eaaa942`; generated 2026-12-07; records 5,000 browser assets, 5,000 visuals and 5,000 QR assets; qc_passed 4,716; dispatch_released 0; sales_claimed 0; payment_claimed 0; independent_verification_claimed 0. It also labels qc_state READY_FOR_QC while the QC JSON says QC_PASS_READY_FOR_DISPATCH; this state-label mismatch requires reconciliation.
- `generated/PRODUCTION-TRUTH.json`: `f561f9821081684b4332f1d1ee3256f55cfd09ca`; 0 independent verified records, 0 sales claimed, 0 delivered customer orders claimed.

The 4,716/4,716 QC result is 100% of the produced subset, not 100% of the 5,000 catalogue. 284 catalogue entries are outside the QC produced_count. Do not describe the whole 5,000 as QC-passed.

The inspected `factory/product_qc_gate.py` (`25960821bbfd116eb0330fc0b7a57759ca42bbd9`) checks required catalogue fields, whether the referenced asset file exists, and presence of QC/Gate/Dispatch/price tokens in the QR payload. It does not launch a browser, execute product functions, validate the product's domain-specific result, check the broken demo link, validate the missing module paths, or test AI/payment integrations. Therefore its deterministic pass is a structural metadata/asset gate, not functional product acceptance.

## Representative 25-family source review

One product from each family was inspected. The 25 pages expose a shared set of 11 JavaScript functions rather than 25 distinct domain engines:

| Product family | Sample ID | Actual sampled behavior |
|---|---:|---|
| Counting & Math | SP-0001 | Basic arithmetic calculator |
| Text & Language | SP-0002 | Character, word and line counts |
| SEO & Web | SP-0003 | Captures title and description; description truncated to 160 characters |
| Data Tools | SP-0004 | JSON parse/display; invalid JSON falls back to non-empty line count |
| Sketch & Drawing | SP-0005 | Text brief converted to a visual-production stage list; no drawing output |
| Painting & Pixel Art | SP-0006 | Same visual-brief scaffold; no painting/pixel-art output |
| Mini Games | SP-0007 | 3×3 board; automated O fills first empty cell; no observed win/draw logic |
| Education | SP-0008 | Topic/notes plan scaffold; no lesson or quiz content generation |
| Research | SP-0009 | User-entered claim/source/evidence record; no external research or source verification |
| Productivity | SP-0010 | Generic topic/notes plan scaffold |
| Audio & Media | SP-0011 | Generic brief and production-stage record; no audio/video generation |
| Commerce | SP-0012 | Generic production brief; no cart, checkout or payment flow |
| Accessibility | SP-0013 | Generic plan scaffold; no observed accessibility evaluation or remediation |
| Visualization | SP-0014 | Visual brief/specification text; no chart or visualization rendering |
| Security & Quality | SP-0015 | Claim/source/evidence record; no security scan or quality test |
| AI Prompt Tools | SP-0016 | Generic production brief; no model call or prompt-generation engine observed |
| ML/NLP Tools | SP-0017 | Character, word and line counts; no ML/NLP inference observed |
| Quantum-Inspired | SP-0018 | Selects a gate label and emits a classical-simulation record; hardware explicitly NONE |
| Engineering | SP-0019 | Basic calculator UI/function |
| Knowledge | SP-0020 | Character, word and line counts |
| Calendar & Time | SP-0021 | Generic topic/notes plan; no calendar/time calculation observed |
| Files & Formats | SP-0022 | JSON inspection / invalid-input line-count fallback |
| Marketing | SP-0023 | SEO title/description text package |
| Creator Tools | SP-0024 | Generic production brief |
| Nature & Earth | SP-0025 | Generic production brief; no nature/environment data or analysis observed |

The shared function set is: `runCalc`, `runText`, `runSeo`, `runData`, `runVisual`, `runPlan`, `runResearch`, `runPackage`, `runQuantum`, `newGame`, and `move`. The sampled pages route their visible button to one of these generic operations. The generated result is shown as JSON text in a `<pre>` element. In the five deeper-inspected pages, no download/export, Blob, localStorage, fetch-based AI service, or AI provider integration was found. The QR library is loaded from cdnjs, so QR display depends on an external CDN.

Distinct page files and unique visuals are real repository assets; distinct file identity does not establish distinct software capability.

## Commercial readiness decision

- **No sampled family is approved as a complete, customer-ready product on this source evidence alone.**
- Basic calculator, text counter and JSON inspector are plausible small utility candidates, but need live browser tests, edge-case tests, mobile/accessibility review, clear output/export behavior, licensing review and a customer deliverable/usage guide before sale.
- Research, AI, ML/NLP, quantum, security, commerce, media, accessibility, education and nature claims must not imply functionality that the sampled source does not implement.
- Do not offer 5,000 distinct products or claim 25 fully implemented engines. Do not dispatch, collect payment, contact prospects or publish new claims from this audit.
- No sales, payment, dispatch or independently verified delivery is evidenced by these inspected artifacts.

## Required repair / validation order

1. Correct the broken product-demo relative link, and reconcile every catalogue module path against actual files.
2. Reconcile the 4,716 produced/QC count with the 5,000 catalogue and the conflicting public qc_state label.
3. Define and implement one genuine, testable core capability per product family; remove unsupported AI/ML/quantum/security/media/commerce claims until real integrations and tests exist.
4. Add functional browser tests for all 25 family engines, including empty input, invalid input, boundary values, mobile behavior, and output correctness.
5. Add durable export/download and clear customer instructions where appropriate; make QR generation robust if the CDN is unavailable.
6. Only after passing tests, create a short verified sellable shortlist and then research public evidence of existing buyers/users of comparable products.

## Evidence boundary

This review is based on public GitHub source files and manifests at the inspected refs. It does not prove the deployed website behaves identically, does not constitute a browser runtime test, does not establish ownership/licensing of third-party content, and does not establish sales or customer acceptance.
