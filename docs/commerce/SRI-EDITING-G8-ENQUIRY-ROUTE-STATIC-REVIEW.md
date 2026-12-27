# SRI Editing — G8 Enquiry Route Static Review

**Review date:** 2026-12-27  
**Status:** PARTIAL — SOURCE REVIEW ONLY; LIVE DELIVERY NOT VERIFIED  
**Branch:** `work/sri-editing-first-client-qa-gate-2026-12-27`  
**Safety:** No form was submitted. No POST request, customer data, email, WhatsApp message, payment, or production change was created.

## 1. Routes identified

The public service pages do not all use the same route:

- `writing-research-services.html` exposes email, WhatsApp and GitHub issue links. These are user-initiated external actions; they are not server-persisted enquiry submissions.
- `services-writing-research.html` links to `writing-research-enquiry.html` as the separate enquiry form. Its offline form creates local email/WhatsApp drafts; it is not the server-backed form.
- `writing-research-enquiry.html` contains a separate API-backed submit handler. It sends a JSON `POST` to `https://shirmani-social-api-node.onrender.com/v1/enquiries`.

## 2. Static source checks

| Check | Result | Evidence |
|---|---|---|
| API endpoint is explicit | PASS | Meta `shirmani-api-base` and `POST /v1/enquiries` |
| Consent is required client-side | PASS | Submit handler checks `consent` before fetch |
| Contact required client-side | PASS | Requires email or phone |
| Topic required by browser form | PASS | `topic` input has native `required` |
| Consent enforced server-side | PASS — SOURCE | API returns `CONSENT_REQUIRED` unless consent is true |
| Contact validation server-side | PASS — SOURCE | Email/phone validation in API |
| Rate limiting | PASS — SOURCE | 8 requests per 15 minutes on public enquiry route |
| Database required | PASS — SOURCE | `dbRequired` returns 503 when no pool |
| Enquiry separated from order/payment | PASS — SOURCE | API response explicitly says human review; no order/payment created |
| Owner inbox protected | PASS — SOURCE | Bearer authentication and owner allowlist/email check |
| Exact production CORS origin | NOT VERIFIED | `CORS_ORIGIN` must match Pages origin; no deployed config evidence in this review |
| Live health/database readiness | NOT VERIFIED | No successful live health response captured |
| Real form submission and persistence | NOT TESTED | Deliberately not submitted |
| Owner inbox access and review SLA | NOT TESTED | No live owner access test |
| Duplicate/idempotent retry behaviour | NOT ESTABLISHED | Public route source has no visible idempotency key or duplicate suppression |

## 3. Important distinctions

1. The server-backed form is not the same as SRI-WRITE-006. The drafting studio remains browser-local and has no server persistence, messaging, invoicing, checkout or payment processing.
2. The presence of an API URL and source code does not prove the service is deployed, healthy, correctly configured, or storing enquiries.
3. An enquiry reference, if returned by a successful API request, means only that a lead was stored for human review. It is not an accepted quote, order, payment, or revenue.
4. The page collects contact details and may transmit topic, goal, word count, deadline, budget, sources and notes. The client-facing privacy/retention wording and operational data-handling controls still need owner review.
5. The backend source includes an 8-per-15-minute rate limiter, consent validation, contact validation, database requirement and owner-only inbox. These are source-level findings, not production security certification.

## 4. Release requirements before a live smoke test

- Confirm the deployed API service and database are healthy using authorized read-only status checks.
- Verify the exact GitHub Pages origin is configured in `CORS_ORIGIN`.
- Confirm the schema is applied and the owner identity/inbox is configured.
- Approve client-facing privacy wording, retention and deletion handling.
- Only then run a clearly marked synthetic test through the real form, using a reserved test contact and approved deletion procedure; do not use real buyer details.
- Verify the saved record in the owner-only inbox, then remove the test record using an approved process and retain only a PII-free test result.

**Conclusion:** G8 = PARTIAL. The separate API-backed route and source-level safeguards are identified. Live health, CORS, database persistence, owner inbox and deletion are NOT VERIFIED / NOT TESTED. No customer enquiry was submitted.
