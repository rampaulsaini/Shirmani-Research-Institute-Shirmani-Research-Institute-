# Provider-neutral payment ledger — design review

Status: design only; not approved for implementation or production use.

## Why the current model is not ready

The current draft migration `003_private_income_proof.sql` creates `paid_orders` with a unique `order_id`, mandatory globally-unique `payment_id` and `upi_ref`, and a required screenshot locator. The current owner API also requires both `payment_id` and `upi_ref`, then copies the full order total into the payment row. This prevents multiple receipts/partial payments, makes non-UPI methods awkward or impossible, and can misstate the amount actually received. The current verification route records an owner bank-statement match; this is owner attestation, not an independent audit. The public webhook remains fail-closed and must stay that way until a provider-specific signed-event verifier and idempotency handling exist.

## Proposed data model (before implementation)

Use one row per actual receipt, not one row per order:

- `payment_receipts`: id, order_id, amount_minor actually received, currency, payment_method, provider_code, provider_reference (nullable), bank_reference (nullable), provider_event_id (nullable), private_evidence_locator (nullable), evidence_consent (boolean), verification_status, verification_method, verified_by, verified_at, created_at.
- Permit multiple receipts per order so split/partial payments can be recorded.
- Use a partial unique index for provider-scoped references, e.g. unique(provider_code, provider_reference) where provider_reference is not null; never require UPI UTR for cards, PayPal, bank transfer or cash.
- Scope webhook idempotency by provider and provider event ID. A missing reference must not silently become a synthetic payment identifier.
- Evidence locator must be optional when a provider's signed, independently verifiable event is the evidence; when supplied, enforce a private-only locator in both API and database. Evidence consent applies to customer-uploaded evidence and must not be represented as consent to unrelated processing.
- Keep provider webhook handling disabled until raw-body signature verification, amount/currency/order mapping, event replay protection, and negative tests are implemented.

## Settlement and income rules

- A receipt is not settled income merely because a record exists or a screenshot was uploaded.
- Only verified receipts matched to the order, in the same currency, count toward collected gross.
- Partial payment remains PARTIALLY_PAID. Mark an order paid only inside a transaction after the sum of eligible verified receipts reaches the exact order total. Lock the order row to avoid concurrent double settlement.
- Overpayment is an exception requiring review; do not silently mark it paid and discard the excess.
- Track refunds/chargebacks in a separate append-only `payment_adjustments` ledger with provider references and verification. Report gross receipts, refunds/chargebacks, fees/direct costs, and net separately.
- Never aggregate different currencies without an explicit, auditable FX conversion record.
- Owner bank-statement matching must be labelled OWNER_ATTESTED, not provider-verified or independently audited.

## API changes required together

The current `POST /api/owner/orders/:orderId/payment-proof`, verification endpoint, `/api/export-income`, `/api/status`, and their tests all read/write `paid_orders.payment_id/upi_ref/screenshot_url`. A schema-only change would break the application. The owner submission route currently copies the entire order total into a payment row rather than recording an amount actually received. `/api/status` filters verified income to INR, while `/api/export-income` currently sums all verified currencies and labels the total INR; a separate draft fix is tracked in PR #4027 and is not live. The export's `verification_basis` string also groups owner-attested bank matching with provider verification, although the webhook is deliberately fail-closed; these evidence classes must be reported separately. Update the schema, owner input validation, insert/query paths, exports, public status aggregation, audit events, and tests as one reviewed change set. Keep `/v1/payments/webhook` returning 503 until a real provider adapter is implemented and verified.

## Migration order and deployment gate

The repository currently has two files numbered `004`: delivery/acceptance evidence and Yatharth Genesis registry. There is also a `005_yatharth_public_verification.sql`. No authoritative migration runner or applied-migration ledger has been established. Before production use:
1. Define one canonical ordered migration manifest with unique IDs, dependencies, checksums, and applied status.
2. Preserve `004_delivery_acceptance_evidence.sql` at its current path for now: existing lifecycle tests read that exact path, and the file explicitly depends on migration 003. It currently has no explicit `BEGIN`/`COMMIT` wrapper, so test failure/partial-application behavior must be assessed before production use.
3. The other `004` file, `004_yatharth_genesis_account_registry.sql`, is a separate transactional identity registry. `005_yatharth_public_verification.sql` creates another table (`yatharth_accounts`) and does not reference the registry table or declare a dependency. These are not payment prerequisites and should be isolated from the first-income schema rollout until their overlapping Genesis identity purpose is reviewed.
4. Before renaming or re-numbering either Yatharth migration, prove from every target database's migration history that neither was applied; update all references/tests/runbooks atomically. Do not infer applied status from the currently empty Neon branch because Render's actual database target remains unknown.
5. Reconcile baseline schema, 002, 003, delivery/acceptance, and any intentionally retained Yatharth migrations in a disposable PostgreSQL database using an explicit manifest with unique IDs, dependencies, checksums, and applied status.
6. Run upgrade-from-empty and repeat/idempotency tests; verify rollback/recovery strategy. Update API and all dependent tests in the same reviewed branch.
7. Do not apply to production until the exact Render database target, backup/restore, migration ownership, and deployment plan are confirmed.

## Explicit non-goals

This design does not configure a payment provider, create a checkout, accept money, verify a bank account, claim a sale, or authorize production migration/deployment. No customer data or secrets belong in this document.
