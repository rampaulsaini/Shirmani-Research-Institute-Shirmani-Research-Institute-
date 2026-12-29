# SRI capability-gap audit — 29 November 2026

## Purpose and evidence standard

Compare SRI's actual repository assets and deployed routes with the minimum capabilities visible in established tools. This is a gap audit, not a claim of feature parity, certification, customer use, or production readiness.

## Executive finding

SRI has useful working assets but is currently a **collection of small browser tools and proposed services**, not yet a cohesive customer-grade product platform. The principal weakness is not the number of products. It is the missing operational layer around them: reliable onboarding, discoverability, documentation, interoperability, accessibility, tested output quality, customer workflow, secure evidence handling, analytics, support and repeat purchase.

## SRI baseline observed in the repository

- Eight micro browser tools are listed in \`products/micro-product-manifest.json\`, with status \`WORKING_ASSET\`.
- The eight source files are self-contained and have no external script/style dependency. Ten more micro-tool pages exist outside the manifest; their presence must not inflate the verified product count.
- The original tools had minimal controls, no export on most tools, very limited validation, and no automated test suite tied to their actual user-visible behavior.
- The public catalog contains 25 offers, but records have mixed evidence/readiness statuses. A catalog entry is not a working product or a completed sale.
- The service catalogue dated 1 Nov 2026 explicitly calls seven AI service lines proposed specifications, not deployed integrations.
- API exposes enquiry, auth, marketplace, AI-task and legacy order/payment endpoints. The payment webhook intentionally returns 503 until a provider-specific signature verifier and idempotency ledger exist.
- Public status/capability routes explicitly distinguish architecture, MVP, live and independently verified states. Preserve this honesty.

## Inventory reconciliation finding

The eight-item public manifest is not the full HTML asset inventory. The repository tree also contains ten additional micro-tool pages that are not listed in the eight-item manifest or the public eight-tool landing page:

- Invoice Calculator
- JSON Schema / Shape Checker
- Reading Time Calculator
- Regex Tester
- Text Diff Studio
- UTM Builder
- Nishpaksh Understanding Brief Studio
- Yatharth Clarity & Evidence Mapper
- Yatharth Listing & Offer Studio
- Yatharth Product Passport Studio

These are **unregistered assets**, not ten additional verified sale-ready products. Several are very small prototypes; each needs source review, functional test, privacy/security review, accessibility review, documented limits and product-owner approval before it can be promoted into the public catalogue. This inventory mismatch itself is a serious discoverability and governance defect: maintain one canonical registry, and make the public pages render only from that registry.

## Market benchmark: capabilities users now expect

These examples are feature references, not claims that SRI should clone them or buy them.

| Benchmark | Publicly documented capability | SRI gap |
|---|---|---|
| [Docmint](https://docmint.io/) | 32 browser PDF tools, OCR, signing, redaction, forms, local processing, free quota/account tiers | SRI has no PDF workflow, file import/export, OCR or usage limits/account tier for microtools |
| [Your Browser Can Do It](https://www.yourbrowsercandoit.com/how-it-works) | PDF/image/audio/video/text/developer tools; local browser processing; no-upload privacy claim | SRI's tools cover only narrow text, arithmetic, length, JSON, palette, drawing, Markdown and SEO tasks |
| [Foxit PDF Editor](https://www.foxit.com/pdf-editor/) | PDF edit/convert/OCR/forms/sign, compare, redaction, admin controls, team DMS, version history, integrations and AI assistant | No SRI document editing/management, access governance, versioning, collaboration or supported integrations |
| [Nutrient](https://www.nutrient.io/capabilities/) | Document editing, conversion, OCR, extraction to schema JSON, source grounding, redaction, comparison and document authoring | SRI has no document extraction schema, field-level provenance, redaction, comparison or document pipeline |
| [IBM Docling](https://www.ibm.com/products/docling) | Multi-format PDF/image/Office/HTML/Markdown/CSV ingestion, OCR, layout/table preservation, Markdown/JSON/HTML outputs for RAG | SRI has no tested document ingestion/OCR/RAG preparation service |
| [ONLYOFFICE](https://github.com/ONLYOFFICE) | Office documents, spreadsheets, presentations, forms and PDF editing, real-time co-editing, comments, track changes, AI tools, access controls | SRI has no office suite, multi-user editing, comments, version history or granular roles |

## Micro-product upgrades committed to the quality branch

| Product | Previous practical gap | Upgrade in this branch | Still missing |
|---|---|---|---|
| Word counter | Basic counts only | Unicode-aware segmentation where available, no-space count, paragraphs, reading-time estimate, copy/download | Language-specific editorial rules and validated sentence segmentation |
| Percentage calculator | Only X% of Y, weak zero handling | Five calculation modes, finite input checks, zero-denominator guards, readable formatting | Financial rounding/currency and formula history |
| Length converter | Five units, no invalid-input guard | 11 metric/imperial/nautical units, live all-unit results, swap, finite validation | Additional dimensions (mass, volume, temperature) |
| JSON formatter | Format only | 2 MB input guard, validation, pretty/minify, copy/download, clear | Schema validation, JSONPath, diff, file upload, streaming for large data |
| Palette generator | Random colors only | Base-color harmony, WCAG contrast calculation, copy hex/CSS, CSS export | Full accessibility audit and color-vision simulation |
| Drawing board | Draw/clear only | Touch/pointer controls, color, brush size, eraser, undo, PNG export | Layers, resize, transparent export option, project file |
| Markdown preview | Minimal parser, raw HTML risk | Escaped raw HTML, HTTP(S)-only links, headings/lists/quotes/code/emphasis, copy/download | Full CommonMark/GFM, tables, fenced code highlighting and print/export styling |
| SEO meta generator | Unsafe/basic string concatenation | Escaped output, HTTP(S)-only URLs, title/description counts, canonical, robots, Open Graph/Twitter, copy/download | Live SERP preview, social-card image checks, sitemap/schema validation and crawler audit |

## Platform-wide capability gaps — prioritized

### P0 — Make the existing customer journey reliable
1. Reconcile the deployed API, database schema and current customer-order UI routes. Test the exact public enquiry endpoint from the deployed showroom.
2. Protect the database: verify backups, restoration and migration status before moving production data.
3. Build a single canonical offer registry: stable ID, real artifact/demo URL, readiness state, scope, price, exclusions, delivery time, support and refund terms.
4. Test every customer-facing route on Android Chrome and desktop: navigation, enquiry submit, response, owner inbox and customer confirmation.
5. Fix owner/customer workflow integration only after matching API routes, request fields, database migrations and actual deployment.

### P1 — Make products useful to businesses
1. Add a common product shell: version, last updated, help, feedback, keyboard access, mobile layout, clear errors, privacy statement and export.
2. Add file import/export and batch operations where they are genuinely useful.
3. Publish exact supported formats, limits, offline behavior and known limitations.
4. Add automated functional tests and accessibility checks. Source inspection alone is not runtime testing.
5. Add usage telemetry only with clear notice/consent and privacy minimization; do not collect user text or documents by default.

### P2 — Add business integration and recurring value
1. Stable documented APIs only after a tested backend exists; API keys, quotas, audit logs, rate limits and revocation.
2. Team workspaces, roles, sharing, version history and repeat workflow templates.
3. Secure private document storage with malware scanning, encryption, retention/deletion controls and access audit before accepting sensitive client files.
4. Provider-backed AI service adapters with model/provider status, spend caps, retry policy, data-processing disclosures and human review.
5. Customer support path, incident status, release notes and maintenance policy.

### P3 — Grow only where demand is proven
Prioritize document processing/OCR, bilingual content and research workflows because SRI has existing writing/research offers and a market reference. Do not build a PDF editor, CRM or voice agent merely to imitate large vendors. First interview/test with a real buyer and prove the exact workflow and unit economics.

## Verification plan and gates

- Gate A: all eight HTML pages pass JavaScript syntax checks and source-level contract tests.
- Gate B: run browser tests on Android Chrome and desktop; test keyboard, screen reader basics, small screens, copy/download and error states.
- Gate C: compare outputs against hand-calculated reference cases and independent fixtures.
- Gate D: test public enquiry end-to-end against the deployed API and confirm owner inbox receipt.
- Gate E: only after database backup/restore and migration verification, enable order/payment/delivery flow.
- Gate F: test provider payment webhooks with signed sandbox events, replay/idempotency and amount/currency/order mismatch cases before any automatic paid status.
- Gate G: first real customer pilot, written acceptance, payment proof, delivery proof and customer feedback; then decide whether to expand.

## Honest current status

- The branch upgrades are proposed code changes, not yet merged or deployed.
- Node/browser tests must complete before merge.
- No new PDF/OCR/CRM/voice service is claimed to be live.
- No customer usage, sales, revenue, independent security certification or production acceptance is claimed by this audit.
