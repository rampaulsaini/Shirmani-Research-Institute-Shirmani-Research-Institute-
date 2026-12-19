# SRI Product Source Audit — SP-0101 to SP-0150
Date: 2026-12-19
Status: source inspection only; no real-browser interaction tests performed.

## Classification by primary active control
| Function family | IDs | Count |
|---|---|---:|
| Calculator | 0101, 0119, 0126, 0144 | 4 |
| Text/NLP counter | 0102, 0117, 0120, 0127, 0142, 0145 | 6 |
| SEO package | 0103, 0123, 0128, 0148 | 4 |
| JSON/data inspection | 0104, 0122, 0129, 0147 | 4 |
| Visual specification | 0105, 0106, 0114, 0130, 0131, 0139 | 6 |
| Mini game | 0107, 0132 | 2 |
| Plan generator | 0108, 0110, 0113, 0121, 0133, 0135, 0138, 0146 | 8 |
| Research/QC record | 0109, 0115, 0134, 0140 | 4 |
| Production-package template | 0111, 0112, 0116, 0124, 0125, 0136, 0137, 0141, 0149, 0150 | 10 |
| Quantum-inspired classical label | 0118, 0143 | 2 |
| **Total** | **0101–0150** | **50** |

## Interpretation
- The 50 pages map to the same 10 shared function families as the preceding inspected ranges.
- This classification is based on primary buttons and invoked JavaScript function names; it does not certify the page's full UI or behavior.
- In this family template, names such as Audio & Media, Commerce, Accessibility, Nature & Earth, AI Prompt Tools, Calendar & Time and Files & Formats are category labels, not evidence that a complete specialized tool is implemented.
- Representative implementation patterns already inspected in SP-0052, SP-0054, SP-0059, SP-0061 and SP-0068 apply to the same shared function families, but each product's own complete functionality has not been independently tested.
- READY_FOR_SALE certification from this range: **0/50**.
- Browser/device tests: **none recorded**.
- No production file changed; no merge, deploy, listing, publication, customer contact or sale performed.

## Source evidence — Git blob SHAs
| Product | SHA |
|---|---|
| SP-0101 | d8fecdd110ba57741e246b5fdb197bd5c80cecda |
| SP-0102 | 308a49d14ad9e91c3ac1338c2ed85ab542846d01 |
| SP-0103 | 3484008678b1acc9c529d253ec59602435fc6c85 |
| SP-0104 | bcd6d8d13be9beb8be4e373bb1a1b328df5a36f7 |
| SP-0105 | 98afca2803858c7d53713fc4142478cbf67cff0f |
| SP-0106 | 9f0a1b1d700b75d25a12c4a645d551d8f45d7078 |
| SP-0107 | a826b25f39ea9038579f8bd8ce6cac42a0996142 |
| SP-0108 | 81b95ebe8f5f91d035d3e3e7a407b4a286e94100 |
| SP-0109 | 2bf428e995b4463b04cd67aefb734de22aca25df |
| SP-0110 | 636519250b1b5edfd77d21f65463f12597a494bd |
| SP-0111 | 882f9485d8a5ebfab3f64fc48e2fa0863c57b628 |
| SP-0112 | 9dea8e5a0f4cbec877107860897631ae0be6bf56 |
| SP-0113 | aca0f09df9ca7cb88e2e9e1def48ac8217b7ee5f |
| SP-0114 | c34d3386bfdad1a47b35ca58290f955dd742e24e |
| SP-0115 | 1612ec8a9e50d824726cbcf2034c090ad004f0d3 |
| SP-0116 | 85ecc43945393c0795283d1026ffd2535981674c |
| SP-0117 | e3504305093c056ce98ab3e4cd72b7a694089ec1 |
| SP-0118 | ffe69c5be51bfea9ac2c46fc0e2083a91325d357 |
| SP-0119 | 1030fea8eeb19e93ca9d0098dd39d3b8337ef01f |
| SP-0120 | 36a2d25e2c74b102f8353e7f7e09b85b15b79c1e |
| SP-0121 | cd4ddabe602847cd9cfbb81eae2d7c77d8a4058a |
| SP-0122 | 70cb919b2a779001269ef5d3b1f3e216e2363100 |
| SP-0123 | 98712d4d98e6352e3aca7edfb974dbec9ffbaa0e |
| SP-0124 | 1580957d6e03f1bf1870daf4e18c9d4eeb902dec |
| SP-0125 | 1170e8d6f227a6765dbfb84cf0278321e007d236 |
| SP-0126 | b223c7a4d59461e7995edaff353899fe6c13cf1f |
| SP-0127 | 2a34348e84610f06f326cee5483893f56f37897d |
| SP-0128 | 8edc4ea69632aff7c0d657662ecf31ad0db10254 |
| SP-0129 | d33bc5e3ffe2fd57aa9abe61cca9a1b245e4f25a |
| SP-0130 | 3c4b902e002edb6eda38f7fd4dd5eff0b50f2a9f |
| SP-0131 | a0f83a7cfb95649e2aceffcfaa9bc6544e9f2135 |
| SP-0132 | d49ad800670e61683f9ff56288de1796108b87e8 |
| SP-0133 | e84bcd6dc30af95cf17d0920eb4652f437cce72b |
| SP-0134 | f264d9652b4d2cb4c25b810e7941c399606a0365 |
| SP-0135 | 469552186b065634cadac56faed524762895bbfe |
| SP-0136 | 72a91257e8d807a42ce540d9ae23cd6b35fd1ed2 |
| SP-0137 | d2052389e316c95321fc5337251b5785399f5ecf |
| SP-0138 | 5cbc09a3d8267f061f7716aee2d2a8b84230df60 |
| SP-0139 | 062416cba4eaf7cafcc04a6ac8969609aa5e6358 |
| SP-0140 | 3c5b1c70ee4b2155c80e86875dd06b8aa28a80a0 |
| SP-0141 | 361165bfe7dee3c676655a4ce7fe400c4393a8b9 |
| SP-0142 | 03795538b246ba3fb84a0f03269c4fb345d47032 |
| SP-0143 | cc7c69756455604483e6e42abd5fdaf2ae0d153e |
| SP-0144 | 821ed4e64da84dfeb54e63e26d9bb5ddade27ea5 |
| SP-0145 | 4f55ec2cf290176a1a5493478f4d88cca570c375 |
| SP-0146 | f24608982e1b6f361935442a0347af531cba3364 |
| SP-0147 | e008ebdd7a8ccf0030d2290736749fa8adaf267f |
| SP-0148 | ffb3b3346aa5b1b3c2ac2abdbd571eba728c6972 |
| SP-0149 | 7ac6d6d53646a780929bfd3ccfcd89af293b917e |
| SP-0150 | 964f0f22919c18a0f4cc8fd0b07e24631e3189c5 |
