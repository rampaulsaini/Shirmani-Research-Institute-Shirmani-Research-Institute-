# SRI Product Source Audit — SP-0801 to SP-0850

Date: 2026-12-20  
Scope: read-only static inspection of 50 production HTML files on `main`.  
Decision: **0/50 independently certified READY_FOR_SALE**. No production assets changed; no deployment, publication, dispatch, or buyer contact.

## Findings

- 50/50 files exist and are readable.
- 50/50 contain the same ten generic handlers: `runCalc`, `runText`, `runSeo`, `runData`, `runVisual`, `runPlan`, `runResearch`, `runPackage`, `runQuantum`, `newGame`.
- All 50 load QRCode.js from `cdnjs.cloudflare.com`.
- No `fetch()`, XMLHttpRequest, WebSocket, `eval()`, or `new Function` detected.
- Declared engine labels cycle through catalogue categories, but the common handler set does not demonstrate distinct specialist implementations.
- Sample SP-0801 has a two-input arithmetic UI with +, −, ×, ÷ and remainder options. Its page explicitly says dispatch remains NO until downstream QC/dispatch gate. Price, QC code, gate number and guarantee are metadata, not evidence of independent QA or completed fulfilment.
- Other generic handlers produce simple text counts, SEO title/description excerpt, JSON inspection, visual brief, plan/research/package templates and a quantum-inspired selector. These do not prove connected AI, independent web research, rendered visual assets, or specialist-grade tools.
- Static source inspection is not browser/device acceptance, accessibility testing, security certification, rights/provenance clearance, customer acceptance, or proof of revenue.

## Coverage

Source inspection through SP-0850: 850/5,000 = **17%**. This is source-inspection coverage only—not product completion or sale readiness.

## File inventory (Git blob SHAs)

| Product | Declared engine | Bytes | Git blob SHA |
|---|---|---:|---|
| SP-0801 | calculator | 7045 | `990738c59feb7c9b55fea25b6cbf4b90b3817edc` |
| SP-0802 | text | 6913 | `b4ecfa87a49912d72874cfccf07636f7133afcb1` |
| SP-0803 | seo | 6846 | `7b53b902e6c84e876f2b3ca0f2028c0737559424` |
| SP-0804 | data | 6810 | `144614d50e37aeb3b22a19ff9075ba0a8bebf8c1` |
| SP-0805 | draw | 6917 | `4a90a090e52e8c66b6d679d0a7e92b3cc86db602` |
| SP-0806 | pixel | 6995 | `6499e5478aac02a83f4707d8a531b74ae3b19a5b` |
| SP-0807 | game | 6757 | `b5ff8f38b5979318dfec0246f862200e5b4213e8` |
| SP-0808 | quiz | 6825 | `681b6f495418e44f227976569214958cb04d7cad` |
| SP-0809 | research | 6918 | `67772ad172c8f9bd835787be525a46f780674cd8` |
| SP-0810 | productivity | 6884 | `e76e96989e17bed3ecd03fa1332f6da76f9651c3` |
| SP-0811 | media | 6924 | `777c5cc0d7c5d253f6787bbc3a95c4ed8cab2039` |
| SP-0812 | commerce | 6817 | `f9e60e433781d764ae7fd6a3706bb7f7059c843a` |
| SP-0813 | access | 6870 | `566e6eeaa42940dc4c4b63845ae5377aa92ee696` |
| SP-0814 | visual | 6860 | `705f7d69791f45009026c5db2fa6241a84214b43` |
| SP-0815 | quality | 7068 | `366bf9ff7a6169fbcb94b80eb90c325931b7e805` |
| SP-0816 | ai | 6896 | `98d779fa9825a6cc83fed96217c742e118e3b197` |
| SP-0817 | nlp | 6871 | `f02ae64e617a7ec54c978e139e27bdb45c71ae6a` |
| SP-0818 | quantum | 6972 | `196de8e881f2a6346682d1ce374606ed2d4c55d3` |
| SP-0819 | engineering | 6973 | `aca2883d3d68afe5f1acf4b81924bfcd69b35cd1` |
| SP-0820 | knowledge | 6805 | `818b647cc895c864018610f4930bbf65cf7bb72e` |
| SP-0821 | time | 6943 | `6dc172360502b04a016b4c10bd86df19df9466ae` |
| SP-0822 | files | 6925 | `6e5e20ef232886ba1be5e58a2bdeb217a71becca` |
| SP-0823 | marketing | 6861 | `6138d55f92856ab28b0fcfbda24190d3adf2333b` |
| SP-0824 | creator | 6882 | `70ee4bb2db4bfa3e81992756ed0a1a90695dfb39` |
| SP-0825 | nature | 6938 | `667c89da5d91313625101ad371d493b33ca41920` |
| SP-0826 | calculator | 7059 | `1541ac66182b1b26edbc16dba5806093dcf19e32` |
| SP-0827 | text | 6934 | `1c6c5adf68ebba08b58167461f547c129e6f3b35` |
| SP-0828 | seo | 6860 | `c26efa434572ff72b6d7927fa7b696cf53d5860e` |
| SP-0829 | data | 6817 | `6883d3437d5fd387494a88520dd66f0805888bc2` |
| SP-0830 | draw | 6952 | `152324b938fea6374e71a441a551f42a0ead472b` |
| SP-0831 | pixel | 6988 | `cc299c44d22433a3895926f4a06841d1b3c742d8` |
| SP-0832 | game | 6771 | `cd3ddbf4adf62705208b5a2fdad4b6f3636a0d2c` |
| SP-0833 | quiz | 6818 | `30f9f3e00423e54463fa4c6a7238b9b5c6381827` |
| SP-0834 | research | 6911 | `695e716ad3f26aec6161816e501e2d9c51340ff3` |
| SP-0835 | productivity | 6891 | `d255af0f3f7e547916bdbfb45ea1ba91aea51f1f` |
| SP-0836 | media | 6910 | `8bbd66df99690845f51bad69a69255d08ca62ba2` |
| SP-0837 | commerce | 6838 | `d3bc65d2fdfcc4fc28d7bbaa391e5c8fe011a0b4` |
| SP-0838 | access | 6877 | `ec9719ef4b978e0f3905301de2880924b8148f31` |
| SP-0839 | visual | 6874 | `f4b26c2a5284c81f1ff31fef51c57beaf35f952c` |
| SP-0840 | quality | 7082 | `a87e81c695aba2f494c6077fe39de98bef62ee33` |
| SP-0841 | ai | 6896 | `51b5897175efc611e8b0d90a63ea3cf8f2d974a8` |
| SP-0842 | nlp | 6843 | `c389c8a67e2732c10e8cdfe257720d08f3c45b93` |
| SP-0843 | quantum | 6937 | `c37036d172d293faa431f175460eb9a6f93874bb` |
| SP-0844 | engineering | 6966 | `618205a52620d4bd1702f45bf076467742d73dff` |
| SP-0845 | knowledge | 6812 | `136af8343517d78d3cf49e2677af10fda46df181` |
| SP-0846 | time | 6936 | `d425649b6a69c3d0ed3f5dae560a34fda3487232` |
| SP-0847 | files | 6897 | `7773555318f59b8d079ea1f8224bf9e9fd5d1972` |
| SP-0848 | marketing | 6854 | `aceb9a534d25f7979b79d6e14aaeba1cd02b35cf` |
| SP-0849 | creator | 6882 | `ce49685ee2b2c465d0e001b06f7fa43eeb12e113` |
| SP-0850 | nature | 6931 | `d7f204fb0dcf04b07dcc0b1b4c58e9744251312a` |

## Gate result

- Source presence: PASS 50/50.
- Shared handler and CDN dependency findings: recorded.
- Network API / dynamic-code scan: no matches in this batch.
- Product-specific independent functional/browser QA: NOT RUN.
- Rights, support, owner-approved commercial terms, payment and fulfilment: NOT ESTABLISHED.
- **READY_FOR_SALE: 0/50.**

Keep this batch isolated. Do not match it to existing buyers until a product-specific implementation passes functional, rights, commercial and fulfilment release gates.
