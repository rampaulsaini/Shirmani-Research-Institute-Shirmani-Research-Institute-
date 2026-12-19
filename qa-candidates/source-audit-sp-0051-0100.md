# SRI Product Source Audit — SP-0051 to SP-0100
Date: 2026-12-19
Status: source inspection only; no real-browser interaction tests performed.
Branch: qa/sp-0051-0100-source-audit

## Classification by active primary control/function

| Primary function | Product IDs | Count |
|---|---|---:|
| Calculator | SP-0051, SP-0069, SP-0076, SP-0094 | 4 |
| Text/NLP counter | SP-0052, SP-0067, SP-0070, SP-0077, SP-0092, SP-0095 | 6 |
| SEO package | SP-0053, SP-0073, SP-0078, SP-0098 | 4 |
| JSON/data inspection | SP-0054, SP-0072, SP-0079, SP-0097 | 4 |
| Visual specification | SP-0055, SP-0056, SP-0064, SP-0080, SP-0081, SP-0089 | 6 |
| Mini game | SP-0057, SP-0082 | 2 |
| Plan generator | SP-0058, SP-0060, SP-0063, SP-0071, SP-0083, SP-0085, SP-0088, SP-0096 | 8 |
| Research/QC record | SP-0059, SP-0065, SP-0084, SP-0090 | 4 |
| Production-package template | SP-0061, SP-0062, SP-0066, SP-0074, SP-0075, SP-0086, SP-0087, SP-0091, SP-0099, SP-0100 | 10 |
| Quantum-inspired classical label | SP-0068, SP-0093 | 2 |
| **Total** | **SP-0051–SP-0100** | **50** |

## Findings from representative active functions
Representative source implementations inspected:
- SP-0052: `runText()` counts `t.length`, whitespace-separated tokens and LF-separated lines. This is not grapheme-aware Unicode counting or language-aware NLP.
- SP-0054: `runData()` calls `JSON.parse`; invalid input returns nonempty line count as `DATA_INSPECTION` while status remains `PRODUCED`. This is not CSV inspection and does not identify JSON syntax location.
- SP-0059: `runResearch()` echoes claim/source/evidence and sets verification to `DOWNSTREAM`; it does not independently verify a claim.
- SP-0061: `runPackage()` echoes a brief and fixed stages `produce/package/QC/gate/dispatch`; it does not create the finished deliverable.
- SP-0068: `runQuantum()` emits a selected gate and `hardware:'NONE'`; no quantum hardware execution is implemented.
- SP-0057: game logic is a small 3×3 X/O board; each move places X and then fills the first empty cell with O. No win/draw/turn-state rules were observed in the inspected function.

The pages expose shared function families; different category labels such as “Audio & Media”, “Commerce”, “Accessibility”, “Nature & Earth”, “AI Prompt Tools”, “Education”, “Calendar & Time” or “Files & Formats” do not establish implementation of those full specialty products.

## Interpretation
- 50/50 pages inspected at source level for this range.
- They map to 10 shared primary function families; this is a classification, not 50 independently implemented products.
- The category names and `PRODUCED` status labels are not proof of finished deliverables, functional correctness, independent QC, customer acceptance, or sale readiness.
- READY_FOR_SALE certified from this range: **0/50**.
- Browser/device tests: **none recorded**.
- No production files changed; no merge, deploy, listing, publication, customer contact, or sale performed.

## Source evidence — Git blob SHAs
| Product | SHA |
|---|---|
| SP-0051 | aa795f18f9679a166e236c984b091d77ddbdbdde |
| SP-0052 | 8c0b749dd681127a2a9665f2539aedb8eb13993d |
| SP-0053 | 3c7961b24acbead03679fcd92ee2a2d082bc21ca |
| SP-0054 | b227b0b29f197dec0f74e84515b9d1d2966aa879 |
| SP-0055 | 808d4710818f14b22c6d39bc760ff7478f255d81 |
| SP-0056 | dcf20eb912334290047409d167bdccf6d8833586 |
| SP-0057 | 3af69850f64471e90cabeb1dc1629e344bbace99 |
| SP-0058 | 81610b6b7a9b6002429b0c250e1fd37f2c6e6443 |
| SP-0059 | 6a0ae22a25777936580e262a6513ac7712362412 |
| SP-0060 | 53144f97b47c0c6a2c77d35e2c72d7adbad9ac17 |
| SP-0061 | 8a2f8d55c2747d4de7cdd7eea7316115d753ecc3 |
| SP-0062 | 46fceef932af116885a583ae4375ce020c68c40a |
| SP-0063 | ceec7efff48d36f35a9d9308733c2ebb98277b74 |
| SP-0064 | 6ad9f2d12154ead13532437f943f4378216b3933 |
| SP-0065 | 336673ad926188dd05775d81ae35b485fc9d5d33 |
| SP-0066 | aead50428f034d1afc8e7b3d9e1e66fa2c68ffa3 |
| SP-0067 | 1621f9f88476eaf5cac113bb1964b11f2b1c6bf8 |
| SP-0068 | a04fc7cb67df8ed8d141a93d87339125a4808156 |
| SP-0069 | 3a3f83bedd012054698cf807172dd829db30fd60 |
| SP-0070 | 3101051608ccbc2c55262a59dcfc7e8eaf0c391a |
| SP-0071 | b5c7c7379d6a95b812e1f189ef15bffb04fc59cf |
| SP-0072 | db39bf7f1527c9a55d01ade02dd8dba60ee32672 |
| SP-0073 | 111a31b5122d3be07961d2943a0b59b6280aeb19 |
| SP-0074 | e611ac8e8b135abc553829868d86ee4a4cd57586 |
| SP-0075 | bac86e8db60436395076bbe184f378febcedcfc7 |
| SP-0076 | 82f2147455ded87b5b73f4e9055d7922964b7f9c |
| SP-0077 | ca8d20bcdc7e77118eea33c718b7904b2bb3b3b6 |
| SP-0078 | c3ab3ea04554478b25ab173e65386d4b4f9d2ab0 |
| SP-0079 | b7a84e97e8faf0ac9c06fb7c156a141f47bfd3d8 |
| SP-0080 | febd29c91260f4ecd077658caac67f9bd37bb6e9 |
| SP-0081 | cbd47e5847817d24983243ed688f0c385acd175b |
| SP-0082 | 061ea8106b9e5c6c3d0aa6b3663a6e877e2aba93 |
| SP-0083 | 0428dd7ffc9a3681944b4cd6c3248487938194e5 |
| SP-0084 | b8e6e60d9fbe2955b3f7431033d2fb3c78756ce6 |
| SP-0085 | 95d41b89f11d3fedab3fd6f4bd12fb1276df7ad2 |
| SP-0086 | d51c7f23a1e0c3ec2c8688a308f569e3db9bbaf9 |
| SP-0087 | 175b417f43c060914d052f037ef62e16d4238712 |
| SP-0088 | c079fa4bae9dc61f67758fb8661ed9c33b72d023 |
| SP-0089 | 5764cc35381138fc18a21f84a40dddd47f33bbdf |
| SP-0090 | 6fed05f847335b74ce2689912037b62bfab06547 |
| SP-0091 | 3bd1b5e4a266f2d89ff14dc511e34f81d688bafa |
| SP-0092 | f2baebef5d57c703cdb823678f2afeb3bcd460cd |
| SP-0093 | fa9706e55207241577a64d8c46063bd172cb2f4f |
| SP-0094 | 549d958f7a6d5e5fc7b02aa59f3a284da4aff3e3 |
| SP-0095 | 837092e995b55a1c4bfa7cefb3aa3bb7093d1550 |
| SP-0096 | 1567fdac0ad7ed6b9ea44c74d1e99e97e4aba4fb |
| SP-0097 | f53e2c4331d0c6115b4382023e2e83378cbe89d8 |
| SP-0098 | 4efdaf780f152b44717d884ea6ae20bb9a6c489f |
| SP-0099 | 2d29150c0cf7f4f3696f1bb5cfd1c62268249e66 |
| SP-0100 | 51c3a6def97229a98684b53e87d65fd950fefd13 |
