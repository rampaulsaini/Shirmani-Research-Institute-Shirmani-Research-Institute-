# SRI Enquiry Route and Migration Transaction Review — 2026-12-27

Status: READ-ONLY source review. No API calls were sent to the live service, no database rows were changed, no migration was run, and production was not accessed for writes.

## 1. Two public enquiry routes are not behaviorally equivalent

Source inspected: `server/src/index.js`, blob `7ccd5ce96695bfb7be12faa0e8606e4781a49bf2`.

### `POST /api/enquiry`

- Requires consent, name, service, topic, accepted language, and valid email or phone.
- Uses a database transaction.
- Uses a PostgreSQL advisory transaction lock and checks for a matching enquiry in the preceding 24 hours.
- On a duplicate, returns the existing record and does not insert another.
- On a new enquiry, inserts `client_enquiries` and a minimal `audit_events` record in the same transaction.
- Returns `owner_notification: NOT_CONFIGURED`, `payment: PENDING`, and explicitly says no order/payment was created.
- The public showroom's current source-contract test expects this legacy endpoint.

### `POST /v1/enquiries`

- Requires consent, service, topic, accepted language, and valid email or phone.
- Does not require a non-empty name; the database currently permits an empty string for name.
- Inserts the enquiry directly using `pool.query`.
- Does not perform the 24-hour duplicate check.
- Does not append an `audit_events` record.
- Returns that the enquiry is awaiting human review and no order/payment was created.

### Finding

Both routes are consent-gated, but they differ in name validation, duplicate suppression, and audit trail. The currently documented showroom path is `/api/enquiry`, which has the stronger duplicate/audit behavior. Do not assume the newer `/v1/enquiries` route provides the same safeguards.

Recommended review decision (not implemented): designate one canonical public enquiry route and either make the other a compatibility wrapper to it or explicitly document their different guarantees. Add request-level tests for both routes before any merge/deployment decision.

## 2. Payment webhook remains deliberately disabled

`POST /v1/payments/webhook` currently returns HTTP 503 with `PAYMENT_PROVIDER_ADAPTER_NOT_CONFIGURED`. It explicitly states no payment event can mark an order paid until a provider-specific verifier and idempotency ledger exist.

Therefore:
- a browser redirect or customer screenshot cannot automatically mark an order paid;
- the current payment-proof route is an owner evidence workflow, not a connected payment provider;
- owner bank-statement matching remains owner-attested, not independent bank/provider verification.

## 3. Migration transaction styles differ

Source files and observed transaction wrappers:

| Migration source | Explicit BEGIN/COMMIT in file | Main behavior |
|---|---|---|
| `002_platform_hardening.sql` | No | Adds media, AI agent/event, privacy, and verification-evidence structures; inserts bounded agent registry rows |
| `003_private_income_proof.sql` | No | Creates private `paid_orders` proof ledger and index |
| `004_delivery_acceptance_evidence.sql` | No | Adds delivery/acceptance columns and recreates their checks |
| `004_yatharth_genesis_account_registry.sql` | Yes | Creates append-only identity registry, sequence, functions, triggers, view, and reserved identity/event |
| `005_yatharth_public_verification.sql` | Yes | Creates and seeds separate public verification marker table |

The two distinct migration files named `004` remain a naming collision. Neither should be dropped or silently overwritten.

### Runner design consequence

A runner that wraps every file in one outer transaction cannot blindly execute the two files that contain their own `BEGIN/COMMIT`: PostgreSQL transaction nesting is not a true nested transaction, and an inner `COMMIT` can end the runner's transaction. Conversely, applying the three unwrapped files without a transaction can leave partial DDL if a statement fails.

Before implementation, the migration manifest must state a normalized transaction policy per migration. Prefer removing embedded transaction control from runner-managed copies only after source review, or use an explicitly documented per-file execution mode. Do not mutate the canonical migration files as part of this audit.


## 3A. Baseline/migration overlap and prerequisites

A direct table-declaration comparison against the 24-table review candidate found:

- The baseline candidate already declares all five tables that migration 002 also declares: `media_assets`, `ai_agents`, `ai_task_events`, `privacy_requests`, and `verification_evidence`. Migration 002 uses `CREATE TABLE IF NOT EXISTS`, so these declarations do not add those tables when the candidate has already created them. Its remaining effects include indexes, idempotent agent seed rows, comments, and making `audit_events.actor_id` nullable.
- Migration 003 depends on baseline `orders` and `accounts`, and creates `paid_orders`.
- Migration 004 delivery depends on baseline `orders`; the candidate already includes the four delivery/acceptance columns, while this migration adds/re-adds the private-reference and paired-timestamp checks.
- Migration 004 Yatharth creates a separate registry, event log, sequence, functions, triggers, and view. It is not the same object as `yatharth_accounts`.
- Migration 005 creates the separate `yatharth_accounts` public marker table.

Thus, the proposed order must preserve both differently named 004 migrations and distinguish the Yatharth registry/event ledger from the public marker. The candidate-plus-migrations set is not equivalent to a clean install until this exact order and the final constraints/indexes have been executed on a fresh PostgreSQL database.

## 4. Runtime and workflow boundaries

- The validation branch is inherited from production and is not a clean empty database.
- No clean-install migration sequence has been run.
- No HTTP/PostgreSQL integration test has been run.
- The existing Node test script uses `node --test test/*.test.js`; the reviewed sale-gate tests assert source fragments and do not prove live HTTP/database behavior.
- For commit `8190a7c3d582f77dd29f25d42771b560056cee0a`, the latest workflow poll returned 14 runs: Node CI and two other runs completed successfully; 12 runs were still in progress. Do not report all workflows passed.

## 5. Safe next gate

1. Approve one canonical enquiry route and its exact validation/audit/deduplication contract.
2. Produce a stable, unique migration manifest with explicit dependency and transaction mode for each file.
3. Establish an isolated empty PostgreSQL test target, with cost and connection target confirmed before creating any new Neon resource.
4. Run clean-install, repeatability, and synthetic HTTP integration tests there.
5. Keep production untouched; do not merge, deploy, publish, set a sale price, or contact prospects based on these source findings.

Settled SRI income remains NOT VERIFIED.
