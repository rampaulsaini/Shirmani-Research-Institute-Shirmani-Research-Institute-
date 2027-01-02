# SRI VyaparOS — migration inventory and registry proposal
Date: 2027-01-01
Status: review evidence only; no shared database mutation.

## Purpose
Record the currently inspected SQL migration streams before introducing a migration registry. This document is not an executable migration plan and does not authorize applying SQL to Neon, Render, or any other shared database.

## Verified source inventory

| Stream ID (proposed) | Current path | Git blob SHA | Dependency / finding |
|---|---|---|---|
| sri-platform-baseline-v1 | `server/sql/schema.sql` | `7243c1a1eccd00b784ab8f046e1969624e37207b` | Baseline; creates `accounts`, `orders`, and other platform objects. Current baseline contains malformed orphan payment-proof fragments and is not approved for direct application. |
| sri-platform-hardening-002 | `server/sql/migrations/002_platform_hardening.sql` | `2b0b1f3947d1b784527202c8c49ef4e7bf0703c4` | Requires baseline objects such as `accounts`; intended after baseline. |
| sri-private-income-proof-003 | `server/sql/migrations/003_private_income_proof.sql` | `49fb271ad779c2925796f477e2cabe52133cb48b` | Explicitly requires baseline + 002; creates `paid_orders` referencing `orders` and `accounts`. |
| sri-delivery-acceptance-004 | `server/sql/migrations/004_delivery_acceptance_evidence.sql` | `f0dd5a03050ca374d9ab8b8b20f591255a99b872` | Explicitly requires 003; alters `orders`. |
| yatharth-genesis-registry-004 | `server/sql/migrations/004_yatharth_genesis_account_registry.sql` | `2ca98f9ff7fe573d550f5ac8e95e93ba1606fa99` | Separate Yatharth identity stream; current filename collides at sequence 004. Its own transaction creates registry objects; no dependency on VyaparOS ledger tables was found in the inspected SQL. |
| yatharth-public-verification-005 | `server/sql/migrations/005_yatharth_public_verification.sql` | `29e2e4e517d36b80608e17ba5feb8cef63357e05` | Creates separate `yatharth_accounts`; no dependency on the 004 registry tables was found in the inspected SQL. Confirm intended business relationship before grouping streams. |
| yatharth-mudra-verification-20261102 | `database/migrations/20261102_yatharth_mudra_verification.sql` | `30f27c6f565cc422b69d38aadf7b0604b40755e9` | Separate root and feature stream. Requires pgcrypto extension; creates Yatharth Mudra case/evidence/review/audit/certificate objects. Requires security/access-policy review before any live use. |

Review-only baseline candidate B:
- Path: `server/sql/review-candidates/schema.review-candidate.sql`
- Blob SHA: `37efe301603b824f38aaf1e99049e4d7c869fc5b`
- Retains one copy of each repeated table definition and removes malformed orphan payment fragments.
- It is explicitly labelled review-only and is not an approved deployment baseline.

## Dependency findings

1. The only demonstrated linear platform sequence is baseline → 002 → 003 → 004_delivery_acceptance.
2. The two files currently numbered 004 are not interchangeable and must receive distinct immutable identifiers. The Yatharth registry file appears independent of the delivery migration at SQL-object level; semantic ownership and intended deployment order remain to be confirmed.
3. 005 creates a different Yatharth table (`yatharth_accounts`) and does not consume the registry objects created by 004_yatharth_genesis_account_registry. Do not infer that the number alone establishes a dependency.
4. `database/migrations/` is a second migration root. Its file has no recorded dependency declaration and is not included in the existing VyaparOS PostgreSQL CI workflow.
5. The existing workflow tests only candidate baseline A/B + 002 + 003 + 004_delivery_acceptance on disposable PostgreSQL 16. It does not test either Yatharth 004/005 file or the separate Yatharth Mudra migration.

## Proposed registry contract (not implemented)

A future manifest should give each migration:
- globally unique immutable `id` (never derived only from the numeric filename);
- exact repository-relative `path`;
- SHA-256 checksum of the exact file bytes;
- declared `stream` and `depends_on` IDs;
- `transaction_mode` (transactional / non-transactional / self-managed transaction);
- `repeatability` (one-time / idempotent-by-design / explicitly replayable);
- `risk_class` and owner approval requirement;
- minimum PostgreSQL version and required extensions;
- test fixture and expected schema objects;
- status: inventoried, reviewed, disposable-tested, owner-approved, applied, or blocked.

Runner requirements:
- verify checksum before execution;
- reject duplicate IDs, missing dependencies, cycles, and ambiguous ordering;
- never silently skip a failed migration;
- record immutable migration ID, checksum, start/end, outcome, and database identity in a migration-history table;
- use an advisory lock and one database transaction per migration where safe;
- keep self-managed transaction scripts separate until their transaction behavior is normalized;
- refuse execution unless the target database identity is explicitly allow-listed;
- provide dry-run/plan output and backup/restore + failure-recovery tests;
- never treat a successful disposable test as evidence of a shared database having been migrated.

## Remaining blockers
- Full repository SQL inventory is not yet proven exhaustive; additional migration files or roots may exist.
- Candidate B remains a review candidate, not a canonical baseline.
- The two 004 files and separate Yatharth root need owner/domain decisions before any renumbering or dependency assertion.
- The current workflow has not tested Yatharth SQL, failure recovery, backup/restore, historical upgrades, or API compatibility.
- Live Neon/Render migration state remains NOT VERIFIED; no shared database was touched in this work.

## Next bounded validation
1. Enumerate every tracked `.sql` file in the repository, not just the known paths.
2. Inspect each migration's referenced tables, functions, extensions, and transaction boundaries.
3. Build a candidate manifest with unique IDs/checksums and an explicit dependency DAG; mark unresolved semantic dependencies as BLOCKED rather than guessing.
4. Extend disposable PostgreSQL tests by isolated stream. Test Yatharth scripts on separate clean databases first, including replay/partial-failure behavior where safe.
5. Do not apply to shared Neon/Render until owner approval, backup/restore evidence, target identity verification, and a reviewed rollback/recovery plan exist.

## Safety boundary
No shared database SQL was applied. No production source, deployment, customer record, payment, or customer communication was changed by this inventory.
