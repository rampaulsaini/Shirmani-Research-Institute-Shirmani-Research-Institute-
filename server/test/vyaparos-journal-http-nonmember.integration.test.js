import test from "node:test";
import assert from "node:assert/strict";
import { randomUUID } from "node:crypto";
import { spawn } from "node:child_process";
import net from "node:net";
import pg from "pg";
import jwt from "jsonwebtoken";

const databaseUrl = process.env.DATABASE_URL;
const secret = "vyaparos-nonmember-http-test-only-secret";
const { Pool } = pg;

async function freePort() {
  const server = net.createServer();
  await new Promise((resolve, reject) => server.listen(0, "127.0.0.1", error => error ? reject(error) : resolve()));
  const { port } = server.address();
  await new Promise(resolve => server.close(resolve));
  return port;
}

async function waitForHealth(url, child) {
  const deadline = Date.now() + 15000;
  let lastError;
  while (Date.now() < deadline) {
    if (child.exitCode !== null) throw new Error(`API process exited early: ${child.exitCode}`);
    try {
      const response = await fetch(url + "/health");
      if (response.ok) return;
      lastError = new Error(`health status ${response.status}`);
    } catch (error) {
      lastError = error;
    }
    await new Promise(resolve => setTimeout(resolve, 150));
  }
  throw new Error(`API did not become healthy: ${lastError}`);
}

test("HTTP journal route rejects an authenticated non-member without persisting a journal", {
  skip: !databaseUrl ? "DATABASE_URL is not configured; targeted disposable PostgreSQL workflow runs this test" : false,
  timeout: 60000
}, async () => {
  const pool = new Pool({ connectionString: databaseUrl, max: 4 });
  const ids = {
    owner: randomUUID(),
    outsider: randomUUID(),
    business: randomUUID(),
    period: randomUUID(),
    cash: randomUUID(),
    income: randomUUID()
  };
  const prefix = `vyaparos-nonmember-${randomUUID()}`;
  const port = await freePort();
  const baseUrl = `http://127.0.0.1:${port}`;
  let child;

  try {
    await pool.query(
      "insert into accounts(id,email,password_hash) values ($1,$2,'test-only'),($3,$4,'test-only')",
      [ids.owner, `${prefix}-owner@example.invalid`, ids.outsider, `${prefix}-outsider@example.invalid`]
    );
    await pool.query(
      "insert into businesses(id,display_name,base_currency,created_by) values ($1,'Non-member HTTP Test Business','INR',$2)",
      [ids.business, ids.owner]
    );
    await pool.query(
      "insert into accounting_periods(id,business_id,period_name,start_date,end_date,created_by) values ($1,$2,'FY 2027','2027-01-01','2027-12-31',$3)",
      [ids.period, ids.business, ids.owner]
    );
    await pool.query(
      "insert into accounting_accounts(id,business_id,account_code,account_name,account_type) values ($1,$2,'1000','Cash','ASSET'),($3,$2,'4000','Service Income','INCOME')",
      [ids.cash, ids.business, ids.income]
    );

    child = spawn(process.execPath, ["src/index.js"], {
      cwd: new URL("../", import.meta.url),
      env: {
        ...process.env,
        PORT: String(port),
        DATABASE_URL: databaseUrl,
        JWT_SECRET: secret,
        NODE_ENV: "test",
        CORS_ORIGIN: baseUrl
      },
      stdio: ["ignore", "pipe", "pipe"]
    });
    let childOutput = "";
    child.stdout.setEncoding("utf8");
    child.stderr.setEncoding("utf8");
    child.stdout.on("data", chunk => { childOutput += chunk; });
    child.stderr.on("data", chunk => { childOutput += chunk; });
    await waitForHealth(baseUrl, child).catch(error => {
      throw new Error(`${error.message}; ${childOutput}`);
    });

    const token = jwt.sign({ sub: ids.outsider }, secret, {
      issuer: "shirmani-social-api",
      expiresIn: "5m"
    });
    const endpoint = `${baseUrl}/v1/vyaparos/businesses/${ids.business}/journals`;
    const response = await fetch(endpoint, {
      method: "POST",
      headers: {
        "content-type": "application/json",
        authorization: `Bearer ${token}`
      },
      body: JSON.stringify({
        period_id: ids.period,
        entry_number: `${prefix}-entry`,
        entry_date: "2027-01-01",
        currency: "INR",
        description: "Must not be posted by a non-member",
        idempotency_key: `${prefix}-idempotency`,
        lines: [
          { account_id: ids.cash, debit_minor: 5000, credit_minor: 0 },
          { account_id: ids.income, debit_minor: 0, credit_minor: 5000 }
        ]
      })
    });

    assert.equal(response.status, 403);
    assert.equal((await response.json()).error, "BUSINESS_ACCESS_DENIED");

    const persisted = await pool.query(
      "select count(*)::int as count from journal_entries where business_id=$1 and idempotency_key=$2",
      [ids.business, `${prefix}-idempotency`]
    );
    assert.equal(persisted.rows[0].count, 0);
  } finally {
    if (child && child.exitCode === null) {
      child.kill("SIGTERM");
      await new Promise(resolve => child.once("exit", resolve));
    }
    await pool.end();
  }
});
