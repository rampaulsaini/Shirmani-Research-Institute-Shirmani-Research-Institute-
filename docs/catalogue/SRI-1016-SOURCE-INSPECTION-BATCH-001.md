# SRI 1,016 Programme — Source Inspection Batch 001

Date: 2027-01-01. Scope: first 20 source files in `products/production/` (SP-0001–SP-0020), fetched from `main` and read as source. This is source inspection, **not runtime QA**. No browser test, automated test, payment test or deployment was run.

## Findings

The 20 files share a common browser-side JavaScript scaffold with a small number of generic handlers. Their names/families overstate some actual functions: several pages produce JSON/text specifications rather than the full service implied by their category. The output function writes JSON to a page element; source inspection alone does not prove customer usability or repeatability.

| ID | Exact name | Actual source-visible action | Main gap / claim limit | SHA |
|---|---|---|---|---|
| `SP-0001` | SHIRMANI Starter Counting & Math 0001 | calculator input + operation selection; browser-side arithmetic result in JSON | Basic calculator only; no saved records or billing/delivery evidence. | `9f8c1ec8734efe63384f9e28e699033c8e1b1f1a` |
| `SP-0002` | SHIRMANI Quick Text & Language 0002 | text input; output counts characters, words and lines | Not semantic NLP, translation, proofreading or AI writing. | `76f4d38a67d90c432560a61fbc9a36c6bb09c5b2` |
| `SP-0003` | SHIRMANI Pro SEO & Web 0003 | title/description input; creates a small SEO_PACKAGE JSON record | No website crawl, keyword research, ranking data or live SEO analysis. | `fa16d9f9b899111df0f84997af42dc5a4eb59699` |
| `SP-0004` | SHIRMANI Studio Data Tools 0004 | JSON parse inspection; on invalid input reports line-row count | No full CSV import, data cleaning, transformation pipeline or export workflow evidenced. | `b563de427f56a4cf9ece949db61007c634f2ed1c` |
| `SP-0005` | SHIRMANI Mini Sketch & Drawing 0005 | visual brief to a visual production specification with stages | Does not render an image or drawing. | `1189c7fa47984c1225f4e89d8d097ebab53d9697` |
| `SP-0006` | SHIRMANI Advanced Painting & Pixel Art 0006 | visual brief to a visual production specification | Does not create painting or pixel-art image. | `9f50972c549d362ba617be4b6524b3d746735595` |
| `SP-0007` | SHIRMANI Smart Mini Games 0007 | simple browser tic-tac-toe style X/O board | A small demo game; no evidence of packaged game collection or commercial game product. | `ac24d5adf9197e25c48f68b61b663f4812b26d64` |
| `SP-0008` | SHIRMANI Express Education 0008 | topic/notes to a structured productivity-style plan | Not a course platform, LMS, grading or student management system. | `1780ac3ff3a78e39a4f6919b96d29258de61a05e` |
| `SP-0009` | SHIRMANI Creator Research 0009 | claim/source/evidence fields create a research QC record | Verification is explicitly DOWNSTREAM; no external research or independent fact-checking. | `80d7686692fb2805f35fa1aa1bdf25baa29aa063` |
| `SP-0010` | SHIRMANI Research Productivity 0010 | topic/notes to a structured productivity output | Template output; no task persistence or collaboration evidence. | `a3fe306e644b4b63f976ab0bde0e821af6744af0` |
| `SP-0011` | SHIRMANI Classroom Audio & Media 0011 | brief to a production-package JSON with named stages | No audio recording, editing, media rendering or MP4 output evidenced. | `086bb70d1bc97fe71f67829fc00e9009661bbaf3` |
| `SP-0012` | SHIRMANI Mobile Commerce 0012 | brief to a production-package JSON with named stages | No storefront, inventory transaction, checkout or payment integration evidenced. | `f0398d18efb6a1e6f6703eff7cd8fd851dd6243a` |
| `SP-0013` | SHIRMANI Visual Accessibility 0013 | topic/notes to a generic productivity-style plan | No accessibility scan, WCAG audit or remediation output evidenced. | `f201569b48fd85146c2e03d76cdb14b0b7a714a5` |
| `SP-0014` | SHIRMANI Batch Visualization 0014 | visual brief to a visual production specification | No chart/image rendering or batch visualization output evidenced. | `a8793a8d9a7e5c280d75a2a4eb7795f6f3e34d10` |
| `SP-0015` | SHIRMANI Insight Security & Quality 0015 | claim/source/evidence fields create a research QC record | No vulnerability scan, security control or quality test evidence; verification downstream. | `980e4fffd491c48876431beee615838feba5294f` |
| `SP-0016` | SHIRMANI Toolkit AI Prompt Tools 0016 | brief to a generic production-package JSON | No connected AI model, prompt execution or generated AI result evidenced. | `6a61d257984323774a865499b7cc70ae93f4015a` |
| `SP-0017` | SHIRMANI Generator ML/NLP Tools 0017 | text input to character/word/line counts | No ML model, language model or NLP inference evidenced. | `2d89f78f04c96249dbde2c58502a014ced9c73d5` |
| `SP-0018` | SHIRMANI Analyzer Quantum-Inspired 0018 | selects a gate and emits a classical simulation record; hardware=NONE | Explicitly classical simulation, not quantum hardware or quantum computing. | `0b56ccc97375d3cba5b6068def649d9ff85247ad` |
| `SP-0019` | SHIRMANI Planner Engineering 0019 | calculator inputs and arithmetic operation result | Basic calculator only; engineering calculations/standards not evidenced. | `6b6ed332380abe340fc1acd7558ef99ea77661c5` |
| `SP-0020` | SHIRMANI Lab Knowledge 0020 | text input to character/word/line counts | No knowledge base, retrieval, source citation or semantic search evidenced. | `027d602b3dcfbe387ed761c0ba238c2e0c0a8429` |

## Cross-cutting blockers observed

- Common client-side scaffold; no evidence in this batch of server persistence, authenticated user accounts, CRM, invoice, checkout or payment integration.
- Some outputs are structured JSON/text records or plans, not finished media, SEO research, ML/NLP, security audits, education/LMS, commerce transactions or engineering-grade calculations.
- Product identity/QR/passport fields include QC/gate/dispatch metadata; `dispatch_no` is `NO` in the source inventory. Metadata is not independent QC or fulfilment proof.
- SP-0001 source contains embedded `price_inr: 99` and `offer_price_inr: 79`, but this is not an owner-approved canonical price or an active checkout. Do not publish or charge on this basis.
- No customer communication was sent. No merge, deployment, production mutation or payment setting change occurred.

## Batch status

- Inventory records: 1,016.
- Source files actually inspected in this batch: 20 / 1,016.
- Source files still not inspected: 996 / 1,016.
- Runtime-functionally verified in this batch: NOT VERIFIED (no runtime QA was run).
- Customer-ready / buy-ready from this batch: NOT VERIFIED; no complete commercial path evidenced.
- Next work: inspect the next bounded source batch and determine whether the shared scaffold can be upgraded once for genuinely distinct product behaviours, rather than repeating identical tests or hand-editing 1,016 clones.
