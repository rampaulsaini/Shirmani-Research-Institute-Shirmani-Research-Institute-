# Public Enquiry Privacy Lifecycle Gate — 2026-12-01

## Status

**BLOCKED — design and implementation evidence are incomplete.** This document is an engineering release gate, not a legal opinion or a claim of regulatory compliance.

No public enquiry intake, customer-data automation, or unattended sales flow should be enabled until every required control below is implemented and tested. Existing enquiry endpoints must not be treated as a completed privacy workflow.

## Verified source facts (main branch inspected 2026-12-01)

- `POST /api/enquiry` accepts public enquiries when explicit consent is true and writes contact and request fields to `client_enquiries`.
- The response says that an enquiry was saved for owner review and that no order or payment was created.
- The log explicitly reports owner notification as not configured.
- The schema stores name, email, phone, service, topic, goal, word count, deadline, budget, sources, notes, consent timestamp, creation timestamp, and update timestamp.
- The `privacy_requests` table requires an `account_id`; the current privacy request endpoints require authenticated accounts.
- No public, verifiable self-service privacy-request path for an unauthenticated enquiry was found in the inspected API routes.
- No explicit retention deadline, scheduled deletion/redaction process, or per-enquiry deletion status was found in the inspected schema and route code.
- The public endpoint's duplicate suppression is not a retention or deletion control.

These are source-inspection findings only. They do not establish what is deployed or what production data currently exists.

## Data lifecycle that must be implemented

1. **Before collection**
   - Publish a concise privacy notice identifying the operator, exact purpose, fields collected, retention rule, contact channel, and how to exercise access/correction/deletion requests.
   - Collect only fields required to scope and respond to the requested service.
   - Make optional fields genuinely optional; do not require budget, sources, or sensitive project details by default.
   - Record the exact notice version and consent timestamp with each enquiry.
   - Do not collect payment credentials, identity documents, health data, or other sensitive data in free-text enquiry fields.

2. **At collection**
   - Use TLS, server-side validation, abuse controls, and bounded field lengths.
   - Do not expose enquiry identifiers as authorization tokens.
   - Do not put contact data, notes, or request content into application logs, workflow artifacts, public repositories, analytics, or email subjects.
   - Confirm clearly that an enquiry is not an order and does not create a payment obligation.

3. **Access and correction**
   - Provide a customer-verifiable request path for both account holders and people who submitted an enquiry without an account.
   - Verify control of the original contact channel using a short-lived, single-use challenge before disclosing or changing personal data.
   - Never reveal whether a particular email address or phone number has an enquiry before verification.
   - Rate-limit challenges, store only appropriately protected challenge material, expire it, and prevent replay.

4. **Deletion and redaction**
   - Support verified deletion requests for unauthenticated enquiries as well as account-linked requests.
   - Define and document what is deleted, what is irreversibly anonymized, and what must be retained for a separately documented legal/accounting/security reason.
   - Do not delete a paid-order or accounting record merely because an enquiry is deleted; define a minimal separation between operational enquiry content and legally necessary transaction evidence.
   - Remove or redact copied data in exports, queued jobs, backups, email notifications, and third-party processors according to a documented deletion schedule.
   - Record a minimal deletion receipt without retaining the deleted contact data or original free text.

5. **Retention and automatic cleanup**
   - A retention period must be selected and approved before public collection is re-enabled. Do not invent a period in code.
   - The policy must separately define periods for: unqualified enquiries, declined/closed enquiries, active quotes, accepted orders, verified payment evidence, security/audit records, and backups.
   - Implement an idempotent scheduled cleanup job with dry-run mode, bounded batches, metrics, retry handling, and a verifiable deletion report.
   - Exclude records under a documented legal hold or active dispute only through an explicit, audited exception with an expiry/review date.
   - Never allow a workflow to delete production data until retention policy, backup behavior, and recovery tests have been reviewed.

6. **Third-party processing**
   - Inventory every processor that receives enquiry or customer data (hosting, database, email, analytics, support, payment, AI model providers).
   - Document data fields sent, purpose, region, retention/deletion behavior, and whether the processor uses data for model training.
   - Do not send customer content to an AI provider unless the purpose is necessary, the provider configuration is reviewed, and the customer notice covers that processing.

## Release checklist (all required)

- [ ] Retention periods and exceptions explicitly approved and published.
- [ ] Privacy notice versioned and linked at the point of collection.
- [ ] Data minimization implemented and tested.
- [ ] Consent version and timestamp stored.
- [ ] Anonymous enquiry access/correction/deletion flow uses verified contact-channel control.
- [ ] Account privacy flow and anonymous enquiry flow have separate authorization tests.
- [ ] No account/enquiry existence leaks before verification.
- [ ] Deletion/redaction covers primary database, exports, queues, notifications, processors, and backup lifecycle.
- [ ] Scheduled cleanup has dry-run, idempotency, bounded batches, audit receipt, and recovery tests.
- [ ] Logs and workflow artifacts are checked for PII leakage.
- [ ] Disposable PostgreSQL integration tests cover consent, access, correction, deletion, expiry, replay, rate limits, and retention exceptions.
- [ ] Production deployment and database migration are separately approved and verified.
- [ ] Only after all gates pass may public enquiry intake be considered for re-opening.

## Current decision

**Keep public enquiry and payment intake closed on the new buyer-facing entry page.** Keep the API's existing consent and owner-review behavior fail-closed; do not imply it is a self-service privacy system. The product catalogue may list only offers that independently pass the commercial admission gate.

## Evidence boundary

A passing unit test, disposable PostgreSQL integration test, CI workflow, or source-code inspection is not proof of production deployment, actual deletion from backups/processors, customer acceptance, a credited payment, or legal compliance. Those require separate evidence.
