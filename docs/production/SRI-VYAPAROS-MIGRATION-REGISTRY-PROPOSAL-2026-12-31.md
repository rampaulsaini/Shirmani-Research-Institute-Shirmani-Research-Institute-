# SRI VyaparOS — migration registry proposal (review only)

**Date:** 2026-12-31  
**Status:** PROPOSED / NOT EXECUTABLE  
**Purpose:** Give every discovered SQL file an immutable identity, recorded repository checksum, and explicit dependency status without pretending that any file has been applied.

> This is a documentation manifest only. It does not execute SQL, establish an applied state, rename historical files, repair the baseline, or authorize a database change.

## Registry rules

1. Use the stable `migration_id` below as the registry key. Do not use the numeric filename prefix as a unique key.
2. `git_blob_sha1` is the Git object identifier for the exact file content at the audited repository revision. It is not a SHA-256 digest and must not be labelled as one.
3. Applied status is **NOT_VERIFIED** for every entry until an operator's deployment evidence and the exact database's read-only schema state agree.
4. Preserve existing filenames and contents until all deployed environments have been reconciled.
5. The two historical roots remain separate tracks. Do not infer a global order between unrelated domain migrations.
6. Before any runner is built, define transactional behavior, checksum mismatch handling, concurrent-run locking, failure recovery, backup/restore and least-privilege execution.

## Proposed registry

| Migration ID | Source file | Git blob SHA-1 | Dependency / track | Applied state |
|---|---|---|---|---|
| `sri.platform.baseline.v1` | `server/sql/schema.sql` | `7243c1a1eccd00b784ab8f046e1969624e37207b` | Platform baseline; empty disposable database only | NOT_VERIFIED; baseline source has known incomplete SQL fragments |
| `sri.platform.hardening.002` | `server/sql/migrations/002_platform_hardening.sql` | `2b0b1f3947d1b784527202c8c49ef4e7bf0703c4` | Requires valid platform baseline | NOT_VERIFIED |
| `sri.income.private-proof.003` | `server/sql/migrations/003_private_income_proof.sql` | `49fb271ad779c2925796f477e2cabe52133cb48b` | Requires baseline and platform hardening 002 | NOT_VERIFIED |
| `sri.orders.delivery-acceptance.004` | `server/sql/migrations/004_delivery_acceptance_evidence.sql` | `f0dd5a03050ca374d9ab8b8b20f591255a99b872` | Requires orders table from baseline; file comment says after private-proof 003 | NOT_VERIFIED |
| `sri.yatharth.account-registry.004` | `server/sql/migrations/004_yatharth_genesis_account_registry.sql` | `2ca98f9ff7fe573d550f5ac8e95e93ba1606fa99` | Separate Yatharth identity track; no dependency on the accounting engine identified from source | NOT_VERIFIED |
| `sri.yatharth.public-verification.005` | `server/sql/migrations/005_yatharth_public_verification.sql` | `29e2e4e517d36b80608e17ba5feb8cef63357e05` | Separate Yatharth public-registry track; no dependency on the accounting engine identified from source | NOT_VERIFIED |
| `sri.yatharth.mudra-verification.20261102` | `database/migrations/20261102_yatharth_mudra_verification.sql` | `30f27c6f565cc422b69d38aadf7b0604b40755e9` | Separate `database/migrations` track; creates pgcrypto extension itself | NOT_VERIFIED |

## Important interpretation

- The numeric `004` collision is resolved here only at the **registry identity** level. No historical migration has been renamed or reordered.
- The baseline is not safe to run as-is. A proposed registry does not make invalid SQL valid.
- Migration 002 uses baseline tables. Migration 003 explicitly follows baseline and 002. Delivery/acceptance migration 004 follows 003 per its own header.
- The Yatharth identity, public-verification and Mudra migrations are recorded as separate domain tracks. Their historical execution order and target database remain unverified.
- A missing `001` file is not proof that no earlier migration was ever applied; it may reflect an incomplete repository inventory or another deployment path.
- No schema inspection can prove a migration's historical execution by itself if the migration is not tracked in a durable ledger. Existing table shape may have been created manually or by another script.
- Do not mark an entry APPLIED based on a successful Node CI run, a Git commit, a deployment timestamp, a health endpoint, or the presence of an environment variable.

## Required evidence fields for a future applied-state ledger

A production-grade ledger should store at minimum:

- immutable `migration_id`
- exact checksum algorithm and digest (use SHA-256 for the future ledger)
- source repository, commit SHA and file path
- dependency IDs
- started/completed timestamps
- execution outcome and error reference
- runner identity / deployment reference
- database environment identifier that is safe to disclose (never credentials)
- operator or approved automation identity
- verification timestamp and verification result

The ledger must be append-only or otherwise tamper-evident, and a checksum mismatch must stop execution for human review. A runner must acquire a database-level lock and execute each migration under a documented transaction policy.

## Next gate

1. Reconcile the Render service's actual database target privately without revealing its connection string.
2. Obtain any manual-application records from the database operator/deployment records.
3. Verify each environment's schema and any existing migration records read-only.
4. Repair the baseline in a separate review-only commit.
5. Use a disposable PostgreSQL database to test clean install, upgrade paths, replay behavior, failure recovery and backup/restore.
6. Only after these pass, propose a migration runner or accounting schema.

**Current gate: BLOCKED.** No SQL was run and no database was changed by this proposal.
