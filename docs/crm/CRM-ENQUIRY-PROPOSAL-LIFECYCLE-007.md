# CRM enquiry and proposal lifecycle — migration 007

## Scope

This increment adds owner-only enquiry status history and versioned service proposals.

It does **not**:
- send email, SMS, WhatsApp, or other customer messages;
- create marketplace or service orders;
- collect or verify payments;
- schedule or deliver reminders;
- independently verify customer acceptance.

Every proposal share/acceptance transition is recorded as an owner-attested event with an evidence reference. An evidence reference is an audit pointer, not independent proof by itself.

## Database prerequisites

Migration `server/sql/migrations/007_crm_enquiry_proposal_lifecycle.sql` requires the deployed PostgreSQL database to already contain:
- `public.client_enquiries`
- `public.accounts`

The migration checks these prerequisites and aborts if either is absent. Apply it only after confirming the deployed database's actual schema and migration history, and after taking a verified backup. Do not blindly run `server/sql/schema.sql`: the canonical file has previously been found to contain malformed SQL fragments and duplicate table definitions; that separate baseline issue must be repaired and validated before any fresh-database installation.

Migration 007 is transactional. It creates:
- `client_enquiry_events`: append-only status transition history with actor, note and timestamp;
- `service_proposals`: versioned scope, deliverables, price, deadline, revision count, payment terms and evidence-gated status.\n- `service_proposal_events`: immutable status-transition history for proposals.\n\nDatabase triggers reject UPDATE/DELETE operations on both audit-event tables; history is append-only at the database layer.

## Owner API

All routes require a valid bearer token and the configured owner identity.

- `GET /v1/owner/enquiries/:id/events`
- `PATCH /v1/owner/enquiries/:id` — status and optional note; invalid transitions return 409.
- `POST /v1/owner/enquiries/:id/proposals` — creates a draft proposal. `amount_minor` is the smallest currency unit (for INR, paise); zero is permitted for explicitly free work.
- `PATCH /v1/owner/proposals/:id` — controlled state transitions.\n- `GET /v1/owner/proposals/:id/events` — proposal history.

Proposal lifecycle:
`DRAFT → READY_TO_SHARE → SHARED → ACCEPTED | DECLINED`, with `WITHDRAWN` available before a terminal decision.

- `READY_TO_SHARE` means the draft is prepared; it does not mean a message was sent.
- `SHARED` requires an owner-supplied `shared_evidence_reference`; this is an owner-attested record of sharing.
- `ACCEPTED` requires an owner-supplied `acceptance_evidence_reference`; it is not independent verification.
- Enquiry status advances to `quote_sent` only when the proposal is marked `SHARED`, and to `accepted` only when the proposal is marked `ACCEPTED`.

## Release gates

Before deployment:
1. Validate the complete migration sequence against a copy of the actual deployed schema.
2. Run the PostgreSQL migration on a disposable database and test rollback behavior.
3. Run `npm test` and `npm run check`.
4. Add authenticated integration tests for owner/non-owner access, invalid IDs, concurrent proposal version creation, invalid transitions, and transaction rollback.
5. Confirm no public route exposes customer contact data.
6. Keep the new routes unavailable in production until migration 007 is applied and the deployment's schema readiness check explicitly confirms both new tables.

## Follow-on work

A reminder queue should be a separate, consent-aware outbox with opt-out, idempotency, provider delivery receipts and a disabled-by-default sender. It must not be represented as active until a real provider is configured and delivery is tested.
