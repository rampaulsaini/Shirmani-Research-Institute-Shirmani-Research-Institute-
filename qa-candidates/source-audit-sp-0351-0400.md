# Source Audit — SP-0351 to SP-0400

**Repository:** `rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-`  
**Source branch:** `main`  
**Audit date:** 2026-12-19  
**Scope:** 50 production HTML pages; source-level inspection only.

## Result

- Files fetched and inspected: **50/50**.
- Catalogue families: **25**, two pages per family.
- Distinct specialized execution patterns demonstrated by active handlers: **0/50**.
- **READY_FOR_SALE: 0/50** on the evidence reviewed.
- Browser/device acceptance: **NOT RUN**.
- Production files changed: **0**; no merge, deployment, listing, publication, customer contact or sale.

## Active handler findings

The fetched pages repeat the same generic handler family. In the reviewed source, the handlers include:

- `runCalc`: unary `+` coercion and basic arithmetic; blank values become zero; explicit non-finite/input validation is absent; division by zero returns a sentinel and modulo by zero can produce `NaN`.
- `runText`: `t.length`, whitespace token count and LF line count; not language-aware NLP, grammar analysis or grapheme-aware counting.
- `runSeo`: entered title plus the first 160 description characters; no site crawl, keyword research, structured-data check, ranking or search-console integration.
- `runData`: JSON.parse-only; invalid input produces generic data-inspection output; no CSV or broad file conversion.
- `runVisual`: emits a visual brief and fixed concept/layout/asset/export stages; no actual drawing, painting or pixel-art output.
- `runPlan`: echoes topic/notes and fixed stages; no persisted tasks or calendar scheduling.
- `runResearch`: echoes claim/source/evidence and sets verification to `DOWNSTREAM`; no independent fact-checking.
- `runPackage`: echoes a brief and fixed production/QC/gate/dispatch stages; no finished media, commerce, AI or creator deliverable.
- `runQuantum`: gate selector with `hardware: 'NONE'`; no quantum hardware execution.
- Game handler in the common page family: simple 3×3 X/O placement, with no full win/draw/turn-state rules demonstrated.

These same handler bodies were observed across the ten-file source fetch batches spanning SP-0351–0400. Category titles therefore do not demonstrate the specialized capability suggested by the title. A source audit is not proof of runtime behavior; browser tests remain outstanding.

## Per-file source identities

| Product ID | Source title | Git blob SHA |
|---|---|---|
| SP-0351 | Manager Counting & Math | `8ecb270423fba748f2036de21898cf925fea441b` |
| SP-0352 | Tracker Text & Language | `876421614df6952d9ad804c2ea1952a2c43968eb` |
| SP-0353 | Mapper SEO & Web | `3ac6c0f31dab27b8368301731d9e28d107c46199` |
| SP-0354 | Canvas Data Tools | `9b0b4b8e597e75ef5441ba1b8005c81b990b4cd7` |
| SP-0355 | Workbench Sketch & Drawing | `b545b7f5b83f00ea92779ed31b329a1aa000e414` |
| SP-0356 | Console Painting & Pixel Art | `7f496e3b81c028ba7cca5baeff6e61b497f9f774` |
| SP-0357 | Assistant Mini Games | `5a3dca1a08394bd4d946857ad144463fe1a1f255` |
| SP-0358 | Monitor Education | `25d0da124dcffda795c8f8eb1bc648ca2c790fd9` |
| SP-0359 | Archive Research | `f8715db8320abb47df1c8becaa5d06d74688ad54` |
| SP-0360 | Universal Productivity | `235be2562890fd744e3a69837aba2afc25fd34d4` |
| SP-0361 | Starter Audio & Media | `63d8cb4359c87ba7b22cddee6b630b409c456874` |
| SP-0362 | Quick Commerce | `8f4fd404e5c90bb568cea539d34a6aa2ccaa8117` |
| SP-0363 | Pro Accessibility | `3dc5f7fa11bbd157bd7b4874273469f35701c127` |
| SP-0364 | Studio Visualization | `7042279533e27fe4167f09d753533396760fef7c` |
| SP-0365 | Mini Security & Quality | `038d165cf096dd176ae8fa7cadd0b050ca46ecf5` |
| SP-0366 | Advanced AI Prompt Tools | `eae7ee53ace16571b19ef8c6d0f0a12cd04568af` |
| SP-0367 | Smart ML/NLP Tools | `00f11da94bbd245d341c52aa1ca83f5aafcd5bde` |
| SP-0368 | Express Quantum-Inspired | `23662aef7c4e6adcbf0f357c531881d1c7bc83b3` |
| SP-0369 | Creator Engineering | `1840f715ab7d36c9720ed2c3adad58ae1cbcd195` |
| SP-0370 | Research Knowledge | `19d85a3f21a7694dbc14ca38dd778fe08d8508fd` |
| SP-0371 | Classroom Calendar & Time | `e454207f4f169010a94d31b902162635a0b97022` |
| SP-0372 | Mobile Files & Formats | `cb1d479d9465c2c678138b79deb100aab1902697` |
| SP-0373 | Visual Marketing | `fcd75d1c48d1d0e76e025be22320c348d1c11dd0` |
| SP-0374 | Batch Creator Tools | `fee091f33b5df5976de0a1d642172014d796b918` |
| SP-0375 | Insight Nature & Earth | `40bb99b0594421bb9705ef5c22f89bfc264ac548` |
| SP-0376 | Toolkit Counting & Math | `031384d5d031c122be1d4ec0432e218a0d55fbbe` |
| SP-0377 | Generator Text & Language | `f0017b80c740059e242e8862153043edba526fb6` |
| SP-0378 | Analyzer SEO & Web | `645ce67cc14bebfd3b782bcd50591ca7d71fe961` |
| SP-0379 | Planner Data Tools | `7f79466cf8b37af9ea5f571b792a113cfe2dd969` |
| SP-0380 | Lab Sketch & Drawing | `091eb5df8a6a8ecb2b774463d93ab353a1271bb5` |
| SP-0381 | Workspace Painting & Pixel Art | `4623fa73f74da84920974421336e9a6e1ab9cc1e` |
| SP-0382 | Dashboard Mini Games | `bc4edb69ad0a1b7b294442402ba172b5952d8644` |
| SP-0383 | Explorer Education | `79db89064b513e4b6f8df286f326d5a5bbec6973` |
| SP-0384 | Builder Research | `7259b4984f77b39a28d09acb3894221cc19ff74d` |
| SP-0385 | Converter Productivity | `45dc9301135c7a66c2b51dca0e737e9b10b60f05` |
| SP-0386 | Inspector Audio & Media | `666a08e4a7e36ad48a0c45992e3641ab77513701` |
| SP-0387 | Composer Commerce | `bc9d9fd289e7c9162061f3a2c99e7257d6005364` |
| SP-0388 | Maker Accessibility | `62c4b099acc00faf58c53adff506ff6ed70baca0` |
| SP-0389 | Trainer Visualization | `009699c3b8646969bc9443f14104d4811645ab05` |
| SP-0390 | Simulator Security & Quality | `23d90494bdb0034594bf42af3aeb7e50590a8d53` |
| SP-0391 | Manager AI Prompt Tools | `7f0fc034fb5615a026911ec2f49a10e1ef3f5670` |
| SP-0392 | Tracker ML/NLP Tools | `e39fda8251cfff08b84a388c5a21edade21f3e7b` |
| SP-0393 | Mapper Quantum-Inspired | `cd6d38648b69b90d53785d618b483ba04c96ecfa` |
| SP-0394 | Canvas Engineering | `126d3f8fd16e4ef6467770a9170eb603946980cc` |
| SP-0395 | Workbench Knowledge | `e4b4ac02b0ec70241dedebae93c1f50a48434991` |
| SP-0396 | Console Calendar & Time | `4aaa9dba433a1ab3e69fb1a4ce76601dd50ae927` |
| SP-0397 | Assistant Files & Formats | `6060590e7eb369efa5500c34d0daba473d2ea5ac` |
| SP-0398 | Monitor Marketing | `fb4130f260dc80fd99b4e20ac1f7a24e1831b13a` |
| SP-0399 | Archive Creator Tools | `50b1a374c687b5f4c70b785c76368c733df8253d` |
| SP-0400 | Universal Nature & Earth | `7d02fb48ef7e3f60ab359073946921362d3388f5` |

## Commercial and release decision

Do not present any of these pages as a finished specialized product solely because its title, family, price field, QR/passport, demo route or QC label exists. All 50 remain **IN TEST / NOT RELEASED**. To qualify, each candidate needs an actual usable deliverable, runtime browser/device tests, rights/dependency review, privacy/security/accessibility checks, a real demo and usage instructions, and approved price/scope/support/licence terms. No buyer proposals or outreach are authorized by this audit.

No source in the production branch was edited. No licence or certificate was issued, and no revenue or customer acceptance is claimed.
