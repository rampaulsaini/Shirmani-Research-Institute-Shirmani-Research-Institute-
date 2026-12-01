# Anonymous Enquiry Privacy and Retention Gate — 2026-12-01

## Scope

This is a source-level privacy gap assessment for the public service-enquiry path. It is not a legal opinion, a production database audit, or evidence that any live personal data currently exists.

## Verified implementation facts

- `POST /v1/enquiries` accepts public enquiries only when explicit consent is true and a valid email or phone contact is supplied.
- The endpoint stores contact details and enquiry content in `client_enquiries`, including `consent_at`, `created_at`, and `updated_at`.
- The response explicitly says that the enquiry is for human review and does not create an order or payment.
- `GET /v1/owner/enquiries` is protected by authentication and owner-only authorization.
- `privacy_requests.account_id` is non-null and references `accounts(id)`; the self-service privacy-request endpoints require an authenticated account.
- The inspected `client_enquiries` schema has no retention deadline, deletion-request token/hash, redaction timestamp, or expiry state.
- The source-level integration test exercises consent rejection, consented persistence, absence of order/payment creation, and owner-only access. It does not test anonymous-enquirer deletion or automatic retention cleanup.

## Blocking gap

A person who submits an enquiry without creating an account has no demonstrated self-service mechanism to locate, export, correct, or request deletion of that enquiry. The account-based privacy-request mechanism does not solve this case. No automatic retention/deletion job for `client_enquiries` was identified in the inspected source.

## Required design before reopening public enquiry

1. **Data minimization:** retain only fields needed to assess and respond to the requested service; avoid collecting sensitive or unnecessary material.
2. **Clear notice and consent:** explain purpose, fields, access, retention period, deletion request route, and that an enquiry is not an order or payment.
3. **Retention decision:** have the data controller explicitly approve a concrete retention period and any narrowly defined legal/financial exceptions. Do not invent a period in code.
4. **Anonymous request verification:** design a high-entropy, single-purpose, expiring verification token. Store only a cryptographic hash; do not expose enquiry IDs or contact details as authorization secrets. Consider email/phone verification without disclosing whether a record exists.
5. **Safe deletion/redaction:** implement a transactionally safe workflow with audit evidence that excludes enquiry content and contact details. Define whether deletion or irreversible redaction is appropriate for each field and exception.
6. **Abuse controls:** rate-limit requests, prevent enumeration, make tokens single-use, expire them, and avoid leaking personal data in logs or responses.
7. **Automated retention:** implement a tested scheduled job only after the approved retention policy exists. It must be idempotent, bounded, observable, and tested against synthetic data.
8. **Owner workflow:** provide an owner-only queue for exceptional requests and a recorded completion status, without making the owner inbox public.
9. **Tests:** cover valid/invalid/expired/reused tokens, wrong contact verification, enumeration resistance, deletion/redaction, retention expiry, audit-log minimization, and rollback on database failure.
10. **Release gate:** run disposable PostgreSQL integration tests and a privacy/security review; only then consider reopening public enquiry. Production migration and deployment remain separate, explicitly reviewed steps.

## Current release decision

**Public enquiry remains closed on the buyer-facing entry page.** Do not collect new enquiries, enable checkout, or claim autonomous sales until the above gates are implemented and tested. CI success is not production validation, and a privacy request marked "requested" is not proof that deletion has been completed.

## Evidence boundary

Inspected source: `server/src/index.js`, `server/sql/schema.sql`, `server/test/enquiry-postgres.integration.js` on the PostgreSQL integration-test branch. This assessment is source-level only; it does not inspect production records, provider retention, backups, logs, or deployed environment configuration.
