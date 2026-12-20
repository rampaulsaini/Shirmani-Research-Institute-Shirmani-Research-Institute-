# SRI Catalogue-to-Implementation Reference Audit v1

Date: 2026-12-20  
Scope: first ten catalogue records (SP-0001–SP-0010), their declared module paths, and corresponding production HTML. Read-only inspection of `main`; this report is an isolated QA artifact.

## Executive result

**0/10 module references resolve on `main`.** The catalogue declares a module path for each of SP-0001–SP-0010, but GitHub returns 404 for every declared path under `products/modules/`. This does not prove no other implementation exists elsewhere in the repository; it proves these ten catalogue module pointers do not resolve at their declared paths.

The production HTML pages exist, but the inspected pages embed the same generic collection of handlers rather than importing their declared module files. Their shared handlers produce template/metadata outputs; for example, the research handler packages user-entered claim/source/evidence and marks verification as `DOWNSTREAM`, rather than independently researching or fact-checking.

## Ten declared module pointers tested

| Product | Engine | Declared module path | Result |
|---|---|---|---|
| SP-0001 | calculator | `products/modules/calculator.html` | 404 NOT_FOUND |
| SP-0002 | text | `products/modules/text.html` | 404 NOT_FOUND |
| SP-0003 | seo | `products/modules/seo.html` | 404 NOT_FOUND |
| SP-0004 | data | `products/modules/data.html` | 404 NOT_FOUND |
| SP-0005 | draw | `products/modules/draw.html` | 404 NOT_FOUND |
| SP-0006 | pixel | `products/modules/pixel.html` | 404 NOT_FOUND |
| SP-0007 | game | `products/modules/game.html` | 404 NOT_FOUND |
| SP-0008 | quiz | `products/modules/quiz.html` | 404 NOT_FOUND |
| SP-0009 | research | `products/modules/research.html` | 404 NOT_FOUND |
| SP-0010 | productivity | `products/modules/productivity.html` | 404 NOT_FOUND |

## Source evidence

- Catalogue: `generated/1000-digital-products.json`, Git blob SHA `324858f21683f72fbf6426241c18032175a2dbe4`; declares 5,000 products and 25 families. First ten records point to the module paths above and label each product `CATALOG_READY`, `READY_FOR_QC`, `DOWNSTREAM_QC_GATE`, `PRODUCED`, with `dispatch_no: NO`.
- SP-0001 production page: `products/production/sp-0001.html`, SHA `9f8c1ec8734efe63384f9e28e699033c8e1b1f1a`.
- SP-0002 production page: `products/production/sp-0002.html`, SHA `76f4d38a67d90c432560a61fbc9a36c6bb09c5b2`.
- SP-0009 production page: `products/production/sp-0009.html`, SHA `80d7686692fb2805f35fa1aa1bdf25baa29aa063`.
- SP-0010 production page: `products/production/sp-0010.html`, SHA `a3fe306e644b4b63f976ab0bde0e821af6744af0`.

The sampled production pages contain shared handlers: `runCalc`, `runText`, `runSeo`, `runData`, `runVisual`, `runPlan`, `runResearch`, `runPackage`, `runQuantum`, `newGame`, `move`. The SP-0001 page exposes a calculator UI but includes other generic handler code without corresponding visible inputs in that page. SP-0009's research handler emits a user-supplied evidence record with verification marked `DOWNSTREAM`; it is not an independent research or verification engine.

## Commercial / release consequence

- Catalogue metadata and generated passport/QR labels are not proof of a working specialist product.
- A missing declared module pointer is a traceability and implementation gap that must be resolved before product-specific acceptance.
- No independently certified READY_FOR_SALE item is established by this audit.
- Do not use these ten records as buyer-match candidates until the actual product implementation is located or corrected, independently tested, rights-cleared, and approved through the release gate.
- No production files changed; no deployment, publication, dispatch, listing, customer contact, or payment action performed.

## Recommended corrective sequence (QA branch only)

1. Resolve each catalogue module pointer to an actual tracked implementation, or correct the catalogue pointer if the implementation lives elsewhere.
2. Build one genuine, specialist implementation at a time; remove irrelevant shared handlers from each product page.
3. Add product-specific functional and browser acceptance tests, including invalid inputs, mobile layout, accessibility basics, offline/dependency behavior, and export/output integrity.
4. Record rights/dependency provenance, limitations, customer deliverables, support, and owner-approved commercial terms.
5. Only after all gates pass, set an explicit release decision; do not infer Dispatch YES from catalogue labels.



## Follow-up correction: generated module-product wrappers found

A full recursive tree inspection of `main` found an additional generated-output layer that was not covered by the initial declared-path check:

- `generated/module-product-registry.json` exists (blob SHA `8da014cd31491797ec8ad87009b5bc8243b852f8`).
- It records 2,694 discovered modules, but only 500 materialized module-product records; registry timestamp is 2026-10-06.
- All 500 records are `PRODUCED`, all 500 are `NOT-DISPATCHED`, and all 500 have `verification: DOWNSTREAM`.
- Their source bindings are heterogeneous: 389 point into `products/`, while the remainder point to dashboards, scripts, docs, agents, tests and other repository artifacts. Therefore this registry is not a list of 500 independently saleable customer products.
- The public pages under `generated/module-products/mod-*.html` are static production-output wrappers. The inspected sample embeds an escaped snapshot of its source page inside a `pre` block and displays source path/fingerprint/QC/gate/dispatch metadata. It is not itself a working specialist product interface or independent test result.
- `factory/concrete_product_modules.py` declares `products/modules/{engine}.html` family files as redirect stubs to the production launch center; these are routing placeholders, not specialist engines. The ten exact declared module paths tested above still do not exist on `main` at the time of this inspection.
- The 500-record registry contains no entries whose source binding equals SP-0001 through SP-0010, so it does not resolve the ten first catalogue pointers.

### Refined conclusion

The initial finding remains valid but should be read precisely: **the ten catalogue module pointers do not resolve at their declared paths**. There are 500 generated module-product wrapper pages elsewhere, but they are source-bound production snapshots with downstream QC and no dispatch; they do not establish 500 complete or sale-ready products. No READY_FOR_SALE count is upgraded by this follow-up.

This follow-up changes no production file and performs no deployment, publication, dispatch, customer contact, or payment action.
