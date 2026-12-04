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
2. Provision PostgreSQL and apply the canonical `server/sql/schema.sql` baseline, followed by migrations `002_platform_hardening`, `003_private_income_proof`, `004_delivery_acceptance_evidence`, `004_yatharth_genesis_account_registry`, `005_yatharth_public_verification`, and `006_yatharth_identity_canonicalization` in that exact order. Do not use the deprecated `server/schema.sql` reduced schema or sort migrations by numeric prefix.
3. Apply migrations in a disposable PostgreSQL environment first. Migration 006 converts `yatharth_accounts` into a read-only compatibility view over the canonical identity registry/event log; deploy the matching API code only after migration 006 succeeds. Production application requires backup/restore rehearsal and explicit release authorization.\n4. Set `DATABASE_URL`, `JWT_SECRET`, `CORS_ORIGIN`, and `PORT` as deployment secrets/environment variables.
4. Configure the public MVP's API URL to the deployed HTTPS API.
5. Run registration, login, feed and marketplace integration tests.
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
