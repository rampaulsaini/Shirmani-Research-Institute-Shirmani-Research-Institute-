# SRI Income Readiness Audit — 2026-12-01

**Status:** Internal review branch only; not merged or published.
**Branch:** `audit/income-pricing-privacy-review-2026-12-01`
**Purpose:** Record evidence-backed blockers before the writing/editing/research offer is treated as a single live commercial offer.
**Boundary:** This is a source inspection, not a legal review, market-price validation, live API test, customer acceptance test, or revenue verification.

## Executive decision

**Do not advertise one canonical price list yet.** The repository contains conflicting prices and scope limits across public-facing pages and operating documents. Resolve the authorised offer and scope first, then update all affected surfaces in one reviewed change.

## 1. Pricing and scope conflicts found

| Source | Editing | Website / article | Research brief | Scope discrepancy |
|---|---:|---:|---:|---|
| `writing-research-services.html` | ₹999 / up to 500 words | ₹2,999 / up to 1,000 words | ₹1,999 / 800–1,200 words, up to 3 sources | Proposed rates |
| `first-client-proposal-kit.html` | ₹999+ / up to 500 words | ₹2,999+ / up to 1,000 words | ₹1,999+ / 800–1,200 words, up to 3 sources | Proposed rates |
| `income-client-outreach-desk.html` | ₹999 / up to 500 words | ₹2,999 / up to 1,000 words | ₹1,999 (verify full card scope) | Same higher-price family |
| `revenue/README.md` | ₹499 / up to 700 words | ₹999 / up to 1,000 words | ₹1,499 / 800–1,200 words, 3–5 sources | Different prices and scope |
| `income-outreach-kit.md` | ₹499 / up to 700 words | ₹999 / up to 1,000 words | ₹1,499 / 800–1,200 words, 3–5 sources | Explicitly calls these introductory rates |
| Separate minimal repo `README.md` | ₹499 introductory offer through 2026-11-30; ₹999 indicative standard | — | — | Introductory date has passed as of 2026-12-01 |

The separate minimal repository also states that its GitHub Pages site is static, does not store enquiries in a database, has no backend, and does not claim receipt until the owner sees the message. Its README says payment details are not configured there.

### Required decision before public correction

The owner must authorise one current service menu and settle:
- Editing word limit (500 or 700).
- Whether bilingual work is priced as one or two deliverables.
- Research source range (up to 3 or 3–5) and source quality expectations.
- Website/article word limit and revision scope.
- Whether prices are fixed starter prices or quote-from prices.
- Whether taxes, urgent work, formatting, and source acquisition are included or separately quoted.

Until then, mark conflicting menus as **review required** and do not quote a single canonical rate from this audit.

## 2. Customer data and enquiry flow

Source inspected: `server/src/index.js`.

Observed in source:
- `POST /v1/enquiries` requires consent, service, topic, an allowed language, and a valid email or phone.
- A honeypot field is checked and the endpoint has an eight-per-15-minute rate limit.
- Enquiry fields are inserted into `client_enquiries`, including name, email, phone, service, language, topic, goal, word count, deadline, budget, sources, notes, and consent timestamp.
- The response explicitly says the enquiry is for human review and that no order or payment has been created.
- `GET /v1/owner/enquiries` is protected by authentication and owner identity checks in the inspected code.
- The owner inbox query returns customer contact and brief fields.

Not established by this source inspection:
- Whether the production database is currently configured and reachable.
- Whether production CORS, JWT, and owner identity settings are correct.
- Whether database access, backups, retention, deletion, export, and incident procedures are operational.
- Whether a customer-facing privacy notice accurately explains purpose, retention duration, deletion requests, and access controls.
- Whether the live enquiry path has passed end-to-end testing.

**Blocker:** Before scaling collection of customer enquiries, document and verify retention/deletion handling, access policy, backup protection, and a customer-facing privacy notice. Do not infer these controls from the existence of consent or owner-only routes.

## 3. Local prospect ledger limitations

Source inspected: `income-client-outreach-desk.html`.

Observed:
- The desk stores prospect records in browser `localStorage`.
- CSV and JSON backup/restore are browser actions.
- Payment amount, payment date, and receipt reference are user-entered.
- The page explicitly states those references are not independently verified.
- The page does not send outreach or upload the ledger.

Operational risk:
- Browser storage is device/browser-specific and may be lost if site data is cleared or the device/browser changes.
- A user-entered receipt reference is a record pointer, not bank/payment-provider reconciliation.
- Exported backups need appropriate local protection because prospect notes may contain personal data.

## 4. Recommended safe sequence

1. Owner confirms the single authorised service menu and scope.
2. Prepare one source-of-truth offer record; derive all public price displays from it or test them for consistency.
3. Add a visible review/expiry rule for temporary introductory prices.
4. Complete a privacy/retention review for enquiry data before promoting the database-backed form.
5. Test the live enquiry path with a non-sensitive test record only after an approved test plan; verify owner-only access and deletion behaviour.
6. Keep prospect, message sent, reply, quote, accepted order, payment received, delivery, and customer acceptance as separate evidence states.
7. Publish only after a separate review of the exact diff and a successful smoke test.

## 5. Changes made in this review

- Created this report on a separate audit branch.
- No files on `main` were edited.
- No public pages were changed.
- No prices, payment links, contact details, database records, secrets, workflows, deployments, or customer data were changed.
- No prospects or third parties were contacted.
- No revenue, order, customer, or independent verification claim is made.

## Source paths

- `writing-research-services.html`
- `first-client-proposal-kit.html`
- `income-client-outreach-desk.html`
- `revenue/README.md`
- `income-outreach-kit.md`
- `server/src/index.js`
- Separate repository: `rampaulsaini/Shirmani-Research-Institute/README.md`
