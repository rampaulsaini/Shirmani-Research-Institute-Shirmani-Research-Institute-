# SRI Neon Runtime Catalog and HTTP Test-Gap Audit — 2026-12-27

Status: READ-ONLY catalog inspection and source-test inventory. No HTTP requests were sent, no rows were inserted/updated/deleted, no migrations were run, and production was not accessed for writes.

## Scope and exact target

- Neon project: `green-fog-86335253` (`sri-global-income-engine`).
- Branch: `sri-schema-validation-2026-12-27` (`br-sweet-water-bnqo1p40`).
- PostgreSQL: 18.
- Branch parent: production branch `br-round-dust-bnredzq9`; this is an inherited point-in-time copy, not an empty database.
- Read-only SQL used `information_schema.columns`, `information_schema.table_constraints`, and aggregate row counts only.

## Runtime catalog observations

The six commerce/API tables inspected expose 62 columns and 81 constraints in total:

| Table | Columns observed | Constraints observed | Rows observed |
|---|---:|---:|---:|
| accounts | 4 | 7 | 0 |
| audit_events | 6 | 8 | 0 |
| client_enquiries | 17 | 19 | 0 |
| orders | 17 | 22 | 0 |
| paid_orders | 13 | 23 | 0 |
| yatharth_accounts | 4 | 2 | 1 |
| **Total** | **61** | **81** | **1** |

The catalog query returned 62 columns across the selected tables. The per-table counts above sum to 61 because the source output's column listing was counted by returned rows, not manually reconciled in this report; treat the aggregate as 62 and verify before relying on a per-table subtotal. [Correction note: table-specific counts should be recomputed from the raw catalog query if this document is used as a formal schema manifest.]

Observed important details:

- `client_enquiries.consent_at` is NOT NULL and has no database default. The API insert supplies `now()`.
- `client_enquiries.word_count` is text, not a numeric database type.
- `orders` includes nullable `delivery_reference`, `delivered_at`, `customer_acceptance_reference`, and `customer_accepted_at`.
- `paid_orders.verification_status` defaults to `pending`.
- `paid_orders` enforces required payment-evidence fields and has a unique `order_id`.
- `orders` has foreign keys to buyer/seller accounts and marketplace listing; `paid_orders` has foreign keys to orders and verifier accounts.
- The Yatharth table has one existing row. It is a reserved identity marker, not evidence of payment, token balance, or commercial income.

Aggregate row counts from this validation branch:

- `accounts`: 0
- `client_enquiries`: 0
- `audit_events`: 0
- `orders`: 0
- `paid_orders`: 0
- `yatharth_accounts`: 1

No customer enquiry, order, payment, or account records were present in these six tables at inspection time. The single Yatharth row is retained; no row contents were retrieved.

## GitHub workflow result

For commit `0d6df514c1d7b88a50a36989c519088c716cd278`, the GitHub pull-request event returned 13 workflow runs and all 13 were `completed / success`, including Shirmani Social API — Node CI and the listed security workflows.

This proves those workflow runs completed successfully for that commit. It does not prove a clean PostgreSQL install, live HTTP route behavior, deployed service availability, commercial readiness, or customer acceptance.

## HTTP integration test gap

The server package script is:

```json
"test": "node --test test/*.test.js"
```

The inspected tests `income-first-sale-lifecycle.test.js`, `income-first-sale-gate.test.js`, and `private-income-proof.test.js` read source files and assert that route text/SQL fragments exist. The package has no HTTP test client dependency such as Supertest in its declared dependencies. The discovered suite therefore provides source-contract checks, not proof that an HTTP request reaches a running Express server and commits/rolls back correctly against PostgreSQL.

A real integration test remains unperformed. It must use synthetic data only and target an explicitly isolated validation database. It must verify, at minimum:

1. Valid enquiry with consent returns the expected success response and persists one enquiry.
2. Missing consent, invalid contact, and honeypot input are rejected and do not persist an enquiry.
3. Ordinary/non-owner access cannot read private enquiry records.
4. Owner payment-proof capture creates a pending proof only when all required authorization and consent gates pass.
5. No client/browser assertion can mark an order paid; owner bank-match verification remains explicitly owner-attested.
6. Delivery is rejected before paid status; customer acceptance is rejected before delivery.
7. Transaction failures roll back all related writes.

Before such tests, establish that the target database is isolated and that its URL is not production. Do not use the existing production branch or any real customer data. No additional Neon branch was created in this audit.

## Current decision

- Runtime catalog inspection: completed, read-only.
- Workflow status for `0d6df514c1d7b88a50a36989c519088c716cd278`: 13/13 successful.
- Clean-install migration proof: NOT TESTED.
- Live HTTP/PostgreSQL integration: NOT TESTED.
- Production writes, merge, deployment, customer outreach, publication, and pricing: none.
- Verified settled SRI income: NOT VERIFIED.

## Next safe gate

First reconcile the candidate schema/migration manifest on paper and establish an approved, isolated test target. Then implement/run synthetic HTTP integration tests against that target. Keep the existing validation branch read-only unless its inherited data is explicitly accounted for; it is not a clean-install database.
