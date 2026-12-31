# SRI VyaparOS — disposable PostgreSQL validation results

**Audit date:** 2027-01-01 (IST)  
**Code under test:** review branch commit `7211f2e47810fdbe3578fce47cdce29f51df1669`  
**Scope:** CI evidence only. No shared Neon, Render, or production database was used or changed.

## 1. PostgreSQL review gate — PASS

Workflow run: `53019900011`  
URL: https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/53019900011  
Workflow: `.github/workflows/vyaparos-postgres-review.yml`

Both independent PostgreSQL 16.16 disposable-container jobs completed successfully:

| Job | Candidate | Result |
|---|---|---|
| `disposable-postgres` | `server/sql/schema.review-candidate.sql` | PASS |
| `disposable-postgres-deduplicated-candidate` | `server/sql/review-candidates/schema.review-candidate.sql` | PASS |

Each job:
1. Starts its own PostgreSQL 16.16 CI service container with localhost-only test connection.
2. Applies its review-only baseline.
3. Applies migrations 002, 003, and 004 delivery/acceptance in the workflow's declared order.
4. Checks required `accounts`, `orders`, `paid_orders`, and `ai_agents` objects and four delivery/acceptance columns.
5. Replays the baseline and those migrations to check idempotent reapplication.
6. Runs `pg_dump` and restores into a fresh disposable database; checks table counts and the four seeded AI agents.
7. Stops and removes the PostgreSQL service container.

No Render/Neon connection string or production secret is used by this workflow. Job logs show the test connection points to the local CI PostgreSQL container.

### Candidate identities

- Minimal-fragment-removal candidate: `server/sql/schema.review-candidate.sql`, blob `c83944e40adfbdb694b8d24a2b86bd9a875f8c1c`.
- Deduplicated candidate: `server/sql/review-candidates/schema.review-candidate.sql`, blob at test time `37efe301603b824f38aaf1e99049d4e7c869fc5b`. Its header was subsequently corrected in a documentation-only commit; SQL body unchanged.

The two candidates are materially different. The second retains the first complete occurrence of repeated table definitions and removes malformed orphan payment fragments. Passing both is useful comparative evidence, not a decision that either candidate is the approved deployment baseline.

## 2. Yatharth SQL disposable review — PASS

Workflow run: `53019900008`  
URL: https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/53019900008

Both jobs passed:
- `genesis-registry`: applies the Yatharth account registry and public-verification migrations, verifies required registry objects and the reserved identity, then replays the migrations and checks idempotent seed records.
- `mudra-verification`: applies the Yatharth Mudra verification migration, checks tables/functions/triggers and a negative certificate-gate case, then replays the migration.

These are separate disposable PostgreSQL tests. They do not establish the complete cross-directory migration order or a single authoritative migration ledger.

## 3. Node API CI — PASS

Workflow run: `53019900027`  
URL: https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/53019900027

- Server test suite: 85 passed, 0 failed.
- Server entrypoint syntax check: passed.

This does not prove API/database integration for the accounting ledger. The accounting engine remains a pure module not connected to the runtime API or durable journal tables.

## 4. What is now verified

- Two review-only baseline candidates can be installed into fresh disposable PostgreSQL 16 databases.
- The selected baseline candidate can be followed by migrations 002, 003, and 004 delivery/acceptance.
- Required payment-proof and delivery/acceptance objects are present after those migrations.
- Replay of those idempotent scripts succeeds in the tested sequence.
- The tested schema can be dumped and restored to a fresh disposable database with the checks included in CI.
- Separate Yatharth SQL review workflows also pass.
- The Node API test suite passes at 85/85 on the tested code revision.

## 5. What remains unverified or out of scope

- Which exact database target the Render API's `DATABASE_URL` selects.
- Whether any operator manually applied SQL to a shared database in the past.
- An authoritative migration ledger with unique immutable IDs/checksums across both SQL roots.
- Resolution of the duplicate migration number 004 and the dependency relationship of the separate `database/migrations/` track.
- Failure-injection/rollback recovery, interrupted migration recovery, and restore of an actual production backup.
- PostgreSQL 18 compatibility (these review workflows used PostgreSQL 16.16).
- Business/membership tenancy, authorization, accounting periods, journal headers/lines, atomic durable posting, and API integration for VyaparOS.
- Customer acceptance, commercial readiness, or settled income.

## 6. Gate decision

**Review-only PostgreSQL baseline validation: PASS.**  
**Historical applied-migration reconciliation: NOT VERIFIED.**  
**Production/shared database application: NOT AUTHORIZED / NOT DONE.**  
**VyaparOS accounting persistence and commercial readiness: BLOCKED.**

No shared database, customer data, deployment, merge, pricing, or customer contact was touched. Continue with migration identity/dependency reconciliation and the remaining failure-recovery tests before proposing any shared schema action.
