# Provider-Neutral, Free-First Automission Blueprint

**Review date:** 2026-12-15  
**Status:** architecture proposal; no provider has been connected or deployed by this document.  
**Commercial rule:** no paid plan, billing upgrade, purchase, customer outreach, payment, or irreversible external action without separate explicit approval.

## 1. Purpose

Shirmani Research Institute must not depend on one hosting company. The system should preserve one canonical source of truth and allow replaceable providers for:
- public website and static assets;
- API and application compute;
- persistent Automission worker;
- database and file/object storage;
- queues and scheduled jobs;
- CI, deployment, monitoring, backup and restore.

"Connect all providers" means prepare and test adapters and fallback paths—not duplicate production writes across providers or send private data to every vendor. A provider is **available** only after account connection, configuration, health check, data-protection review and a tested rollback.

## 2. Repository facts found during this review

- `render.yaml` currently describes one Render worker named `sri-automission-worker`, with a 1 GB persistent disk and a 300-second heartbeat setting.
- Render account inspection on 2026-12-15 did not show a Background Worker or Cron Job service. Therefore the Blueprint is not evidence that the worker is deployed.
- `automission-runtime/worker.py` is a Python process loop. It uses SQLite files under `AUTOMISSION_STATE_DIR`, defaults to a 300-second cycle interval, supports `AUTOMISSION_RUN_ONCE`, writes heartbeats, recovers stale queue work, and fails closed after a configured number of consecutive failures.
- `automission-runtime/README.md` already says a persistent host/container is required and that GitHub Actions is CI/health validation, not the sole 24x7 runtime.
- The worker has a connector boundary, but provider-specific adapters and a provider-neutral deployment/restore test still need verification.
- Existing income controls require evidence and authorization. This blueprint does not relax those controls.

## 3. Provider catalogue: free-first roles, not a promise of unlimited free hosting

Limits below are taken from official vendor pages reviewed on 2026-12-15. Vendors can change quotas, eligibility, regions and terms. Recheck the account's actual dashboard before deployment.

| Provider | Best-fit role | Free allowance / important boundary | Proposed use |
|---|---|---|---|
| Cloudflare Workers + Cron + Queues | Edge API, small scheduled tasks, queue dispatch | Workers Free: 100,000 requests/day, 10 ms CPU per request, 5 Cron Triggers/account. Queue Free: 10,000 queues/account; free message retention is 24 hours. | Preferred edge/static/API experiment and bounded microtasks; not a long-running Python process. |
| Cloudflare D1 | Small edge-side relational data | Free: 5 million rows read/day, 100,000 rows written/day, 5 GB total storage; daily limit enforcement can reject queries after quota. | Optional cache/index or small edge metadata only; not automatically the canonical ledger. |
| Netlify | Static website, previews, small functions | Current Free credit plan: 300 credits/month with a hard limit and no auto-recharge. Function billing/limits depend on plan generation. | Website preview/fallback after validating build and route behavior. |
| Supabase | Managed Postgres, Auth, Storage | Free: two projects, 500 MB database per project, 5 GB egress; free projects may pause after low activity for seven days; no automatic backups on Free. | Candidate canonical Postgres only after export/restore and pause-risk tests. |
| Firebase Spark | Auth and app services | No-cost plan with product-specific quotas; not every Google Cloud product is included. | Alternative auth or app backend after feature-by-feature quota check. |
| Google Cloud Run | Containerized API/jobs | Request-based free tier currently lists 2 million requests/month plus CPU/RAM allowances; usage is aggregated by billing account and excess usage can bill. | Candidate container fallback with billing alerts and spend controls; not assumed zero-cost at all traffic levels. |
| Oracle Cloud Infrastructure Always Free | Persistent VM/container host | Always Free compute in home region includes up to 2 AMD micro VMs and/or Ampere A1 allowance equivalent to 2 OCPU and 12 GB RAM; capacity can be unavailable. | Strong candidate for a persistent Python worker, subject to account eligibility, region capacity, instance availability and backup test. |
| GitHub Actions | CI, tests, scheduled audits, artifact publication | Standard hosted runners are free for public repositories; private-repository usage depends on plan and included minutes. | CI and bounded scheduled checks only; not the 24x7 runtime. |
| Render / Railway | Existing container hosting and paid upgrade path | Plan, service type, trial credit and persistent-disk terms differ; free/trial must not be treated as permanent always-on compute. | Keep as optional provider; do not make it the only route. |
| Vercel Hobby | Frontend previews/personal prototypes | Hobby is limited to personal, non-commercial use by its terms. | Do not host the revenue-generating production storefront on Hobby. |

### Official documentation reviewed

- Cloudflare Workers limits: https://developers.cloudflare.com/workers/platform/limits/
- Cloudflare Queues limits: https://developers.cloudflare.com/queues/platform/limits/
- Cloudflare D1 pricing and limits: https://developers.cloudflare.com/d1/platform/pricing/ and https://developers.cloudflare.com/d1/platform/limits/
- Netlify Free plan: https://docs.netlify.com/manage/billing/billing-for-credit-based-plans/credit-based-pricing-plans/
- Netlify function usage: https://docs.netlify.com/build/functions/usage-and-billing/
- Supabase pricing: https://supabase.com/pricing
- Supabase free project pausing: https://supabase.com/docs/guides/platform/free-project-pausing
- Firebase pricing: https://firebase.google.com/pricing
- Cloud Run pricing: https://cloud.google.com/run/pricing
- Oracle Always Free resources: https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm
- GitHub Actions billing: https://docs.github.com/en/actions/concepts/billing-and-usage
- Vercel Hobby terms: https://vercel.com/legal/terms

## 4. Recommended initial topology

1. **Canonical source:** GitHub repository and reviewed configuration. Do not store credentials, customer private data or payment secrets in Git.
2. **Public web:** keep current public site intact while building a Cloudflare Pages or Netlify preview. Verify all routes, forms, assets, custom domain and HTTPS before switching DNS.
3. **Edge/API:** Cloudflare Worker may serve bounded HTTP endpoints and queue dispatch. Keep CPU-intensive and long-running Python tasks out of the Workers Free request path.
4. **Persistent worker:** candidate OCI Always Free VM (if capacity and account eligibility permit) or the existing Render worker if it is explicitly provisioned. Run the existing Docker image with restart policy, healthcheck and persistent disk. A provider name in YAML is not a running process.
5. **Database:** do not migrate the current SQLite runtime state to multiple databases simultaneously. First define a storage interface, export/import format, checksums and tested restore. For a small pilot, SQLite on a durable mounted disk is acceptable; managed Postgres can be evaluated as a later canonical store.
6. **Queue:** use a durable queue only after retry, expiry, idempotency, dead-letter and replay behavior are tested. Cloudflare Queues is a candidate for small dispatch messages, not a replacement for the durable business ledger.
7. **CI:** GitHub Actions tests configuration, builds containers, runs unit/contract tests and publishes audit artefacts. Scheduled CI is not proof of continuous runtime.
8. **Monitoring:** heartbeat age, last successful cycle, queue depth, retry count, disk space, provider health, spend and backup age. Alert on stale heartbeat and failed restore tests.

## 5. Provider-neutral adapter contract

Every provider adapter must implement the same small contract:

- `health()`: return reachable, authenticated, quota status and observed timestamp.
- `deploy(artifact, config)`: deploy an immutable build reference; dry-run by default.
- `read_state()` / `write_state()`: use a declared canonical store and explicit idempotency key.
- `export_backup()` / `restore_backup()`: produce and verify checksummed backup/restore artefacts.
- `enqueue(job)` / `ack(job)` / `retry(job)`: preserve at-least-once delivery with idempotent processing.
- `metrics()`: report actual counts and timestamps, never estimated sales as completed sales.

Provider-specific credentials remain in that provider's secret manager. Never copy the same long-lived secret into every provider. Use least privilege and separate development/production credentials.

## 6. Failover and data integrity rules

- One canonical writer for each business record. No active-active dual writes until conflict resolution and replay tests exist.
- Static site can fail over to a second host from the same immutable Git commit.
- API failover requires health checks, compatible environment variables, database reachability and DNS rollback.
- Worker failover must use a lease/leader lock so two workers do not execute the same irreversible action.
- Database failover is **restore from verified backup**, not silently switching to an empty second database.
- Every job uses an idempotency key; every external action produces an execution receipt.
- If provider health, quota, authorization or evidence is uncertain: pause that action and keep it in review.
- No automatic paid-tier upgrade, credit-card activation, domain/DNS switch, customer message, payment or irreversible external action without explicit approval.

## 7. Income-first execution order

The only immediate commercial goal is a first genuine, paid Hindi/English writing or research assignment. Avoid building more infrastructure before the service can be demonstrated.

1. Publish one clear Writing & Research service page and one concrete sample.
2. Test enquiry submission end-to-end using a non-customer test record; prove receipt and privacy behavior.
3. Prepare a human-reviewed proposal with scope, language, word count, source requirements, deadline, revision count, price and payment terms.
4. Send an offer only after explicit approval of the exact recipient and message.
5. Record payment only after actual provider/bank evidence is checked.
6. Deliver the agreed work and capture customer acceptance.
7. Count revenue only when payment evidence is verified; count a completed sale only after delivery/acceptance gates are met.

Do not present catalogue count, workflow success, generated assets, enquiries or proposals as income.

## 8. Acceptance gates before any production switch

- [ ] Repository and target branch confirmed; no duplicate repository migration.
- [ ] Build reproducible from a pinned commit and dependency lock.
- [ ] Worker starts in `RUN_ONCE=true` test mode and passes contract tests.
- [ ] Continuous mode heartbeat observed for at least 24 hours on the selected host.
- [ ] Restart test preserves state and does not duplicate a job.
- [ ] Backup export, checksum and restore test pass.
- [ ] Quota exhaustion test pauses work safely and does not incur surprise charges.
- [ ] Provider outage test proves fallback or safe pause.
- [ ] Public route, API health/readiness and enquiry path pass from an external client.
- [ ] DNS rollback and previous deployment recovery are documented.
- [ ] Human reviewer approves the evidence packet before production switch.

## 9. Upgrade path after verified income

After actual revenue is received and reconciled, compare paid plans using measured monthly traffic, worker CPU/RAM, database growth, storage, egress, backup retention, support and recovery objectives. Prefer a measured upgrade of the bottleneck over buying every premium service at once. Keep at least one tested export/restore route so future provider migration remains possible.

**Bottom line:** free-first, provider-neutral, evidence-led. Multiple providers should increase resilience, not multiply complexity, cost or data inconsistency.
