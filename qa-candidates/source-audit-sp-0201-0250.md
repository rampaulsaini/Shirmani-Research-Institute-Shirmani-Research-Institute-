# SRI Product Source Audit — SP-0201 to SP-0250

Date: 2026-12-19  
Status: source inspection only; no real-browser/device interaction tests performed.

## Scope and method
- Retrieved all 50 production HTML files SP-0201 through SP-0250 from `products/production/`.
- Recorded the Git blob SHA for each retrieved page.
- Inspected page title/category/engine metadata and the JavaScript handler implementations.
- Checked the common handler implementation on SP-0201. It contains the same generic handler pattern previously identified in earlier audited batches. This is source-level inspection, not independent functional, security, accessibility, compatibility, performance, or commercial acceptance testing.

## Catalogue family inventory
This 50-page range contains two pages in each of the 25 repeating catalogue families:

| Family | Product IDs | Count |
|---|---|---:|
| Counting & Math / calculator | 0201, 0226 | 2 |
| Text & Language / text | 0202, 0227 | 2 |
| SEO & Web / SEO | 0203, 0228 | 2 |
| Data Tools / data | 0204, 0229 | 2 |
| Sketch & Drawing / draw | 0205, 0230 | 2 |
| Painting & Pixel Art / pixel | 0206, 0231 | 2 |
| Mini Games / game | 0207, 0232 | 2 |
| Education / quiz | 0208, 0233 | 2 |
| Research / research | 0209, 0234 | 2 |
| Productivity / productivity | 0210, 0235 | 2 |
| Audio & Media / media | 0211, 0236 | 2 |
| Commerce / commerce | 0212, 0237 | 2 |
| Accessibility / access | 0213, 0238 | 2 |
| Visualization / visual | 0214, 0239 | 2 |
| Security & Quality / quality | 0215, 0240 | 2 |
| AI Prompt Tools / ai | 0216, 0241 | 2 |
| ML/NLP Tools / nlp | 0217, 0242 | 2 |
| Quantum-Inspired / quantum | 0218, 0243 | 2 |
| Engineering / engineering | 0219, 0244 | 2 |
| Knowledge / knowledge | 0220, 0245 | 2 |
| Calendar & Time / time | 0221, 0246 | 2 |
| Files & Formats / files | 0222, 0247 | 2 |
| Marketing / marketing | 0223, 0248 | 2 |
| Creator Tools / creator | 0224, 0249 | 2 |
| Nature & Earth / nature | 0225, 0250 | 2 |
| **Total** | **0201–0250** | **50** |

The metadata/category labels describe catalogue groupings. They do not prove that each specialized product is independently implemented.

## Representative handler findings
The inspected SP-0201 handler bundle contains the following behavior; this same shared pattern has been found across the preceding audited ranges:

- `runCalc()`: coerces input values with unary `+`; supports basic arithmetic; division by zero returns `DIV0`; no explicit blank/non-numeric input validation or finite-result guard is visible.
- `runText()`: counts JavaScript string length, whitespace-separated tokens, and LF-separated lines. It is not grapheme-aware and does not perform locale-aware word or sentence analysis.
- `runSeo()`: outputs the entered title and first 160 characters of description. It does not crawl a site, research keywords, run a technical SEO audit, or verify search rankings.
- `runData()`: attempts `JSON.parse`; invalid input is represented by a generic data-inspection result with non-empty line count. It is not a CSV converter or general file/data-format processor.
- `runVisual()`: outputs the user's brief and fixed concept/layout/asset-list/export-spec stages. It does not render a finished image or design.
- `runPlan()`: echoes topic and notes with fixed stages. It does not create a live schedule, calendar, or task workflow.
- `runResearch()`: echoes claim/source/evidence and sets verification to `DOWNSTREAM`; it does not independently verify the claim.
- `runPackage()`: echoes the brief with fixed production stages. It does not itself generate a finished customer deliverable.
- `runQuantum()`: labels the result as a quantum-inspired classical simulation and sets hardware to `NONE`; it does not run quantum hardware or computation.
- `newGame()` / `move()`: creates a 3×3 X/O board; a user move places X and then places O in the first empty cell. The inspected handler does not implement win/draw detection or a complete game-state engine.

## Sale-readiness and QA status
- READY_FOR_SALE certification from this 50-page range: **0/50**.
- Browser/device tests: **none recorded**. No browser test pass is claimed.
- The previously created acceptance matrix for SP-0001, SP-0002 and SP-0004 remains a test plan, not completed test evidence.
- A page, displayed price, passport, QR/SVG/MP4 reference, or `PRODUCED` status does not establish a complete working product, successful delivery, customer acceptance, or a sale.
- No production files were changed. No merge, deployment, public listing, publication, customer contact, or sale was performed.

## Git blob SHA evidence
| Product | Blob SHA |
|---|---|
| SP-0201 | 57dbbe9b5471001a5c6ffbd03a1adb0485eed2ba |
| SP-0202 | 70caf5aca16fc026c084c21c81d0664758a42802 |
| SP-0203 | e8ae2b543e9dc60a6ab731341ffb9c7b936fb36e |
| SP-0204 | dfd3d32b0b6f7adf944b2330dd85baa576e8840a |
| SP-0205 | cbdbc264dc815f9d48b71a5fccdb019dc33a3148 |
| SP-0206 | e4a0900178fe4c7717640291faec0fabb4082944 |
| SP-0207 | 982c0f8b367b02f12b9b8c262cbd3fae96e2c823 |
| SP-0208 | 1db358092c408cb24c38c255b8a2fecafdafee0c |
| SP-0209 | ecb0afbb07b983b230b37210ac5a0873dcc6368a |
| SP-0210 | 5c925f9a263326011369801a750e99da8f60a0cd |
| SP-0211 | 6a740730c754ad9d7f6acb525b85495a6acc3ae1 |
| SP-0212 | fce56ef81eb9a9e5628759c8daea7f9e00648d3c |
| SP-0213 | 27bc5fb2ebde002b05e2da72eb44fb0f68270816 |
| SP-0214 | 85cd40886bd04317255bf812ac36da8da2b3ae57 |
| SP-0215 | 29acc37ec88a141c63ea4d6687eeabf90bfa0e09 |
| SP-0216 | e3677107c03f4b108565114fe554bddb44a06a9c |
| SP-0217 | f9dff5ac02c162a402d0de4760da1b48a137dd3c |
| SP-0218 | cb7599f57f0fd1eb782fc7ac556d47eec27efd82 |
| SP-0219 | b62b52ab96a4c1948ffdb3a7f922fb1fa3da8c08 |
| SP-0220 | 2d3841d895c736dd995d3f66e20a0a0b1d82824c |
| SP-0221 | faf4b68aae4168b871780d7e85d78ebe37ee81e5 |
| SP-0222 | 80e8eb32e4cb76ccec5101fe6aad6b076ddfd18b |
| SP-0223 | ad67fa798ceb7e614bc5064b4680be3d12832c78 |
| SP-0224 | 3ec2fbfbc605cc20b0e0dd048a270613124c0d12 |
| SP-0225 | 0993f3aafce9a737609cc6849eeb01aed182c48a |
| SP-0226 | 9c471e05cc836c14a0b6ba306a7b79c2f7331d01 |
| SP-0227 | 2008362a3f4fc1f4dbeaa03dcfe6443cd74dbb70 |
| SP-0228 | 02687a63db40e4f013c10eb2c4cb1b52287bd680 |
| SP-0229 | 8427b3d353341755cb72328d9b38ab99c0600679 |
| SP-0230 | cc5a39141b9195e01eaf63908ce98cc7aec08030 |
| SP-0231 | a042f20bf304b8412ff9883192dd027c7415a529 |
| SP-0232 | 89ccce84c4f0922b6a0dd98ef8ab56957fdea33e |
| SP-0233 | e20afda3303e27f999c166678f5b90f59e450f14 |
| SP-0234 | 12fcc1e084ae529bfd3c76a68b326bc233802374 |
| SP-0235 | a715242ac606a2f9d29430fe167147a131277b30 |
| SP-0236 | e271038eafea63c1234ad857a86ccbe832ac8e4e |
| SP-0237 | 270513d8bcd5241aa8924054f97e843a9e39ddb0 |
| SP-0238 | 3e0a1469ba8e901026160689cd9b479c999b98c5 |
| SP-0239 | 5ae21e679aa49a8c5b53f62fe93dff31bf4243b5 |
| SP-0240 | 6cc19d0c77e449412a752511cc6186cfe8525b85 |
| SP-0241 | f1c014d56330b86f874049f5e8274889f02c04d3 |
| SP-0242 | 6781aed49a7d5774753c15293ffe29591567ba4d |
| SP-0243 | bc814f98f5138b867500f4809065ab0a5728873c |
| SP-0244 | 7542e5f139ba564823d92942b50396514e809951 |
| SP-0245 | c055f285f97843ecff8553fbb302ea7dbd062d02 |
| SP-0246 | 3bd615ad97fa483daa89a2ac17f2cc91ef9498d8 |
| SP-0247 | 60211b9b31c87882920331d928a5f16c0600f57f |
| SP-0248 | eaa4e6c3c03701c532100a52c600c930506ecb5f |
| SP-0249 | b3020ef7b4388c2a0e0c3840ebd235c8189521db |
| SP-0250 | 06cbf109b5a34273eac039ed869003409dc12bab |
