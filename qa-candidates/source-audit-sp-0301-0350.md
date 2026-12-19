# Source Audit — SP-0301 to SP-0350

**Repository:** `rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-`  
**Branch:** `qa/sp-0301-0350-source-audit`  
**Audit date:** 2026-12-19  
**Scope:** Source-level inspection of the exact 50 production HTML files. This is not a browser/device test, security certification, legal rights opinion, independent product verification or sale approval.

## Result

- Files fetched: **50/50**.
- Product IDs: SP-0301 through SP-0350, no gaps.
- Engine families: 25, with two pages per family.
- Distinct execution patterns: same small set of generic handlers repeated across category labels.
- **READY_FOR_SALE: 0/50** on the evidence reviewed.
- Browser/device tests: **NOT RUN**.
- Production changes, merge, deployment, listing, customer contact, bid or sale: **none**.

## Source findings

1. **Calculator / engineering (0301, 0319, 0326, 0344):** basic arithmetic only. Unary `+` coercion means blank input becomes zero; no explicit finite-number/input validation. Division by zero returns a sentinel string; modulo by zero can return `NaN`. Not a validated engineering calculator.
2. **Text / NLP / knowledge (0302, 0317, 0320, 0327, 0342, 0345):** `t.length`, whitespace-token count and LF line count. UTF-16 code units are not user-perceived graphemes; no language-aware segmentation, grammar, semantic NLP or knowledge retrieval.
3. **SEO / marketing (0303, 0323, 0328, 0348):** returns entered title and first 160 description characters. No website crawl, keyword research, structured-data validation, ranking or search-console integration.
4. **Data / files (0304, 0322, 0329, 0347):** `JSON.parse` only. Invalid input falls back to a generic line-count/data-inspection record; no CSV conversion, file-format conversion or general data processing.
5. **Drawing / pixel art / visualization (0305, 0306, 0314, 0330, 0331, 0339):** emits a brief and fixed stages `concept/layout/asset-list/export-spec`; no actual drawing, painting, pixel-art canvas or rendered visual export.
6. **Games (0307, 0332):** simple 3×3 X/O placement. A move places X and then the first empty cell receives O. No complete turn-state, win/draw detection or finished game rules were identified in the inspected handler.
7. **Education / productivity / accessibility / calendar (0308, 0310, 0313, 0321, 0333, 0335, 0338, 0346):** echoes topic/notes and fixed stages; no persistent quiz engine, calendar, scheduling, task state or accessibility audit.
8. **Research / security / quality (0309, 0315, 0334, 0340):** echoes claim/source/evidence; verification is explicitly `DOWNSTREAM`. No independent fact verification, vulnerability scan or security test suite.
9. **Audio/media, commerce, AI prompt, creator, nature (0311, 0312, 0316, 0324, 0325, 0336, 0337, 0341, 0349, 0350):** generic brief-to-package output with fixed stages; no completed media asset, live commerce integration, executed AI workflow, creator deliverable or ecological measurement.
10. **Quantum-inspired (0318, 0343):** gate selector reports `hardware: 'NONE'`; no quantum hardware execution or quantum computation.

### Repeated implementation warning

All inspected pages display product-specific IDs, QR/QC strings, price/offer fields and a demo route. The page itself also says dispatch is `NO`. These identifiers, prices, generated visuals and usage-guide routes are catalogue/presentation metadata; they do not prove functional completeness, real video availability, independent QC, commercial rights or dispatch readiness.

## Batch index and source blob SHAs

| Product ID | Family / engine | Source blob SHA |
|---|---|---|
| SP-0301 | Counting & Math / `calculator` | `14f169f44fa198291140f1e3d834f5c3cfe04def` |
| SP-0302 | Text & Language / `text` | `5f5d4d62b3ba84f5dabf51ec4d1099e180ebf17d` |
| SP-0303 | SEO & Web / `seo` | `e99384f40c2f87a6b4f32143c780f97e5e0fd6e6` |
| SP-0304 | Data Tools / `data` | `613d4d71928e6f67c7ca80f5edd30490df881911` |
| SP-0305 | Sketch & Drawing / `draw` | `761b4582f303bcfa9cddf46ec70856e8cef07d7d` |
| SP-0306 | Painting & Pixel Art / `pixel` | `ae221664701e07621433c9bd46735a8626653aeb` |
| SP-0307 | Mini Games / `game` | `b1bf77d11804d9ae314c7338abf6c82249af3bd8` |
| SP-0308 | Education / `quiz` | `71f2200708cf66564ab63e357497d7bb504d18f7` |
| SP-0309 | Research / `research` | `5103b4e96e623437cfdd04b873af01330af6e78a` |
| SP-0310 | Productivity / `productivity` | `2eb784b05eec70ca7663d29f67313af836fba3eb` |
| SP-0311 | Audio & Media / `media` | `9e2e80b68dac755d5419994668147f8ea7aad6e2` |
| SP-0312 | Commerce / `commerce` | `a9c98379a68518a32d8d9c4200f1f0bc38e9c2f5` |
| SP-0313 | Accessibility / `access` | `bbb821fded981f00ead5c381adf3704bcb440ade` |
| SP-0314 | Visualization / `visual` | `3461ff8f0eaabc180b4ca7137253baa4433aabc9` |
| SP-0315 | Security & Quality / `quality` | `208eb715adbd69f6e818ced3eddc21d83e3eca47` |
| SP-0316 | AI Prompt Tools / `ai` | `0e2eb65b923ea9914b409bd37c57bc8656d0184b` |
| SP-0317 | ML/NLP Tools / `nlp` | `8ce928a3f444aabac50f004c7b985c6bb962343a` |
| SP-0318 | Quantum-Inspired / `quantum` | `f8568e768242371bc696a0351ff13bab1264a82c` |
| SP-0319 | Engineering / `engineering` | `4c1edbb5e3152c8fed47c2d0fcfd2d7e6b8539e5` |
| SP-0320 | Knowledge / `knowledge` | `c9f9b83728dd1435571d997a8049f76d0e1a3f15` |
| SP-0321 | Calendar & Time / `time` | `71cd9f659671495f1e690caf64e41430b9971ecf` |
| SP-0322 | Files & Formats / `files` | `bd719ac64cc63d34a6db572f23ef21af53a3d89a` |
| SP-0323 | Marketing / `marketing` | `2beb48a2fdc9d71e90e2374ea67664e987d1c5ea` |
| SP-0324 | Creator Tools / `creator` | `b5634d18d31a30d2574dc72406a0251f5e9144c6` |
| SP-0325 | Nature & Earth / `nature` | `a765b5fb42f978c63b3a90b35c6b33606f3a13a3` |
| SP-0326 | Counting & Math / `calculator` | `d9aaa3cd165f7cd8e9d18d2649fc5e35ea8963cd` |
| SP-0327 | Text & Language / `text` | `0e64de7fd5f529bd2eb6b1ef0cf499f4d86a6596` |
| SP-0328 | SEO & Web / `seo` | `ed434178b005f2c6f47d8e8ab4ac2f49cdcc39b6` |
| SP-0329 | Data Tools / `data` | `8f09da0007ef6bce4142c5eeb91d00067e5c4557` |
| SP-0330 | Sketch & Drawing / `draw` | `47c6dfc59835c556d3c7f2ca12bd1dadd27e2e2a` |
| SP-0331 | Painting & Pixel Art / `pixel` | `008da1b9cfa020ad59262a50899ac964cdeb4181` |
| SP-0332 | Mini Games / `game` | `cbfbccdda66dd0d6dcb45c34e2cc60447ed1cd94` |
| SP-0333 | Education / `quiz` | `cfc62b971a2196908126b13b393193acc4778ef6` |
| SP-0334 | Research / `research` | `b8ad48ed5d63f3a2a8f6532ccdf64757324a6b0a` |
| SP-0335 | Productivity / `productivity` | `52803cb1ed743d719be7754193f6e45a487d65da` |
| SP-0336 | Audio & Media / `media` | `d81ab19e1dd5dc95dbc6ae3f8ee8a8b1230e99a0` |
| SP-0337 | Commerce / `commerce` | `83df641e950b5675139fc693a34d72c9e451a9e8` |
| SP-0338 | Accessibility / `access` | `81f1917d8575363dd5342fa68943df328c6cb2ce` |
| SP-0339 | Visualization / `visual` | `31931f8e1013c68d97ca87b902a2f5d6f4432dc3` |
| SP-0340 | Security & Quality / `quality` | `a9c5ae46147811d9d588194e4dd596ac69829625` |
| SP-0341 | AI Prompt Tools / `ai` | `9d155cfe294f5a98818cf44054f11e6b50beb5c5` |
| SP-0342 | ML/NLP Tools / `nlp` | `635f577d52858aa6c8f911f5a970d815c1c154dc` |
| SP-0343 | Quantum-Inspired / `quantum` | `4c6b23ae4083f066754d7143fb4a2f7ac42bee76` |
| SP-0344 | Engineering / `engineering` | `d20e00f915c9f11f28d93508dde3124182bc3c74` |
| SP-0345 | Knowledge / `knowledge` | `f148671fd725e7f4ad913915a697699e3587c277` |
| SP-0346 | Calendar & Time / `time` | `4dbeb10028905beac13ee8ab66283c45aa963f9e` |
| SP-0347 | Files & Formats / `files` | `33b1d72adaf9476d708e6d961d00064d50395960` |
| SP-0348 | Marketing / `marketing` | `da6fabb870846efd7b30e625e3a49fc800ba997d` |
| SP-0349 | Creator Tools / `creator` | `2d0ed8cca2742a376843c1ca3b262eab2146ca0b` |
| SP-0350 | Nature & Earth / `nature` | `ded42d403fd0b1ef44378e04493e64e57bfe85e1` |

## Decision

Keep all 50 in **IN TEST / NOT RELEASED** until their actual deliverables are built or confirmed, rights and dependency licences are cleared, core workflows are browser/device-tested, security/privacy/accessibility checks pass, and each product has a real demo, usage guide, support terms and approved licence. Do not send buyer proposals based on catalogue labels or these source pages alone.

**Audit conclusion:** the source confirms 50 catalogue pages and 25 repeated family labels, not 50 complete, distinct, saleable products.
