import test from "node:test";
import assert from "node:assert/strict";
import { getProfitAndLoss, getBalanceSheet } from "../src/vyaparos/financial-statement-service.js";

const business = "20000000-0000-4000-8000-000000000001";
const owner = "10000000-0000-4000-8000-000000000001";

function poolWith(responses) {
  const calls = [];
  const client = {
    async query(sql, params = []) {
      calls.push({ sql: sql.replace(/\\s+/g, " ").trim(), params });
      const next = responses.shift();
      if (next instanceof Error) throw next;
      return next || { rows: [] };
    },
    release() { calls.push({ sql: "release" }); }
  };
  return { calls, connect: async () => client };
}

test("profit and loss separates income and expense normal balances exactly", async () => {
  const pool = poolWith([
    { rows: [] },
    { rows: [{ role: "OWNER" }] },
    { rows: [
      { account_id: "i1", account_code: "4000", account_name: "Service Income", account_type: "INCOME", debit_minor: "0", credit_minor: "9007199254740993" },
      { account_id: "e1", account_code: "5000", account_name: "Rent", account_type: "EXPENSE", debit_minor: "300", credit_minor: "0" }
    ] },
    { rows: [] }
  ]);
  const report = await getProfitAndLoss(pool, owner, business, "2027-01-01", "2027-12-31", "INR");
  assert.equal(report.report, "PROFIT_AND_LOSS");
  assert.equal(report.totals.income_minor, "9007199254740993");
  assert.equal(report.totals.expenses_minor, "300");
  assert.equal(report.totals.net_profit_minor, "9007199254740693");
  assert.match(pool.calls[2].sql, /e.status='POSTED'/);
  assert.match(pool.calls[2].sql, /e.currency=\\$2/);
  assert.equal(pool.calls.at(-2).sql, "commit");
});

test("balance sheet includes all-history current earnings and checks equation", async () => {
  const pool = poolWith([
    { rows: [] },
    { rows: [{ role: "OWNER" }] },
    { rows: [
      { account_id: "a", account_code: "1000", account_name: "Cash", account_type: "ASSET", debit_minor: "1000", credit_minor: "0" },
      { account_id: "l", account_code: "2000", account_name: "Payable", account_type: "LIABILITY", debit_minor: "0", credit_minor: "200" },
      { account_id: "e", account_code: "3000", account_name: "Capital", account_type: "EQUITY", debit_minor: "0", credit_minor: "500" },
      { account_id: "i", account_code: "4000", account_name: "Income", account_type: "INCOME", debit_minor: "0", credit_minor: "400" },
      { account_id: "x", account_code: "5000", account_name: "Expense", account_type: "EXPENSE", debit_minor: "100", credit_minor: "0" }
    ] },
    { rows: [] }
  ]);
  const report = await getBalanceSheet(pool, owner, business, "2027-12-31", "INR");
  assert.equal(report.current_earnings_minor, "300");
  assert.equal(report.totals.assets_minor, "1000");
  assert.equal(report.totals.liabilities_minor, "200");
  assert.equal(report.totals.equity_minor, "500");
  assert.equal(report.totals.liabilities_and_equity_including_current_earnings_minor, "1000");
  assert.equal(report.balanced, true);
});

test("financial statements reject non-members and invalid date/currency before connecting", async () => {
  const pool = poolWith([{ rows: [] }, { rows: [] }]);
  await assert.rejects(getProfitAndLoss(pool, owner, business, "2027-01-01", "2027-01-31", "INR"), /BUSINESS_ACCESS_DENIED/);
  assert.equal(pool.calls.at(-2).sql, "rollback");
  let connected = false;
  const noConnect = { connect: async () => { connected = true; throw new Error("unexpected"); } };
  await assert.rejects(getBalanceSheet(noConnect, owner, business, "2027-02-30", "INR"), /INVALID_STATEMENT_DATE/);
  await assert.rejects(getProfitAndLoss(noConnect, owner, business, "2027-02-01", "2027-01-31", "INR"), /INVALID_STATEMENT_DATE_RANGE/);
  await assert.rejects(getBalanceSheet(noConnect, owner, business, "2027-01-31", "ZZZ"), /INVALID_STATEMENT_CURRENCY/);
  assert.equal(connected, false);
});
