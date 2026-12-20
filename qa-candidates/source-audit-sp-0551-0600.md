# SP-0551–SP-0600 — Source-Level Audit

Date: 2026-12-20
Branch: `qa/sp-0551-0600-source-audit`
Scope: all 50 production HTML files fetched and source-inspected. This is source inspection only, not browser/device runtime QA or independent commercial certification.

## Results

- Production files inspected: **50/50**.
- Missing/unreadable files: **0**.
- Each of the 50 files contains the same 10 shared handler definitions: `runCalc`, `runText`, `runSeo`, `runData`, `runVisual`, `runPlan`, `runResearch`, `runPackage`, `runQuantum`, `newGame`.
- Each of the 50 pages references QRCode.js from `cdnjs.cloudflare.com`; QR generation depends on an external network/library.
- Each of the 50 inspected pages has dispatch marked `NO`.
- Independently verified READY_FOR_SALE: **0/50**.
- Browser/device tests: NOT RUN.
- No production source files changed; no listing, publication, customer contact, merge, or deployment.

The common handlers implement generic browser-side operations, not 50 distinct specialist applications. Broadly: basic arithmetic; character/word/line counts; title/description formatting; JSON parsing with line-count fallback; visual brief stages; plan/research/package echo templates; a non-hardware quantum-inspired selector; and a rudimentary 3×3 X/O board. A handler's presence in a page does not prove that the product's visible controls invoke it correctly or that it fulfils the catalogue promise.

## Per-file source identity

| ID | Blob SHA | Bytes |
|---|---|---:|
| SP-0551 | `ffb0a12fbae04024e70a75495c5a09cc4a8af07b` | 7,045 |
| SP-0552 | `342072a126eb04410ac017ff8e8e5afc153902e7` | 6,927 |
| SP-0553 | `701f012c8bf0e32af879ca35bb8501d3e66cd023` | 6,867 |
| SP-0554 | `e65a467ecb8766a0a0c91f22c1073971eeda637e` | 6,810 |
| SP-0555 | `5c25bcfdd12616b1b8db160f926063c4aeed66f2` | 6,952 |
| SP-0556 | `d408d6a6d25a4d4fd3bca80e01272c4b8ecba76a` | 6,988 |
| SP-0557 | `d80e26708d79bb46cab7d7fbdc06405ce4ad5078` | 6,785 |
| SP-0558 | `5e9ec3928cf27b2bb6bdf9ca64f0b3c8bcb67191` | 6,825 |
| SP-0559 | `19e029b0c8c63d1ac2fc17b62cdaa7422d359f73` | 6,918 |
| SP-0560 | `3a26d7dbbc56f3de50588045830f3f651955a30d` | 6,891 |
| SP-0561 | `3e9024fbe538982907e51ddb79d70f31865b91fd` | 6,910 |
| SP-0562 | `1b29afc0c0510ec3a72758ac83f5ca711628fe21` | 6,810 |
| SP-0563 | `99acb425a7680ab505b87acfb33c21ea43259262` | 6,849 |
| SP-0564 | `2cf85f4c9619ca27e72a6dfab4436c328342b6da` | 6,867 |
| SP-0565 | `f1c56f38ab941006311490847b47c65e2e4cbb6a` | 7,047 |
| SP-0566 | `85ff1adb837baf599f9be2effde1c6f74a8c8493` | 6,903 |
| SP-0567 | `cf85d56afdf2ef38691c1a3a87eafc8362410b90` | 6,843 |
| SP-0568 | `752901a96d746362b96ae262046a8b2a6a5f288e` | 6,965 |
| SP-0569 | `3d42eb43fdd19451cd17b48828acb5f0616f69f2` | 6,973 |
| SP-0570 | `4a42283c3fc590f3c314f284a6aa1066c2d77cff` | 6,840 |
| SP-0571 | `bd28836fef8ff48135e47c78d7323e86b02fcc32` | 6,943 |
| SP-0572 | `760a00efd3597ed7f5746747d489044aa10c0f1c` | 6,904 |
| SP-0573 | `d980bf2693e2f9f0a91be69d85c77fad269ba5c6` | 6,847 |
| SP-0574 | `dbce52859a67e3600850633ea9f3132d7d83b3c3` | 6,868 |
| SP-0575 | `e9904aedffd8b0d0e113f8a1c2ffe1efdc34918e` | 6,924 |
| SP-0576 | `84cb66cd179a4ce177df5f274045d959312d72a3` | 7,045 |
| SP-0577 | `bc034f6bf24e6685068ca91343d3702d1d324613` | 6,941 |
| SP-0578 | `7ff79f698daac2f9451a1d823efe3a0a2b14374b` | 6,881 |
| SP-0579 | `8c427cfce4adbeaeee07d4815011db024b34e53f` | 6,817 |
| SP-0580 | `1dbbd3e6d32b4b877395aaa61db06829ee4e2704` | 6,910 |
| SP-0581 | `bf712808f0d590f2219503e8277e34c45a39be57` | 7,002 |
| SP-0582 | `16c4f96c89a8781c28f172b9856bd2a247c24484` | 6,785 |
| SP-0583 | `fb54c3a417dd1a637961da04bf43b12c661165a6` | 6,832 |
| SP-0584 | `adc1b5e34d031565635d849de223ed459157b085` | 6,918 |
| SP-0585 | `a1b314263abb29647dbd731d0fcf0f9545128f21` | 6,891 |
| SP-0586 | `f492de517f01bb2ba5b8bf30eaf9d70c211ff632` | 6,924 |
| SP-0587 | `b9d9dc16c3a1b5683834868b4b23535bdd4e54ed` | 6,831 |
| SP-0588 | `789eead7d47abc70e7884d4bef4a95fb8050d345` | 6,863 |
| SP-0589 | `4cf25ba79fad57e8bb4f87ee5df34f37dd3e7af1` | 6,874 |
| SP-0590 | `060596c37f5f44b53c2cbf9321dc71c0da528090` | 7,082 |
| SP-0591 | `e7ebf946b550e4fd6cc567f3739caebc9905af66` | 6,896 |
| SP-0592 | `4fd5b2e6be4056896d979afb8356bf7c5f15044c` | 6,857 |
| SP-0593 | `8c82dfbd09849c90c58973c764b6e24a3f642204` | 6,958 |
| SP-0594 | `8f66ba6bfd1b3b933b40214eafc8a5878e13090e` | 6,966 |
| SP-0595 | `52afb8cfaee09219ea7ecfe4b8c5ffc297ead9f2` | 6,847 |
| SP-0596 | `96612681a466143e1640730236b94e9dea682b0c` | 6,929 |
| SP-0597 | `741f1d50635ec70d86803462ba04b4c096dbcd3e` | 6,925 |
| SP-0598 | `8dbc28e4699ce5d38d5ddcbd576a84593ee51fdb` | 6,854 |
| SP-0599 | `8cad1bea88fe2ba96a9f34a24e8793c3387f2258` | 6,882 |
| SP-0600 | `1d968dee462f6d53edf656ed9fe8533d49278ca5` | 6,938 |

## Next action

After source auditing this batch, choose one real customer outcome and perform isolated browser acceptance, output/edge-case tests, rights/dependency/privacy/security review, packaging and delivery checks. Only then search for buyers already purchasing the same category. Do not treat catalogue labels or public tender signals as SRI product qualification.
