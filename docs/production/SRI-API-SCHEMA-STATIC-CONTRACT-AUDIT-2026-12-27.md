# SRI API-to-Schema Static Contract Audit — 2026-12-27

Status: STATIC SOURCE REVIEW ONLY. No API requests, inserts, updates, migrations, deployment, or production writes were performed.

## Inputs inspected

- API source: `server/src/index.js`, blob `7ccd5ce96695bfb7be12faa0e8606e4781a49bf2`
- Review-only baseline candidate: `server/sql/schema.review-candidate.sql`, blob `1d903fdc712a8272abb7b4fe4eb59c2b77611331`
- Neon read-only runtime snapshot: `sri-schema-validation-2026-12-27` test branch.

## Static table-reference result

The API source contains SQL references to the candidate's 24 baseline tables, plus two objects supplied by later migrations:

- `paid_orders` — supplied by `003_private_income_proof.sql`.
- `yatharth_accounts` — supplied by `005_yatharth_public_verification.sql`.

The static extractor also saw the SQL keyword `SET` as a false-positive table reference in UPDATE statements; it is not a missing table. No other referenced application table was absent from the candidate-plus-listed-migrations set in this scan.

This is a lexical/static check, not PostgreSQL execution or proof that every column, constraint, type, index, foreign key, and runtime route is correct.

## Route-level observations

1. Public enquiry routes write `client_enquiries` and set `consent_at=now()`; the backward-compatible route also writes a minimal `audit_events` record in the same transaction. The source explicitly returns that no order/payment was created.
2. Owner payment-proof capture inserts a pending `paid_orders` row only after owner authentication, customer consent, and a private evidence locator. It uses the order's stored total and currency. It does not itself mark the order paid.
3. Payment verification is owner-attested bank-statement matching, not independent audit. The route uses a transaction to mark the proof verified, move the order to paid, and append an audit event; it rolls back if the order cannot transition.
4. Delivery is allowed only from paid state and records a private delivery reference plus timestamp. Customer acceptance is a separate later route requiring an explicit confirmation flag and private reference. Its response explicitly scopes the record as owner-recorded, not independent audit.
5. The public Yatharth verification route queries `yatharth_accounts` and validates a reserved identity marker only. It does not verify wallet ownership, tokens, funds, or legal tender.
6. `/api/init-db` checks only whether `client_enquiries` exists. It does not install schema or validate the rest of the API's dependencies. A successful response from this route must not be described as full database readiness.

## Important remaining risks / test gaps

- API static SQL coverage does not prove the complete schema/migration sequence can install on a clean PostgreSQL 18 database.
- Candidate baseline and migrations have overlapping responsibilities: the candidate already includes the four order delivery/acceptance columns that migration 004 adds with `IF NOT EXISTS`. This appears repeatable for those columns, but must be tested from a clean database and recorded in the manifest.
- The two distinct migration files numbered `004` remain an ordering/naming defect requiring stable unique migration IDs; neither file should be dropped.
- Owner-attested bank matching is not an independent payment provider/bank API verification. Any income report must retain that qualification.
- Customer acceptance is owner-recorded evidence of a customer confirmation, not independent verification.
- No API integration test against Neon was performed. No real customer data was inserted. No income or commercial readiness is established by this source review.

## CI status

For commit `e56865743bdf0064183aa379838f7cc19c4bce49`, GitHub reported `Shirmani Social API — Node CI` completed successfully. At the time checked, three security baseline/scanning workflows were still in progress; they must not be reported as passed until they complete.

CI success does not replace database integration tests or a clean-install migration test.

## Next gate

Use a clean disposable PostgreSQL 18 database to run the stable-ID migration manifest and API integration tests. Keep production untouched. Do not merge or deploy based on this static audit.
