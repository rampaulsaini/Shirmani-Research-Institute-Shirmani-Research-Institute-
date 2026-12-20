# SRI PR #3796 — Release-blocker closure matrix

**Assessment date:** 2026-12-20  
**PR:** [#3796](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/pull/3796)  
**Reviewed head at assessment:** `6cd2f9b3e96d8959326c36482e00358d1aaf74b3`  
**Status:** Documentation-only readiness record. No production migration, deployment, payment activation, customer outreach, or real-customer evidence collection is authorized by this document.

## Decision

GitHub mergeability and passing CI demonstrate repository/test conditions only. They do not establish production readiness, genuine customer consent, customer identity, durable private evidence, or independent financial verification. Keep live customer/payment use disabled until the applicable blockers below are closed and reviewed.

## Closure matrix

| ID | Blocker | Evidence / current limitation | Required implementation | Minimum closure evidence | Status |
|---|---|---|---|---|---|
| RB-01 | Private evidence storage | `private://...` is a caller-supplied locator; no production binary upload, object existence check, ACL, retrieval authorization, durable checksum, retention/deletion, or malware scanning is established. The temporary-directory adapter fixture is test-only. | Implement a real private storage adapter with authenticated owner/order scoping, upload and retrieval authorization, content hash/size/MIME validation, retention/deletion controls, audit trail, and safe failure behavior. Select a provider only after separate authorization and privacy/data-location review. | Integration tests against an isolated provider/test bucket; cross-owner and cross-order denial; checksum round-trip; size/MIME rejection; deletion/retention tests; independent security review. | NOT IMPLEMENTED — BLOCKING |
| RB-02 | Customer identity and acceptance | The 72-hour one-time bearer token proves possession only. Manual out-of-band sharing does not prove recipient identity or verified email/phone ownership. | Decide and implement an approved recipient-verification channel. Bind the invitation to an immutable order-version snapshot; revoke on cancellation or any scope/price/deadline/revision change. Show the exact terms to the customer before acceptance. | Tests for wrong recipient, wrong order, expired/replaced/replayed token, order-version mismatch, cancellation, and delivery failure; evidence that the verified recipient saw and accepted the exact terms. | NOT IMPLEMENTED — BLOCKING |
| RB-03 | Customer payment-proof consent | The owner route accepts `customer_consent: true` and an owner-supplied locator. This is not customer-authenticated consent; the original enquiry consent is not automatically consent to a later payment-proof artifact. | Add an explicit customer-side consent action tied to the exact proof/artifact and order, or reclassify the field and every downstream aggregate/export/UI label as owner-recorded only. Do not expose it as independently verified customer consent. | API/UI tests proving consent provenance, order/proof binding, revocation/withdrawal behavior where applicable, and accurate public aggregate/export labels. | NOT IMPLEMENTED — BLOCKING |
| RB-04 | Payment reconciliation | `confirm_bank_match: true` is an owner attestation. It is not provider confirmation or an independent audit; earlier review noted the bank statement date/reference and reconciliation record were not fully persisted. | Persist a minimally sufficient reconciliation record: amount, currency, credited date, bank reference (appropriately protected), verifier, timestamp, source classification, and correction/reversal trail. Keep owner-attested and provider-verified states distinct. | Tests for exact amount/currency, duplicate references, mismatch, partial/duplicate/reversed payments, export-to-status reconciliation, and access control; manual reconciliation review. | PARTIAL — OWNER ATTESTATION ONLY |
| RB-05 | Customer-visible order terms | Earlier review found the acceptance experience did not show the complete quote terms before token submission; the token was not bound to an immutable displayed snapshot. | Present service description/scope, exclusions, INR amount and currency, due date, revision limit, delivery/acceptance process, and support/ refund/cancellation terms before acceptance. Store a versioned immutable snapshot/hash. | Browser/API tests that accepted snapshot equals the owner-approved quote and cannot silently change after invitation; customer-visible acceptance receipt. | NOT VERIFIED AT REVIEWED HEAD |
| RB-06 | Current-head verification | Historical CI run #157 passed 64 tests on an earlier commit; it is not evidence for a later HEAD. A previous audit of HEAD `6cd2f9b...` found 16 PR-triggered workflow runs completed successfully. | Re-run and record all required tests against the exact final candidate HEAD after each code change. Include real disposable PostgreSQL migration/lifecycle tests and security checks. | Green required checks tied to exact final HEAD SHA, test artifacts/logs, and review of skipped/optional checks. | RECHECK REQUIRED AFTER THIS DOC COMMIT |
| RB-07 | Operational controls and truthful reporting | No messaging provider, production storage provider, payment webhook, or customer identity-verification mechanism is selected/authorized in the PR description. | Keep production routes gated. Do not collect real customer evidence or enable payment flows until all relevant blockers close. Clearly label owner-attested vs customer-authenticated vs provider-verified evidence. | Release checklist signed by responsible human reviewer; production readiness evidence; rollback plan; explicit authorization for any provider, credentials, migration, deployment, or customer communication. | BLOCKED |

## Non-negotiable terminology

- **Owner-attested bank match** is not “provider verified” or “independently audited.”
- **Bearer-token possession** is not “verified customer identity.”
- **Owner-entered consent flag/reference** is not “customer-authenticated consent.”
- **A `private://` locator** is not proof that a private file exists, is retrievable, or is access-controlled.
- **CI PASS** is not production readiness, customer acceptance, or settled income.
- **Settled income** requires actual funds received and reconciled; leads, quotes, invoices, pending payouts, and test fixtures are not income.

## Safe implementation order

1. Keep production/customer/payment use gated.
2. Resolve RB-01 with a real private evidence provider and security review.
3. Resolve RB-05 and RB-02 together: immutable quote snapshot, customer-facing terms, verified recipient channel, token binding/revocation.
4. Resolve RB-03: customer-authenticated proof consent or explicitly owner-recorded classification throughout every public aggregate and export.
5. Complete RB-04 reconciliation and ensure JSON/CSV exports reconcile with status totals.
6. Re-run all required CI/security checks on the final exact HEAD; record reviewer findings.
7. Only after all gates are closed, seek explicit release authorization. This document itself grants no authorization.

## Scope and non-actions

This is a readiness/engineering record only. It does not create provider accounts, select or provision storage, add credentials, run migrations against production, enable webhooks, send messages, accept customer evidence, publish a listing, change pricing, deploy, or merge the PR.
