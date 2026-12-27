# SRI Neon Database Schema Audit — 2026-12-27

**Status:** INTERNAL TECHNICAL AUDIT — REVIEW DRAFT ONLY  
**Target project selected by owner:** Neon project `green-fog-86335253`, branch `production`  
**Production database changes:** NONE  
**Schema or migration executed:** NO  
**Deployment or merge:** NO

## 1. Verified target state

A read-only inspection of Neon project `green-fog-86335253` found:
- Branch `production` exists, is the default branch, and reports ready.
- PostgreSQL version reported: 18.7.
- Database `neondb` contains zero application tables at the time inspected.
- No application schema or migration was applied during this audit.

This confirms the selected Neon branch is provisioned, not that the SRI application is connected or operational.

## 2. Canonical schema findings

File inspected: `server/sql/schema.sql`  
Blob SHA observed: `7243c1a1eccd00b784ab8f046e1969624e37207b`  
Length: 593 lines.

The file contains repeated table-definition groups. These 13 table names each have three `CREATE TABLE IF NOT EXISTS` declarations:
- follows
- comments
- reactions
- notifications
- media_assets
- ai_agents
- ai_task_events
- privacy_requests
- verification_evidence
- course_enrollments
- work_orders
- disputes
- verification_reviews

The repeated groups occur around lines 144–284, 291–431, and 453–593. The latter two groups repeat earlier table definitions rather than introducing distinct table names.

The file also contains visibly orphaned SQL fragments:
- Around line 284, a closing `),` is followed by payment-related column declarations beginning with `payment_id` and `upi_ref`, without a corresponding `CREATE TABLE paid_orders (` header.
- Around line 431, another closing `),` is followed by `customer_consent` and `verification_status` fragments, again without a corresponding table header.
- The fragments are not a valid standalone SQL statement sequence and appear to be accidental partial insertions into the repeated schema.

These are source-level defects. A live database parser test was not run against Neon because no schema was to be applied.

## 3. Existing migration separation

The repository contains a separate complete payment-proof migration:
- `server/sql/migrations/003_private_income_proof.sql`
- It defines `paid_orders` as a complete table, including order reference, amount, currency, payment identifiers, private evidence locator, consent, and verification fields.
- It expects the canonical baseline schema and migration 002 to have been applied first.

The separate delivery/acceptance migration:
- `server/sql/migrations/004_delivery_acceptance_evidence.sql`
- Adds delivery and explicit customer-acceptance references/timestamps to `orders`.

Migration 002 creates additional hardening tables and references baseline tables such as `accounts` and `ai_tasks`. The full dependency order and compatibility still require isolated validation.

## 4. Important distinction: Render build failure

The previously observed Render deployment configuration runs:
```sh
cd server && npm install --omit=dev
npm start
```

The malformed SQL is a serious database-schema defect, but there is no evidence that it caused the historical Render build failure. The recorded Render build failure has no accessible detailed log in the inspected retention window. Do not present the SQL defect as the proven Render build root cause.

## 5. Safe remediation plan — not yet executed

1. Preserve the current `main` schema unchanged.
2. Build a separately reviewed canonical baseline schema in a draft branch. Remove accidental duplicated blocks and orphaned fragments; do not casually remove intended platform tables.
3. Keep payment proof and delivery/acceptance structures in their versioned migration files rather than splicing fragments into the baseline.
4. Validate the proposed baseline and migrations against a disposable local PostgreSQL instance or isolated disposable database, never the selected production branch.
5. Add automated schema checks for syntax, duplicate declarations, dependency order, and migration idempotency where applicable.
6. Review API startup/database initialization behavior and confirm the exact migration runner before any deployment.
7. Only after passing isolated tests and explicit production approval, plan a controlled backup-and-migration procedure.

## 6. Connection status — not verified

GitHub code search found no references to `NEON_PROJECT_ID` or `NEON_API_KEY` in indexed repository code. This does not prove that the secrets are unused; they may be consumed by workflow settings or external configuration.

The Render service has a `DATABASE_URL` environment-variable key, but its value was not read. Its target hostname/project association remains unverified. No secret values were accessed or disclosed.

## 7. Release decision

**NOT READY for production schema application.**

Reasons:
- Canonical schema contains repeated table declarations and orphaned SQL fragments.
- Zero application tables currently exist in the selected Neon database.
- Migration execution order has not been validated end-to-end.
- Render-to-Neon connection has not been verified.
- No isolated PostgreSQL migration test has been run.

This document records source inspection only. It is not evidence of a successful migration, live API, customer delivery, payment, or verified income.
