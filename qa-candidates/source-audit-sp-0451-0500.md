# Source Audit — SP-0451 to SP-0500

**Repository:** `rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-`  
**Source branch:** `main`  
**Audit date:** 2026-12-19  
**Scope:** 50 production HTML pages; source-level active-handler inspection only.

## Result

- Files fetched: **50/50**.
- Catalogue families: **25**, two pages per family.
- Distinct specialized execution patterns demonstrated by active handlers: **0/50**.
- **READY_FOR_SALE: 0/50** on evidence reviewed.
- Browser/device acceptance: **NOT RUN**.
- Production files changed: **0**.

## Repeated implementation findings

The inspected files share the same generic JavaScript handler family despite catalogue titles referring to different specialist tools:

- `runCalc`: unary numeric coercion and basic arithmetic; blanks become zero; no robust finite-number/input validation is demonstrated; division by zero returns a sentinel and modulo by zero can yield `NaN`.
- `runText`: JavaScript string length, whitespace-token count and LF line count; not language-aware NLP, grammar analysis or grapheme-aware counting.
- `runSeo`: entered title and first 160 description characters; no site crawl, keyword research, ranking measurement or Search Console integration.
- `runData`: JSON.parse only; not batch conversion or broad file-format support.
- `runVisual`: emits a brief and fixed stages; does not produce actual drawings, paintings or pixel art.
- `runPlan`: echoes topic/notes with fixed stages; no persistent calendar or task scheduling.
- `runResearch`: echoes claim/source/evidence and marks verification `DOWNSTREAM`; no independent fact-check.
- `runPackage`: echoes a brief and fixed production/QC/gate/dispatch stages; no completed media, commerce, creator or AI deliverable.
- `runQuantum`: classical gate selector with `hardware: 'NONE'`; no quantum hardware computation.
- Game family: simple 3×3 X/O placement; full win/draw/turn-state rules are not demonstrated.

This is a source-level finding about the inspected handlers, not proof that no page has any useful interface or that no product can ever be developed. The title, displayed price, QR/passport, demo link and QC labels are not proof of the promised customer outcome.

## Per-file source identities

| Product ID | Source title | Git blob SHA |
|---|---|---|
| SP-0451 | Classroom Counting & Math | `efe1f6db8a68521976037550b0e391f766e0ca2f` |
| SP-0452 | Mobile Text & Language | `3694deeff1a79456d67aa467d97abb2a66e98a44` |
| SP-0453 | Visual SEO & Web | `cf1e07dc86319f1726d01723d95d92bbb5c22027` |
| SP-0454 | Batch Data Tools | `bab57145b950e5cb623413045535c730641b52f1` |
| SP-0455 | Insight Sketch & Drawing | `4ff70d01c51c71e026aad8e344dd72e1a32ab06a` |
| SP-0456 | Toolkit Painting & Pixel Art | `3b2bf3d95428ade123b3990af5f500e37c9b75d9` |
| SP-0457 | Generator Mini Games | `3a3e698f2f3e5419d3ad37b0258a821a3d716b50` |
| SP-0458 | Analyzer Education | `dfa62806dfeefe2b81bc82b33e5d52bf297441f2` |
| SP-0459 | Planner Research | `b71af39b48e8d659d9102347b1a9e4160276bdcd` |
| SP-0460 | Lab Productivity | `bc6f0b149aa4d3d29d0360203ba5fd06ca45fd0b` |
| SP-0461 | Workspace Audio & Media | `295b68174b670be8d8b8725e4ac64b7a51882484` |
| SP-0462 | Dashboard Commerce | `31974521562b570b891681dd7ec36ef5a7c51ec0` |
| SP-0463 | Explorer Accessibility | `21ff27c09f58164cafd42cc835c26ba0fff1640d` |
| SP-0464 | Builder Visualization | `2e527b2c2424e6a5e4bf8cf15e66ead4571d9bb4` |
| SP-0465 | Converter Security & Quality | `378d753761b3ef64df4bef1df7af0ed9340baab8` |
| SP-0466 | Inspector AI Prompt Tools | `c0f7206b7ec2d1cf261b5495e735452d7fc86745` |
| SP-0467 | Composer ML/NLP Tools | `e196a4835e8416eefd204bb74ae8ee8cdf9a7177` |
| SP-0468 | Maker Quantum-Inspired | `f6b3e84c7df9a25e50eee43eedd51b4bf31ece5c` |
| SP-0469 | Trainer Engineering | `58bad3a67523e86ce6d25af449388a5e0042715b` |
| SP-0470 | Simulator Knowledge | `3c7b70a7084c1334467abeb278f9e74dee02deb4` |
| SP-0471 | Manager Calendar & Time | `86ca277aa3d515ac08a11d1ebfad052dc4c2edd0` |
| SP-0472 | Tracker Files & Formats | `0dfdd0cffaaafacc64cda9829befa20771d6e1ba` |
| SP-0473 | Mapper Marketing | `66291feeec34e9bbd00163f92765e10d483ac163` |
| SP-0474 | Canvas Creator Tools | `c2b18e7a5c83d5237c4c9dac9a1b89b782b1db09` |
| SP-0475 | Workbench Nature & Earth | `13a0c40b17b39aa11651caf565fccc4ff1cb72c5` |
| SP-0476 | Console Counting & Math | `14757f8439c4fe558f3af0e31eefc85e380b0699` |
| SP-0477 | Assistant Text & Language | `0bb4d3f4c2199ae7f747d4e19c9e574df796a643` |
| SP-0478 | Monitor SEO & Web | `0e9a5fbc7b31f2802cf053b406d1208d81178fe1` |
| SP-0479 | Archive Data Tools | `afb987a62848caa5257362d2f8e97bde357336bb` |
| SP-0480 | Universal Sketch & Drawing | `f1f300fc5ca6426424df855b5890f61fe2984739` |
| SP-0481 | Starter Painting & Pixel Art | `29e8a82ce79c032073a9397d5e0e18874f158984` |
| SP-0482 | Quick Mini Games | `56a530eddbc6705f27805427be0b6e180ee3d549` |
| SP-0483 | Pro Education | `621df5ee182a0b4f8bb6079322d78c51dfed1769` |
| SP-0484 | Studio Research | `17e7eaf4a1b0824a2357e591271bc1b8a7c11e48` |
| SP-0485 | Mini Productivity | `fd4dc523e272e1ccef4f1e02c00e8f656c561847` |
| SP-0486 | Advanced Audio & Media | `b257e8d6ed60a6f8f1f337db9a9c9930914a4235` |
| SP-0487 | Smart Commerce | `be7a35c151bbb82970e04e27e46e68c4a8281ecc` |
| SP-0488 | Express Accessibility | `f43992567688e685c027e870a320c82b034f64f6` |
| SP-0489 | Creator Visualization | `d590a910f7286300380ca0344c8c37900a374b06` |
| SP-0490 | Research Security & Quality | `b6f20fddec922ea2ebd31b6642249b14d6d734d8` |
| SP-0491 | Classroom AI Prompt Tools | `9a409788780e13cc51a0aa4409ff0308664bc4b2` |
| SP-0492 | Mobile ML/NLP Tools | `0affa0a014a9e2733ea9697f5ae8fc2bb45d7da4` |
| SP-0493 | Visual Quantum-Inspired | `928040e85b5698ad98c47e2105f4451a88fcd0c5` |
| SP-0494 | Batch Engineering | `28cce3904f8e6834491eb54f46c01b2314a3b5a1` |
| SP-0495 | Insight Knowledge | `6534c6e1fdb4a29004820cc34cf9812b5080ed0d` |
| SP-0496 | Toolkit Calendar & Time | `e8ac0220f82a49cc49306a5fae744af80a085ce5` |
| SP-0497 | Generator Files & Formats | `b222741c9adaecbe4127a2f2673b1cf60611bdda` |
| SP-0498 | Analyzer Marketing | `d420048733402b614bcb3ac58a13ab118902dc27` |
| SP-0499 | Planner Creator Tools | `92c773e723da22712bc52d6d7dd33704855062a2` |
| SP-0500 | Lab Nature & Earth | `287186963a31249968d9119e1fbdcd245a273100` |

## Commercial decision

All 50 remain **IN TEST / NOT RELEASED**. A product can advance only after its actual customer outcome is demonstrated, browser/device and output tests pass, rights/dependency and privacy/security review is complete, and owner-approved scope, price, support and licence terms are reconciled. Buyer research remains focused on public evidence of people or institutions already purchasing/using comparable solutions; no outreach is authorized by this audit.

No production file was changed. No merge, deployment, listing, publication, customer contact, licence/certificate issue, or revenue claim was made.
