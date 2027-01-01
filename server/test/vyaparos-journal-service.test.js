import test from "node:test";
import assert from "node:assert/strict";
import { postJournal } from "../src/vyaparos/journal-service.js";

const businessId = "20000000-0000-4000-8000-000000000001";
const ownerId = "10000000-0000-4000-8000-000000000001";
const cashId = "30000000-0000-4000-8000-000000000001";
const incomeId = "30000000-0000-4000-8000-000000000002";
const periodId = "40000000-0000-4000-8000-000000000001";
const entryId = "50000000-0000-4000-8000-000000000001";

function fakePool(responses = []) {
  const calls = [];
  const client = {
    async query(sql, params = []) {
      calls.push({ sql: sql.replace(/\\s+/g, " ").trim(), params });
      const next = responses.shift();
      if (next instanceof Error) throw next;
      return next || { rows: [] };
    },
    release() { calls.push({ sql: "release", params: [] }); }
  };
  return { calls, connect: async () => client };
}

function validInput(overrides = {}) {
  return {
    period_id: periodId,
    entry_number: "JV-0001",
    entry_date: "2027-01-01",
    currency: "INR",
    description: "Opening service income",
    idempotency_key: "request-0001",
    lines: [
      { account_id: cashId, debit_minor: 10000, credit_minor: 0, narration: "Cash received" },
      { account_id: incomeId, debit_minor: 0, credit_minor: 10000, narration: "Service income" }
    ],
    ...overrides
  };
}

function successfulResponses() {
  return [
    { rows: [] },
    { rows: [{ role: "OWNER" }] },
    { rows: [] },
    { rows: [{ start_date: "2027-01-01", end_date: "2027-12-31", status: "OPEN" }] },
    { rows: [{ id: cashId }, { id: incomeId }] },
    { rows: [{ id: entryId }] },
    { rows: [] },
    { rows: [] },
    { rows: [], rowCount: 1 },
    { rows: [{ id: entryId, business_id: businessId, status: "POSTED", currency: "INR", created_by: ownerId, posted_by: ownerId }] },
    { rows: [
      { line_number: 1, account_id: cashId, debit_minor: "10000", credit_minor: "0" },
      { line_number: 2, account_id: incomeId, debit_minor: "0", credit_minor: "10000" }
    ] },
    { rows: [] }
  ];
}

test("posts a balanced journal atomically and returns persisted header and lines", async () => {
  const pool = fakePool(successfulResponses());
  const result = await postJournal(pool, businessId, ownerId, validInput());
  assert.equal(result.duplicate, false);
  assert.equal(result.entry.id, entryId);
  assert.equal(result.entry.status, "POSTED");
  assert.equal(result.entry.lines.length, 2);
  assert.equal(pool.calls[0].sql, "begin");
  assert.ok(pool.calls.some(call => call.sql.startsWith("update journal_entries set status='POSTED'")));
  assert.equal(pool.calls.at(-2).sql, "commit");
  assert.equal(pool.calls.at(-1).sql, "release");
});

test("rejects a viewer before reading or writing journal data", async () => {
  const pool = fakePool([{ rows: [] }, { rows: [{ role: "VIEWER" }] }, { rows: [] }]);
  await assert.rejects(postJournal(pool, businessId, ownerId, validInput()), /BUSINESS_ROLE_FORBIDDEN/);
  assert.ok(pool.calls.some(call => call.sql === "rollback"));
  assert.ok(!pool.calls.some(call => call.sql.startsWith("insert into journal_entries")));
});

test("rejects unbalanced input before acquiring a database connection", async () => {
  let connected = false;
  const pool = { connect: async () => { connected = true; throw new Error("unexpected connection"); } };
  await assert.rejects(postJournal(pool, businessId, ownerId, validInput({
    lines: [
      { account_id: cashId, debit_minor: 10000, credit_minor: 0 },
      { account_id: incomeId, debit_minor: 0, credit_minor: 9999 }
    ]
  })), /UNBALANCED_JOURNAL/);
  assert.equal(connected, false);
});

test("rolls back the complete journal if a line insert fails", async () => {
  const responses = successfulResponses();
  responses[7] = new Error("simulated second-line insert failure");
  const pool = fakePool(responses);
  await assert.rejects(postJournal(pool, businessId, ownerId, validInput()), /simulated second-line insert failure/);
  assert.ok(pool.calls.some(call => call.sql === "rollback"));
  assert.ok(!pool.calls.some(call => call.sql === "commit"));
});

test("rejects posting outside an open accounting period", async () => {
  const pool = fakePool([
    { rows: [] },
    { rows: [{ role: "OWNER" }] },
    { rows: [] },
    { rows: [{ start_date: "2027-02-01", end_date: "2027-12-31", status: "OPEN" }] },
    { rows: [] }
  ]);
  await assert.rejects(postJournal(pool, businessId, ownerId, validInput()), /ACCOUNTING_PERIOD_NOT_OPEN/);
  assert.ok(pool.calls.some(call => call.sql === "rollback"));
  assert.ok(!pool.calls.some(call => call.sql.startsWith("insert into journal_entries")));
});

test("rejects a journal that references an account outside the active business chart", async () => {
  const pool = fakePool([
    { rows: [] },
    { rows: [{ role: "OWNER" }] },
    { rows: [] },
    { rows: [{ start_date: "2027-01-01", end_date: "2027-12-31", status: "OPEN" }] },
    { rows: [{ id: cashId }] }
  ]);
  await assert.rejects(postJournal(pool, businessId, ownerId, validInput()), /JOURNAL_ACCOUNT_UNAVAILABLE/);
  assert.ok(pool.calls.some(call => call.sql === "rollback"));
  assert.ok(!pool.calls.some(call => call.sql.startsWith("insert into journal_entries")));
});
