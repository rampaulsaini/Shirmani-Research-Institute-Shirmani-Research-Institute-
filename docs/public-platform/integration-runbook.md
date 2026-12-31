# Public Platform Integration Runbook

## Current implementation

PR #491 contains:
- public platform hub
- local-first public platform MVP
- browser console prototype
- machine-readable capability registry
- multi-user API server scaffold
- PostgreSQL schema for accounts, profiles, posts, self-interviews and marketplace listings
- OpenAPI contract
- production dependency and launch gates

## To make the multi-user platform genuinely live

1. Deploy the API server from `server/` to a managed HTTPS runtime.
2. Provision PostgreSQL only after an approved database plan. The canonical source path is `server/sql/schema.sql`; `server/schema.sql` is a compatibility notice and must not be applied.
3. Do not apply SQL from this runbook yet: the current `server/sql/schema.sql` baseline has malformed fragments and repeated declarations. First reconcile the exact database target and applied history, repair the baseline in review, and pass clean-install/upgrade/replay/restore tests on disposable PostgreSQL. Then apply only the reviewed migration sequence recorded in the migration registry. `DATABASE_URL`, `JWT_SECRET`, `CORS_ORIGIN`, and `PORT` must remain deployment secrets/environment variables.
4. The two `004` migration files and the separate `database/migrations/` root are distinct tracks; do not infer their execution order from filename prefixes.
5. Configure the public MVP's API URL to the deployed HTTPS API, then run registration, login, feed and marketplace integration tests only after the database and API gates pass.
6. Add object/media storage before accepting user uploads.
7. Add payment/payout provider only after legal, tax, fraud, refund and webhook controls are implemented.
8. Add moderation, reporting, appeals, deletion/export and audit logging before broad public exposure.
9. Add AI/ML/NLP workers behind authenticated queues, rate limits, evaluation and human escalation.
10. Keep independent verification separate from automated QC and from successful API/workflow execution.

## Security rules

- Never commit credentials, tokens or passwords.
- Use HTTPS in production.
- Keep database credentials server-side only.
- Use short-lived credentials where appropriate and rotate secrets.
- Do not treat client-side localStorage as production authentication.
- Do not expose private user data through public endpoints.
- Validate authorization on every write.
- Log security-relevant events without storing unnecessary secrets.

## Truth/status rule

A code path is **BUILT** when implemented, **TESTED** after reproducible tests, and **LIVE** only after real deployment plus security/privacy/monitoring gates. **AUTONOMOUS** additionally requires rollback, safety and human-oversight controls.

A listing is not proof of payment, sale, delivery, employment, income or customer satisfaction. AI output is not independent verification.
