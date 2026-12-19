# SRI source audit — SP-0251 to SP-0300

**Audit type:** source-level inspection of the 50 production HTML pages on `main`; title/category/engine, visible working-module controls, and the primary handler mapping were inspected. This is not browser/device QA, independent functional verification, commercial/legal review, or a customer-delivery test.

## Result

- Pages inspected: **50/50**.
- Distinct specialised, complete products independently certified READY_FOR_SALE from this batch: **0/50**.
- Browser/device tests passed: **0 recorded** (not run; do not interpret as failed test cases).
- Dispatch field in the pages: **NO**.
- No production files changed; this audit report is isolated on branch `qa/sp-0251-0300-source-audit`. No merge, deployment, listing, publication, outreach, or sale occurred.

## Family and primary-control findings

This batch contains two instances of each of 25 catalogue families. The product title, family label, base/offer price, visual SVG, QR/QC passport, and “CATALOG READY” label are metadata/presentation; they do not demonstrate a complete specialised deliverable. Each inspected page's active control maps to one of a small set of generic handlers:

| Product IDs | Family / visible action | Source-level capability actually evidenced | Gap preventing READY_FOR_SALE |
|---|---|---|---|
| 0251, 0276 | Counting & Math — calculator | Basic +, −, ×, ÷, remainder | Unary numeric coercion; no blank/non-numeric validation or finite-result guard; division by zero yields a text sentinel and remainder by zero can yield NaN. |
| 0252, 0277 | Text & Language / ML-NLP — text analysis | UTF-16 length, whitespace-token count, LF line count | Not language-aware NLP; no grapheme, locale word, sentence, or meaning analysis. |
| 0253, 0278 | SEO & Web / Marketing — SEO package | Returns entered title and first 160 description characters | No site crawl, keyword research, technical SEO audit, ranking evidence, or validation. |
| 0254, 0279 | Data Tools — inspect data | JSON.parse for valid JSON | Invalid JSON falls into generic line-count/data-inspection output; not a general file/CSV converter or robust validator. |
| 0255, 0280 | Sketch & Drawing — visual specification | Echoes brief and fixed concept/layout/asset/export stages | Does not create or export an actual drawing. |
| 0256, 0281 | Painting & Pixel Art — visual specification | Same generic visual-spec handler | Does not create pixel art or an exportable image. |
| 0257, 0282 | Mini Games — new game | Simple 3×3 X/O board; move places X then first available O | No complete turn logic, win/draw detection, or terminal-state validation was evidenced. |
| 0258, 0283 | Education — build plan | Echoes topic/notes with fixed planning stages | Active action is a plan generator, not a working quiz/learning assessment. |
| 0259, 0284 | Research — research/QC record | Echoes claim, source, and evidence fields | Explicitly marks verification as DOWNSTREAM; does not independently verify claims or sources. |
| 0260, 0285 | Productivity — build plan | Echoes topic/notes with fixed stages | No task persistence, calendar integration, execution, or live scheduling. |
| 0261, 0286 | Audio & Media — production package | Echoes brief with fixed produce/package/QC/gate/dispatch stages | No audio/video creation, editing, rendering, or downloadable media deliverable. |
| 0262, 0287 | Commerce — production package | Generic brief-to-stage output | No commerce workflow, inventory, checkout, order, or payment integration. |
| 0263, 0288 | Accessibility — build plan | Generic topic/notes planning output | No accessibility audit, assistive-technology test, or WCAG conformance evidence. |
| 0264, 0289 | Visualization — visual specification | Generic visual brief and fixed stages | No rendered chart/visualisation or export output. |
| 0265, 0290 | Security & Quality — research/QC record | Echoes claim/source/evidence; verification downstream | No security scan, test suite, defect analysis, or quality certification. |
| 0266, 0291 | AI Prompt Tools — production package | Generic brief-to-stage output | No model/API invocation, prompt evaluation, or AI-generated deliverable. |
| 0267, 0292 | ML/NLP Tools — text analysis | Same basic text counts as text engine | No machine-learning inference, model, embeddings, or language understanding. |
| 0268, 0293 | Quantum-Inspired — classical simulation | Selectable gate label with hardware NONE | No quantum hardware execution; the output is not evidence of a quantum simulation engine. |
| 0269, 0294 | Engineering — calculator | Same basic arithmetic handler | Not an engineering calculator: no units, formula library, tolerances, or domain validation. |
| 0270, 0295 | Knowledge — text analysis | Same basic text counts as text engine | No knowledge base, retrieval, indexing, or semantic analysis. |
| 0271, 0296 | Calendar & Time — build plan | Generic topic/notes plan | No calendar, timezone-aware event, reminder, or scheduling functionality. |
| 0272, 0297 | Files & Formats — inspect data | JSON.parse-only data handler | No actual file import/export or broad format conversion evidenced. |
| 0273, 0298 | Marketing — SEO package | Title plus truncated description output | No audience research, campaign creation, distribution, analytics, or conversion evidence. |
| 0274, 0299 | Creator Tools — production package | Generic brief-to-stage output | No finished creator asset or exportable deliverable. |
| 0275, 0300 | Nature & Earth — production package | Generic brief-to-stage output | No environmental dataset, measurement, analysis, or validated ecological output. |

## Source blob SHAs

The SHA below is the Git blob SHA returned by GitHub for each inspected production HTML file on `main`.

| ID | Blob SHA |
|---|---|
| SP-0251 | c113d08bf855f3e25d123579970a743f14fb0197 |
| SP-0252 | 886932fd6bfd35eef7c24c7e11fc8fb16eb975e0 |
| SP-0253 | e95f29c7df75bbde36de391fe59172a296ddb689 |
| SP-0254 | 9da9039d75fd74e7756ef86cb75e5044b2476d02 |
| SP-0255 | f4d66750ad18945bd69801aa7950f42e08a48b2d |
| SP-0256 | 7d2829229ca4b0a897f150b4ad82d83bbf612205 |
| SP-0257 | 14324618384fd0cfe4574d15f20d23b504ef5c82 |
| SP-0258 | fb6ea5f3a7a1bfb740c184f2ac3647d7bb880d5b |
| SP-0259 | e1b043abd6cfdbde49d61c13a12e031c19736d02 |
| SP-0260 | 45925b06cd4dbda7fd832d8b19d9459642c3e231 |
| SP-0261 | 0e4d08d4880a71737287a56805abbd4785c388fe |
| SP-0262 | 8a1b3ca2df53b41d3819b6bf4089877bd221fabe |
| SP-0263 | 8fdcedf4c4b431573bc976d660067baf08a9595f |
| SP-0264 | 32520668f6b17429b4e8bdd0e5808efa9f099dc6 |
| SP-0265 | 328b9b3233182eaf959b61ca3c2aa36ca8d785cf |
| SP-0266 | ffcaea8476a357f1d97af85b3cd30b922892a198 |
| SP-0267 | cfc07eeaac1801bba81a225cafd0bbeecadca0b8 |
| SP-0268 | f23166a26fe124f9758e96797e9524cdcc461fcf |
| SP-0269 | ed936f0a9c9a5456d21c3d099b9734a48d4a87f0 |
| SP-0270 | 641dcdd2613e7fcfa6ea14e6083051d2e0c7250d |
| SP-0271 | 48f2289d2ed0f7362b09ecb5b00b585ecddbac24 |
| SP-0272 | 0e4f5c44533c9704f7ea1423446cf236142a0777 |
| SP-0273 | bb471e12cef5515c680b23975fe70fe913f3798a |
| SP-0274 | e9b142ca88ded26a52409bbeabfea37f19d7229e |
| SP-0275 | 65d8e0f32cf92e700f0ee86780d1d8f785cea04b |
| SP-0276 | 0e6d02030cdb05d823163a9de34d2d8a516b2907 |
| SP-0277 | a7b7838a5d15c2bc86da5eebdeeb11bdb3f4e6e2 |
| SP-0278 | f2904f2666e9eb948a2fe41547f694818872d66d |
| SP-0279 | 53ef50e374721dcfe5ec4989efc0455c817ddc70 |
| SP-0280 | 5a0dc293446c5c21ccbdeee76d432e581009284 |
| SP-0280 | 5a0dc293446c5c21ccbdeee76d432e581009284 |
| SP-0281 | 0cbb29d712896da9377b8e3fe4a2532cc5b79045 |
| SP-0282 | 79b3c9114e4a8bfa5cd5f5fb5cbd9055283a8ea7 |
| SP-0283 | e56e18c6ce2c7a94b61ad0747f1e0fa0929d2e15 |
| SP-0284 | 25f11d18459d0cb2edef3770da735cd9473ecad4 |
| SP-0285 | 89a3073aaa840a95744d714ddd609976ce8908be |
| SP-0286 | 3c0ddc4655e1c9c5e49bcec54305b32f26d99917 |
| SP-0287 | d7df23bfdc1cd53fcff235beda3feb72e6ea7847 |
| SP-0288 | 5eb9c1ba4e22b9d1c7d0a0cfaf604032cad40d8a |
| SP-0289 | 479695cbb349d8f08791754bbc72f8730de7449e |
| SP-0290 | 6bb4edd7dc2c9db50354fbf24142ea340f0d7620 |
| SP-0291 | 920f4075645d65218932db35206518c75596b979 |
| SP-0292 | 01b74bfd4792360fd0b6dffdcd9df8391b3d5b1b |
| SP-0293 | 883eca8bc96874bc35facd29d6abac65d0445b18 |
| SP-0294 | e430d3165ac51f91a0b98128f7423ed5a63cc9cf |
| SP-0295 | d93f49fbd525d295464e57b063551fee80c41d1e |
| SP-0296 | 9e12b582e5c291147b7de6b38955cc95d71f6031 |
| SP-0297 | 060b8aafffe17cbc334b6e551f2c09b9aa4ce66d |
| SP-0298 | 0b16be6deba035cccc6e83ba5dd73562212fde0e |
| SP-0299 | b318adde8b4fc781c05db746129bb6ab36607d99 |
| SP-0300 | f776ef5e58dc030e7c7f7324f6a87b07332daf8d |

## Next gate

Do not target buyers or represent these pages as sale-ready yet. First, select one genuinely narrow use case, build the actual deliverable beyond the generic handler, then run reproducible browser/device tests, verify all linked assets and customer instructions, and complete an independent review. Only after a product passes those gates should the buyer-research engine match it to public evidence of existing users/purchasers of comparable solutions.
