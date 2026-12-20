# SRI Product Source Audit — SP-0751 to SP-0800

Date: 2026-12-20
Scope: read-only static source inspection of 50 production HTML assets on `main`.
Decision: **0/50 independently certified READY_FOR_SALE**. No product source was modified, deployed, listed, dispatched, or offered to a buyer.

## Method and coverage

Inspected the exact `products/production/sp-NNNN.html` source for SP-0751–SP-0800. Recorded Git blob SHA, declared engine, file size, shared JavaScript handler declarations, QRCode.js dependency, and source patterns for fetch/XHR/WebSocket and eval/new Function.

Sequential source inspection now covers SP-0001–SP-0800: 800/5,000 = **16% source-inspection coverage**. This is not product completion, functional acceptance, or sale readiness.

## Findings

- 50/50 production HTML files were present and readable.
- 50/50 expose the same generic handlers: `runCalc`, `runText`, `runSeo`, `runData`, `runVisual`, `runPlan`, `runResearch`, `runPackage`, `runQuantum`, and `newGame`.
- Declared engines rotate through the 25 catalogue family labels, but the handler surface remains the same across this batch. The label does not prove a distinct specialist implementation.
- 50/50 reference QRCode.js from `cdnjs.cloudflare.com`, so QR generation relies on an external script.
- No `fetch()`, XMLHttpRequest, or WebSocket use was detected in the inspected source files.
- No `eval()` or `new Function` use was detected.
- A direct review of SP-0751 confirms the visible working module is a basic two-input arithmetic calculator, while other generic handlers output text counts, SEO title/description excerpt, JSON inspection, a visual brief/specification, a productivity plan, a research QC record, and other structured/template outputs. These are not evidence of connected AI, external research, image rendering, or specialist service execution.
- SP-0751 explicitly displays `Dispatch remains NO` until downstream QC/dispatch gate. This sample's QC code, gate number, catalogue price, and guarantee are page metadata, not independent verification or evidence of actual delivery.
- Static inspection does not establish browser/device acceptance, accessibility, independent review, rights/provenance clearance, approved commercial terms, customer support readiness, customer acceptance, or settled revenue.

## Product IDs, declared engines, file sizes and Git blob SHAs

| Product | Engine | Bytes | Git blob SHA |
|---|---|---:|---|
| SP-0751 | calculator | 7045 | `9e525345d92ffa0f921fa6d8de6f0e0af1be64b8` |
| SP-0752 | text | 6927 | `47edb08d2f60d178d2fd7ea862373282ba91600b` |
| SP-0753 | seo | 6867 | `6432fa674505737688aaf4cfddbf1a9aa344cf72` |
| SP-0754 | data | 6810 | `19bb38af3dc6b330a45ec1899fa1d5dae2cbec43` |
| SP-0755 | draw | 6952 | `71e70061a84a0494c32e8303bffe252248ab2fc4` |
| SP-0756 | pixel | 6988 | `e94461088cbdd5bd54886d20e8cf0970dc8c0096` |
| SP-0757 | game | 6785 | `9be08d63cd5c51a22721faea7b84709dcd2e40b2` |
| SP-0758 | quiz | 6825 | `4594dbda49b1df0177c7ec73551c111de3aa84ba` |
| SP-0759 | research | 6918 | `eb65f9edacb8622fc02bd32b939f475a6ade7fe2` |
| SP-0760 | productivity | 6891 | `a0a2e030b82aa96690ab0956ea9d9b015f702883` |
| SP-0761 | media | 6910 | `0ceb6e116bfd66cad2e08195fabf26d05a19f222` |
| SP-0762 | commerce | 6810 | `6bbc06bcc518744ea79949ed888ac72712133b0f` |
| SP-0763 | access | 6849 | `cd33236d84f192cc66e451b58ec86485fe13940f` |
| SP-0764 | visual | 6867 | `ba503f4ab0dd62f5c77c4b8fd9cf4241d3874103` |
| SP-0765 | quality | 7047 | `71b9fd71730d9fc54c8b4ceb319dbba7476d47c0` |
| SP-0766 | ai | 6903 | `b1f82caf8fc1b055170f072774d00c2cd599bdf3` |
| SP-0767 | nlp | 6843 | `cf6da50ad079204513707442bc1298cef223faa7` |
| SP-0768 | quantum | 6965 | `27d2a6e5758f311333196f7c380c80bf8fe93db9` |
| SP-0769 | engineering | 6973 | `2067ac7c0c1c2c161970c3fab7bba2a9feddacdc` |
| SP-0770 | knowledge | 6840 | `7f9dece9c825af70e722ea6209ff9e9b97442a71` |
| SP-0771 | time | 6943 | `8217053bc7c1ac5b69d9c3d0b24ad4b6043f8e18` |
| SP-0772 | files | 6904 | `15647a99c9f854acc4ddce65dc74f565602cb22f` |
| SP-0773 | marketing | 6847 | `0d6859f83565542066a2652499c1746061137533` |
| SP-0774 | creator | 6868 | `e75f3d611472573360f42ee39d4670649cbea8cf` |
| SP-0775 | nature | 6924 | `760340f0bb3674be3d275dbda75fbb773d756149` |
| SP-0776 | calculator | 7045 | `6fb867cc87d82f3d26eecc591ed4098faceadef7` |
| SP-0777 | text | 6941 | `b676ed4af88943da3647f63f50ade346efbb32e6` |
| SP-0778 | seo | 6881 | `115766a4fbc339c9c766f667a888bbff05df7d68` |
| SP-0779 | data | 6817 | `c8d0858fece7d9c0d55ee485789a3653cedfedb6` |
| SP-0780 | draw | 6910 | `55e75b60a4243d083ce32c925bfd974a6a38315e` |
| SP-0781 | pixel | 7002 | `4f39f3e15924ab4a7c60c24880fb92b34b3acfa7` |
| SP-0782 | game | 6785 | `3f0e30d07a09ac9fdfe68da6bdfa080b9a574a87` |
| SP-0783 | quiz | 6832 | `e03b535498e9f36cf60a344f509045b8a9e09930` |
| SP-0784 | research | 6918 | `2d138f3d70233b36783753044175d6a9a434d0ab` |
| SP-0785 | productivity | 6891 | `eb3fd9d4b6e743df1370562bb65cf7e7a3d4eddb` |
| SP-0786 | media | 6924 | `c1c2791dc9d2c49106fa406d1bf097bb6cedcad2` |
| SP-0787 | commerce | 6831 | `a4d659de83d251ccc710ad94ae012a440489e6b2` |
| SP-0788 | access | 6863 | `da0770074785a9f1ae953c133039d3e1a79d3604` |
| SP-0789 | visual | 6874 | `81c07a4b9e57cf4329636f7e88ad5a9b86c75c7e` |
| SP-0790 | quality | 7082 | `ff8464b1772fa2a7888e7f68a58a215285d0255f` |
| SP-0791 | ai | 6896 | `18ae8122453af2ecba68d5e1b47a174e9f4747e1` |
| SP-0792 | nlp | 6857 | `f6cafaab1374b4ad0bed1e62611948088dd1ebf6` |
| SP-0793 | quantum | 6958 | `3e8a740f12dbe5371b86d8c40ae95fafee0e7e90` |
| SP-0794 | engineering | 6966 | `0518c4bf873f2564c5233a9d12b713d40217b031` |
| SP-0795 | knowledge | 6847 | `16240ceff27ae5fd69dc6abc462a60d59323bf5d` |
| SP-0796 | time | 6929 | `1681c56c3288aef63b7eceb25833a2db165eb858` |
| SP-0797 | files | 6925 | `9325336660656da6935e5ff5c3f0d64b540e9688` |
| SP-0798 | marketing | 6854 | `469ffb4033da5985679a61b9777f3a1317b8a0d0` |
| SP-0799 | creator | 6882 | `54abbbbacccf209cd93717288fbedc32cc0d8917` |
| SP-0800 | nature | 6938 | `f3dfd71577fd97e6b9c9e60a588a03290953128f` |

## Release decision

- Source presence: PASS (50/50).
- Generic-handler and external dependency findings: recorded.
- Network API / dynamic-code pattern scan: none detected in inspected sources.
- Product-specific independent functional/browser QA: NOT RUN.
- Rights/provenance, customer support, owner-approved price/order/payment and fulfilment: NOT ESTABLISHED.
- **READY_FOR_SALE: 0/50.**

Catalogue names, price labels, QC codes, QR artwork, and generated output records must not be treated as proof of a complete saleable product. Keep this batch isolated from production and buyer matching until a product-specific implementation passes the required release gates.
