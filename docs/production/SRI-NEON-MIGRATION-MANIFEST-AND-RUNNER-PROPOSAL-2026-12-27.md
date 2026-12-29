# SRI Neon Migration Manifest and Runner Proposal
Date: 2026-12-27
Status: REVIEW PROPOSAL ONLY — NOT APPROVED, NOT EXECUTABLE, NOT APPLIED TO PRODUCTION

## Safety boundary
- The Neon `production` branch is the protected primary database and must not be changed by this proposal.
- All validation must use a disposable Neon test branch or local disposable PostgreSQL database.
- No application startup path may apply migrations automatically.
- No deployment, merge, credential read, production write, customer outreach, payment action, or schema mutation is authorized by this document.
- Never put connection strings, tokens, passwords, customer data, payment evidence, or private object-storage locators in Git.

## Evidence reviewed
- Review candidate: `server/sql/schema.review-candidate.sql` on branch `work/sri-neon-schema-audit-2026-12-27`.
- Existing migration files: `002_platform_hardening.sql`, `003_private_income_proof.sql`, `004_delivery_acceptance_evidence.sql`, `004_yatharth_genesis_account_registry.sql`, and `005_yatharth_public_verification.sql`.
- API implementation: `server/src/index.js`; package scripts: `server/package.json`.
- Disposable Neon test branch currently reports PostgreSQL 18.7, 28 public base tables, and 1 public view. The two Yatharth registry migrations create separate tables: `yatharth_account_registry` / `yatharth_account_events` and `yatharth_accounts`.
- The test branch has system seed rows (including a reserved Yatharth identity); it has no customer enquiry or payment-proof rows.
- The test branch does not contain a migration ledger table. This is evidence that a durable migration ledger is not yet established there.
- GitHub Node CI run 308 reported the server test suite and entrypoint syntax check as successful. This does not prove database integration or production readiness.

## Proposed explicit migration order
Do not infer execution order from the numeric filename prefix alone. Preserve both existing `004` files; do not silently rename or discard either.

| Order | Stable migration key (proposed) | Existing source | Prerequisite |
|---:|---|---|---|
| 1 | `0001_baseline_schema` | `server/sql/schema.review-candidate.sql` (review candidate only) | Disposable empty PostgreSQL database |
| 2 | `0002_platform_hardening` | `002_platform_hardening.sql` | Baseline |
| 3 | `0003_private_income_proof` | `003_private_income_proof.sql` | Baseline + platform hardening |
| 4 | `0004_delivery_acceptance_evidence` | `004_delivery_acceptance_evidence.sql` | Orders table from baseline |
| 5 | `0005_yatharth_genesis_account_registry` | `004_yatharth_genesis_account_registry.sql` | Independent registry; review its seed semantics |
| 6 | `0006_yatharth_public_verification` | `005_yatharth_public_verification.sql` | Public verification registry |

This is a proposed canonical ordering, not a statement that these files have been renumbered or that this order has been approved. Before implementation, verify every dependency from a clean database and reconcile the baseline candidate against the complete canonical schema. The baseline candidate was extracted from a repeated/fragmented source and must not be promoted solely because the test branch accepted it.

## API-to-schema contract checks required
The current API source issues SQL against at least these objects and fields:
- `client_enquiries`: insert/read/export; columns include `name,email,phone,service,language,topic,goal,word_count,deadline,budget,sources,notes,consent_at,status,created_at,updated_at,id`.
- `audit_events`: insert with nullable `actor_id`, plus `event_type,target_type,target_id,metadata`.
- `accounts` and `profiles`: registration/login/owner identity.
- `orders`: `id,total_amount_minor,currency,status`, plus delivery and customer-acceptance evidence columns.
- `paid_orders`: payment evidence and verification columns, including `order_id,amount_minor,currency,payment_id,upi_ref,screenshot_url,customer_consent,verification_status,verification_method,verified_by,verified_at`.
- `yatharth_accounts`: `account_id,status,proof_hash,created_at` for the existing public verification endpoint.
- Other social API routes also reference `posts`, `self_interviews`, `follows`, `comments`, `reactions`, `notifications`, and related baseline tables. A focused income-only schema test is not sufficient to claim the entire API is compatible.

## Runner design requirements (future implementation)
1. Use an explicit, version-controlled manifest with stable unique IDs, exact source paths, SHA-256 checksums, prerequisites, and transaction policy.
2. Add a migration ledger (for example `schema_migrations`) recording migration ID, checksum, start/completion timestamps, runner version, and outcome. Reject an already-applied ID whose checksum changes.
3. Acquire a PostgreSQL advisory lock so two runners cannot apply the same migration concurrently.
4. Apply each transactional migration and its ledger success record in one transaction. Explicitly mark and separately handle any non-transactional migration; do not pretend it is atomic.
5. Fail closed on missing prerequisites, unknown migration files, checksum drift, duplicate IDs, SQL errors, or partial/ambiguous prior state.
6. Provide `status` / `plan` / `verify` operations before any `apply` operation. Default command must be read-only.
7. Do not run migrations during `npm start`, API boot, health checks, or ordinary deployment.
8. Require an explicit environment allow-list and a second deliberate confirmation for any future production apply. Production should be blocked by default in code and CI.
9. Never log SQL parameter values, connection strings, secrets, customer data, payment evidence, or private storage references.
10. Test clean install, repeat execution, interrupted transaction rollback, checksum drift rejection, missing dependency rejection, concurrent runner locking, and API contract tests on disposable PostgreSQL 18.

## API contract test cases required
- Enquiry: valid consented request inserts one lead; duplicate request behavior is deterministic; invalid consent/contact rejected; no order/payment is created.
- Owner inbox/export: unauthenticated and non-owner access denied; owner-only route requires configured owner identity.
- Payment proof: invalid/public evidence locator rejected; valid private locator remains pending; pending proof is not counted as income; duplicate payment identifiers rejected.
- Verification: only explicit owner bank-match confirmation changes proof state; transaction updates order and audit event consistently; rollback on invalid order state.
- Delivery: only paid order can be marked fulfilled; private evidence locator required.
- Customer acceptance: only fulfilled order can be completed; explicit customer confirmation and private evidence required.
- Readiness/status: database connection and required tables checked separately; no claim of income if no verified consented INR proof exists.
- Yatharth verification: endpoint only proves the reservation row; no wallet, token, funds, or legal-tender claim.

## Known issues / open decisions
- The canonical `server/sql/schema.sql` has repeated table blocks and orphan SQL fragments noted in the companion schema audit. Do not run it as-is without resolving and reviewing those fragments.
- Two migration files share the `004` prefix. This proposal uses unique manifest IDs but does not modify filenames.
- No durable migration runner or migration ledger was found in the reviewed branch.
- `003_private_income_proof.sql` assumes `orders` and `accounts` exist.
- `004_delivery_acceptance_evidence.sql` assumes `orders` exists.
- The baseline candidate's completeness and all API table/column compatibility remain to be proven from a clean database.
- The Yatharth registry migrations create two distinct registries with different purposes; whether both should remain is a product/schema decision requiring review, not an automatic cleanup.
- The Neon test branch currently has seed records. Repeatability must additionally be tested from a fresh empty disposable branch to distinguish schema creation from retained prior state.

## Acceptance gate
This proposal may move to implementation only after:
- a clean disposable PostgreSQL 18 database is created;
- the exact manifest order succeeds from empty state;
- second-run behavior and checksum enforcement are tested;
- API contract tests pass against that database;
- a reviewer confirms the baseline schema and Yatharth registry design;
- the PR review explicitly approves implementation.

Until then: NOT PRODUCTION READY. No production migration, merge, deployment, or customer-facing claim is authorized.
