import test from "node:test";
import assert from "node:assert/strict";
import { randomUUID } from "node:crypto";
import { spawn } from "node:child_process";
import { once } from "node:events";
import { createServer } from "node:net";
import { fileURLToPath } from "node:url";
import pg from "pg";
import jwt from "jsonwebtoken";

const { Pool } = pg;
const databaseUrl = process.env.DATABASE_URL || "";
const databaseTargetIsDisposable = (() => {
  try {
    const parsed = new URL(databaseUrl);
    return ["localhost", "127.0.0.1", "::1"].includes(parsed.hostname) &&
      /test|disposable|review/i.test(parsed.pathname);
  } catch { return false; }
})();
const enabled = process.env.SRI_VYAPAROS_HTTP_E2E === "1" &&
  Boolean(databaseUrl) && databaseTargetIsDisposable;

async function unusedPort() {
  const server = createServer();
  server.listen(0, "127.0.0.1");
  await once(server, "listening");
  const port = server.address().port;
  await new Promise((resolve, reject) => server.close(error => error ? reject(error) : resolve()));
  return port;
}

async function waitForServer(baseUrl, child) {
  const deadline = Date.now() + 15_000;
  while (Date.now() < deadline) {
    if (child.exitCode !== null) throw new Error("API process exited before becoming ready");
    try {
      const response = await fetch(baseUrl + "/api/health");
      if (response.ok) return;
    } catch {}
    await new Promise(resolve => setTimeout(resolve, 150));
  }
  throw new Error("API process did not become ready within 15 seconds");
}

test("VyaparOS HTTP routes enforce authentication, tenant scope and PostgreSQL journal outcomes", {
  skip: enabled ? false : "Requires the explicitly enabled disposable localhost PostgreSQL CI database"
}, async () => {
  const pool = new Pool({ connectionString: databaseUrl, max: 8 });
  // Test-only DDL uses a separate setup connection; API traffic stays least-privilege.
  const setupDatabaseUrl = process.env.E2E_SETUP_DATABASE_URL || databaseUrl;
  const setupPool = new Pool({ connectionString: setupDatabaseUrl, max: 2 });
  const secret = "http-e2e-only-" + randomUUID();
  const port = await unusedPort();
  const baseUrl = `http://127.0.0.1:${port}`;
  const apiPath = fileURLToPath(new URL("../src/index.js", import.meta.url));
  const child = spawn(process.execPath, [apiPath], {
    cwd: process.cwd(),
    env: { ...process.env, PORT: String(port), DATABASE_URL: databaseUrl, JWT_SECRET: secret, NODE_ENV: "test" },
    stdio: ["ignore", "ignore", "pipe"]
  });
  const stderr = [];
  child.stderr.on("data", chunk => stderr.push(String(chunk)));
  const accounts = {
    owner: randomUUID(), otherOwner: randomUUID()
  };
  const suffix = randomUUID();
  const token = id => jwt.sign({ sub: id }, secret, { expiresIn: "5m", issuer: "shirmani-social-api" });
  const request = async (path, { method = "GET", bearer, body } = {}) => {
    const headers = {};
    if (bearer) headers.authorization = "Bearer " + bearer;
    if (body !== undefined) headers["content-type"] = "application/json";
    const response = await fetch(baseUrl + path, {
      method, headers, body: body === undefined ? undefined : JSON.stringify(body)
    });
    const text = await response.text();
    let payload;
    try { payload = text ? JSON.parse(text) : null; } catch { payload = text; }
    return { status: response.status, payload };
  };

  try {
    await pool.query(
      "insert into accounts(id,email,password_hash) values($1,$2,'http-e2e-only'),($3,$4,'http-e2e-only')",
      [accounts.owner, `http-e2e-${suffix}@example.invalid`, accounts.otherOwner, `http-e2e-other-${suffix}@example.invalid`]
    );
    await waitForServer(baseUrl, child);

    assert.equal((await request("/v1/vyaparos/businesses")).status, 401);
    assert.equal((await request("/v1/vyaparos/businesses", { bearer: "not-a-valid-token" })).status, 401);
    assert.equal((await request("/v1/vyaparos/businesses/not-a-uuid/accounts", { bearer: token(accounts.owner) })).status, 400);

    const ownerToken = token(accounts.owner);
    const otherToken = token(accounts.otherOwner);
    const createdA = await request("/v1/vyaparos/businesses", {
      method: "POST", bearer: ownerToken,
      body: { display_name: "HTTP Integration A " + suffix, base_currency: "INR", timezone: "Asia/Kolkata" }
    });
    assert.equal(createdA.status, 201, JSON.stringify(createdA.payload));
    const businessA = createdA.payload.business.id;

    const createdB = await request("/v1/vyaparos/businesses", {
      method: "POST", bearer: otherToken,
      body: { display_name: "HTTP Integration B " + suffix, base_currency: "INR", timezone: "Asia/Kolkata" }
    });
    assert.equal(createdB.status, 201, JSON.stringify(createdB.payload));
    const businessB = createdB.payload.business.id;

    const listedA = await request("/v1/vyaparos/businesses", { bearer: ownerToken });
    assert.equal(listedA.status, 200);
    assert.ok(listedA.payload.items.some(item => item.id === businessA));
    assert.ok(!listedA.payload.items.some(item => item.id === businessB));

    const createAccount = async (businessId, bearer, code, name, type) => request(
      `/v1/vyaparos/businesses/${businessId}/accounts`,
      { method: "POST", bearer, body: { account_code: code, account_name: name, account_type: type } }
    );
    const cashA = await createAccount(businessA, ownerToken, "C" + suffix.replaceAll("-", "").slice(0, 10), "Cash A", "ASSET");
    const incomeA = await createAccount(businessA, ownerToken, "I" + suffix.replaceAll("-", "").slice(0, 10), "Income A", "INCOME");
    const cashB = await createAccount(businessB, otherToken, "B" + suffix.replaceAll("-", "").slice(0, 10), "Cash B", "ASSET");
    assert.equal(cashA.status, 201, JSON.stringify(cashA.payload));
    assert.equal(incomeA.status, 201, JSON.stringify(incomeA.payload));
    assert.equal(cashB.status, 201, JSON.stringify(cashB.payload));

    const chartA = await request(`/v1/vyaparos/businesses/${businessA}/accounts`, { bearer: ownerToken });
    assert.equal(chartA.status, 200);
    assert.equal(chartA.payload.items.length, 2);
    assert.ok(chartA.payload.items.every(item => item.business_id === businessA));

    const period = await pool.query(
      "insert into accounting_periods(business_id,period_name,start_date,end_date,created_by) values($1,$2,'2027-01-01','2027-12-31',$3) returning id",
      [businessA, "HTTP E2E " + suffix, accounts.owner]
    );
    const periodId = period.rows[0].id;
    const journalInput = (key, extra = {}) => ({
      period_id: periodId,
      entry_number: "HTTP-" + suffix + "-" + key,
      entry_date: "2027-01-01",
      currency: "INR",
      description: "HTTP route integration test",
      idempotency_key: "HTTP-" + suffix + "-" + key,
      lines: [
        { account_id: cashA.payload.account.id, debit_minor: 4200, credit_minor: 0, narration: "Cash received" },
        { account_id: incomeA.payload.account.id, debit_minor: 0, credit_minor: 4200, narration: "Service income" }
      ],
      ...extra
    });
    const route = `/v1/vyaparos/businesses/${businessA}/journals`;

    const unbalanced = journalInput("unbalanced", {
      lines: [
        { account_id: cashA.payload.account.id, debit_minor: 4200, credit_minor: 0 },
        { account_id: incomeA.payload.account.id, debit_minor: 0, credit_minor: 4100 }
      ]
    });
    const invalid = await request(route, { method: "POST", bearer: ownerToken, body: unbalanced });
    assert.equal(invalid.status, 400);
    assert.equal(invalid.payload.error, "UNBALANCED_JOURNAL");

    const crossTenant = journalInput("cross-tenant", {
      lines: [
        { account_id: cashA.payload.account.id, debit_minor: 4200, credit_minor: 0 },
        { account_id: cashB.payload.account.id, debit_minor: 0, credit_minor: 4200 }
      ]
    });
    const denied = await request(route, { method: "POST", bearer: ownerToken, body: crossTenant });
    assert.equal(denied.status, 422);
    assert.equal(denied.payload.error, "JOURNAL_ACCOUNT_UNAVAILABLE");

    const missingReversal = journalInput("missing-reversal", {
      reversal_of: "50000000-0000-4000-8000-000000000099",
      lines: [
        { account_id: cashA.payload.account.id, debit_minor: 0, credit_minor: 4200, narration: "Reverse missing original" },
        { account_id: incomeA.payload.account.id, debit_minor: 4200, credit_minor: 0, narration: "Reverse missing original" }
      ]
    });
    const missingReversalResponse = await request(route, { method: "POST", bearer: ownerToken, body: missingReversal });
    assert.equal(missingReversalResponse.status, 422);
    assert.equal(missingReversalResponse.payload.error, "INVALID_REVERSAL_TARGET");

    const posted = await request(route, { method: "POST", bearer: ownerToken, body: journalInput("posted") });
    assert.equal(posted.status, 201, JSON.stringify(posted.payload));
    assert.equal(posted.payload.entry.status, "POSTED");
    assert.equal(posted.payload.entry.lines.length, 2);

    const duplicate = await request(route, { method: "POST", bearer: ownerToken, body: journalInput("posted") });
    assert.equal(duplicate.status, 200);
    assert.equal(duplicate.payload.duplicate, true);
    assert.equal(duplicate.payload.entry.id, posted.payload.entry.id);

    const conflict = await request(route, {
      method: "POST", bearer: ownerToken,
      body: journalInput("posted", { description: "Different payload with same idempotency key" })
    });
    assert.equal(conflict.status, 409);
    assert.equal(conflict.payload.error, "IDEMPOTENCY_CONFLICT");

    const trigger = "http_e2e_fail_" + suffix.replaceAll("-", "");
    const triggerFunction = trigger + "_fn";
    await setupPool.query(`create function ${triggerFunction}() returns trigger language plpgsql as $$ begin if new.narration = 'FORCE_HTTP_ROLLBACK' then raise exception 'HTTP_E2E_INJECTED_FAILURE'; end if; return new; end $$`);
    await setupPool.query(`create trigger ${trigger} before insert on journal_lines for each row execute function ${triggerFunction}()`);
    try {
      const rollbackInput = journalInput("rollback", {
        lines: [
          { account_id: cashA.payload.account.id, debit_minor: 4200, credit_minor: 0, narration: "FORCE_HTTP_ROLLBACK" },
          { account_id: incomeA.payload.account.id, debit_minor: 0, credit_minor: 4200, narration: "Service income" }
        ]
      });
      const failed = await request(route, { method: "POST", bearer: ownerToken, body: rollbackInput });
      assert.equal(failed.status, 503);
      assert.equal(failed.payload.error, "VYAPAROS_JOURNAL_POST_UNAVAILABLE");
      const noHeader = await pool.query(
        "select count(*)::int as count from journal_entries where business_id=$1 and idempotency_key=$2",
        [businessA, rollbackInput.idempotency_key]
      );
      assert.equal(noHeader.rows[0].count, 0);
    } finally {
      await setupPool.query(`drop trigger if exists ${trigger} on journal_lines`);
      await setupPool.query(`drop function if exists ${triggerFunction}()`);
    }

    const original = posted.payload.entry;
    const reversalInput = journalInput("reversal", {
      reversal_of: original.id,
      description: "HTTP exact reversal",
      lines: [
        { account_id: cashA.payload.account.id, debit_minor: 0, credit_minor: 4200 },
        { account_id: incomeA.payload.account.id, debit_minor: 4200, credit_minor: 0 }
      ]
    });
    const reversed = await request(route, { method: "POST", bearer: ownerToken, body: reversalInput });
    assert.equal(reversed.status, 201, JSON.stringify(reversed.payload));
    assert.equal(reversed.payload.entry.reversal_of, original.id);
    const secondReversal = await request(route, {
      method: "POST", bearer: ownerToken,
      body: journalInput("second-reversal", {
        reversal_of: original.id,
        lines: [
          { account_id: cashA.payload.account.id, debit_minor: 0, credit_minor: 4200 },
          { account_id: incomeA.payload.account.id, debit_minor: 4200, credit_minor: 0 }
        ]
      })
    });
    assert.equal(secondReversal.status, 409);
    assert.equal(secondReversal.payload.error, "JOURNAL_CONFLICT");

    // Trial Balance is served through the authenticated HTTP API and must
    // aggregate only POSTED entries for the requested currency and cutoff.
    const trialBalance = await request(
      `/v1/vyaparos/businesses/${businessA}/reports/trial-balance?as_of=2027-01-01&currency=INR`,
      { bearer: ownerToken }
    );
    assert.equal(trialBalance.status, 200, JSON.stringify(trialBalance.payload));
    assert.equal(trialBalance.payload.report, "TRIAL_BALANCE");
    assert.equal(trialBalance.payload.business_id, businessA);
    assert.equal(trialBalance.payload.currency, "INR");
    assert.equal(trialBalance.payload.balanced, true);
    assert.equal(trialBalance.payload.totals.total_debit_minor, "8400");
    assert.equal(trialBalance.payload.totals.total_credit_minor, "8400");

    const otherCurrency = await request(
      `/v1/vyaparos/businesses/${businessA}/reports/trial-balance?as_of=2027-01-01&currency=USD`,
      { bearer: ownerToken }
    );
    assert.equal(otherCurrency.status, 200, JSON.stringify(otherCurrency.payload));
    assert.equal(otherCurrency.payload.totals.total_debit_minor, "0");
    assert.equal(otherCurrency.payload.totals.total_credit_minor, "0");

    const invalidReportDate = await request(
      `/v1/vyaparos/businesses/${businessA}/reports/trial-balance?as_of=2027-02-30&currency=INR`,
      { bearer: ownerToken }
    );
    assert.equal(invalidReportDate.status, 400);

    const generalLedger = await request(
      `/v1/vyaparos/businesses/${businessA}/reports/general-ledger?account_id=${cashA.payload.account.id}&from=2027-01-01&to=2027-01-31&currency=INR`,
      { bearer: ownerToken }
    );
    assert.equal(generalLedger.status, 200, JSON.stringify(generalLedger.payload));
    assert.equal(generalLedger.payload.report, "GENERAL_LEDGER");
    assert.equal(generalLedger.payload.entries.length, 2);
    assert.equal(generalLedger.payload.totals.debit_minor, "4200");
    assert.equal(generalLedger.payload.totals.credit_minor, "4200");
    assert.equal(generalLedger.payload.totals.closing_debit_balance_minor, "0");
    assert.equal(generalLedger.payload.totals.closing_credit_balance_minor, "0");

    const crossTenantLedger = await request(
      `/v1/vyaparos/businesses/${businessA}/reports/general-ledger?account_id=${cashB.payload.account.id}&from=2027-01-01&to=2027-01-31&currency=INR`,
      { bearer: ownerToken }
    );
    assert.equal(crossTenantLedger.status, 404);
    assert.equal(crossTenantLedger.payload.error, "LEDGER_ACCOUNT_NOT_FOUND");
  } finally {
    child.kill("SIGTERM");
    if (child.exitCode === null) {
      await Promise.race([once(child, "exit"), new Promise(resolve => setTimeout(resolve, 3000))]);
      if (child.exitCode === null) child.kill("SIGKILL");
    }
    await pool.end();
    await setupPool.end();
    if (child.exitCode !== 0 && child.exitCode !== null && stderr.length) {
      // Keep diagnostics available when the child fails; assertions above remain primary.
      process.stderr.write(stderr.join("").slice(-4000));
    }
  }
});
