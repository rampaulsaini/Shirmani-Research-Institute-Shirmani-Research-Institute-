# SRI VyaparOS — migration registry design draft

**Date:** 2027-01-01  
**Branch:** review/sri-vyaparos-foundation-2026-12-31  
**Status:** design-only; not an executable migration manifest or deployment instruction.

## Purpose

Establish stable identities and explicit dependency/transaction rules before any migration runner or shared database change. Filenames and numeric prefixes are not globally unique: two different files use the human sequence label `004`. Migration identity must therefore be independent of the filename.

## Proposed migration identities

These IDs are proposals for review. They are not yet recorded as applied anywhere.

| Proposed immutable ID | Source path | Git blob SHA-1 (source identity) | Depends on | Transaction mode |
|---|---|---|---|---|
| `sri.platform.baseline.review-b.v1` | `server/sql/review-candidates/schema.review-candidate.sql` | `7f462bff86f8ebe33481f4c48ffd000d19c97a05` | none | runner-owned per-file transaction candidate; verify with PG16/18 |
| `sri.platform.hardening.002.v1` | `server/sql/migrations/002_platform_hardening.sql` | `2b0b1f3947d1b784527202c8c49ef4e7bf0703c4` | baseline review-b | runner-owned per-file transaction candidate; verify |
| `sri.platform.private-income-proof.003.v1` | `server/sql/migrations/003_private_income_proof.sql` | `21c7d8a13b29850422d6e13bf285068eda2280b2` | baseline review-b, hardening 002 | runner-owned per-file transaction candidate; early-failure rollback passed in disposable PG16 CI |
| `sri.platform.delivery-acceptance.004.v1` | `server/sql/migrations/004_delivery_acceptance_evidence.sql` | `f0dd5a03050ca374d9ab8b8b20f591255a99b872` | private-income-proof 003 | runner-owned per-file transaction candidate; early-failure rollback passed in disposable PG16 CI |
| `yatharth.identity.genesis-registry.004.v1` | `server/sql/migrations/004_yatharth_genesis_account_registry.sql` | `2ca98f9ff7fe573d550f5ac8e95e93ba1606fa99` | separate Yatharth identity stream; baseline dependency to be confirmed from actual deployment history | self-managed BEGIN/COMMIT; do not wrap blindly |
| `yatharth.identity.public-verification.005.v1` | `server/sql/migrations/005_yatharth_public_verification.sql` | `29e2e4e517d36b80608e17ba5feb8cef63357e05` | none declared in SQL; verify intended relation to genesis registry before sequencing | self-managed BEGIN/COMMIT; do not wrap blindly |
| `yatharth.mudra.verification.20261102.v1` | `database/migrations/20261102_yatharth_mudra_verification.sql` | `30f27c6f565cc422b69d38aadf7b0604b40755e9` | independent migration root; `pgcrypto` extension | runner mode not selected; no outer transaction in source |

The historical malformed baseline `server/sql/schema.sql` (Git blob `7243c1a1eccd00b784ab8f046e1969624e37207b`) and alternative candidate A `server/sql/schema.review-candidate.sql` (Git blob `c83944e40adfbdb694b8d24a2b86bd9a875f8c1c`) are retained as source/review artifacts, not selected as the canonical review-b baseline. The compatibility pointer `server/schema.sql` (Git blob `45d3d2dc031d319f6105bf2422331d26fddfcb78`) is not a separate migration identity.

## Checksum policy

- The Git blob SHA-1 values above identify the currently audited Git objects only.
- The runtime registry must store SHA-256 of the exact raw file bytes (not normalized text, line-ending-converted text, or a Git blob hash).
- SHA-256 values are intentionally **NOT COMPUTED** in this design draft. Do not treat this file as a runnable manifest.
- A future manifest must reject checksum mismatch, duplicate immutable IDs, duplicate source path/version, missing dependency, dependency cycles, and changed content under an already-applied ID.
- A migration edit after application requires a new immutable ID and a reviewed forward migration; never rewrite the historical applied checksum.

## Application-history and environment gates

1. Historical applied state is **NOT VERIFIED**. CI success on disposable databases does not establish what was manually or automatically applied to Render/Neon.
2. Before a registry is installed anywhere shared, privately reconcile deployment logs, operator records and the actual database target. Do not expose connection secrets.
3. Build and test the registry/runner only against disposable PostgreSQL databases first.
4. The runner must acquire a concurrency lock, validate the full dependency graph and all checksums before executing, and record one immutable result per ID.
5. Each non-self-managed migration should run in its own explicit transaction where PostgreSQL supports the script. Self-managed scripts need an explicit, separately tested runner mode.
6. Failure must leave a detectable failed/blocked state. Never mark a migration applied on partial execution or ambiguous outcome.
7. Test interrupted process, concurrent runner, duplicate ID, checksum mismatch, missing dependency, dependency cycle, failure after early DDL, rollback, safe retry and backup/restore.
8. PostgreSQL 18 compatibility is still **NOT TESTED**.

## Current CI evidence

GitHub Actions run [53022027048](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/53022027048) completed successfully on the review commit. Its PostgreSQL 16 disposable jobs passed baseline/migration install, replay, required-object checks, dump/restore, plus deliberately injected early failures and successful retries for migrations 003 and delivery/acceptance 004.

This proves the tested transaction-wrapped failure cases on disposable PostgreSQL 16 only. It does not prove the runner registry, shared environment state, PostgreSQL 18, accounting journal persistence, API integration, tenant isolation or commercial readiness.

## Explicit non-actions

No SQL was run against a shared database. No migration was marked applied. No schema, production deployment, payment route, customer record, customer contact, merge or publication was changed by this design note. PR #4076 remains draft/open/unmerged.
