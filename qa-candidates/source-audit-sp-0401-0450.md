# Source Audit — SP-0401 to SP-0450

**Repository:** `rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-`  
**Source branch:** `main`  
**Audit date:** 2026-12-19  
**Scope:** 50 production HTML pages; source-level active-handler inspection only.

## Result

- Files fetched: **50/50**.
- Catalogue families: **25**, two pages per family.
- Distinct specialized execution patterns demonstrated by inspected active handlers: **0/50**.
- **READY_FOR_SALE: 0/50** on evidence reviewed.
- Browser/device acceptance: **NOT RUN**.
- Production files changed: **0**.

## Repeated implementation findings

All 50 fetched files expose the same generic JavaScript handler family, regardless of their catalogue titles:

- `runCalc`: unary numeric coercion and basic arithmetic. Blank values coerce to zero; explicit robust validation and finite-result guards are not demonstrated; division by zero returns a sentinel and modulo by zero can yield `NaN`.
- `runText`: `t.length`, whitespace-token count and LF line count; not full language-aware NLP, grammar analysis or true grapheme counting.
- `runSeo`: entered title plus first 160 characters of description; no site crawl, keyword research, ranking check or search-console integration.
- `runData`: JSON parsing only; no general CSV/file conversion. Invalid input behavior is not a robust diagnostic workflow.
- `runVisual`: emits a visual brief and fixed stages; does not create drawing, painting or pixel art.
- `runPlan`: echoes topic/notes with fixed stages; no persistent task manager or live calendar scheduling.
- `runResearch`: echoes claim/source/evidence and marks verification `DOWNSTREAM`; no independent fact-checking.
- `runPackage`: echoes a brief and fixed production/QC/gate/dispatch stages; no completed media, commerce, creator or AI deliverable.
- `runQuantum`: classical gate selector with `hardware: 'NONE'`; no quantum hardware computation.
- The common game family remains a simple 3×3 X/O placement loop, without full win/draw/turn-state rules demonstrated.

Representative source evidence: SP-0401 contains the generic calculator, text, SEO, JSON, visual, planning, research, package and quantum handlers; the same handler signatures and output structures recur in SP-0411–0450. The 50 pages are separate HTML files, but their active product behavior is not 50 distinct specialized implementations.

## Per-file source identities

| Product ID | Source title | Git blob SHA |
|---|---|---|
| SP-0401 | Starter Counting & Math | `32da77aa222a788555cda035331b13b69533eb75` |
| SP-0402 | Quick Text & Language | `74adcb3e1618e4db16fd8a3fc446e21ccdc7c075` |
| SP-0403 | Pro SEO & Web | `fefb787b07b21c092314a87fa8e30bccaac1a3b1` |
| SP-0404 | Studio Data Tools | `c86c490a45aeb5346eee6f189779406cff8b132f` |
| SP-0405 | Mini Sketch & Drawing | `72e2e0b826d8ec450baa1f253a4c649d0ef29d35` |
| SP-0406 | Advanced Painting & Pixel Art | `9a62977ec033297dd46655967214b05c3f86cd6b` |
| SP-0407 | Smart Mini Games | `ed1bba89bbbe1f8a1db25026a293cf247218f8d1` |
| SP-0408 | Express Education | `33ae13252ff571d0a4cba897635ab5f8143c6b62` |
| SP-0409 | Creator Research | `0a80976a74ca971095fa2d7982b645eebebcc6a2` |
| SP-0410 | Research Productivity | `463f60c8da9213d2f5fe245f99209d859276a391` |
| SP-0411 | Classroom Audio & Media | `a2bfd897e67771a807881dd743adab26658c9b7f` |
| SP-0412 | Mobile Commerce | `f1f746d2a5c52c86f57c4ed4a7713f78f77e0e8c` |
| SP-0413 | Visual Accessibility | `a674145ad39dbe584bad126bc72898c3ad073646` |
| SP-0414 | Batch Visualization | `f11e091d0addffca49a361effd41a861701d131f` |
| SP-0415 | Insight Security & Quality | `b6f4814513bc08a09655c0dae479c9466b479418` |
| SP-0416 | Toolkit AI Prompt Tools | `fba0261df54e38878328396095ea03b6a6e71fec` |
| SP-0417 | Generator ML/NLP Tools | `6053686c363bbdcc9120b5e790c5a98df5db3560` |
| SP-0418 | Analyzer Quantum-Inspired | `b2f47ec97bf561936327a978b035cd0b98c09b59` |
| SP-0419 | Planner Engineering | `ec0695b04703ee97a1d8b0d1545dd86113127860` |
| SP-0420 | Lab Knowledge | `6741a9b56511c2b084ad1d965eecedb722454d42` |
| SP-0421 | Workspace Calendar & Time | `63c76b97f4a21c782d5aa6385de94d4edac2bf1d` |
| SP-0422 | Dashboard Files & Formats | `b14effcee78a47b62a19ba11d855c75dfeb21542` |
| SP-0423 | Explorer Marketing | `245d296e9dce872121cfbcd2d1e497900c48b3bc` |
| SP-0424 | Builder Creator Tools | `0d5d00ada1e07fca17b2c8e676329b5c63bbc4b7` |
| SP-0425 | Converter Nature & Earth | `4a4ce02394e25cb73de0be7674c36dc309711b8f` |
| SP-0426 | Inspector Counting & Math | `fb4696f1fe73fb6989a1b9e8391f04e117f89ad8` |
| SP-0427 | Composer Text & Language | `9f8961d767c98d05583c765f7ce0fe3559cf4a28` |
| SP-0428 | Maker SEO & Web | `8ebfb5b43d778cfd7d3d94856efdd6b71fd71f5e` |
| SP-0429 | Trainer Data Tools | `6ad00fe46eb91db8fc6f85f47b8159de699e8b38` |
| SP-0430 | Simulator Sketch & Drawing | `b0f8d1971b35964a9c6d5f68a7200cf64e7194dd` |
| SP-0431 | Manager Painting & Pixel Art | `83f74b35a406bd8a8fdc719f353efd0e8c8ce77b` |
| SP-0432 | Tracker Mini Games | `b4e27fe23d19dbb9e1420ae6cf83c767c7d0245c` |
| SP-0433 | Mapper Education | `77896aeca1d53ccc93756871af7027ded2d70188` |
| SP-0434 | Canvas Research | `ef076074724766ed4a74ab916aca79faec1c17fd` |
| SP-0435 | Workbench Productivity | `46df5ab7cbeeaf855d2e7e827e0bace727a8d43d` |
| SP-0436 | Console Audio & Media | `4e91ab6b8f1809d30cbd5ac8b6e65a7f22219739` |
| SP-0437 | Assistant Commerce | `03fe848cbf752c5ede172f2d94ef2c53f55d7c0d` |
| SP-0438 | Monitor Accessibility | `5d904b15030dd038613dc252c234b03626d34606` |
| SP-0439 | Archive Visualization | `75ef6039ca624aba95d1727c68828952f14ed95d` |
| SP-0440 | Universal Security & Quality | `b28b9a2f12d3f725c78aac2a7659028733a65891` |
| SP-0441 | Manager AI Prompt Tools | `68e907c56537ac9a7ae8ec4992921bf271ba9520` |
| SP-0442 | Tracker ML/NLP Tools | `59943341264c7d778e0f213ba722747dd5058c14` |
| SP-0443 | Mapper Quantum-Inspired | `cf7876e061ad2892eb72dd0bf30580078c64c442` |
| SP-0444 | Canvas Engineering | `cb550c6ee7305c7500a81cbfe342db7ee408b993` |
| SP-0445 | Workbench Knowledge | `010f8f73b607a2953a329d2e2036e58cea2fd9c0` |
| SP-0446 | Console Calendar & Time | `0dae08cec5ead6398df00684aa556555a0d05b72` |
| SP-0447 | Assistant Files & Formats | `59772b1386bfe8eddf2ba39d3306c240872fd4b8` |
| SP-0448 | Monitor Marketing | `2026fffc0edba229042d57f20234d745780c3ed2` |
| SP-0449 | Archive Creator Tools | `7e638d08efa15c248560240481bc0905e1e62491` |
| SP-0450 | Universal Nature & Earth | `be24fb2b894578f75880acb255e582691ccd5af9` |

## Commercial decision

Do not count the title, QR/passport, displayed price, demo route or QC labels as proof of a complete saleable product. All 50 remain **IN TEST / NOT RELEASED**. A candidate must demonstrate the promised customer outcome, pass browser/device and output tests, clear rights/dependency and privacy/security review, and have owner-approved price, scope, support and licence terms. Buyer discovery remains restricted to public evidence of existing purchasers/users of comparable solutions; this audit does not authorize outreach.

No production file was changed. No merge, deployment, listing, publication, customer contact, licence/certificate issue, or revenue claim was made.
