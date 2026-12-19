# SRI Product Source Audit — SP-0151 to SP-0200

Date: 2026-12-19  
Status: source inspection only; no real-browser/device interaction tests performed.

## Scope and method
- Retrieved the production HTML source for each ID SP-0151 through SP-0200 from `products/production/`.
- Recorded the Git blob SHA for every fetched page.
- Inspected page title/category/engine metadata and the embedded JavaScript handler bundle.
- Compared the executable handler implementations across the range. This is a source-level review, not an independent usability, security, accessibility, performance, compatibility, or commercial acceptance test.

## Engine/category inventory
| Group | IDs | Count |
|---|---|---:|
| Counting & Math / calculator | 0151, 0176 | 2 |
| Text & Language / ML-NLP | 0152, 0167, 0177, 0192 | 4 |
| SEO & Web / Marketing | 0153, 0173, 0178, 0198 | 4 |
| Data Tools / Files & Formats | 0154, 0172, 0179, 0197 | 4 |
| Sketch & Drawing / Pixel Art / Visualization / Engineering / Nature & Earth | 0155, 0156, 0164, 0169, 0175, 0180, 0181, 0189, 0194, 0200 | 10 |
| Mini Games | 0157, 0182 | 2 |
| Education / Calendar & Time | 0158, 0171, 0183, 0196 | 4 |
| Research / Knowledge | 0159, 0170, 0184, 0195 | 4 |
| Productivity / Audio & Media / Commerce / Accessibility / Security & Quality / AI Prompt Tools / Creator Tools | 0160, 0161, 0162, 0163, 0165, 0166, 0174, 0185, 0186, 0187, 0188, 0190, 0191, 0199 | 14 |
| Quantum-Inspired | 0168, 0193 | 2 |
| **Total** | **0151–0200** | **50** |

These are catalogue engine/category groupings, not proof that each named specialty is implemented. The pages share the same generic handler bundle, so category labels must not be mistaken for separate complete products.

## Representative source findings
The following handler bodies were present in the inspected production page (and the same handler pattern appeared across the retrieved range):

- `runCalc()`: coerces input fields with unary `+`; performs basic arithmetic; division by zero returns the string `DIV0`; no explicit blank/non-numeric input validation or finite-result guard is visible in this handler.
- `runText()`: counts `t.length`, whitespace-separated tokens, and LF-separated lines. It does not provide grapheme-aware counts, locale-aware word segmentation, or sentence analysis.
- `runSeo()`: returns the entered title and only the first 160 characters of the description. It does not perform a site crawl, keyword research, technical SEO audit, or ranking check.
- `runData()`: attempts `JSON.parse`; on failure it reports non-empty line count under a generic data-inspection result. It is not a CSV/data-format converter and does not report structured parse diagnostics.
- `runVisual()`: returns the supplied brief and fixed stages (concept, layout, asset-list, export-spec); it does not render an actual image/design.
- `runPlan()`: echoes topic/notes with fixed stages; it does not create a live calendar or task schedule.
- `runResearch()`: echoes claim/source/evidence and marks verification as `DOWNSTREAM`; it does not independently verify the claim.
- `runPackage()`: echoes the brief and fixed production stages; it does not itself create a finished customer deliverable.
- `runQuantum()`: returns a selected gate with `hardware: 'NONE'`; no quantum hardware or quantum computation is performed.
- `newGame()` / `move()`: creates a 3×3 X/O board; a move places X and then places O in the first empty cell. The inspected handler does not implement win/draw detection or a complete turn/game-state engine.

## Sale-readiness and QA status
- READY_FOR_SALE certification from this 50-page range: **0/50**.
- Browser/device tests: **none recorded**. No test pass is claimed.
- The existing acceptance matrix for SP-0001, SP-0002 and SP-0004 remains a test plan, not test evidence.
- A page existing, a displayed price, a product passport, QR/SVG/MP4 reference, or a `PRODUCED` status is not evidence of a complete working specialty product, successful delivery, or a sale.
- No production file changed; no merge, deploy, public listing, publication, customer contact, or sale performed.

## Git blob SHA evidence
| Product | Blob SHA |
|---|---|
| SP-0151 | b5bedf47194e75795533e4fc4559525a00bc7d72 |
| SP-0152 | edf40d9cb89a9e4da29b26697fdad7fe61434716 |
| SP-0153 | 1ff9793f7660df8d1722b20c1ffb678314ea6e9d |
| SP-0154 | 807cc47ad92c6907fc594b266844e6704ac42ada |
| SP-0155 | 65387ee552bdfb44889c3f730decf15905a2f993 |
| SP-0156 | 712c0c750c270e619ebab1eb69bc92be386e5462 |
| SP-0157 | aa7292b3afe69117a22472c942608e0642410c3a |
| SP-0158 | 1b126f8ad5aeb0ad5dd39ed495b62eb401f257a1 |
| SP-0159 | 39316a8ce24bc8f29b764eb219e5524a838b8a30 |
| SP-0160 | 975a65d20b7d916342b5891f185b5880f088c93f |
| SP-0161 | a3361f51274c882697f66e0a68263303fd2d260f |
| SP-0162 | 003dd33930c6d7e085bef816a1371cde85ac9263 |
| SP-0163 | c6cf6c1ef25d0fefee8f2fe528dd272e3a98bfa3 |
| SP-0164 | dacfc7d2b8f69a847dd28122cf05ccd56ddf7fad |
| SP-0165 | 31adf6e48e0e486a67770a02c7a526389ae70f2b |
| SP-0166 | 7aa6f36e0c80c8db7d4525bc65a4afa5fdc4ca0a |
| SP-0167 | 0899654d7766c7614ed05e3c581dd03176a86c76 |
| SP-0168 | a37cdd6ecad4780fd41bda09f06ccde6a185d36d |
| SP-0169 | 6965d61c72076daf61a99a9166fc5dc32dfb0fbb |
| SP-0170 | bae4d2227e41507fc14e600cdd4b11e671e951c1 |
| SP-0171 | 0980694357a2abea02625917f20c6abf658fe1c6 |
| SP-0172 | 8f7081231ea51e39b272a9f2fa94c70db49f4766 |
| SP-0173 | def657733f429a3656db2a5eeb03ccaf47ad2496 |
| SP-0174 | 3c6dfa32ef9803b06abe63fc330f74dc22b76761 |
| SP-0175 | 6ee7572987d1b62563dac79f69e7e463b17ff58c |
| SP-0176 | 73b4d739d1aabbb0743d1b1cbc03a43e11ceb52d |
| SP-0177 | 0feb26eaff991def3280d453f162c5e79681ff36 |
| SP-0178 | 8e837da23b095722efa69c40fad12745e7a9a344 |
| SP-0179 | 2b84d21caf69b8bb1d9d006fdef0f97819cdfae1 |
| SP-0180 | b212dab5ff152d01da6359b5c12923dbddba0015 |
| SP-0181 | 901f783bc068d50306406cb0828e2ee2c2542545 |
| SP-0182 | 0dfc37e49832fba4dffa9e92410b382aea0d5a44 |
| SP-0183 | bfcb52cf91a189c3c39a8a82ae4e7482bb0df5d3 |
| SP-0184 | 672e2b3bea135505c437777541f777ea69fb4e9c |
| SP-0185 | 96a59401e24cdeb11e3f5e4af9ba621f96f968e4 |
| SP-0186 | f76b677edefc35016c3e5caaf80e476ad25097d5 |
| SP-0187 | a26983a8c4f703c35a2f4ebe183fc4e867065166 |
| SP-0188 | 7dd9b3d73ec60c3cb6f700b4e5a910cf182869e3 |
| SP-0189 | b0c5d815e8c2da89d5928c62ebbea9ed108f521b |
| SP-0190 | c1ca0311ac2770684a6e7c3a5aeb187a6c241132 |
| SP-0191 | 6f3e20a154832f44265644f3a95c081a5c4e41bd |
| SP-0192 | aa87db02757d2eeea55e6dcd4964e20d0eb1c610 |
| SP-0193 | 6b76a81021856c91190e7da5a715c2dc553a50b5 |
| SP-0194 | 603710e9a4c84ebab122af022f216bdad4e37e89 |
| SP-0195 | 7e30fedbc2443a692d9247479cdd3269636bbef1 |
| SP-0196 | 14987761fd84fabcdd154d3b2ad8971a1312d562 |
| SP-0197 | 94ecfca520b53fe86a14229b181019dfd5e864c1 |
| SP-0198 | ac96561c123f8d04085ac7e00fbdb9f6c0868e72 |
| SP-0199 | 8dbb3fe47bd7d5ce722e68087924617e5a32ba46 |
| SP-0200 | e75c37c789200e20a9753393897f968f06955d90 |
