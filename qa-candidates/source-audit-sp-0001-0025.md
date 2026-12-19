# SP-0001–SP-0025 Catalogue and Asset Source Audit

Date: 2026-12-19
Branch: qa/sp-0001-0025-catalogue-audit
Scope: read-only GitHub source inspection. No browser/device runtime testing, no deployment, no customer contact, no sale or dispatch.

## Executive result

- 25/25 production HTML files exist on `main`.
- 5/5 corresponding visual SVG files checked for SP-0001–SP-0005 exist.
- 5/5 generator-declared module paths checked for the engines represented in SP-0001–SP-0005 and SP-0006–SP-0025 returned GitHub 404:
  - `products/modules/calculator.html`
  - `products/modules/text.html`
  - `products/modules/seo.html`
  - `products/modules/data.html`
  - `products/modules/draw.html`
- Important qualification: production HTML files contain their own inline working-panel controls and refer to named JavaScript handlers. Therefore, the missing module files establish a catalogue/generator path inconsistency, not proof that the pages cannot execute.
- The pages display catalogue prices, QC passport labels, guarantee text and `Dispatch: NO`. Those labels do not prove QA, customer acceptance, or a sale.
- No product in this sample is certified READY_FOR_SALE. Browser/device tests, rights/dependency review, operational delivery, support terms and acceptance evidence remain outstanding.

## Catalogue/generator inconsistency

The generator `factory/real_product_factory.py` constructs `module=f"products/modules/{engine}.html"` and `asset=f"products/production/{pid.lower()}.html"`. The generated catalogue therefore records a module path separately from the concrete production page. The module paths tested above do not exist on the `main` branch, while the concrete HTML paths do exist.

Catalogue source:
- `generated/1000-digital-products.json` SHA `68a3e643f6aee701b9bd4025dfaea60acf75feda`
- `factory/real_product_factory.py` SHA `3a3971e7310d70a0fadd2b1a0a64530806fa4896`

## First 25 production HTML files

All listed files were fetched successfully from `main`. SHA values are Git blob SHAs from the fetch response.

| Product | Production HTML blob SHA | Source-level work panel |
|---|---|---|
| SP-0001 | `9f8c1ec8734efe63384f9e28e699033c8c1b1f1a` | Calculator inputs and Run calculator |
| SP-0002 | `76f4d38a67d90c432560a61fbc9a36c6bb09c5b2` | Text input and Analyze NLP |
| SP-0003 | `fa16d9f9b899111df0f84997af42dc5a4eb59699` | Title/description and Build SEO package |
| SP-0004 | `b563de427f56a4cf9ece949db61007c634f2ed1c` | JSON/CSV text input and Inspect data |
| SP-0005 | `1189c7fa47984c1225f4e89d8d097ebab53d9697` | Visual brief and Build visual specification |
| SP-0006 | `9f50972c549d362ba617be4b6524b3d746735595` | Visual brief and Build visual specification |
| SP-0007 | `ac24d5adf9197e25c48f68b61b663f4812b26d64` | New game and board |
| SP-0008 | `1780ac3ff3a78e39a4f6919b96d29258de61a05e` | Topic/notes and Build plan |
| SP-0009 | `80d7686692fb2805f35fa1aa1bdf25baa29aa063` | Claim/source/evidence and Build research/QC record |
| SP-0010 | `a3fe306e644b4b63f976ab0bde0e821af6744af0` | Topic/notes and Build plan |
| SP-0011 | `086bb70d1bc97fe71f67829fc00e9009661bbaf3` | Production brief and Build production package |
| SP-0012 | `f0398d18efb6a1e6f6703eff7cd8fd851dd6243a` | Production brief and Build production package |
| SP-0013 | `f201569b48fd85146c2e03d76cdb14b0b7a714a5` | Topic/notes and Build plan |
| SP-0014 | `a8793a8d9a7e5c280d75a2a4eb7795f6f3e34d10` | Visual brief and Build visual specification |
| SP-0015 | `980e4fffd491c48876431beee615838feba5294f` | Claim/source/evidence and Build research/QC record |
| SP-0016 | `6a61d257984323774a865499b7cc70ae93f4015a` | Production brief and Build production package |
| SP-0017 | `2d89f78f04c96249dbde2c58502a014ced9c73d5` | Text input and Analyze NLP |
| SP-0018 | `0b56ccc97375d3cba5b6068def649d9ff85247ad` | Gate selector and classical quantum-inspired simulation |
| SP-0019 | `6b6ed332380abe340fc1acd7558ef99ea77661c5` | Calculator inputs and Run calculator |
| SP-0020 | `027d602b3dcfbe387ed761c0ba238c2e0c0a8429` | Text input and Analyze NLP |
| SP-0021 | `6764b571fbee7bcb2e3ab4e71eac009e4a1fda3` | Topic/notes and Build plan |
| SP-0022 | `5f9f2fa2f3a027f9ee03784f6ec3df33b5ea2051` | JSON/CSV text input and Inspect data |
| SP-0023 | `7290754db45eca8b1e2b7714e01f3af3c4397bfb` | Title/description and Build SEO package |
| SP-0024 | `e3ffa70100c9d6f22f25a5aecb40ca4b0c581fb1` | Production brief and Build production package |
| SP-0025 | `e1a8271532cfec10cda9f9b8f9e24b6d0b0e6975` | Production brief and Build production package |

## Visual assets checked

The following five referenced visual assets exist:
- `products/visuals/sp-0001.svg` SHA `a1e3ef5ee7b086bb97f43865633e3fae74e2d669`
- `products/visuals/sp-0002.svg` SHA `94bb67a640a6a993334b67f74ad6bfe03feb8c4b`
- `products/visuals/sp-0003.svg` SHA `2526bf6ef697830d22ff56e022e9697b35a935f1`
- `products/visuals/sp-0004.svg` SHA `11010eec961827fda265551fdf443f726368d2f4`
- `products/visuals/sp-0005.svg` SHA `46250a3c60d2bb081f8c7fed5d63d1212bced754`

This is only a five-file visual-path sample; it is not a full 25-file visual audit.

## Functional scope warning

The visible controls show that these are not 25 unrelated software implementations. The first 25 sample the same small set of generic handler types: calculator, text counter/analyser, title/description formatter, JSON inspector, visual brief formatter, simple game, plan builder, research record builder, production brief packager, and classical gate simulation. Source-level review of earlier samples found several handlers primarily echo inputs or produce fixed templates rather than delivering the advanced capabilities suggested by family names. Examples:
- SEO panel does not establish website crawling, keyword research, rankings or Search Console access.
- Research/QC panel does not independently verify claims or sources.
- Visual specification panel is not a drawing or image-rendering tool.
- Production package panel is not evidence of a finished media/commerce deliverable.
- Quantum-inspired panel is explicitly a classical simulation, not quantum hardware computation.

## Release blockers

1. Run the acceptance matrix in real desktop and mobile browsers; record environment, steps, expected/actual result, screenshots/logs and exact commit.
2. Inspect all local references and network requests, including QR, visual, demo and any linked assets.
3. Confirm source provenance, MIT licence scope, third-party dependency terms, fonts, images and customer-data handling.
4. Replace misleading capability labels where actual function is narrower.
5. Define a single owner-approved price, delivery, support, refund/correction and customer acceptance policy.
6. Only after independent review and owner approval may a product be frozen and considered for listing or dispatch.

## Decision

SP-0001–SP-0025: SOURCE_ASSETS_PRESENT (HTML 25/25), MODULE_METADATA_PATHS_MISSING (5/5 checked), BROWSER_TEST_NOT_RUN, RIGHTS_AND_COMMERCIAL_GATES_OPEN, READY_FOR_SALE = 0/25.

No public changes, deployments, merges, dispatches, customer contact, or payment actions were made.
