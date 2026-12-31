# SP-0003 SEO & Web — Review-Branch Correction Specification

**Status:** review specification only; not an implementation or commercial approval  
**Prepared:** 2026-12-31  
**Base:** main at `aa1e28e34a428716261f75d94612d63d830ebb40`

## 1. Decision and scope

SP-0003 is **NOT VERIFIED / NOT COMMERCIAL-READY**. The repository contains multiple conflicting executable candidates and product registries that disagree about the authoritative asset and module. This document defines the work required before any implementation can be accepted.

This review branch is isolated from `main`. No public-page, price, payment, order, customer, database, hosting, or production change is authorized by this specification. Do not merge or deploy this branch without separate approval.

## 2. Evidence-backed discrepancy register

| Area | Observed evidence | Required resolution |
|---|---|---|
| Concrete uppercase asset | `products/concrete/SP-0003.html` (previously recorded SHA `5c6c845828e84db88b4295c763ebede909019017`) emits `SEO_PACK`, truncates description, and creates an ASCII-only slug. Empty fields are not rejected. | Decide whether this is retained as the canonical executable; align behavior with the contract below. |
| Production asset | `products/production/sp-0003.html` (SHA `fa16d9f9b899111df0f84997af42dc5a4eb59699`) emits `SEO_PACKAGE`, has no slug, and uses browser named-element globals. | Remove format divergence; use explicit element lookup and the canonical output contract. |
| Lowercase concrete asset | `products/concrete/sp-0003.html` (SHA `e2ffaa7df6aa8e84e2605caaa2f51934efd8a714`) has a reduced output and duplicate top-level lexical declarations `P` and `O`, previously confirmed to cause a JavaScript parse error. | Do not treat as runnable; consolidate or retire only after reference audit. |
| Module registry | `products/modules/seo.html` returned 404 on 2026-12-31. | Either add a real module at this exact path after implementation approval, or change every registry reference to a verified existing module. |
| Passport registry | SP-0003 passport points to production asset and missing module, status `READY_FOR_QC`, dispatch `NO`, price 199 / offer 159. | Reconcile references and status only from repeatable test evidence; no status promotion based on labels. |
| Product overlay/catalogue | Overlay/catalogue identify `CATALOG_READY`, `UNVERIFIED`, `READY_FOR_QC`, dispatch `NO`; base 199 and offer 159. | Keep non-sale state until all gates pass and owner approves canonical terms. |
| Surface manifest | Public listing state `LISTED_NOT_SALE_VERIFIED`; both base and offer shown as 159. | Align only after approved source-of-truth pricing; listing is not sale verification. |
| Order gate | `product-order.html` only enables payment when `commercial_status === "PRICE_APPROVED"` and a positive price exists. SP-0003 is `CATALOG_READY`. | Preserve payment pause. Do not change status or payment visibility as part of QA. |
| Passport page | `product-passport.html` source contains a literal backslash-n sequence in JavaScript source near a declaration; potential parse blocker, not yet browser-runtime-confirmed. | Run syntax and browser checks; distinguish confirmed parse errors from suspected ones. |
| Demo media | Both `products/demos/products/sp-0003.mp4` and `products/demos/seo.mp4` exist by GitHub content fetch; playback not tested. | Treat media as demo assets only; test playback separately, never as proof the SEO engine works. |
| Inventory metadata | `generated/public-module-inventory.json` reports 2,121 bytes for uppercase concrete asset, while the inspected file was 7,482 bytes. | Regenerate or correct inventory only after its generation source and intended measurement are established. |

## 3. Proposed canonical execution contract

All supported execution surfaces must call one shared implementation or be proven behaviorally identical. The exact canonical path must be selected during implementation review; no registry should point to a missing file.

### Inputs
- `title`: required non-empty string after trimming.
- `description`: required non-empty string after trimming.
- Normalize line endings and trim outer whitespace; do not silently invent content.
- Reject invalid/empty inputs with a visible validation result. Never emit `PRODUCED` for invalid input.

### Successful output
Use one stable JSON object:
- `product_id: "SP-0003"`
- `type: "SEO_PACK"`
- `title: string`
- `description: string` (maximum 160 Unicode code points)
- `slug: string`
- `status: "PRODUCED"`

The production implementation's `SEO_PACKAGE` and the concrete implementation's `SEO_PACK` must not coexist as competing public contracts. The recommended contract here is `SEO_PACK`; implementation must update all consumers and tests together.

### Slug policy — owner decision required
- English/ASCII slug behavior may be tested with lowercase hyphen-separated words and punctuation removal.
- Hindi title `जम्मू की बेकरी` must not silently become an empty slug.
- Before coding Hindi slug behavior, choose and document either Unicode-preserving URL slugging or a deterministic transliteration policy. Do not claim transliteration unless an actual transliteration implementation and tests exist.
- Slug generation must be deterministic and safe for URL use.

### Rendering and runtime
- Use explicit DOM element lookups; do not rely on browser named-element globals such as `st` or `sd`.
- Render generated text with safe text APIs (for example, `textContent`); do not inject user input through `innerHTML`.
- Core SEO generation must work without an optional QR/media CDN. Optional media failure must not block the core output.
- Repeat execution with identical inputs must return identical output.
- A failed run must display a clear error and must not leave a stale prior success labeled as the current result.

## 4. Required regression dataset

Run the same cases against every retained execution surface:

1. English: title `Small Bakery in Jammu`; short valid description.
2. Description longer than 160 Unicode code points.
3. Hindi: title `जम्मू की बेकरी`.
4. Empty title.
5. Empty description.
6. Special characters: `A & B Bakery!`.
7. Same valid input twice.
8. Description containing emoji and multi-code-point characters near the 160-character boundary.

### Acceptance criteria
- Valid cases return the exact common schema and `status: "PRODUCED"`.
- Description limit is measured in Unicode code points, not UTF-16 code units; no split surrogate pair.
- Empty title/description return explicit validation errors, not a success object.
- Hindi slug follows the explicitly approved policy and is non-empty.
- Special characters remain safe in display and produce deterministic slug output.
- Repeated input yields byte-for-byte equivalent normalized JSON.
- No uncaught console errors; no duplicate lexical declarations; no missing required script/module/network dependency.
- Passport page parses and renders the correct record for SP-0003.
- All catalogue, passport, overlay, manifest, QR, demo, and order references agree on the canonical asset identity and do not claim sale/dispatch/verification without evidence.

## 5. Test evidence required (not yet run)

Record each test as PASS / FAIL / BLOCKED with:
- commit SHA and exact file path,
- browser/runtime and version,
- exact input,
- observed output or error,
- console/network errors,
- screenshot or machine-readable test artifact where practical.

Minimum checks:
1. Static JavaScript syntax check for every retained script.
2. Automated regression tests for all eight inputs.
3. Browser smoke test in Chromium, Firefox, and WebKit.
4. Mobile viewport and physical Android device check (emulation alone is not a physical-device test).
5. Keyboard/accessibility and readable-output review.
6. Passport/listing/order navigation checks.
7. Media playback check, recorded separately from core engine QA.

No test may be marked PASS from source inspection alone when it requires runtime execution.

## 6. Commercial-readiness gates

SP-0003 remains **NOT COMMERCIAL-READY** until all are evidenced:
- one canonical executable asset and correct module/registry references;
- repeatable functional QA with recorded results;
- usable desktop/mobile output and accessibility review;
- rights/provenance and privacy review;
- precise customer deliverable, exclusions, support and correction terms;
- one canonical price and terms explicitly approved by the owner;
- safe enquiry → written scope/quote approval → verified payment → delivery → customer acceptance/support path.

Until then:
- keep `commercial_status` non-approved;
- keep payment paused;
- do not quote either ₹159 or ₹199 as an approved price;
- do not claim sales, dispatch, customer acceptance, or independent verification.

## 7. Safe implementation sequence

1. Review this specification and record the owner's Hindi slug policy decision.
2. Perform a complete reference search for all SP-0003 paths/IDs before choosing the canonical asset.
3. Propose one implementation and synchronized registry edits on a dedicated review branch only.
4. Run syntax and regression tests; attach evidence.
5. Reconcile passport/listing/order surfaces without changing price or payment state.
6. Conduct human output, accessibility, rights/privacy, and mobile-device review.
7. Present a complete diff and test evidence for owner review.
8. Stop before merge, public publishing, deployment, price approval, or payment activation unless separately authorized.

## 8. Current outcome

- Specification: prepared on this review branch.
- Source implementation: unchanged.
- Main/public site: unchanged.
- Database/payment/order: unchanged.
- Customer contact: none.
- Browser runtime tests: not yet run.
- Commercial status: NOT COMMERCIAL-READY.
- Settled income / customer enquiries / qualified prospects / orders: NOT VERIFIED from this SP-0003 audit.
