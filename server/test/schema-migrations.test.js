import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const databaseUrl = process.env.TEST_DATABASE_URL;

test("canonical PostgreSQL baseline and ordered migrations execute on a fresh database", {
  skip: !databaseUrl
}, async () => {
  const { Client } = await import("pg");
  const client = new Client({ connectionString: databaseUrl });
  const sqlFiles = [
    "../sql/schema.sql",
    "../sql/migrations/002_platform_hardening.sql",
    "../sql/migrations/003_private_income_proof.sql",
    "../sql/migrations/004_delivery_acceptance_evidence.sql",
    "../sql/migrations/004_yatharth_genesis_account_registry.sql",
    "../sql/migrations/005_yatharth_public_verification.sql"
  ];

  await client.connect();
  try {
    for (const relativePath of sqlFiles) {
      const sql = fs.readFileSync(path.join(here, relativePath), "utf8");
      try {
        await client.query(sql);
      } catch (error) {
        throw new Error(`Failed applying ${relativePath}: ${error.message}`, { cause: error });
      }
    }

    const { rows } = await client.query(
      "select to_regclass('public.accounts') is not null as accounts, " +
      "to_regclass('public.client_enquiries') is not null as enquiries, " +
      "to_regclass('public.orders') is not null as orders, " +
      "to_regclass('public.paid_orders') is not null as paid_orders, " +
      "to_regclass('public.yatharth_accounts') is not null as yatharth_accounts"
    );
    assert.deepEqual(rows[0], {
      accounts: true,
      enquiries: true,
      orders: true,
      paid_orders: true,
      yatharth_accounts: true
    });

    const { rows: genesis } = await client.query(
      "select account_id,status from yatharth_accounts where account_id='YTH-0000000001'"
    );
    assert.equal(genesis[0]?.status, "RESERVED_PERMANENT");
  } finally {
    await client.end();
  }
});
