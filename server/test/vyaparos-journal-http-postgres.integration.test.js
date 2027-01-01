import test from "node:test";
import assert from "node:assert/strict";
import { randomUUID } from "node:crypto";
import { spawn } from "node:child_process";
import net from "node:net";
import pg from "pg";
import jwt from "jsonwebtoken";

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
const secret = "vyaparos-http-integration-only-secret";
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
    } catch (error) { lastError = error; }
    await new Promise(resolve => setTimeout(resolve, 150));
  }
  throw new Error(`API did not become healthy: ${lastError}`);
}

test("HTTP journal route enforces JWT, role and tenant boundaries against PostgreSQL", {
  skip: enabled ? false : "Requires SRI_VYAPAROS_HTTP_E2E=1 and a localhost disposable/test PostgreSQL DATABASE_URL",
  timeout: 60000
}, async () => {
  const pool = new Pool({ connectionString: databaseUrl, max: 6 });
  const ids = {
    owner: randomUUID(), viewer: randomUUID(), otherOwner: randomUUID(),
    business: randomUUID(), otherBusiness: randomUUID(), period: randomUUID(),
    cash: randomUUID(), income: randomUUID(), foreignAccount: randomUUID()
  };
  const prefix = `vyaparos-http-${randomUUID()}`;
  const port = await freePort();
  const baseUrl = `http://127.0.0.1:${port}`;
  let child;

  try {
    await pool.query(
      "insert into accounts(id,email,password_hash) values ($1,$2,'test-only'),($3,$4,'test-only'),($5,$6,'test-only')",
      [ids.owner, `${prefix}-owner@example.invalid`, ids.viewer, `${prefix}-viewer@example.invalid`, ids.otherOwner, `${prefix}-other@example.invalid`]
    );
    await pool.query(
      "insert into businesses(id,display_name,base_currency,created_by) values ($1,'HTTP Integration Business','INR',$2),($3,'HTTP Other Business','INR',$4)",
      [ids.business, ids.owner, ids.otherBusiness, ids.otherOwner]
    );
    await pool.query(
      "insert into business_memberships(business_id,account_id,role,status) values ($1,$2,'VIEWER','ACTIVE')",
      [ids.business, ids.viewer]
    );
    await pool.query(
      "insert into accounting_periods(id,business_id,period_name,start_date,end_date,created_by) values ($1,$2,'FY 2027','2027-01-01','2027-12-31',$3)",
      [ids.period, ids.business, ids.owner]
    );
    await pool.query(
      "insert into accounting_accounts(id,business_id,account_code,account_name,account_type) values ($1,$2,'1000','Cash','ASSET'),($3,$2,'4000','Service Income','INCOME'),($4,$5,'1000','Other Cash','ASSET')",
      [ids.cash, ids.business, ids.income, ids.foreignAccount, ids.otherBusiness]
    );

    child = spawn(process.execPath, ["src/index.js"], {
      cwd: new URL("../", import.meta.url),
      env: { ...process.env, PORT: String(port), DATABASE_URL: databaseUrl, JWT_SECRET: secret, NODE_ENV: "test", CORS_ORIGIN: baseUrl },
      stdio: ["ignore", "pipe", "pipe"]
    });
    let childOutput = "";
    child.stdout.setEncoding("utf8");
    child.stderr.setEncoding("utf8");
    child.stdout.on("data", chunk => { childOutput += chunk; });
    child.stderr.on("data", chunk => { childOutput += chunk; });
    await waitForHealth(baseUrl, child).catch(error => { throw new Error(`${error.message}; ${childOutput}`); });

    const ownerToken = jwt.sign({ sub: ids.owner }, secret, { issuer: "shirmani-social-api", expiresIn: "5m" });
    const viewerToken = jwt.sign({ sub: ids.viewer }, secret, { issuer: "shirmani-social-api", expiresIn: "5m" });
    const endpoint = `${baseUrl}/v1/vyaparos/businesses/${ids.business}/journals`;
    const payload = (key, extra = {}) => ({
      period_id: ids.period,
      entry_number: `${prefix}-${key}`,
      entry_date: "2027-01-01",
      currency: "INR",
      description: "HTTP integration service receipt",
      idempotency_key: `${prefix}-${key}`,
      lines: [
        { account_id: ids.cash, debit_minor: 25000, credit_minor: 0, narration: "Cash received" },
        { account_id: ids.income, debit_minor: 0, credit_minor: 25000, narration: "Service income" }
      ],
      ...extra
    });

    const unauthenticated = await fetch(endpoint, { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify(payload("no-auth")) });
    assert.equal(unauthenticated.status, 401);

    const forbidden = await fetch(endpoint, {
      method: "POST",
      headers: { "content-type": "application/json", authorization: `Bearer ${viewerToken}` },
      body: JSON.stringify(payload("viewer"))
    });
    assert.equal(forbidden.status, 403);
    assert.equal((await forbidden.json()).error, "BUSINESS_ROLE_FORBIDDEN");

    const request = () => fetch(endpoint, {
      method: "POST",
      headers: { "content-type": "application/json", authorization: `Bearer ${ownerToken}` },
      body: JSON.stringify(payload("persist"))
    });
    const first = await request();
    assert.equal(first.status, 201);
    const firstBody = await first.json();
    assert.equal(firstBody.duplicate, false);
    assert.equal(firstBody.entry.status, "POSTED");
    assert.equal(firstBody.entry.lines.length, 2);

    const duplicate = await request();
    assert.equal(duplicate.status, 200);
    const duplicateBody = await duplicate.json();
    assert.equal(duplicateBody.duplicate, true);
    assert.equal(duplicateBody.entry.id, firstBody.entry.id);

    const conflict = await fetch(endpoint, {
      method: "POST",
      headers: { "content-type": "application/json", authorization: `Bearer ${ownerToken}` },
      body: JSON.stringify(payload("persist", { description: "Different payload" }))
    });
    assert.equal(conflict.status, 409);
    assert.equal((await conflict.json()).error, "IDEMPOTENCY_CONFLICT");

    const crossTenant = await fetch(endpoint, {
      method: "POST",
      headers: { "content-type": "application/json", authorization: `Bearer ${ownerToken}` },
      body: JSON.stringify(payload("cross-tenant", {
        lines: [
          { account_id: ids.cash, debit_minor: 25000, credit_minor: 0 },
          { account_id: ids.foreignAccount, debit_minor: 0, credit_minor: 25000 }
        ]
      }))
    });
    assert.equal(crossTenant.status, 422);
    assert.equal((await crossTenant.json()).error, "JOURNAL_ACCOUNT_UNAVAILABLE");

    const persisted = await pool.query(
      "select count(*)::int as count from journal_entries where business_id=$1 and idempotency_key=$2",
      [ids.business, `${prefix}-persist`]
    );
    assert.equal(persisted.rows[0].count, 1);

    const journalList = await fetch(baseUrl + "/v1/vyaparos/businesses/" + ids.business + "/journals?from=2027-01-01&to=2027-12-31&currency=INR&limit=20&offset=0", {
      headers: { authorization: `Bearer ${ownerToken}` }
    });
    assert.equal(journalList.status, 200);
    const journalListBody = await journalList.json();
    assert.equal(journalListBody.count, 1);
    assert.equal(journalListBody.items[0].id, firstBody.entry.id);
    assert.equal(journalListBody.items[0].line_count, 2);

    const journalDetail = await fetch(baseUrl + "/v1/vyaparos/businesses/" + ids.business + "/journals/" + firstBody.entry.id, {
      headers: { authorization: `Bearer ${ownerToken}` }
    });
    assert.equal(journalDetail.status, 200);
    const journalDetailBody = await journalDetail.json();
    assert.equal(journalDetailBody.entry.lines.length, 2);
    assert.equal(journalDetailBody.entry.status, "POSTED");

    const periodsBefore = await fetch(baseUrl + "/v1/vyaparos/businesses/" + ids.business + "/periods", {
      headers: { authorization: `Bearer ${ownerToken}` }
    });
    assert.equal(periodsBefore.status, 200);
    assert.equal((await periodsBefore.json()).count, 1);

    const overlappingPeriod = await fetch(baseUrl + "/v1/vyaparos/businesses/" + ids.business + "/periods", {
      method: "POST",
      headers: { "content-type": "application/json", authorization: `Bearer ${ownerToken}` },
      body: JSON.stringify({ period_name: "Overlapping FY", start_date: "2027-06-01", end_date: "2028-05-31" })
    });
    assert.equal(overlappingPeriod.status, 409);
    assert.equal((await overlappingPeriod.json()).error, "ACCOUNTING_PERIOD_OVERLAP");

    const nextPeriod = await fetch(baseUrl + "/v1/vyaparos/businesses/" + ids.business + "/periods", {
      method: "POST",
      headers: { "content-type": "application/json", authorization: `Bearer ${ownerToken}` },
      body: JSON.stringify({ period_name: "FY 2028", start_date: "2028-01-01", end_date: "2028-12-31" })
    });
    assert.equal(nextPeriod.status, 201);
    assert.equal((await nextPeriod.json()).period.status, "OPEN");

    const viewerPeriodCreate = await fetch(baseUrl + "/v1/vyaparos/businesses/" + ids.business + "/periods", {
      method: "POST",
      headers: { "content-type": "application/json", authorization: `Bearer ${viewerToken}` },
      body: JSON.stringify({ period_name: "Viewer FY", start_date: "2029-01-01", end_date: "2029-12-31" })
    });
    assert.equal(viewerPeriodCreate.status, 403);

    const trialBalance = await fetch(
      baseUrl + "/v1/vyaparos/businesses/" + ids.business + "/reports/trial-balance?as_of=2027-01-01&currency=INR",
      { headers: { authorization: `Bearer ${ownerToken}` } }
    );
    assert.equal(trialBalance.status, 200);
    const trialBalanceBody = await trialBalance.json();
    assert.equal(trialBalanceBody.report, "TRIAL_BALANCE");
    assert.equal(trialBalanceBody.balanced, true);
    assert.equal(trialBalanceBody.totals.total_debit_minor, "25000");
    assert.equal(trialBalanceBody.totals.total_credit_minor, "25000");
    assert.equal(trialBalanceBody.accounts.length, 2);

    const generalLedger = await fetch(
      baseUrl + "/v1/vyaparos/businesses/" + ids.business +
        "/reports/general-ledger?account_id=" + ids.cash + "&from=2027-01-01&to=2027-12-31&currency=INR",
      { headers: { authorization: `Bearer ${ownerToken}` } }
    );
    assert.equal(generalLedger.status, 200);
    const generalLedgerBody = await generalLedger.json();
    assert.equal(generalLedgerBody.report, "GENERAL_LEDGER");
    assert.equal(generalLedgerBody.entries.length, 1);
    assert.equal(generalLedgerBody.entries[0].debit_minor, "25000");
    assert.equal(generalLedgerBody.totals.closing_debit_balance_minor, "25000");

    const profitAndLoss = await fetch(
      baseUrl + "/v1/vyaparos/businesses/" + ids.business +
        "/reports/profit-and-loss?from=2027-01-01&to=2027-12-31&currency=INR",
      { headers: { authorization: `Bearer ${ownerToken}` } }
    );
    assert.equal(profitAndLoss.status, 200);
    const profitAndLossBody = await profitAndLoss.json();
    assert.equal(profitAndLossBody.report, "PROFIT_AND_LOSS");
    assert.equal(profitAndLossBody.totals.income_minor, "25000");
    assert.equal(profitAndLossBody.totals.expenses_minor, "0");
    assert.equal(profitAndLossBody.totals.net_profit_minor, "25000");

    const balanceSheet = await fetch(
      baseUrl + "/v1/vyaparos/businesses/" + ids.business +
        "/reports/balance-sheet?as_of=2027-12-31&currency=INR",
      { headers: { authorization: `Bearer ${ownerToken}` } }
    );
    assert.equal(balanceSheet.status, 200);
    const balanceSheetBody = await balanceSheet.json();
    assert.equal(balanceSheetBody.report, "BALANCE_SHEET");
    assert.equal(balanceSheetBody.totals.assets_minor, "25000");
    assert.equal(balanceSheetBody.current_earnings_minor, "25000");
    assert.equal(balanceSheetBody.balanced, true);


    const invalidGeneralLedgerDate = await fetch(
      baseUrl + "/v1/vyaparos/businesses/" + ids.business +
        "/reports/general-ledger?account_id=" + ids.cash + "&from=2027-02-30&to=2027-12-31&currency=INR",
      { headers: { authorization: `Bearer ${ownerToken}` } }
    );
    assert.equal(invalidGeneralLedgerDate.status, 400);

    const foreignToken = jwt.sign({ sub: ids.otherOwner }, secret, { issuer: "shirmani-social-api", expiresIn: "5m" });
    const foreignReport = await fetch(
      baseUrl + "/v1/vyaparos/businesses/" + ids.business + "/reports/trial-balance?as_of=2027-01-01&currency=INR",
      { headers: { authorization: `Bearer ${foreignToken}` } }
    );
    assert.equal(foreignReport.status, 403);
  } finally {
    if (child && child.exitCode === null) {
      child.kill("SIGTERM");
      await new Promise(resolve => child.once("exit", resolve));
    }
    await pool.end();
  }
});
