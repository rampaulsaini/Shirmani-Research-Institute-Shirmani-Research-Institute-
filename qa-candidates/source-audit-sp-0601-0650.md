# SP-0601–SP-0650 — Source-Level Audit

Date: 2026-12-20  
Branch: `qa/sp-0601-0650-source-audit`

## Findings

- Production HTML files fetched and inspected: **50/50**; missing/unreadable: **0**.
- Every file contains the same 10 shared handler definitions: `runCalc`, `runText`, `runSeo`, `runData`, `runVisual`, `runPlan`, `runResearch`, `runPackage`, `runQuantum`, `newGame`.
- All 50 reference QRCode.js from `cdnjs.cloudflare.com`, an external runtime dependency.
- All 50 show `DISPATCH:NO`.
- Independently certified `READY_FOR_SALE`: **0/50**.
- Browser/device acceptance tests: NOT RUN. This report is source inspection, not a runtime QA certificate.

The common handler names do not represent 50 independently engineered applications. Their known implementation pattern is generic browser-side arithmetic, text counting, title/description formatting, JSON parse with line-count fallback, fixed brief/plan/research/package templates, a classical selector rather than quantum hardware, and a rudimentary 3×3 X/O game. The visible UI-to-handler wiring, edge cases, accessibility, device behavior, rights, security, customer acceptance and delivery must be tested separately.

No production files changed. No PR was opened or merged, no deployment or listing/publication occurred, and no customer was contacted.

## File identities

| Product | Git blob SHA | Bytes |
|---|---|---:|
| SP-601 | `8c2e9ec83b69faadfe3b9257eae893a353951de0` | 7,045 |
| SP-602 | `b013c4287c473ec171d1140c551389392f589cad` | 6,913 |
| SP-603 | `d89d9305591e2b4001cfeb82f2402fa5aaa09f94` | 6,846 |
| SP-604 | `bf7dfa8969143016dd654ff1a6104f11c58f1aca` | 6,810 |
| SP-605 | `f2c178101da58ef147a15aed8b7b98f9a2d55f4d` | 6,917 |
| SP-606 | `0b98da02385e59115eb030fdf9716b01efa6b023` | 6,995 |
| SP-607 | `dca62eb351c5b89c633ca7aec25718c2be258ede` | 6,757 |
| SP-608 | `ebd97db9d2f7f0a0c01901fcd0c9c3197ca6dd95` | 6,825 |
| SP-609 | `a8acce792e4fe39b1c095023fc05c069daaef3e1` | 6,918 |
| SP-610 | `0cd0ae18e2f8ddfb89f373e0ab7abca7bce6f091` | 6,884 |
| SP-611 | `d7ef92fe3dc1e5bfc35b7edc0eb3b802cdbb5a64` | 6,924 |
| SP-612 | `04bda980338e2938892bbb538891befab3651eb7` | 6,817 |
| SP-613 | `841788103691d88c5c6c32a62373691601b9c8c4` | 6,870 |
| SP-614 | `e269bccba7532d2f3c0fe9f4a2e474191e94503c` | 6,860 |
| SP-615 | `e8601312ba1d994f42a2c5c6e56eaf006aef9824` | 7,068 |
| SP-616 | `051618dd1be9de2efd8b753ac2fba9e4dcb8a72b` | 6,896 |
| SP-617 | `854e08cc09dc024b8f3ac9787e9d4ef2483580cd` | 6,871 |
| SP-618 | `29997d4052fc50ba6e97fa6c4e8faf40c5830f27` | 6,972 |
| SP-619 | `4118d9254fa7714e016906cf30e517dacb26810f` | 6,973 |
| SP-620 | `733dea5903f50142f05e885b72b63ae9edaae61a` | 6,805 |
| SP-621 | `3c4781dca118e6640f4e49bdbc14757b9709e5f3` | 6,943 |
| SP-622 | `e38256eb961504454ff5a1ccf495aa975aa4ab95` | 6,925 |
| SP-623 | `f44ae39b783de7a51f498afac4f2097f338ff2a5` | 6,861 |
| SP-624 | `c3c040e6a7d1acd7764f6f5dec23a107dfd1c2bd` | 6,882 |
| SP-625 | `f79fea0ee23fbd90ce458d1bf118c33fdf7b7331` | 6,938 |
| SP-626 | `8efd58eb151b1348e887ce087f5df4a272d53de9` | 7,059 |
| SP-627 | `0510905035de9ac0afb5fa5436f494d41ad9b447` | 6,934 |
| SP-628 | `11f53418122c47214f73967488d797b6c146938b` | 6,860 |
| SP-629 | `892fd26e2937c141e8d0f377f8450a85f48e7b8c` | 6,817 |
| SP-630 | `fe3dfb36c1e6bf2dc732ef129656abb1ef15c679` | 6,952 |
| SP-631 | `a9e22dbe764899cbf56329c414cfbc731dfa88b3` | 6,988 |
| SP-632 | `ba11c99e7c01c5fe70dbea8eef8d5cf828745028` | 6,771 |
| SP-633 | `729383b35d3a1ef9b353b6b41c6334e4d75619ce` | 6,818 |
| SP-634 | `e01422d65af0fbb7be9dbf00fc5828599b798588` | 6,911 |
| SP-635 | `fb484707f61fd9b6d4e48fe0a8bf2b17254210ac` | 6,891 |
| SP-636 | `cd12e41f94818ac261739ae337708df823793970` | 6,910 |
| SP-637 | `9ec5276d8a16f4c7118fa1910c30ffcc01422436` | 6,838 |
| SP-638 | `beb62d5feae13194e065466dafaaa8334d48496d` | 6,877 |
| SP-639 | `280fb06d62f4fec62b88e73e84ff9622cbb41fe6` | 6,874 |
| SP-640 | `1326e9e6bb0dfeb30524dae47ddb3a09f5619f32` | 7,082 |
| SP-641 | `e2d96f9e24eadf2c059dc96a191b7035e74c1e55` | 6,896 |
| SP-642 | `ab4c7125c6a69800390185df53deeb7a0d9e4253` | 6,843 |
| SP-643 | `f1fa39fe62d0726c0f886663b13decdf271a4ea3` | 6,937 |
| SP-644 | `4100484647d5d3aaa040a2505ca229d49b9fea3d` | 6,966 |
| SP-645 | `8c2c0898c3fde69c864ca0a5e90076ec48a5c610` | 6,812 |
| SP-646 | `0ae39384cd24b9a83113351e13a78f8c16b54e28` | 6,936 |
| SP-647 | `08ddc546e2026a6ad250c5566f71c878b30b0c35` | 6,897 |
| SP-648 | `93111e285e5da6faa7f433c699d58707c792f7ab` | 6,854 |
| SP-649 | `00261d06b4f0c321464b6a7bae2eda6fdf377f1d` | 6,882 |
| SP-650 | `6aee5ea71be5dad69538f4ed52867359687f4efc` | 6,931 |

## Commercial interpretation

A source page existing is not proof of a complete product. The repeated generic handlers, external QR dependency and dispatch-disabled state mean this batch cannot be counted as 50 sale-ready products. Continue product-first qualification; only after a real SRI deliverable passes acceptance and rights checks should matching existing buyers be promoted from research signals to qualified prospects.
