import test from "node:test";
import assert from "node:assert/strict";
import { getGeneralLedger } from "../src/vyaparos/general-ledger-service.js";

const business = "20000000-0000-4000-8000-000000000001";
const owner = "10000000-0000-4000-8000-000000000001";
const ledgerAccount = "30000000-0000-4000-8000-000000000001";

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

test("general ledger is tenant-scoped, posted-only and preserves exact running balances", async () => {
  const pool = poolWith([
    { rows: [] },
    { rows: [{ role: "OWNER" }] },
    { rows: [{ account_id: ledgerAccount, account_code: "1000", account_name: "Cash", account_type: "ASSET", is_active: true }] },
    { rows: [{ debit_minor: "9007199254740993", credit_minor: "0" }] },
    { rows: [
      { journal_entry_id: "j1", entry_number: "JV-1", entry_date: "2027-01-03", currency: "INR", description: "Cash receipt", line_number: 1, debit_minor: "10", credit_minor: "0", narration: null },
      { journal_entry_id: "j2", entry_number: "JV-2", entry_date: "2027-01-04", currency: "INR", description: "Cash expense", line_number: 1, debit_minor: "0", credit_minor: "3", narration: "paid" }
    ] },
    { rows: [] }
  ]);
  const report = await getGeneralLedger(pool, owner, business, ledgerAccount, "2027-01-01", "2027-01-31", "INR");
  assert.equal(report.report, "GENERAL_LEDGER");
  assert.equal(report.opening.debit_balance_minor, "9007199254740993");
  assert.equal(report.entries[0].debit_balance_minor, "9007199254741003");
  assert.equal(report.entries[1].debit_balance_minor, "9007199254741000");
  assert.equal(report.totals.debit_minor, "10");
  assert.equal(report.totals.credit_minor, "3");
  assert.match(pool.calls[3].sql, /e.status='POSTED'/);
  assert.match(pool.calls[4].sql, /e.status='POSTED'/);
  assert.equal(pool.calls.at(-2).sql, "commit");
});

test("general ledger rejects non-members and rolls back", async () => {
  const pool = poolWith([{ rows: [] }, { rows: [] }]);
  await assert.rejects(
    getGeneralLedger(pool, owner, business, ledgerAccount, "2027-01-01", "2027-01-31", "INR"),
    /BUSINESS_ACCESS_DENIED/
  );
  assert.equal(pool.calls.at(-2).sql, "rollback");
});

test("general ledger rejects cross-tenant or unknown account", async () => {
  const pool = poolWith([{ rows: [] }, { rows: [{ role: "OWNER" }] }, { rows: [] }]);
  await assert.rejects(
    getGeneralLedger(pool, owner, business, ledgerAccount, "2027-01-01", "2027-01-31", "INR"),
    /LEDGER_ACCOUNT_NOT_FOUND/
  );
});

test("general ledger rejects invalid dates, range and currency before connecting", async () => {
  let connected = false;
  const pool = { connect: async () => { connected = true; throw new Error("unexpected"); } };
  await assert.rejects(getGeneralLedger(pool, owner, business, ledgerAccount, "2027-02-30", "2027-03-01", "INR"), /INVALID_LEDGER_DATE_RANGE/);
  await assert.rejects(getGeneralLedger(pool, owner, business, ledgerAccount, "2027-03-02", "2027-03-01", "INR"), /INVALID_LEDGER_DATE_RANGE/);
  await assert.rejects(getGeneralLedger(pool, owner, business, ledgerAccount, "2027-03-01", "2027-03-02", "ZZZ"), /INVALID_LEDGER_CURRENCY/);
  assert.equal(connected, false);
});
