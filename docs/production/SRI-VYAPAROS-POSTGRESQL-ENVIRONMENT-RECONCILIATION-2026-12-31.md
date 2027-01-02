# SRI VyaparOS — PostgreSQL environment reconciliation follow-up

Date: 2026-12-31  
Branch: `review/sri-vyaparos-foundation-2026-12-31`  
Scope: read-only Neon catalog and repository-source reconciliation. No SQL was applied, no records were inserted, and no production configuration was changed.

## 1. Neon branch inventory

Read-only branch inventory for project `green-fog-86335253` returned two branches:

| Branch | Branch ID | State | Role |
|---|---|---|---|
| `production` | `br-round-dust-bnredzq9` | ready | primary/default branch |
| `sri-schema-validation-2026-12-27` | `br-sweet-water-bnqo1p40` | ready | non-primary validation branch, parent snapshot from 2026-12-27 |

### Production branch
Database `neondb`, PostgreSQL 18.7. Read-only `information_schema` query returned:
- application tables: 0
- `schema_migrations`: absent
- `drizzle_migrations`: absent

The Neon table listing returned no application tables or views. This is a statement about this exact branch/database at inspection time only.

### Validation branch
Read-only table inventory returned 29 public objects: 27 base tables and 2 views. It includes:
- Baseline platform objects such as `accounts`, `orders`, `audit_events`, `ai_tasks`, `client_enquiries`.
- `paid_orders`, whose columns and constraints are consistent with the shape in `003_private_income_proof.sql`.
- `orders.delivery_reference`, `delivered_at`, `customer_acceptance_reference`, and `customer_accepted_at`, with matching private-locator and timestamp-pair constraints consistent with `004_delivery_acceptance_evidence.sql`.
- `yatharth_account_registry` and `yatharth_account_events`, consistent with the Yatharth account-registry migration.
- `yatharth_accounts`, consistent with the separate public-verification migration.

The `audit_events.actor_id` column is nullable, consistent with the hardening migration's ALTER statement.

However, the validation branch has no identified migration-history table. Its current schema shape is evidence that corresponding structures exist, not proof of which exact migration files were applied, in what order, or by which mechanism. Exact applied migration history remains **NOT VERIFIED**.

## 2. Consequence for migration reconciliation

The prior audit's conclusion is refined:

- It would be inaccurate to say that no schema exists in every Neon environment.
- The inspected production branch currently has zero application tables.
- The non-primary validation branch has 27 tables and 2 views, including structures consistent with the existing 002, 003, 004 and 005 SQL files.
- No canonical migration ledger was found on either inspected branch.
- The source directory has two different files with prefix `004`; filename order alone cannot establish deployment order.
- The current checked-in `server/sql/schema.sql` remains structurally malformed at SHA `7243c1a1eccd00b784ab8f046e1969624e37207b`: orphaned payment fragments around lines 284–287 and 431–444, plus repeated table definitions. This baseline must not be applied to production.

## 3. Accounting readiness boundary

Neither inspected branch contains a business-tenant model, chart of accounts, journal headers, journal lines, or accounting periods. The existing ledger remains an in-memory domain prototype; no accounting persistence exists.

The canonical domain candidate remains `server/src/accounting/ledger.js`. The separate `server/src/vyaparos-ledger.js` remains a legacy prototype pending a repository-wide import/reference audit; do not delete it until that audit is complete.

The Node CI result is separate from SQL/database validation: run [52994410417](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/52994410417) passed 78 tests for the tested code revision, but did not parse or apply SQL.

## 4. Required next work — review only

1. Preserve checksums and identify every database/branch that may contain SRI platform data.
2. Recover deployment history from available CI/deployment records and operator records; do not infer exact migration IDs from table shape.
3. Draft a migration manifest with immutable unique IDs, checksums, dependency graph and explicit applied-state reconciliation. Preserve legacy filenames until historical state is proven.
4. Repair the baseline in a separate review-only change, without mixing payment-proof fragments into the base schema.
5. Validate the complete baseline and each migration on a disposable PostgreSQL environment with clean-install, upgrade, replay/idempotency and restore tests.
6. Only then draft business/membership tenancy and accounting persistence DDL.

## 5. Explicit non-actions

No SQL migration or schema change was applied to either Neon branch. No customer data was read or written. No production source file, branch setting, deployment, merge, pricing, or customer communication was changed. PR #4076 remains draft and unmerged.

**Status:** Production schema absent on inspected primary branch; validation schema exists but exact migration history is unknown; accounting persistence remains blocked; no commercial readiness or income claim is supported.
