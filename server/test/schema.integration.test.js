import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import test from "node:test";
import { Client } from "pg";

const hasDatabase = Boolean(process.env.DATABASE_URL);

test("fresh PostgreSQL database accepts the canonical baseline and migrations", {
  skip: !hasDatabase,
  timeout: 60_000
}, async () => {
  const client = new Client({ connectionString: process.env.DATABASE_URL });
  await client.connect();

  try {
    const sqlFiles = [
      "../sql/schema.sql",
      "../sql/migrations/002_platform_hardening.sql",
      "../sql/migrations/003_private_income_proof.sql",
      "../sql/migrations/004_delivery_acceptance_evidence.sql",
      "../sql/migrations/004_yatharth_genesis_account_registry.sql",
      "../sql/migrations/005_yatharth_public_verification.sql"
    ];

    for (const relativePath of sqlFiles) {
      const source = await readFile(new URL(relativePath, import.meta.url), "utf8");
      await client.query(source);
    }

    const expectedTables = [
      "accounts", "profiles", "posts", "client_enquiries", "self_interviews",
      "marketplace_listings", "ai_tasks", "reports", "audit_events", "transactions",
      "orders", "follows", "comments", "reactions", "notifications", "media_assets",
      "ai_agents", "ai_task_events", "privacy_requests", "verification_evidence",
      "course_enrollments", "work_orders", "disputes", "verification_reviews",
      "paid_orders", "yatharth_account_registry", "yatharth_account_events",
      "yatharth_accounts"
    ];
    const tableCheck = await client.query(
      "select name from unnest($1::text[]) as t(name) where to_regclass('public.' || quote_ident(name)) is null",
      [expectedTables]
    );
    assert.deepEqual(tableCheck.rows, [], "all expected baseline and migration tables must exist");

    const deliveryColumns = await client.query(
      "select column_name from information_schema.columns where table_schema='public' and table_name='orders' and column_name = any($1::text[])",
      [["delivery_reference", "delivered_at", "customer_acceptance_reference", "customer_accepted_at"]]
    );
    assert.deepEqual(
      deliveryColumns.rows.map(row => row.column_name).sort(),
      ["customer_acceptance_reference", "customer_accepted_at", "delivered_at", "delivery_reference"].sort(),
      "delivery and customer-acceptance columns must be installed"
    );

    const genesis = await client.query(`
      select
        r.account_number,
        r.account_type,
        r.owner_label,
        p.status as public_status,
        p.proof_hash,
        (
          select count(*)::int
          from yatharth_account_events e
          where e.account_number = r.account_number
            and e.event_type = 'ACCOUNT_RESERVED'
        ) as reservation_event_count
      from yatharth_account_registry r
      join yatharth_accounts p on p.account_id = r.account_number
      where r.account_number = 'YTH-0000000001'
    `);
    assert.equal(genesis.rows.length, 1, "Genesis identity must exist in both current records");
    assert.equal(genesis.rows[0].account_type, "GENESIS");
    assert.equal(genesis.rows[0].owner_label, "Shirmani Founder Account");
    assert.equal(genesis.rows[0].public_status, "RESERVED_PERMANENT");
    assert.equal(genesis.rows[0].proof_hash, "GENESIS-2026-11-06-001");
    assert.equal(genesis.rows[0].reservation_event_count, 1, "exactly one reservation event is expected");

    const ownerIndex = await client.query(
      "select to_regclass('public.media_assets_owner_idx') is not null as present"
    );
    assert.equal(ownerIndex.rows[0].present, true, "migration 002 owner index must exist");
  } finally {
    await client.end();
  }
});
