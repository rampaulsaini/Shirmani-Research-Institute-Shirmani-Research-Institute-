# SRI Existing Product-Audit Engine Reconciliation — 2026-12-17

## Scope and method
Read-only source inspection of five existing Python tools on `main`; no script was executed, no generated file was changed, and no workflow was dispatched. This is a code-level capability review, not a fresh 5,000-product runtime audit.

## Files inspected
| Tool | Main-branch blob SHA | Observed responsibility |
|---|---|---|
| `factory/product_reality_audit.py` | `ecaf3b5930088f2be45d33fd82ed7472549a4353` | Counts catalogue assets by a metadata `asset` path; scans selected source folders for AI/NLP keyword mentions. |
| `factory/digital_product_reality_map.py` | `67452c72024a42ee337d401754cb7165235a52fa` | Builds HTML summary from catalogue, commercial offers and verification registry. |
| `factory/concrete_product_truth.py` | `f73cb276b31bc9eef322475870696d649029c398` | Counts product-specific non-empty HTML assets under `products/concrete/`; writes per-product truth records. |
| `factory/public_module_inventory.py` | `534adc25fa9b535f2766c74901f0604507415b9c` | Maps repository files into broad production lanes using path/text keywords and status regex. |
| `factory/product_qc_gate.py` | `25960821bbfd116eb0330fc0b7a57759ca42bbd9` | Checks selected produced catalogue records for required metadata, asset existence and QR tokens. |

## Key findings
1. **Existing audits overlap but measure different layers.** They should not be merged by simply adding their counts: catalogue asset presence, concrete product HTML, repository module inventory, deterministic metadata QC, commercial offers and independent verification are distinct states.
2. **`product_reality_audit.py` is a discovery signal, not proof of AI/NLP execution.** It counts an asset if the configured path exists and is non-empty. AI/NLP status is triggered by keyword matches in selected source folders; a mention in docs/config/code is not a live model call, successful inference or validated output. It also scans only `factory`, `.github/workflows`, `scripts`, and `source`.
3. **`digital_product_reality_map.py` is a presentation layer, not a detailed product test.** It reads aggregate counts and hardcodes sales/delivery as zero in its HTML. Those hardcoded values must not be treated as current transaction-ledger evidence.
4. **`concrete_product_truth.py` verifies file existence/size only.** It does not execute the HTML, test the declared feature, inspect links, or establish packaging, buyer value, licensing or delivery readiness.
5. **`public_module_inventory.py` is a broad file map.** Its first-match keyword lane assignment and status regex do not prove module semantics, execution, uniqueness or readiness.
6. **`product_qc_gate.py` is deterministic metadata/asset/QR QC.** It does not launch a browser, execute product logic, test domain-specific correctness, accessibility, security, broken relative links, external dependencies, checkout or fulfilment. Its output explicitly disclaims independent scientific verification and sale claims.
7. The previously recorded source audit found that `products/modules/` is empty while catalogue records reference module paths, and that sampled product pages use a relative demo path that resolves to a missing `products/product-demo.html`. The existing five scripts do not close these functional/browser/link gaps.

## Recommended single-source architecture
Do not create another overlapping count-only dashboard. Keep the five tools as separate evidence producers, then add one **read-only reconciliation layer** (only after tests and ownership review) that joins records by immutable product ID and records:
- catalogue identity and declared family/engine;
- product page and all referenced asset/module paths, with existence and size;
- actual JS handler/function names and whether handlers are shared across products;
- declared capability claims versus observed implementation signatures;
- relative/internal/external links and unresolved targets;
- AI/provider integration evidence separated into mention, configured credential reference, network call, successful test inference and independently reviewed output;
- automated static checks versus browser/runtime, accessibility, security and domain-specific test evidence;
- package, guide, license/terms, price/offer, enquiry/checkout, delivery and support evidence;
- independent reviewer, test date, product version, evidence URL/hash and release decision.

Each gate must be tri-state: PASS, FAIL, or NOT TESTED. Missing evidence must never be silently converted to PASS. Product release state must remain separate from QC, scientific verification, sales, payment and delivery state.

## Safe execution sequence
1. Inspect tests and workflow consumers for all five tools before changing code.
2. Map every catalogue product ID to source page, assets and handlers; report missing/unresolved paths.
3. Run static analysis in a controlled test environment only after explicit owner-approved workflow execution.
4. Browser-test a small representative set, then expand only when the harness is reliable.
5. Build the product-specific acceptance matrix and shortlist genuinely complete products.
6. Only after a product passes its applicable release gates, research existing buyers of that same product category.

## Explicit non-actions
No main-branch code, catalogue, price, public listing, dispatch, payment, customer contact, workflow, deployment or merge was changed or triggered. No product has been newly approved for sale by this review.
