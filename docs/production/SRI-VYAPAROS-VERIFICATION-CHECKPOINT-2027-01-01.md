# SRI VyaparOS — 2027-01-01 verification checkpoint

**Review branch:** `review/sri-vyaparos-foundation-2026-12-31`  
**Code revision tested:** `40e3f6da6160959b3127474f983d96582b152904`  
**Pull request:** #4076 — OPEN / DRAFT / UNMERGED  
**Scope:** CI and source-review evidence only. No shared database or production service was changed.

## 1. Confirmed CI results

| Gate | Workflow run | Result | Scope |
|---|---:|---|---|
| Node.js tests and entrypoint syntax | [53089673382](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/53089673382) | PASS | 90 tests passed, 0 failed; server syntax check passed |
| PostgreSQL 18 compatibility | [53089673361](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/53089673361) | PASS | PG18 disposable instance; review baseline, platform migrations, required objects/columns, replay, dump/restore |
| PostgreSQL review gate | [53089673416](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/53089673416) | PASS | PG16 disposable jobs: candidate A, deduplicated candidate B, migration manifest integrity, failure recovery |
| Yatharth SQL disposable review | [53089673393](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/53089673393) | PASS | Separate registry/public-verification and Mudra migration test databases |
| Workflow history integrity guard | [53089673370](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/53089673370) | PASS | Workflow definitions scanned for destructive run-cleanup actions |
| Supreme Security Code Scan | [53089673371](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/53089673371) | PASS | CodeQL JavaScript/TypeScript, Actions and Python jobs |
| Layered Security Baseline | [53089673387](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/53089673387) | IN PROGRESS at checkpoint | Static analysis job had not completed |

### Failure-recovery detail

The PostgreSQL 16 failure-recovery job injected a deliberate SQL error after the payment-proof table creation and after delivery/acceptance column changes. Both expected failures were observed; the transaction rolled back the tested schema effect; the unmodified migration was then retried successfully.

The workflow also applied platform-hardening migration 002 against a baseline that already contained its relevant tables/seed records. Its log explicitly notes that this is a no-op on that baseline and does not claim a novel-effect rollback test for migration 002.

### Currency export correction

The Node CI run includes the currency-separated exact minor-unit aggregation. The 90/90 tests passed. The API no longer emits one cross-currency INR aggregate. Amounts remain represented as exact minor units; no FX conversion or currency decimal formatting is inferred.

## 2. What these passes establish

- The selected review baseline candidates can be installed in disposable PostgreSQL test databases.
- The tested platform migration sequence works in disposable PostgreSQL 16 and 18.
- The tested baseline/migrations replay successfully and the included dump/restore checks pass.
- The manifest's immutable IDs, dependencies, exact-byte SHA-256 values, Git blob identities and tracked-SQL inventory pass its CI integrity gate.
- The selected in-memory accounting domain module and the API's currency-separated income aggregation pass the current Node test suite.

## 3. Remaining blockers — no production claims

1. The original `server/sql/schema.sql` remains malformed; the tested baseline is a review-only candidate, not an approved replacement.
2. The manifest remains `REVIEW_ONLY_NOT_EXECUTABLE`; it is not a migration runner and no migration-history table was installed.
3. Historical applied-migration state and the exact Render `DATABASE_URL` target remain NOT VERIFIED.
4. The accounting domain module is not wired into a customer-facing API and no durable journal tables exist.
5. Business ownership/membership, tenant authorization, open/closed accounting periods, immutable posted journals, atomic journal header/line posting, concurrency-safe idempotency and audit coupling remain to be implemented and tested.
6. No full application workflow, physical-device usability, accountant acceptance, tax/GST compliance or customer acceptance has been demonstrated.
7. No product price or commercial terms have been approved; settled SRI income remains NOT VERIFIED.

## 4. Safety boundary

No shared Neon/Render database was modified. No migration was applied to a shared environment. No production deployment, PR merge, public release, customer contact, offer, payment collection, or customer-data import was performed.

**Current classification:** Domain engine + currency export logic functionally tested in CI; selected review SQL candidates disposable-tested on PostgreSQL 16/18; accounting persistence/API integration NOT IMPLEMENTED; NOT COMMERCIAL-READY.
