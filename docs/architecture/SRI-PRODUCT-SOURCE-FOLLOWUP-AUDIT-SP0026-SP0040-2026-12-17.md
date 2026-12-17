# SRI Product Source Follow-up Audit — SP-0026 to SP-0040
Date: 2026-12-17
Branch: `public/sri-work-history-register`
Status: READ-ONLY SOURCE REVIEW; NOT A RUNTIME TEST

## Purpose
Follow the 25-family sample with a contiguous source inspection of 15 additional product pages (SP-0026 through SP-0040) to check whether more complete, category-specific products were missed. This is a targeted sample of 15/5,000 pages (0.3%), not a full 5,000-page audit.

## Method
- Retrieved each HTML page from the public repository's current default branch.
- Recorded page title, product button, source size, declared JavaScript function names and blob SHA.
- Inspected key page sections for SP-0027, SP-0032, SP-0037 and SP-0038.
- Static source inspection only; no browser execution, external dependency test, accessibility test or mobile runtime test.

## Inventory
| Product | Category | Button / action | HTML bytes | Blob SHA |
|---|---|---|---:|---|
| SP-0026 | Counting & Math | Run calculator | 7,059 | `0e5360129d37c467131eba5a483cc591ea25a6e6` |
| SP-0027 | Text & Language | Analyze NLP | 6,934 | `36823bbb8a4c97f553f22393b95f084231f1788b` |
| SP-0028 | SEO & Web | Build SEO package | 6,860 | `bcf4036fc183e1f2a8523e2f6b43317967ef4a56` |
| SP-0029 | Data Tools | Inspect data | 6,817 | `e12625f075c28ca12f960f56ec97c4711015258c` |
| SP-0030 | Sketch & Drawing | Build visual specification | 6,952 | `527d66a796f3ed8558cf18b93edab7706c1d16d9` |
| SP-0031 | Painting & Pixel Art | Build visual specification | 6,988 | `0f2577ad805aeb2f067013d43e2d820ea35a42a5` |
| SP-0032 | Mini Games | New game | 6,771 | `b65318dd4d54934706b2e8c7cbdd24fc641ae80c` |
| SP-0033 | Education | Build plan | 6,818 | `e37794ab12c9b10f354ec41210888dd8f3d06105` |
| SP-0034 | Research | Build research/QC record | 6,911 | `6340ab8c48ac82aa03a6fbef6678fb6b8ccd32fd` |
| SP-0035 | Productivity | Build plan | 6,891 | `bc3ef98840c2f5bb6478eea4cd09fe8a8eb5a2d3` |
| SP-0036 | Audio & Media | Build production package | 6,910 | `90ca76ecc5f40446005a6710b77cfc5919c47eb7` |
| SP-0037 | Commerce | Build production package | 6,838 | `53d0989f18f74758f2e279ca757db2b219867858` |
| SP-0038 | Accessibility | Build plan | 6,877 | `c6ef909013c739f818211a8b01f4c79d5a08a462` |
| SP-0039 | Visualization | Build visual specification | 6,874 | `ed160a2ef1cc6d1d38947dda7627e11b2fad8071` |
| SP-0040 | Security & Quality | Build research/QC record | 7,082 | `d49d643e942292c2fae478d7c7f3600b430b65ca` |

## Findings
1. All 15 pages declare the same 11 JavaScript function names: `runCalc`, `runText`, `runSeo`, `runData`, `runVisual`, `runPlan`, `runResearch`, `runPackage`, `runQuantum`, `newGame`, and `move`. Distinct titles and page-specific buttons therefore do not, by themselves, prove distinct category engines.
2. SP-0027's visible NLP action calls `runText()`; the source review indicates the underlying behavior is the shared text-count function, not evidence of a natural-language-processing model or NLP analysis service.
3. SP-0032's Mini Games page exposes a New game button and shared `newGame/move` functions. This is a small local game prototype, not evidence of a complete commercial game product or packaged game library.
4. SP-0037 Commerce exposes a production-brief textarea and calls `runPackage()`. The visible action builds a generic text package; no checkout, payment, storefront integration or commerce transaction flow was evidenced in this page.
5. SP-0038 Accessibility exposes a topic/notes form and calls `runPlan()`. It builds a generic plan, not an accessibility audit or automated WCAG checker.
6. All inspected pages repeat a generic promise of a “concrete browser-executable result” and “clean production package”; these claims exceed what several category-specific buttons actually demonstrate.
7. HTML file sizes remain tightly clustered (6,771–7,082 bytes), consistent with a common template. This is a clue, not proof of identical behavior.
8. The 15-page sample does not establish that all 5,000 pages share this behavior. Further stratified/full static analysis and actual browser tests are still needed.

## Commercial decision
- No newly inspected page is promoted to a sale-ready shortlist.
- SP-0027, SP-0037 and SP-0038 are BLOCKED as category-specific commercial products on the evidence inspected.
- SP-0032 remains a prototype candidate only; game rules, replay/reset behavior, win/draw states, mobile usability and packaging need tests.
- SP-0026/0028/0029 and other tools are not cleared by this inventory-only review; their behavior requires dedicated tests.
- Existing listed prices are catalogue values, not validated market prices or evidence of sales.

## Boundaries
No product source, catalogue, price, dispatch, payment, deployment, customer contact, workflow or public claim changed. No runtime test was run. The review branch and PR #3912 remain unmerged and draft.
