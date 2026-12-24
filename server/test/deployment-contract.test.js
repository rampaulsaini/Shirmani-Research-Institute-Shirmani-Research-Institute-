import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";

test("production deployment contract exists without real secrets", () => {
  const env = fs.readFileSync(new URL("../.env.example", import.meta.url), "utf8");
  for (const key of ["DATABASE_URL", "CORS_ORIGIN", "JWT_SECRET", "PAYMENT_WEBHOOK_SECRET"]) {
    assert.match(env, new RegExp("^" + key + "=", "m"));
  }
  assert.doesNotMatch(env, /ghp_[A-Za-z0-9_]+|github_pat_[A-Za-z0-9_]+/);
});

test("payment webhook remains fail-closed until a provider-specific verifier exists", () => {
  const source = fs.readFileSync(new URL("../src/index.js", import.meta.url), "utf8");
  const start = source.indexOf('app.post("/v1/payments/webhook"');
  assert.notEqual(start, -1, "payment webhook route must be explicit");
  const end = source.indexOf("\n});", start);
  assert.notEqual(end, -1, "payment webhook route must be complete");
  const route = source.slice(start, end);
  assert.match(route, /PAYMENT_PROVIDER_ADAPTER_NOT_CONFIGURED/);
  assert.match(route, /provider-specific verifier and idempotency ledger/);
  assert.doesNotMatch(route, /update orders set status/);
  assert.doesNotMatch(route, /x-payment-signature/);
});

test("container and deployment runbook exist", () => {
  assert.ok(fs.existsSync(new URL("../Dockerfile", import.meta.url)));
  const runbook = fs.readFileSync(new URL("../../docs/public-platform/deployment-runbook.md", import.meta.url), "utf8");
  assert.match(runbook, /Production LIVE/i);
  assert.match(runbook, /Independent verification/i);
});


test("PostgreSQL baseline has unique complete table declarations", () => {
  const schema = fs.readFileSync(new URL("../sql/schema.sql", import.meta.url), "utf8");
  const tableNames = schema.split("\n")
    .filter((line) => line.trimStart().toLowerCase().startsWith("create table if not exists "))
    .map((line) => line.trim().split(" ").filter(Boolean)[5]);
  assert.equal(tableNames.length, 24, "baseline table count must match the reviewed schema");
  assert.equal(new Set(tableNames).size, tableNames.length, "baseline table declarations must not be duplicated");
  for (const name of ["accounts", "client_enquiries", "orders", "media_assets", "verification_reviews"]) {
    assert.ok(tableNames.includes(name), "baseline must include " + name);
  }
  assert.ok(!schema.includes("), payment_id text"), "orphaned payment fragment must not return");
  assert.ok(!schema.includes("), customer_consent"), "orphaned consent fragment must not return");
  assert.ok(schema.trimEnd().endsWith(");"), "baseline must end at a complete SQL statement");
});
