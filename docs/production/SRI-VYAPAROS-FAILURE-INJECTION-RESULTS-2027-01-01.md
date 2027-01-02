# SRI VyaparOS — PostgreSQL failure-injection results

**Date:** 2027-01-01 (IST)  
**Scope:** Review-only GitHub Actions run on disposable PostgreSQL 16 service databases.  
**Workflow run:** [53087232922](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/53087232922)  
**Workflow:** SRI VyaparOS PostgreSQL Review Gate, run 33.

## Results

All three jobs completed successfully:

- `disposable-postgres-failure-recovery`
- `disposable-postgres`
- `disposable-postgres-deduplicated-candidate`

Failure-recovery job steps all passed:

1. Prepared an isolated disposable baseline and applied migration 002.
2. Injected a deliberate SQL error immediately after the `paid_orders` table creation statement in migration 003, executed the script with `psql --single-transaction`, and verified the table did not remain after rollback.
3. Retried migration 003 normally in a transaction and verified `paid_orders` existed.
4. Injected a deliberate SQL error immediately after the first delivery-column ALTER statement in migration 004, executed with `--single-transaction`, and verified none of the four delivery/acceptance columns remained after rollback.
5. Retried migration 004 normally in a transaction and verified all four columns existed.

The other two jobs passed baseline/migration install, required-object checks, replay/idempotency checks, and disposable backup/restore for both baseline candidates.

Node CI run [53087232988](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/53087232988) also completed successfully: server test suite and entrypoint syntax check passed. The job summary did not expose an exact test count.

## What this proves

For the tested baseline candidates and migrations 002, 003, and delivery/acceptance 004 on disposable PostgreSQL 16, the tested transaction-wrapped migrations rolled back the injected early failures and could be retried successfully.

## What this does not prove

- A unified migration registry or immutable ID/checksum/dependency enforcement.
- Checksum mismatch, duplicate ID, missing dependency, dependency-cycle, concurrent-runner-lock, or interrupted-run behavior.
- Transaction handling for self-managed Yatharth migration scripts.
- PostgreSQL 18 compatibility.
- Actual Render database target, historical migration application state, or any shared/production database.
- Accounting journal persistence/API integration, tenant isolation, or commercial readiness.

## Safety boundary

No SQL was applied to Neon, Render, or any shared/production database. No production deployment, merge, customer data operation, payment, pricing change, or customer communication occurred. PR #4076 remains draft, open, and unmerged.
