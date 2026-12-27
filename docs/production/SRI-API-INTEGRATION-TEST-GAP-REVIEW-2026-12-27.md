# SRI API Integration-Test Coverage Gap Review — 2026-12-27

**Status:** READ-ONLY REVIEW NOTE — no API, database, deployment, customer, or production changes.

## Evidence reviewed

- PR: #4048, branch `work/sri-neon-schema-audit-2026-12-27`.
- Latest audited commit before this note: `c9ac9a08047e6b0cf0dccaf9c71f309e47c3850b`.
- GitHub Actions for that commit: all 13 returned workflow runs are now completed successfully.
- `Shirmani Social API — Node CI` completed successfully. Its job installed server dependencies, ran `npm test`, and ran the server syntax check.
- Existing test files reviewed: `server/test/health.test.js`, `server/test/enquiry-validation.test.js`, `server/test/deployment-contract.test.js`, `server/test/syntax.test.js`, and `server/test/governance-policy.test.js`.
- Migration-order evidence is recorded in `docs/production/SRI-MIGRATION-ORDER-REVIEW-2026-12-27.md`.

## What the current Node tests establish

- The server entry point parses under Node.
- Selected route declarations and readiness/status boundaries are present in source.
- The enquiry email validator accepts and rejects the listed examples.
- Payment webhook remains fail-closed in the source contract.
- Deployment configuration template keys exist without embedding the scanned credential patterns.
- Governance policy exports the expected bounded-authority declarations.

These tests are useful source/contract checks. A passing CI result does not by itself prove live HTTP behavior or successful database-backed customer workflows.

## Important coverage gap

The reviewed Node tests do not start the Express server against PostgreSQL and do not exercise the full route lifecycle with synthetic database records. In particular, this review did not find tests proving, end-to-end:

1. enquiry POST → consent timestamp persisted → owner retrieval;
2. owner authentication and authorization on payment-proof submission;
3. pending payment proof → owner verification → order state transition, including rollback on failure;
4. paid order → delivery evidence → separate customer-acceptance evidence;
5. invalid, duplicate, replayed, or unauthorized requests fail safely;
6. database outage and missing-table behavior under actual HTTP requests.

This is a bounded review of the named test files, not a claim that no other test exists anywhere in the repository.

## Database validation boundary

The migration-order review reports that the review-only candidate baseline plus migrations 002, 003, both 004 files, and 005 were applied twice on the existing Neon validation branch without SQL errors. It also reports 95/95 extracted SQL statements parsed under PostgreSQL `EXPLAIN` after positional parameters were replaced with NULL and dynamic WHERE interpolation was removed.

That is repeatability and static SQL-resolution evidence for that branch. The branch was not an empty database, the API route handlers were not run end-to-end, and the exercise does not establish production readiness.

## Next safe validation sequence

1. Keep production untouched and do not merge or deploy this PR.
2. Use an already-authorized, disposable PostgreSQL test environment only after confirming no additional charge or resource impact.
3. Run the Express API test process against that test database with synthetic accounts and synthetic enquiry/order records only.
4. Add route-level integration tests for the six lifecycle cases above; use transaction rollback/cleanup and assert no real messages or payments are sent.
5. Test failure cases: missing schema, DB unavailable, invalid owner, duplicate proof, invalid private evidence locator, and failed order transition.
6. Record exact commit, PostgreSQL version, test command, test count, and results before any production decision.

## Truth boundary

- GitHub CI success is not a customer transaction.
- SQL apply/repeat and EXPLAIN are not API route integration tests.
- Owner-attested payment verification is not independent financial audit.
- No customer income, payment, delivery, or acceptance is established by this review.
