# Migration Discovery Addendum — 2026-12-25

Status: read-only source-search result; not a migration runner or approval.

## New repository evidence

- GitHub code search for `schema_migrations` returned no results.
- Searches for `migration runner` and `run migration` found no migration executor in the searched default-branch code.
- `server/package.json` scripts are only `start`, `check`, and `test`; no migration script is declared there.
- `server/src/index.js` `GET /api/init-db` (lines 614–621 at inspected commit `65aeb0dea93528a475906a6182b1b7009a01d2c8`) only checks whether `public.client_enquiries` exists via `to_regclass`. It does not execute SQL migrations. The message tells an operator to apply versioned migrations.
- The deployment runbook at the same commit documents applying only `server/sql/schema.sql`; it does not give a full versioned migration sequence.
- The Node CI workflow runs npm tests and a JavaScript syntax check. It does not start PostgreSQL or apply the SQL files.

## Updated conclusion

Migration execution is not demonstrated by the inspected application route, package scripts, runbook, or Node CI workflow. The search was scoped to GitHub code-search results and these inspected files; it does not prove that no external/manual deployment process exists.

The migration-order question remains HOLD. No database was queried, no SQL was run, and no production state was changed.
