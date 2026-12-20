# SP-0501–SP-0550 — Initial Sampled Source Review

Date: 2026-12-20
Branch: `qa/sp-0501-0550-sampled-review`
Scope: catalogue metadata plus 11 sampled production HTML files. This is an initial sampled review, NOT a complete 50-file audit and NOT browser/runtime QA.

## Catalogue evidence

- File: `generated/1000-digital-products.json`
- Observed Git blob SHA: `324858f21683f72fbf6426241c18032175a2dbe4`
- Declared catalogue count: 5,000; 25 families.
- SP-0501–SP-0550 are two repetitions of the 25-family sequence. The names vary, but the engine family repeats every 25 records.
- Every inspected catalogue entry in this range declares `READY_FOR_QC`, `CATALOG_READY`, and `dispatch_no: NO`. These are generator/catalogue states, not proof of customer-ready functionality.

## Sampled production files

| Product | Engine | Production file blob SHA | Bytes |
|---|---|---|---:|
| SP-0501 | calculator | `e3c135592499a441d62b4b61521ab1e682aad521` | 6,938 |
| SP-0502 | text | `04ecc7984642d2cadfb64e19c3afa3168387f079` | 6,941 |
| SP-0503 | seo | `aaafd54b87e69a77f286af6e208577737f78fc3d` | 6,881 |
| SP-0504 | data | `6b3d33bd520e105dd930f1d8d90318b368a207fa` | 6,817 |
| SP-0505 | draw | `69bc2d5b0bc704533c736c88dc3d6add80d7a3fa` | 6,952 |
| SP-0506 | pixel | `b69ae197d4fd973b3317e4fadafe4bd09fff602f` | 7,002 |
| SP-0507 | game | `1edd5de2cd3e92e6cb5686cbddb4f26931b8603c` | 6,778 |
| SP-0508 | quiz | `91b70467881b8b691e0d6c1788c95a3d130bacae` | 6,811 |
| SP-0509 | research | `aebc0d4a5b56cea408800ad5dc1551cc3c1be20e` | 6,918 |
| SP-0510 | productivity | `6601a768af7e7e9cce3ea0bfb19588b02f8dcb70` | 6,891 |
| SP-0525 | nature | `b84aa5db4fabfca1819cb07075256d978bb6905e` | 6,903 |
| SP-0550 | nature | `5de9eb30ea897b7ae4569b85a6a56a7011363f64` | 6,938 |

Correction: 12 files were sampled (SP-0501–0510, SP-0525, SP-0550).

## Findings from sampled source

1. All 12 fetched files contain the same shared JavaScript handler set: `runCalc`, `runText`, `runSeo`, `runData`, `runVisual`, `runPlan`, `runResearch`, `runPackage`, `runQuantum`, and `newGame`. This indicates the catalogue identities are not 12 distinct specialized implementations. The exact visible interface and data binding vary by page; this review did not execute them in a browser.
2. All 12 sampled pages load QRCode.js from the external cdnjs host. QR generation therefore has an external network/library dependency; offline behavior and availability were not tested.
3. SP-0501 visibly exposes a basic calculator interface. Its source uses unary numeric coercion and basic arithmetic; division by zero returns a sentinel string and modulo-by-zero can yield a non-finite result. This is not yet robustly validated.
4. The repeated handler definitions include text counts, title/description formatting, JSON parsing with line-count fallback, visual brief stages, plan/research/package echo outputs, a classical quantum-inspired selector with no quantum hardware, and a rudimentary X/O board. Their presence in source is not evidence that every product exposes or correctly delivers these capabilities.
5. All sampled pages show Dispatch NO. The sample does not establish delivery readiness, customer acceptance, rights clearance, independent QA, or a working order/payment flow.

## Decision

- Sampled items: 12/50; remaining unsampled in this range: 38.
- Independently verified READY_FOR_SALE in this sample: 0.
- Browser/device execution: NOT RUN.
- Output, accessibility, security, privacy, rights/dependency, and customer-fulfilment acceptance: NOT COMPLETED.
- Buyer matching: do not match this range to existing buyers until at least one concrete offer passes capability, rights, packaging, delivery, and payment-route gates.
- No production files changed; no PR opened, merged, deployed, listed, published, or sent to a customer.

## Next bounded step

Complete the remaining 38 source-file inspections in SP-0501–SP-0550, then run isolated browser tests on the smallest number of distinct engine implementations. Prioritize a product with a demonstrable customer outcome rather than treating 50 catalogue labels as 50 unique products.
