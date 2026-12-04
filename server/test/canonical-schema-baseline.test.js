import assert from "node:assert/strict";
import fs from "node:fs";
import test from "node:test";

const read = path => fs.readFileSync(new URL(path, import.meta.url), "utf8");

test("canonical baseline contains each core table exactly once", () => {
  const sql = read("../sql/schema.sql");
  const names = [
    "accounts", "profiles", "posts", "client_enquiries", "self_interviews",
    "marketplace_listings", "ai_tasks", "reports", "audit_events", "transactions",
    "orders", "follows", "comments", "reactions", "notifications", "media_assets",
    "ai_agents", "ai_task_events", "privacy_requests", "verification_evidence",
    "course_enrollments", "work_orders", "disputes", "verification_reviews"
  ];
  const found = [...sql.matchAll(/create table if not exists ([a-z_]+)/gi)].map(match => match[1].toLowerCase());
  assert.equal(found.length, names.length, "baseline table definition count changed");
  assert.deepEqual([...found].sort(), [...names].sort(), "baseline table inventory changed");
  assert.equal(new Set(found).size, found.length, "duplicate baseline table definitions found");
});

test("canonical baseline has no orphaned SQL fragments or payment-proof table indexes", () => {
  const sql = read("../sql/schema.sql");
  assert.doesNotMatch(sql, /^\s*\),\s*$/m, "orphaned table-column fragment found");
  assert.doesNotMatch(sql, /^\s*(payment_id|upi_ref|screenshot_url|customer_consent|verification_status|verification_method|verified_by|verified_at)\s/m,
    "orphaned paid_orders columns found");
  assert.doesNotMatch(sql, /create\s+index[^;]*\bon\s+paid_orders\b/i,
    "paid_orders indexes belong with the paid_orders migration");
});

test("private payment-proof ledger is introduced by migration 003", () => {
  const sql = read("../sql/migrations/003_private_income_proof.sql");
  assert.match(sql, /create table if not exists paid_orders/i);
  assert.match(sql, /customer_consent boolean not null check \(customer_consent = true\)/i);
});


test("Yatharth public verification uses the canonical event registry, not a fixed marker", () => {
  const api = read("../src/index.js");
  const start = api.indexOf("// Public Yatharth verification reads the canonical append-only registry");
  const end = api.indexOf('app.get("/api/yatharth/verify/:accountId"', start);
  assert.ok(start >= 0 && end > start, "canonical Yatharth verification route must exist");
  const route = api.slice(start, end);
  assert.match(route, /select account_id, status, latest_event, created_at from yatharth_accounts/);
  assert.match(route, /canonical_database_registry_and_event_log_record_only/);
  assert.match(route, /reservation_recorded: true/);
  assert.match(route, /verified: false/);
  assert.doesNotMatch(route, /GENESIS-2026-11-06-001|proof_hash|const verified/);

  const migration = read("../sql/migrations/006_yatharth_identity_canonicalization.sql");
  assert.match(migration, /RENAME TO yatharth_accounts_legacy/);
  assert.match(migration, /RENAME COLUMN proof_hash TO legacy_proof_marker/);
  assert.match(migration, /CREATE UNIQUE INDEX IF NOT EXISTS yatharth_one_account_reserved_event_idx/);
  assert.match(migration, /CREATE OR REPLACE VIEW public\.yatharth_accounts/);
  assert.match(migration, /refusing identity reconciliation/);
});
