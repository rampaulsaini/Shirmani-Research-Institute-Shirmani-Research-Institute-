# SRI Product Source Audit — SP-0651 to SP-0700

Date: 2026-12-20
Scope: read-only source inspection of 50 production HTML assets on `main`.
Decision: **0/50 independently certified READY_FOR_SALE**. This is a source audit, not functional/browser acceptance.

## Scope and method

Inspected each exact path `products/production/sp-NNNN.html` for SP-0651–SP-0700 on `main`. Recorded Git blob SHA, declared engine, dispatch state, handler surface, and external runtime dependency. Checked for fetch/XHR/WebSocket use and unsafe eval/Function patterns in the returned source. No source files were changed and no production deployment, listing, dispatch, buyer contact, or payment action occurred.

This batch covers two catalogue cycles across all 25 declared product families (50 files). It extends the sequential source-inspection coverage from SP-0001–SP-0650 to SP-0001–SP-0700: 700/5,000 = **14% source-inspection coverage**, not product completion or readiness.

## Findings

- 50/50 source files were present and readable.
- 50/50 expose the same generic set of JavaScript handlers: `runCalc`, `runText`, `runSeo`, `runData`, `runVisual`, `runPlan`, `runResearch`, `runPackage`, `runQuantum`, and `newGame`. Presence of a handler declaration does not establish that each product is a complete specialist implementation.
- All 50 reference QRCode.js from `cdnjs.cloudflare.com`; QR rendering therefore depends on a third-party network-loaded script.
- No `fetch()`, XMLHttpRequest, or WebSocket use was detected in these files. No `eval()` or `new Function` was detected.
- All 50 expose inline event handlers; this is a maintainability/security-hardening concern and requires browser/CSP review, not by itself proof of exploitability.
- Every page declares a product passport, price/offer, QC code, gate number, and a dispatch state of `NO`. These are page metadata, not evidence of passed independent QC, delivery, or sale.
- The visible product interface is a thin input/output wrapper around the generic engine. Research, planning, visual, package, quantum-inspired, quiz and other families must not be represented as specialist AI/research/visual production services without domain-specific implementation and validation.
- No real-world usage, cross-browser/device acceptance, accessibility audit, customer acceptance, independent review, or commercial rights clearance was established by this static source inspection.

## Product IDs and source blob SHAs

| Product | Engine | Git blob SHA |
|---|---|---|
| SP-0651 | calculator | `885b096522f93cd0143a1ac18ee8a8ca7bc0c957` |
| SP-0652 | text | `699cd2ba4f1eb7a6c20a43c1e46462ebbb05dcbf` |
| SP-0653 | seo | `1df6d81029f527c205035b5a2667af5d49f8e47c` |
| SP-0654 | data | `fe754fe8ffc10d522a7d1acbcb90eb282f84eb57` |
| SP-0655 | draw | `3fc2920ef6857c69ffd4e1751641d3e51d7802a7` |
| SP-0656 | pixel | `fc0d98b6422fec8c78c8513eeb8b06ee600a5a0e` |
| SP-0657 | game | `66f4c60f04075d4c0d88eab712081a617f8c811c` |
| SP-0658 | quiz | `6524a7c129a306cab936d7201da7b15a319afb65` |
| SP-0659 | research | `c4cd66eb4f07c9b89ec5305df9e4b3135d460253` |
| SP-0660 | productivity | `537cc94f0acc74f562660e3a22924aa13a1e3828` |
| SP-0661 | media | `48adb4023a03024e53b7d2acad474c76cb18f6fe` |
| SP-0662 | commerce | `2f4f2ac6c0581c168289aaf1fa57f5485479189b` |
| SP-0663 | access | `859714cf7338b20cf7209b87c41155836e869edc` |
| SP-0664 | visual | `c56ef7eda66a45ee114687551c536cdde7a1789a` |
| SP-0665 | quality | `5e40a2749f1eba4a2d7325585d8cedcd3b75ef14` |
| SP-0666 | ai | `61d806930ea7a3ff07cab9aab41e2e81f525fdff` |
| SP-0667 | nlp | `0da7ce8cea325f5e103a1799a51bd25341a5f34c` |
| SP-0668 | quantum | `f9b8e2bc5e5a85ccc6e276f2f1ba58c49f4dad58` |
| SP-0669 | engineering | `d001342a330e629cdce698ae37f889b947f81b2e` |
| SP-0670 | knowledge | `bc8f7e65b090bc4a0772d4edd8ae55c74e56cb65` |
| SP-0671 | time | `2e1bf5f8583f04ce2628492c0fc3587068b9423c` |
| SP-0672 | files | `654caf0bb378f2438d0ed2a40959a7cd385eb716` |
| SP-0673 | marketing | `ad822427b9b7b6efd08b80a81b88e05f12e81d36` |
| SP-0674 | creator | `83d4ab62a14ab379a37f72a6a02d25ff81024a3e` |
| SP-0675 | nature | `25ee550a61e518056e27ef9a48f52c7d2393483b` |
| SP-0676 | calculator | `4917d7f7890a06a64a799e63e3c97bf13ad80c6d` |
| SP-0677 | text | `a20ccd4fedab7c04f4f9c022c2d8447539558981` |
| SP-0678 | seo | `6e66da0bba8d3f20500514f44b699644e117bbe2` |
| SP-0679 | data | `ddf485bf04675dc7d297f3d63fa6f7647b7a4424` |
| SP-0680 | draw | `0f54aa657a2fb249588254c18e350751e795e449` |
| SP-0681 | pixel | `1c2e3445c6700dad16fafed815bb3d99e092b5f1` |
| SP-0682 | game | `5ebeaefc6e4c28cbc15b9058bd65dcb63f1b8322` |
| SP-0683 | quiz | `11d02416696dfe2a5d7017e8530a4fb453c3da22` |
| SP-0684 | research | `ca1996e5c5f860f130be4067d550d2ae014b76ed` |
| SP-0685 | productivity | `4bc3e9dc931aa135ad6a5ef96400718d29b71f2f` |
| SP-0686 | media | `a5b331bc2db76e776b76a3f3dfe922f4dbf570ac` |
| SP-0687 | commerce | `3685abfdc413ec15e0ceccd99d665b77b13853e7` |
| SP-0688 | access | `c423a8ccb3c82af8438d257c58ccd656d96d6d6f` |
| SP-0689 | visual | `7ad47d6b7bfb8985e8018472504173bb94be2dfa` |
| SP-0690 | quality | `65e481eda0bfa1619b076a7288239d7b5b2ebf9b` |
| SP-0691 | ai | `54afb9cad49a87ef01491edc81f809c4de3fb683` |
| SP-0692 | nlp | `622c45827fd9f2e6ec597db09b0c77ee8aab7920` |
| SP-0693 | quantum | `9acf2ccdf6fb84fc2deb9f895c20c64fe83e584e` |
| SP-0694 | engineering | `1a6177364cf24d9453d6f46bf0c69dd43e57d965` |
| SP-0695 | knowledge | `472665072cb8e55a4a72b2093bf010f4d62c46fb` |
| SP-0696 | time | `8e41118bf3bc1bd81ae91b6523829216025a1961` |
| SP-0697 | files | `ce67678eabbf371c6294c6bf945fdc75d3549d1a` |
| SP-0698 | marketing | `63e5e9b39ed64d6212c810e026e6b590512d58ce` |
| SP-0699 | creator | `e1916e7ca7f7b80542e485d0f27cdfa487e07f61` |
| SP-0700 | nature | `92aacea91dd9777879b8983c7b3443069810a26f` |

## Release decision

- Source presence: PASS (50/50).
- Static generic-handler/dependency review: findings recorded.
- Independent functional/browser QA: NOT RUN.
- Rights/provenance and support/payment fulfilment: NOT ESTABLISHED.
- Dispatch: NO in the inspected source pages.
- **READY_FOR_SALE: 0/50.**

Do not treat catalogue metadata, QR/QC labels, page presence, or a generated output object as proof of complete saleable product. Keep this batch isolated from production and buyer matching until product-specific implementation and release gates are evidenced.
