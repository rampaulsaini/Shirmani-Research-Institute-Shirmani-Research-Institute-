# SRI API Test-Harness Feasibility Note — 2026-12-27

**Status:** READ-ONLY DESIGN FINDING — no application code, database, deployment, customer, or production changes.

## Evidence inspected

- Commit under review: `0d6df514c1d7b88a50a36989c519088c716cd278`.
- `server/src/index.js` constructs the Express application and PostgreSQL pool at module scope, then unconditionally calls `app.listen(port, ...)` at the end of the module.
- `server/package.json` exposes `start`, `check`, and `test`; the test script is `node --test test/*.test.js`.
- The package manifest does not list a dedicated HTTP test client such as Supertest.
- The 13 workflow runs associated with the reviewed commit are all completed successfully, including the Node CI workflow.

## Consequence

The current entry point is not cleanly importable by an HTTP integration-test process: importing it also starts a listener. The application and pool are not exported as a testable factory or dependency-injected instance. Existing green CI therefore remains source/contract-test evidence, not route-level HTTP plus PostgreSQL evidence.

## Safe implementation design (proposal only)

1. Refactor server construction into an exported factory that accepts explicit configuration and an injected database pool; do not listen during module import.
2. Keep production startup in a separate guarded entry point that creates the real pool and calls `listen`.
3. Add an HTTP test client as a development-only dependency only after reviewing lockfile and CI effects.
4. Require an explicitly supplied test database URL and reject production-like database names/hosts by default. Tests must never fall back to `DATABASE_URL`.
5. Use synthetic identities and records only; isolate test rows and clean them up deterministically. No real email, messaging, payment, or external webhook calls.
6. Cover enquiry persistence/consent, owner authorization, payment-proof pending state, verification and rollback, delivery, customer acceptance, duplicate/replay rejection, and missing-schema/database-outage responses.
7. Keep Neon production untouched. Do not add another Neon branch or incur a paid resource without confirming plan/cost and obtaining authorization.

## Decision boundary

This note does not implement the refactor, install packages, connect to a database, run HTTP tests, or authorize a migration, merge, or deployment. The next code change should be a small, reviewable testability refactor on this draft PR branch, followed by CI-only tests that require no database credentials; live PostgreSQL integration remains separately gated.
