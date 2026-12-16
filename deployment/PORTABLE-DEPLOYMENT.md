# Provider-neutral deployment (Docker Compose)

This package is intended to run on a Linux VPS or another Docker Compose host.
It is not tied to Render, Railway, DigitalOcean, Hetzner, or Coolify.

## Services

- `db`: PostgreSQL 16 with a named persistent volume. The baseline schema is
  initialized only when PostgreSQL creates a new, empty data directory.
- `api`: the Node.js API, exposed on host loopback only
  (`127.0.0.1:8787`) for a local reverse proxy.
- `automission`: the standalone Python worker with a separate persistent
  volume for SQLite state, heartbeats, queues, and execution receipts.

The API healthcheck uses the actual `/health` route. It intentionally does
not rely on the Dockerfile's existing image healthcheck path.

## First start

1. Install Docker Engine and the Docker Compose plugin on a fresh Linux host.
2. Clone this repository and check out the reviewed commit/branch.
3. Copy `.env.example` to `.env`.
4. Generate secrets locally; do not use the example placeholders:

   ```sh
   openssl rand -hex 24  # POSTGRES_PASSWORD
   openssl rand -hex 32  # JWT_SECRET
   ```

5. Put the generated values in the local `.env` file. Set `CORS_ORIGIN`
   to the exact public frontend origin(s), without a wildcard.
6. Start the stack:

   ```sh
   docker compose -f compose.yaml config
   docker compose -f compose.yaml up -d --build
   docker compose -f compose.yaml ps
   docker compose -f compose.yaml logs --tail=100 api automission db
   ```

7. Confirm API readiness locally:

   ```sh
   curl --fail http://127.0.0.1:8787/health
   ```

8. Configure a TLS reverse proxy on the host to forward the intended API
   hostname to `127.0.0.1:8787`. Do not expose PostgreSQL publicly.

## Important operational boundaries

- The first PostgreSQL initialization applies `server/sql/schema.sql`.
  Existing databases are not migrated automatically. Back up and apply
  reviewed SQL migrations explicitly.
- The worker's SQLite state is persisted in the `automission_state` volume.
  Back up this volume consistently before upgrades or migration.
- PostgreSQL and worker state are separate data stores and require separate
  backup/restore procedures. A volume is not itself a backup.
- Empty `AUTOMISSION_SOURCE_FEEDS` means no external feeds are discovered.
  Empty adapter configuration means no external channel adapter is loaded.
- Do not add credentials or adapters until their provider, permissions,
  rate limits, privacy obligations, and rollback behavior have been reviewed.
- The worker enforces authorization gates for irreversible actions. Do not
  bypass them. Human review and independent verification remain separate.
- This Compose package does not provide high availability, off-site backups,
  object storage, email delivery, payment processing, monitoring alerts, or a
  managed database. Add and test those before treating a deployment as
  production resilient.
- Do not switch DNS or shut down the current host until restore tests,
  application smoke tests, and a rollback plan have passed.

## Useful commands

```sh
docker compose -f compose.yaml ps
docker compose -f compose.yaml logs -f api automission
docker compose -f compose.yaml restart automission
docker compose -f compose.yaml down
```

Avoid `docker compose down -v`: it deletes named volumes and can destroy
PostgreSQL and Automission state.
