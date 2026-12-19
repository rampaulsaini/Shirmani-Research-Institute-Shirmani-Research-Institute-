# SRI Final Result Tester (FRT) v1.0

Status: **Specification committed to a review branch; not yet merged, deployed, or executed.**

## 1. Purpose

FRT is the evidence gate for the final customer-facing result of SRI digital products, AI tools, and AI services. It supplements the existing Product Identity System; it does not create a second product registry.

FRT answers three different questions and never conflates them:

1. **Technical test result:** did the tested version meet its defined requirements?
2. **Commercial readiness:** are the offer, terms, order route, support, and fulfilment ready?
3. **Customer evidence:** has a real customer used, accepted, or paid for the offer?

A technical PASS is not a sale, customer acceptance, independent verification, or permission to publish.

## 2. Non-negotiable integrity rules

- Bind every test to the existing stable `product_id`, exact version, source commit or file digest, and test specification revision.
- Write expected results and acceptance criteria before execution.
- Record actual outputs and evidence references; never infer a PASS from source presence, a generated screenshot, a workflow status, or an AI self-assessment.
- Missing evidence means `NOT_TESTED`, not PASS and not an assumed failure.
- Preserve failed records. A retest is a new record linked by `retest_of`; do not overwrite history.
- A critical security, privacy, safety, rights, or core-function defect blocks release regardless of score.
- Keep technical, commercial, independent-review, and customer statuses separate.
- Use synthetic or permissioned test data. Do not put secrets, credentials, payment details, or unnecessary personal data in evidence.
- No public release, external contact, purchase, payment, or irreversible action is authorised by a test result.
- Test reports must state what was not tested and the limits of the evidence.

## 3. Status model

### Technical result

- `NOT_TESTED`: no sufficient execution evidence.
- `FAIL`: one or more required criteria failed, or a blocking defect exists.
- `CONDITIONAL_PASS`: score/criteria indicate partial success but named non-critical remediation remains; not releasable as fully passed.
- `PASS`: all applicable mandatory tests passed with reviewable evidence and no open blocking defect.

### Commercial readiness (separate field)

- `NOT_FOR_SALE`
- `SALE_READY_PENDING_OWNER_APPROVAL`
- `AVAILABLE`

Only an explicit owner-approved release may move a product to AVAILABLE. Required commercial evidence includes price/currency, scope, licence/terms, refund or cancellation terms where applicable, tested enquiry/order route, support contact, fulfilment procedure, and an accurate product passport.

### Customer evidence (separate field)

Use `NONE`, `USAGE_CONFIRMED`, `ACCEPTANCE_CONFIRMED`, or `PAYMENT_RECONCILED`. Each state requires its own dated, permissioned evidence. Payment status means reconciled funds, not an invoice, promise, screenshot alone, or enquiry.

### Independent review (separate field)

Use `NOT_REVIEWED`, `REVIEWED_WITH_FINDINGS`, or `INDEPENDENTLY_VERIFIED`. The reviewer must be independent of the implementation for the latter; disclose any conflict. An LLM grading its own output is not independent verification.

## 4. Quality score (0–100)

Use only where the category has a meaningful rubric. Score each dimension with evidence and a short rationale:

| Dimension | Weight |
|---|---:|
| Functional correctness | 25 |
| Output quality | 25 |
| Completeness | 15 |
| Usability | 10 |
| Reliability | 10 |
| Safety and privacy | 10 |
| Documentation and support | 5 |
| **Total** | **100** |

Interpretation: 90–100 is eligible for PASS only if all mandatory gates pass; 75–89 is CONDITIONAL_PASS; 0–74 is FAIL. If evidence is insufficient, result remains NOT_TESTED regardless of a provisional score. A critical defect overrides the score. Record N/A dimensions with rationale and do not silently redistribute weights; if a category-specific rubric is needed, version it separately before testing.

## 5. Test modules

Run every applicable module; products may belong to multiple categories.

### A. Digital products

- File opens in each claimed supported application and device.
- Required sheets, pages, formulas, links, scripts, and assets work.
- Representative, boundary, invalid, empty, and large inputs are covered.
- Instructions, accessibility, privacy, licence, limitations, and version are accurate.
- Compatibility claims are tested, not assumed.

### B. AI tools

- Real input-to-output execution using a recorded model/provider and version.
- Expected answer or scoring rubric exists before execution.
- Factual claims are checked against authoritative references where applicable.
- Repeat runs, edge cases, malformed inputs, and error handling are covered.
- Prompt injection, unsafe output, data leakage, and privacy boundaries are tested.
- Record model, configuration, prompt/template revision, parameters, and test date.
- LLM self-evaluation may be supporting evidence only, never the sole pass criterion.

### C. AI services

- Approved scope, user need, source requirements, and deliverable format are explicit.
- Final deliverable is checked against the brief, factual claims, and citations.
- Human review is recorded for consequential or factual work.
- Customer acceptance is recorded only when the customer actually confirms it.
- Do not invent client examples, endorsements, acceptance, or outcomes.

## 6. Mandatory release gates

A product cannot be marked technically PASS if any applicable mandatory gate is missing or failed:

1. Identity: product ID, version, source commit/digest.
2. Requirements: approved intended use, supported inputs/outputs, and acceptance criteria.
3. Execution: tests actually run against the identified version.
4. Coverage: representative normal, boundary, invalid, and failure cases.
5. Safety: security, privacy, rights, and safety review appropriate to the product.
6. Defects: no open critical/high-severity blocker; accepted residual risks are documented.
7. Reproducibility: another reviewer can understand and repeat the test from the record.
8. Evidence: outputs, logs, screenshots, and references are available and dated. For PASS, the schema requires at least one dated evidence item with a URI or SHA-256 reference.
9. Human review: PASS requires a recorded review status and a human reviewer classification; `automated_only` or `unknown` cannot satisfy PASS. This does not automatically mean the review is independent; independence remains explicitly classified.

A separate AVAILABLE decision additionally requires every commercial field and owner approval specified in the Product Identity System.

## 7. Initial pilot test plans

These are planned tests, not test results.

### M008 — SEO Meta Draft Generator

- `M008-SEC-001`: title containing `<script>`, angle brackets, quotes, ampersands, and Unicode remains inert in generated HTML.
- `M008-SEC-002`: description and keyword values cannot escape their intended HTML attribute/text context.
- `M008-FUNC-001`: ordinary title/description/keywords produce the documented snippet.
- `M008-EDGE-001`: empty, whitespace-only, and unusually long fields produce safe, understandable behaviour.
- `M008-E2E-001`: paste generated snippet into a separate local HTML fixture; confirm no unintended markup or script execution.
- Record copy/download as NOT_IMPLEMENTED or NOT_TESTED unless the feature exists and is tested.

### M006 — Simple Digital Drawing Board

- `M006-FUNC-001`: pointer down/move/up draws at the expected coordinates.
- `M006-EDGE-001`: release outside the canvas does not leave drawing stuck.
- `M006-EDGE-002`: pointercancel, lost capture, and successive strokes recover safely.
- `M006-DEVICE-001`: real touch and stylus checks on target devices.
- `M006-RESIZE-001`: canvas resize behaviour is documented and tested.
- Synthetic events are useful but do not replace physical-device tests.

## 8. Pilot implementation progress (review branch only)

The following source changes are included in the FRT review branch; they are not merged or deployed:

- M008 now escapes ampersand, angle brackets, both quote types, and displays the generated snippet through `textContent`.
- M008 source-equivalent escaping checks: 5 of 5 cases passed (script-like input, quotes/ampersands, apostrophe/angle brackets, Unicode, and empty input). This is not a browser or end-to-end security test.
- M006 now tracks the active pointer, requests pointer capture, and cleans up on pointerup, pointercancel, lostpointercapture, and window-level fallback events.
- M006 still requires real browser, touch, stylus, pointer-outside, cancellation, and resize testing. No device test is claimed.

Both pilots remain technically `NOT_TESTED` until their required execution evidence and review are recorded. No product is certified or commercially released by these source changes.

## 9. Evidence record lifecycle

1. Create a test plan and record expected results.
2. Identify the exact product version and test environment.
3. Execute tests and retain relevant evidence.
4. Record actual result, defects, severity, and reviewer.
5. Calculate score only when evidence is sufficient.
6. Assign technical result using the status rules.
7. Complete separate commercial and customer-evidence reviews.
8. Retest fixes with new linked records; preserve history.
9. Obtain explicit owner approval before any public availability change.

## 9. Repository integration

- Existing Product Identity System remains canonical for product identity and publication metadata.
- Store each execution as an append-only record conforming to `schema/sri-frt-test-record.schema.json`.
- The schema validates record shape; it does not prove the truth of the contents.
- A dedicated read-only pull-request CI validator checks JSON Schema integrity and positive/negative fixtures. It must not fabricate execution evidence or auto-promote products to AVAILABLE.
- Do not repurpose the existing recurring VIP screenshot workflow as a functional test runner. Screenshots are visual evidence only.
- Any browser/device runner must be separately scoped, least-privilege, non-publishing, and safe for untrusted input.

## 10. Current implementation boundary

This review-branch change adds the protocol and JSON Schema and modifies the M006 and M008 product source files. It does not modify product status records, the Product Identity Registry, existing workflows, secrets, databases, hosting, or public pages. It adds one isolated read-only pull-request workflow for FRT schema/fixture validation. It does not run browser/device tests, certify any product, contact customers, publish offers, or enable sales. The M008 source-equivalent checks are limited to the cases documented in Section 8; M006 has source changes but no execution/device test evidence yet.

## 11. Definition of done for FRT v1.0

- [x] Protocol and status separation documented.
- [x] Machine-readable evidence-record schema added.
- [x] Schema validated with positive and negative fixtures (GitHub Actions run 50490264345: success; 9 positive/negative unittest cases; Draft 2020-12 schema check included).
- [ ] M008 security fix implemented and browser-tested.
- [ ] M006 pointer/touch fixes implemented and device-tested.
- [ ] Independent review of the pilot evidence.
- [ ] Owner approval for any subsequent product release.
