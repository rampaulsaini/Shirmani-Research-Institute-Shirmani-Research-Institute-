# SRI VyaparOS — SQL transaction-boundary and failure-recovery audit

**Audit date:** 2027-01-01 (IST)  
**Scope:** Static review of every tracked SQL file on the current review branch, plus existing disposable PostgreSQL CI workflow behavior.  
**Status:** Evidence note only. No SQL executed by this audit; no source SQL changed; no shared database accessed.

## 1. Complete tracked SQL inventory

The review-branch Git tree contained 10 tracked `.sql` files:

| Path | Git blob SHA | Classification |
|---|---|---|
| `server/sql/schema.sql` | `7243c1a1eccd00b784ab8f046e1969624e37207b` | Historical source baseline; malformed fragments; do not apply |
| `server/sql/schema.review-candidate.sql` | `c83944e40adfbdb694b8d24a2b86bd9a875f8c1c` | Review-only baseline candidate A |
| `server/sql/review-candidates/schema.review-candidate.sql` | `7f462bff86f8ebe33481f4c48ffd000d19c97a05` | Review-only deduplicated baseline candidate B |
| `server/schema.sql` | `45d3d2dc031d319f6105bf2422331d26fddfcb78` | Compatibility pointer; not an independent migration |
| `server/sql/migrations/002_platform_hardening.sql` | `2b0b1f3947d1b784527202c8c49ef4e7bf0703c4` | Platform hardening |
| `server/sql/migrations/003_private_income_proof.sql` | `21c7d8a13b29850422d6e13bf285068eda2280b2` | Payment proof; review-branch version includes two additional indexes vs main |
| `server/sql/migrations/004_delivery_acceptance_evidence.sql` | `f0dd5a03050ca374d9ab8b8b20f591255a99b872` | Delivery/acceptance |
| `server/sql/migrations/004_yatharth_genesis_account_registry.sql` | `2ca98f9ff7fe573d550f5ac8e95e93ba1606fa99` | Separate Yatharth identity registry; colliding human sequence number 004 |
| `server/sql/migrations/005_yatharth_public_verification.sql` | `29e2e4e517d36b80608e17ba5feb8cef63357e05` | Separate Yatharth public identity record |
| `database/migrations/20261102_yatharth_mudra_verification.sql` | `30f27c6f565cc422b69d38aadf7b0604b40755e9` | Separate Yatharth Mudra verification stream |

The inventory includes review candidates so they are not accidentally treated as production migration sources. The compatibility pointer is not a second baseline.

## 2. Transaction-boundary findings

Static count of top-level SQL `BEGIN;` / `COMMIT;` statements:

| SQL file | Explicit outer transaction | Consequence |
|---|---|---|
| Baseline source and both review candidates | No | When run with ordinary `psql -f`, statements commit individually unless caller wraps the file |
| `002_platform_hardening.sql` | No | A failure late in the file may leave earlier DDL/data changes committed |
| `003_private_income_proof.sql` | No | A failure after table creation may leave partial indexes/comments |
| `004_delivery_acceptance_evidence.sql` | No | First `ALTER TABLE` may commit before a later constraint/comment statement fails |
| `004_yatharth_genesis_account_registry.sql` | Yes — self-managed | Contains its own `BEGIN` / `COMMIT`; do not blindly nest under an outer transaction runner |
| `005_yatharth_public_verification.sql` | Yes — self-managed | Contains its own `BEGIN` / `COMMIT`; do not blindly nest under an outer transaction runner |
| `20261102_yatharth_mudra_verification.sql` | No | PL/pgSQL function-body `BEGIN/END` blocks are not an outer migration transaction |

This is source inspection, not a measured failure-injection result. PostgreSQL statement-level atomicity still applies, but multiple statements in a file are not one atomic unit unless executed within a transaction.

## 3. Current CI evidence and boundary

### VyaparOS review gate

Workflow: `.github/workflows/vyaparos-postgres-review.yml`  
Latest observed successful run: [53020895308](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/53020895308)

Both PostgreSQL 16.16 disposable jobs passed:
- baseline candidate A or B;
- migrations 002, 003, and delivery/acceptance 004;
- required-object and delivery-column checks;
- replay of the same scripts;
- `pg_dump` and restore to a fresh disposable database, with table-count and seeded-agent checks.

The workflow invokes each file through separate `psql -f` commands without `--single-transaction`. It verifies successful clean install/replay/restore, but does not inject a failure between statements or prove recovery from partial application.

### Yatharth disposable review

Latest observed run: [53020895237](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/53020895237)

The two jobs passed for:
- Yatharth registry + public verification scripts, including replay;
- Yatharth Mudra migration, required objects/triggers, a negative certificate-gate test, and replay.

These jobs do not prove one unified migration order across all streams or failure recovery for the non-transactional scripts.

## 4. Required failure-recovery design before any runner is trusted

1. Keep migration IDs independent of filenames/numeric labels; the two 004 scripts are distinct.
2. Pin exact file-byte SHA-256 checksums in a reviewed manifest. Git blob SHA-1 values above are source identities, not a substitute for the proposed SHA-256 runtime checksum.
3. For scripts without internal transaction control, evaluate a runner-controlled per-file transaction using disposable tests; do not apply it blindly to scripts that manage their own transaction.
4. Add failure-injection cases that deliberately fail after an early statement, verify expected rollback or documented partial-state detection, then prove safe resume/recovery.
5. Test checksum mismatch, duplicate ID, missing dependency, dependency cycle, concurrent runner lock, and interrupted process.
6. Keep the self-managed Yatharth scripts on an explicitly declared transaction mode until their runner contract is designed.
7. Back up and restore disposable test databases; separately verify a real backup/restore plan before any shared environment action.
8. Do not silently mark a migration applied after partial failure. A failed or ambiguous state must block further migration execution pending read-only reconciliation.

## 5. Gate decision

- Selected baseline candidate A/B + 002/003/delivery-004 clean install, replay, and disposable dump/restore: **PASS** on PostgreSQL 16.16.
- Separate Yatharth disposable install/replay checks: **PASS**.
- Transactional failure-injection and partial-application recovery: **NOT TESTED**.
- Unified immutable-ID/checksum/dependency registry: **NOT IMPLEMENTED**.
- PostgreSQL 18 compatibility: **NOT TESTED**.
- Actual Render database target and historical applied state: **NOT VERIFIED**.
- VyaparOS accounting journals, durable posting API, tenant isolation, and commercial readiness: **BLOCKED**.

No SQL was executed by this audit. No shared Neon/Render database, production deployment, customer record, payment, or customer communication was touched.
