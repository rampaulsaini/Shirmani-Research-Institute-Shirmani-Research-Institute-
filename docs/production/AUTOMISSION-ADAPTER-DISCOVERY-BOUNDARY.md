# Automission adapter discovery boundary

Configured channel adapters are loaded only when both conditions are true:

1. The channel-specific environment variable names a module inside the `adapters.` namespace.
2. That exact module name appears in `AUTOMISSION_ADAPTER_ALLOWLIST`.

An empty allowlist disables all adapters, even if a channel module variable is set.

Each adapter must expose callable `health()`, `discover()`, `prepare(item)`, and `execute(item)` functions. Discovery must return a list of object records. The runtime scopes each accepted record to the configured channel and sends it through the normal candidate preparation, deduplication, and review pipeline.

A source URL is not independent verification. Discovered candidates remain review-required unless the repository's separate evidence-verification process records otherwise. Adapter configuration does not authorize customer contact, applications, publication, contract acceptance, or payments. Those actions retain their explicit approval gates.

## Runtime verification

The existing Income Command Center workflow compiles the standalone runtime, runs the runtime test suite, and performs an isolated one-cycle smoke test. A successful GitHub Actions run validates that workflow's tested commit only; it does not prove that a persistent worker is deployed or continuously running.
