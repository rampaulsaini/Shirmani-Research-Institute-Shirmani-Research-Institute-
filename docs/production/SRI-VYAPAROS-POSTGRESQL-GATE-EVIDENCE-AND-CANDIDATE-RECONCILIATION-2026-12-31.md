# SRI VyaparOS — PostgreSQL gate evidence and candidate-path reconciliation

**Audit date:** 2026-12-31  
**Scope:** Read-only review of the two review-only baseline candidates, PostgreSQL workflow source, and completed GitHub Actions run.  
**Safety:** No production/shared database, SQL migration, merge, deployment, or customer data was touched.

## 1. Verified PostgreSQL CI result

Workflow: `.github/workflows/vyaparos-postgres-review.yml`  
Run: [53016030216](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/53016030216)  
Tested branch commit: `e04d9eb1bca03eeade56801d317830b8d978cd76`  
Result: **SUCCESS**  
Job: `disposable-postgres` — success.

The run created an ephemeral PostgreSQL 16 service container using test-only credentials. Its recorded successful steps were:
1. Start disposable PostgreSQL service.
2. Install PostgreSQL client.
3. Apply `server/sql/schema.review-candidate.sql` using `ON_ERROR_STOP=1`.
4. Apply `002_platform_hardening.sql`, `003_private_income_proof.sql`, and `004_delivery_acceptance_evidence.sql` in that order.
5. Verify `accounts`, `orders`, `paid_orders`, and `ai_agents` exist.
6. Verify all four delivery/acceptance columns exist on `orders`.
7. Replay the same candidate and three migrations without an error.
8. Stop the disposable service.

This proves PostgreSQL 16 accepted the exact workflow-selected candidate and those three migrations on a clean database, passed the listed object/column checks, and accepted the replay.

## 2. Critical candidate-path mismatch

The review branch currently contains **two different files**:

| File | Git blob | Bytes | Lines | Used by CI? |
|---|---|---:|---:|---|
| `server/sql/schema.review-candidate.sql` | `c83944e40adfbdb694b8d24a2b86bd9a875f8c1c` | 26,634 | 574 | **Yes** |
| `server/sql/review-candidates/schema.review-candidate.sql` | `37efe301603b824f38aaf1e99049d4e7c869fc5b` | 13,474 | 295 | No |

The two files are not byte-identical. The PostgreSQL workflow explicitly executes the 574-line file at `server/sql/schema.review-candidate.sql`.

The structural-review document instead identifies the 295-line nested file as its candidate and describes it as containing 24 unique table declarations with repeated definitions removed. That nested file is not the one used by the passing PostgreSQL workflow.

Therefore, the current PASS **must not be attributed to the 295-line deduplicated candidate**. It applies only to the 574-line workflow candidate.

The workflow path filter also watches only the top-level candidate, not the nested candidate. Editing the nested file alone would not trigger this workflow.

## 3. Scope and limits of PASS

The successful run does NOT prove:
- the original production baseline `server/sql/schema.sql` is valid;
- the 295-line deduplicated candidate is PostgreSQL-valid;
- migration 004 Yatharth account registry or migration 005 are ordered/applied;
- the separate `database/migrations/` lineage is reconciled;
- upgrades from historical deployed schemas, failure recovery, rollback, backup or restore;
- an immutable migration checksum ledger exists;
- the Render `DATABASE_URL` target is known or matches either inspected Neon branch;
- VyaparOS accounting journal tables, tenant authorization, persistent posting or API integration exist;
- the software is production-ready or commercially ready.

The workflow uses PostgreSQL 16; the inspected Neon environment reported PostgreSQL 18. A compatibility check on the target major version remains necessary in a disposable environment before any rollout decision.

## 4. Required correction before expanding the gate

1. Choose one canonical review candidate path and document its exact Git blob.
2. Either remove the unused duplicate candidate from the review branch or clearly label it historical/unexecuted. Do not silently switch paths.
3. Update the structural-review document to name the exact candidate that CI executes, or add a separate CI job that tests the deduplicated candidate explicitly.
4. Add a check that fails if candidate files disagree or if the workflow path and documented canonical path diverge.
5. Add upgrade, interrupted-run/failure-recovery, backup/restore, checksum-registry, and PostgreSQL 18 compatibility tests in disposable environments.
6. Keep production/shared databases untouched until operator migration history and the actual Render database target are reconciled.

## 5. Current gate

**Bounded PostgreSQL 16 clean-install + replay: PASS.**  
**Canonical candidate identity: BLOCKED — two divergent candidate files.**  
**Historical applied migration state: NOT VERIFIED.**  
**VyaparOS accounting persistence/API: NOT IMPLEMENTED.**  
**Commercial readiness and settled income: NOT VERIFIED.**

No database writes outside the disposable CI container occurred in this audit.
