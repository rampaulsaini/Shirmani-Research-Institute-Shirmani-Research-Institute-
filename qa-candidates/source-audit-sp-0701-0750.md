# SRI Product Source Audit — SP-0701 to SP-0750

Date: 2026-12-20
Scope: read-only static source inspection of 50 production HTML assets on `main`.
Decision: **0/50 independently certified READY_FOR_SALE**. No product was modified, published, dispatched, or offered to a buyer.

## Method and scope

Inspected each `products/production/sp-NNNN.html` for SP-0701–SP-0750. Recorded Git blob SHA, declared engine, file size, common handler declarations, QR-code CDN reference, and presence of network APIs or dynamic code execution patterns.

This is a source-level audit only. It is not a full runtime, browser, device, accessibility, security, or customer acceptance test. The batch extends sequential source inspection from SP-0001–SP-0700 to SP-0001–SP-0750: 750/5,000 = **15% source-inspection coverage**, not completion or sale readiness.

## Findings

- 50/50 production HTML source files were present and readable.
- 50/50 declare the same ten generic handlers: `runCalc`, `runText`, `runSeo`, `runData`, `runVisual`, `runPlan`, `runResearch`, `runPackage`, `runQuantum`, and `newGame`.
- The declared engine rotates through the 25 catalogue family labels, but the same shared handler surface is present regardless of the declared family. A family label or product-specific title does not demonstrate a specialist implementation.
- 50/50 reference QRCode.js hosted on `cdnjs.cloudflare.com`, creating an external runtime dependency for QR generation.
- No `fetch()`, XMLHttpRequest, or WebSocket usage was detected in the inspected sources.
- No `eval()` or `new Function` usage was detected.
- Sampled page content displays catalogue pricing, a QC code/gate label, and a Dispatch value of NO. Those labels are not proof of independent QC, successful dispatch, customer delivery, or settled revenue.
- The shared generic handlers include calculator, text, SEO excerpt, data/JSON, visual brief, plan, research, package, quantum-inspired selector, and simple game behaviors. Their presence does not establish complete family-specific capabilities such as AI, NLP, engineering, research, media production, or commerce workflows.
- No evidence in this static pass establishes independent functional QA, rights/provenance clearance, verified support, owner-approved commercial terms, or customer acceptance.

## Product IDs, engines, and source blob SHAs

| Product | Engine | Bytes | Git blob SHA |
|---|---|---:|---|
| SP-0701 | calculator | 7059 | `43f353a5da974cad3a45d3d8a92a0578a339e47c` |
| SP-0702 | text | 6941 | `6856c1d60c7168bd4517833bdd6dfa9d277d2d71` |
| SP-0703 | seo | 6881 | `9063f0eeeb0a941b86f79b77266e6b9c7d3fd2a9` |
| SP-0704 | data | 6817 | `fe7dd03d4c49e893f9f65de6fe5495bb8b7e8b4a` |
| SP-0705 | draw | 6952 | `99cca7253f3dc88d41967c88e591d098b593a4e3` |
| SP-0706 | pixel | 7002 | `62780b31b43bb6eadfa04566b3b9e7919b46121c` |
| SP-0707 | game | 6778 | `8a8ebe9b955cd575d47e556c49eb433c41462f74` |
| SP-0708 | quiz | 6811 | `040d75befb94d36014a91b82cdd7bc77c93796fe` |
| SP-0709 | research | 6918 | `e89e25a99eb5c6218c3a788cc8c9e56556453197` |
| SP-0710 | productivity | 6891 | `573a8269682a4c52c9b43539432c79c54dbba195` |
| SP-0711 | media | 6910 | `6a2d74869f7c1a8c4cfffa60aca07765cdb54d51` |
| SP-0712 | commerce | 6824 | `d77627ee5043adc48a555de168d55b6b92b6accd` |
| SP-0713 | access | 6870 | `06e3cb79f9f92264aeb1712e9c0edaa36dd0f31b` |
| SP-0714 | visual | 6867 | `e7c417aff007303017f1dadda947362f5d165c22` |
| SP-0715 | quality | 7082 | `b171b3446c6ec0c2465a8684ec53291ebb2d80d6` |
| SP-0716 | ai | 6896 | `e49886e733870bc82708905c2c506fcef37f6118` |
| SP-0717 | nlp | 6871 | `e022ad21f798fbb34163753ee66590ea99c28c0b` |
| SP-0718 | quantum | 6965 | `1fd53b568690663d4b72f91709d761d357a45540` |
| SP-0719 | engineering | 6973 | `fc9611846ffc9bba83999adf40b7ddfd2a649c18` |
| SP-0720 | knowledge | 6847 | `1be823b05570d8feda7cf8b6512b460de5c3841f` |
| SP-0721 | time | 6929 | `e8b4c8cb5c93a4bf92f72b7b4d7fe8721767cf2a` |
| SP-0722 | files | 6897 | `6d76cd9a33197b9f7f43bc2c0a53b2f9d5f59060` |
| SP-0723 | marketing | 6826 | `4767c5c4d1b3b4bda3c8f5b2dd197288627ada3e` |
| SP-0724 | creator | 6875 | `a1f653e11004edb535fdf831fac8be18793d393e` |
| SP-0725 | nature | 6903 | `61b5dc11939a0df3d91b01e4571b8c2c32275cc3` |
| SP-0726 | calculator | 7052 | `142239390f9eab9f67e381d87838499437ea80e2` |
| SP-0727 | text | 6913 | `eb217c90b936335ae0270b81bac8c94babc096d0` |
| SP-0728 | seo | 6874 | `a849aa965222679acfbcc0d28552083981cdb707` |
| SP-0729 | data | 6817 | `3da66dd9af4a5a46589417f67082a3e85994d6a0` |
| SP-0730 | draw | 6945 | `713a33e582793a93b21f851e10394c219506ac07` |
| SP-0731 | pixel | 7002 | `e0035db5ae3f7033f230ebdb86456b1a1dba0cd2` |
| SP-0732 | game | 6764 | `4ea3c6f415ef7f8b44fa939da8a38a2f33e8ddcd` |
| SP-0733 | quiz | 6818 | `f24a3ffb67b46b5475a76d15e48d4137d5be8ea6` |
| SP-0734 | research | 6904 | `f70b8a52f3fb2437edd27d2e8236e4d4a7f37ecf` |
| SP-0735 | productivity | 6877 | `4a38127076b94d82c9790a076dd9a0ec55a08ba2` |
| SP-0736 | media | 6910 | `0a620ee48595eeb8cfc7ee849ce4e205f5a65a24` |
| SP-0737 | commerce | 6838 | `4fb3983310ab8a7051edd052311461ad339f2fec` |
| SP-0738 | access | 6884 | `2f2761cf5a67159cfd39874900062dbdd69c41a1` |
| SP-0739 | visual | 6874 | `4992e0372aa2fc1596d91b33cce93f5869ab6c95` |
| SP-0740 | quality | 7040 | `cfbc1ade47558c80439036aadae2cb3c78d74ddf` |
| SP-0741 | ai | 6910 | `810bc955000626b77937ad3f4aa6c8b5a77c5b79` |
| SP-0742 | nlp | 6871 | `3258dd424d1ddd6c8de160f57889c26736153d54` |
| SP-0743 | quantum | 6972 | `373efb291b4a75cc13d3e0dd3ee19d7abc665997` |
| SP-0744 | engineering | 6973 | `92cdf5146236a1cd63f4e69ba199ed2c9ca90cd5` |
| SP-0745 | knowledge | 6847 | `351fb5b76d3c229665e980dadd082498d671dfd6` |
| SP-0746 | time | 6943 | `86433757f644e9a581a61467f3246d0bec0cd7ce` |
| SP-0747 | files | 6918 | `b0288f1c843aced6e6fbbc2a01143e20701e36a7` |
| SP-0748 | marketing | 6840 | `ce533393f99b09b5d7f8b78c7cadf376fb0dc02e` |
| SP-0749 | creator | 6882 | `7bc35a1d4ed84bde7ea5fa5081e3c176a920002d` |
| SP-0750 | nature | 6938 | `90c41238b879e46a6790aba89cacfc698229ba6d` |

## Release decision

- Source presence: PASS (50/50).
- Generic-handler and external dependency inspection: findings recorded.
- Network API / dynamic execution pattern scan: none detected in the inspected source.
- Independent product-specific functional/browser QA: NOT RUN.
- Rights/provenance, customer support, approved commercial terms and fulfilment: NOT ESTABLISHED.
- **READY_FOR_SALE: 0/50.**

Do not use catalogue price, QC labels, QR artwork, or a family name as proof of a complete saleable product. Keep the batch isolated from production and buyer matching until a product-specific implementation passes its own release gates.
