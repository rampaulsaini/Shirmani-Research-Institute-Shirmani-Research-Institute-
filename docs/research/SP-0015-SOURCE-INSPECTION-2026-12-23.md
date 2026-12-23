# SP-0015 Source Inspection — 2026-12-23

**Product:** SHIRMANI Insight Security & Quality 0015  
**Review status:** Source inspection only. No browser execution, security scan, merge, publication, deployment, or customer action.  
**Production source SHA:** `980e4fffd491c48876431beee615838feba5294f`  
**Passport source SHA:** `3cf0ccfe35cfbb2be97b4224e23f67069d231285`  
**Visual asset SHA:** `b7d34fc437468b397d7a2cbab73db0b1e7bcdf89`

## 1. Identity and declared status

Passport line 15 declares:
- ID: `SP-0015`
- Name: `SHIRMANI Insight Security & Quality 0015`
- Engine: `quality`
- Module: `products/modules/quality.html`
- Asset: `products/production/sp-0015.html`
- Base price: ₹599; offer field: ₹479
- QC code: `QC-5131E4442A97`
- Gate: `GATE-0015`
- Dispatch: `NO`
- Passport state: `READY_FOR_QC`

`READY_FOR_QC` is not a QC pass or sale approval. The catalogue price fields are not evidence of owner-approved commercial terms.

## 2. Actual behavior observed in source

The page's only visible working production form accepts:
- Research question / claim
- Source
- Evidence

Its `runResearch()` function returns a JSON object containing those input values, product passport fields, `verification: "DOWNSTREAM"`, and `status: "PRODUCED"`.

It does not implement a security scan, vulnerability test, code-quality analysis, evidence-source validation, source credibility check, independent verification, or a QC assessment. The advertised “Security & Quality” label therefore exceeds the behavior evidenced by this page. The behavior is best described as a simple research/QC record form, not a security/quality testing tool.

The page also includes other JavaScript functions (calculator, text count, SEO field pass-through, JSON parse/line count, visual brief, generic plan, generic package, classical simulation, and a simple X/O board) that reference form elements not present in this page's visible HTML. They are not reachable from the visible interface as presented. Do not count them as product features.

## 3. Defects and dependencies

1. **Declared module missing:** `products/modules/quality.html` returned HTTP/API 404 in the repository fetch. Module gate: `FAIL` for path existence.
2. **Incorrect demo relative link:** page uses `../product-demo.html?id=SP-0015`. From `/products/production/sp-0015.html`, this resolves to `/products/product-demo.html`; the repository's demo page is at root `/product-demo.html`. Expected relative path from this page is `../../product-demo.html?id=SP-0015`.
3. **External QR dependency:** QR generation loads QRCodeJS from cdnjs. Offline QR generation is not established; QR creation may fail if the script is unavailable.
4. **No actual security/quality engine:** no security or code-quality checks are implemented in the visible production flow.
5. **No delivery evidence:** passport dispatch is `NO`; no verified sale, order, payment, delivery, acceptance, or support evidence was found in this source inspection.

The visual SVG exists, but its presence proves only that an identity graphic exists. It does not prove the product's security/quality capability.

## 4. Gate assessment

| Gate | State | Reason |
|---|---|---|
| G0 Identity & source | PASS (scope-limited) | Product ID and source revision identified |
| G1 Capability truth | FAIL | Advertised Security & Quality functionality not implemented by visible form |
| G2 Functional behavior | NOT_RUN | No runtime tests executed |
| G3 Runtime & compatibility | NOT_RUN | No browser/device test |
| G4 Security & privacy | NOT_RUN | No security assessment; do not infer safety |
| G5 Accessibility & usability | NOT_RUN | No accessibility test |
| G6 Packaging & delivery | NOT_VERIFIED | Declared module missing; complete package not proven |
| G7 Rights & provenance | NOT_VERIFIED | Source inspection alone does not establish full rights provenance |
| G8 Commercial readiness | NOT_CONFIGURED / OWNER_APPROVAL_REQUIRED | Displayed price is not approval; dispatch NO |
| G9 Customer outcome | NOT_VERIFIED | No sale or customer delivery evidence |

## 5. Current disposition

**Overall:** `NOT_READY_FOR_SALE` (evidence-based recommendation, not a formal repository state change).

Do not advertise SP-0015 as a security scanner, vulnerability assessor, code-quality engine, or independently verified QC product. The next technical task, if authorized, is to define a truthful narrow scope and implement or replace the missing module, then test it in an isolated environment. No edits were made to the product source in this review.
