# SRI Neon Test-Branch Runtime Validation — 2026-12-27

Status: READ-ONLY OBSERVATION REPORT. No schema or row mutations were performed by this audit. Production branch was not queried for writes or changed.

## Scope and identity

- Neon project: `green-fog-86335253` (`sri-global-income-engine`)
- Test branch: `sri-schema-validation-2026-12-27`
- Test branch ID: `br-sweet-water-bnqo1p40`
- Parent: production branch `br-round-dust-bnredzq9`
- PostgreSQL: `18.7`
- Database: `neondb`
- Branch state: ready; not default; not protected.
- The branch is a child of production and therefore is a point-in-time copy, not a clean empty database.

## Observed schema

The test branch exposes 28 public base tables. The following critical tables and columns were confirmed through `information_schema.columns`:

- `client_enquiries`: required `name`, `service`, `language`, `topic`, `goal`, `word_count`, `deadline`, `budget`, `sources`, `notes`, `status`, and `consent_at`; `email` and `phone` are nullable. `consent_at` is NOT NULL and has no default.
- `audit_events`: `actor_id` is nullable; `event_type`, `target_type`, and `target_id` are required; `metadata` defaults to an empty JSON object.
- `orders`: required buyer/seller/listing IDs, quantity, unit and total minor-unit amounts, currency, and status; delivery and customer-acceptance reference/timestamp columns are present and nullable.
- `paid_orders`: requires order ID, amount in minor units, currency, payment ID, UPI reference, screenshot URL, and customer-consent boolean; verification status defaults to pending. This table's presence does not prove a payment is verified.
- `yatharth_accounts`, `yatharth_account_registry`, and `yatharth_account_events` are three separate objects and must not be conflated.

No public table named `schema_migrations`, `migrations`, or `schema_version` was found.

## Row-count snapshot

| Table | Rows |
|---|---:|
| accounts | 0 |
| audit_events | 0 |
| client_enquiries | 0 |
| orders | 0 |
| paid_orders | 0 |
| yatharth_accounts | 1 |
| yatharth_account_registry | 1 |
| yatharth_account_events | 1 |

The three Yatharth rows are existing system/seed state; they are not customer, enquiry, order, or income evidence. Unknown business metrics remain NOT VERIFIED, not zero by inference.

## API contract implications

1. Enquiry creation must always supply an explicit consent timestamp because `client_enquiries.consent_at` is NOT NULL with no default. A UI checkbox alone is not durable evidence unless the API persists consent and timestamp.
2. The API must match the exact required enquiry fields and accepted types. `word_count` is stored as text in this schema; API validation should not silently assume an integer database column.
3. Audit-event writes may omit `actor_id` only when the event is genuinely unauthenticated; event type, target type, and target ID remain mandatory.
4. Payment-proof capture must not mark an order paid merely because a screenshot or UPI reference exists. `paid_orders.verification_status` defaults to pending; verified status needs independent evidence and an authorized verification actor/process.
5. Delivery and customer acceptance are distinct. A delivery timestamp/reference is not proof of customer acceptance.
6. Yatharth account registry tables represent distinct models. API routes must declare which model they read/write and must not imply independent verification from a seeded row.

## CI evidence

For commit `0610dffaadecb6eaa834d87388ffc96dbc8adfec`, GitHub returned completed-success workflow runs, including `Shirmani Social API — Node CI`. Its job `Node.js tests and syntax check` completed successfully: dependency installation, server test suite, and entrypoint syntax check all reported success. Other repository-wide security/verification workflows also reported success.

These CI results do not establish database integration success, a clean-install migration, live Render connectivity, customer delivery, or settled income.

## Remaining blockers

- The test branch is not clean/empty; it inherits production snapshot state and already contains the candidate schema.
- No migration ledger table or verified migration runner exists on this branch.
- A clean disposable PostgreSQL 18 installation test is still required before claiming baseline reproducibility.
- API tests must run against a disposable database and verify enquiry consent, audit writes, order/payment-proof states, delivery vs acceptance, and Yatharth route semantics.
- The full canonical baseline and the two distinct files numbered `004` still require explicit review and an unambiguous migration manifest.
- No production migration, merge, deploy, outreach, payment action, or customer data write is authorized by this report.

## Next safe gate

Prepare a reproducible, disposable PostgreSQL 18 test target with no inherited application data, then test the proposed migration sequence and API contract there. Do not migrate production. Do not add a new Neon branch unless its cost/plan impact is confirmed acceptable.
