# SRI Neon Migration Order and API Contract Review — 2026-12-27

**Status:** REVIEW EVIDENCE ONLY — NOT APPROVED FOR PRODUCTION, NOT A MIGRATION RUNNER.

## Scope and safety boundary

- Neon project: `green-fog-86335253` (`sri-global-income-engine`).
- Untouched production branch: `production` / `br-round-dust-bnredzq9`.
- Disposable validation branch: `sri-schema-validation-2026-12-27` / `br-sweet-water-bnqo1p40`.
- PostgreSQL: 18.
- All SQL execution described below was confined to the validation branch.
- No production schema, data, secrets, deployment, or customer-facing service was changed.
- The validation branch is non-default and is not the production branch.

## Exact tested SQL sequence

The following six files were applied in this order to the validation branch, then the same sequence was applied a second time:

1. Review-only baseline: `server/sql/schema.review-candidate.sql` from `work/sri-neon-schema-audit-2026-12-27`.
2. `server/sql/migrations/002_platform_hardening.sql`.
3. `server/sql/migrations/003_private_income_proof.sql`.
4. `server/sql/migrations/004_delivery_acceptance_evidence.sql`.
5. `server/sql/migrations/004_yatharth_genesis_account_registry.sql`.
6. `server/sql/migrations/005_yatharth_public_verification.sql`.

All six files completed on the first pass and on the repeat pass without SQL errors. This is evidence of repeatability for this exact candidate and sequence on this test branch; it does not establish a production migration procedure.

## Validation branch results

- 28 public base tables and 1 public view.
- 34 foreign-key constraints.
- 41 check constraints.
- 0 unvalidated constraints.
- Required API tables were present, including `client_enquiries`, `orders`, `paid_orders`, and `yatharth_accounts`.
- Record counts: 0 enquiries, 0 orders, 0 payment proofs, 0 application accounts.
- One Yatharth Genesis registry row exists because the registry migration seeds the genesis reservation. This is not a customer, sale, or payment record.

## API SQL contract check

The current `server/src/index.js` was inspected. 95 distinct SELECT/INSERT/UPDATE/DELETE SQL statements were extracted from the source and checked with PostgreSQL `EXPLAIN` against the validation branch. For this static check, positional parameters were replaced with NULL and the dynamic `where` interpolation was removed.

**Result: 95/95 statements parsed and resolved against the validation schema.**

This checks SQL parsing and referenced database objects for those extracted statements. It does not execute route handlers, test real parameter values, prove authentication/CORS behavior, or prove that the deployed Render API connects to this Neon branch.

## Migration numbering issue — still open

The repository currently contains two migrations with the `004_` prefix:

- `004_delivery_acceptance_evidence.sql`
- `004_yatharth_genesis_account_registry.sql`

The tested order above is explicit, but a generic migration runner cannot safely infer an intended order from duplicate numeric prefixes alone.

### Proposed future numbering (not applied)

After reviewing all references and updating tests/docs together, a unique sequence could be:

- `004_delivery_acceptance_evidence.sql`
- `005_yatharth_genesis_account_registry.sql`
- `006_yatharth_public_verification.sql`

Do not rename files or add a runner until every repository reference is checked and a migration-history policy is agreed. The current server README describes applying `sql/schema.sql`; no verified automated migration runner was found in the inspected server setup.

## Remaining gates

1. Resolve duplicate migration numbering and define a durable migration ledger/runner.
2. Test the API process and route handlers against this disposable branch with safe synthetic data and no real customer data.
3. Verify Render's configured database target without reading or exposing secret values.
4. Re-run tests after any migration or API changes.
5. Obtain explicit approval before any production migration, deployment, merge, or customer-facing activation.

## Truth boundary

A successful SQL apply, repeat apply, EXPLAIN check, or GitHub CI result is not proof of production readiness, customer acceptance, payment processing, or independently verified income.
