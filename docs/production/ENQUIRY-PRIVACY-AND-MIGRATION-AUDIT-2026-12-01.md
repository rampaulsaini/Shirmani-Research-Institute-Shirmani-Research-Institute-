# Enquiry privacy and database migration audit

Date: 2026-12-01
Status: audit record and release gate only. This document does not claim that a privacy workflow, retention schedule, migration, or production test has been implemented.

## Scope inspected

Read-only inspection of:

- `server/src/index.js`
- `server/sql/schema.sql`
- `server/sql/migrations/002_platform_hardening.sql`
- `server/sql/migrations/003_private_income_proof.sql`
- `server/sql/migrations/004_delivery_acceptance_evidence.sql`
- `server/sql/migrations/004_yatharth_genesis_account_registry.sql`
- `server/sql/migrations/005_yatharth_public_verification.sql`
- `server/package.json`
- `server/README.md`
- `server/test/public-platform-contract.test.js`
- `server/test/income-first-sale-gate.test.js`

No database connection, customer record, secret, or production write was used.

## Confirmed implementation facts

1. Public `POST /api/enquiry` requires explicit consent, validates contact details, rejects a populated honeypot, rate-limits submissions, deduplicates matching enquiries within 24 hours, stores the enquiry in `client_enquiries`, and writes a PII-excluding audit event.
2. The response explicitly says no order or payment was created. The enquiry record is a lead, not a sale.
3. The owner inbox is a protected read route. The inspected code does not expose a public-enquiry deletion or redaction route.
4. `privacy_requests` is created in migration 002 with a mandatory `account_id` foreign key. The current privacy-request API requires authentication and inserts requests for the authenticated account. This does not provide a request path for a person who submitted a public enquiry without an account.
5. `client_enquiries` stores contact details and enquiry brief fields with `consent_at`, `created_at`, and `updated_at`. The inspected schema does not define an enquiry-specific retention deadline, redaction timestamp, or deletion workflow.
6. The payment webhook remains deliberately fail-closed with HTTP 503 until a provider-specific signature verifier and idempotency ledger are configured. This is a safety control and must not be bypassed.
7. Existing sale-gate tests primarily assert source-code contracts and schema fragments. They do not establish live PostgreSQL persistence, owner access isolation, retention expiry, or deletion behavior.
8. `server/package.json` exposes start/check/test scripts but no migration command. `server/README.md` directs operators to apply `sql/schema.sql`; migration 002 describes itself as deployment-gated and says it is applied after the schema.
9. The migration directory contains two distinct files beginning with `004_`: delivery/acceptance evidence and Yatharth Genesis account registry. No migration ledger or deterministic migration runner was identified in the inspected package/scripts/search. This is a sequencing ambiguity, not proof that either migration has already been applied or failed.

## Required decisions before implementing retention

Do not invent a retention period or silently delete customer records. Before a production retention job is enabled, an authorized policy owner must approve:

- retention period and the event from which it is measured (submission, last customer interaction, closure, or another defined event);
- separate treatment of active quotes, accepted work, disputes, tax/accounting evidence, and legal holds;
- whether deletion means hard deletion or redaction/pseudonymization, including treatment of backups and private object storage;
- an identity-verification process for unauthenticated enquiry submitters that does not expose whether an email/phone exists in the database;
- request status, response-time target, reviewer permissions, audit evidence, and appeal/escalation route;
- customer-facing privacy notice wording and the actual operational contact channel.

A contact string supplied in a deletion request is not, by itself, proof that the requester controls that contact channel.

## Safe implementation sequence

1. Inventory deployed database migration state using a read-only connection and approved operator access. Do not apply or replay migrations during this audit.
2. Choose and document one canonical migration ordering strategy. Resolve duplicate `004_` numbering only after comparing deployed state and all consumers; do not rename or reorder applied migrations.
3. Add a migration ledger/runner only if the deployment architecture requires it, with immutable migration identifiers, checksums, transactional application where supported, and a dry-run/status mode.
4. Design an enquiry-specific privacy-request record that can reference a `client_enquiries` row without storing unnecessary duplicate contact data. Store verification evidence as a minimal event, not raw OTPs or identity documents.
5. Add owner/reviewer-only transitions for verify, approve/reject, redact/delete, and completion. Enforce authorization and state transitions server-side; log metadata without logging PII.
6. Add retention scheduling only after the policy is approved. Default to no destructive action when the deadline, legal-hold status, identity, or migration state is ambiguous.
7. Add isolated PostgreSQL integration tests for consent, persistence, deduplication, non-owner denial, requester verification, request lifecycle, redaction/deletion, legal hold, backup caveats, and retention boundary dates.
8. Keep payment provider integration separate. A privacy request must never mutate payment verification, order status, delivery evidence, or accounting records.

## Release gates

- [ ] Approved retention and deletion policy recorded.
- [ ] Deployed migration state inventoried read-only.
- [ ] Migration ordering conflict resolved without replaying or renaming applied migrations.
- [ ] Enquiry submitter identity verification designed and tested.
- [ ] Enquiry privacy-request workflow implemented with least-privilege access.
- [ ] Redaction/deletion behavior and legal/financial record exclusions tested in isolated PostgreSQL.
- [ ] Retention scheduler tested in dry-run mode before any destructive mode is enabled.
- [ ] Public privacy notice matches the actual operational workflow.
- [ ] No production deployment or customer-data mutation until all relevant gates pass.

## Current release decision

**HOLD public enquiry scale-up and automatic deletion.** The existing consent-gated intake and owner-only inbox are useful foundations, but an enquiry-specific privacy lifecycle and an approved retention schedule are not evidenced. Keep payment webhook fail-closed. This audit is documentation only and does not change runtime behavior.
