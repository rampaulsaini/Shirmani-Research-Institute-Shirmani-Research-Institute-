import test from "node:test";
import assert from "node:assert/strict";
import { createBusiness, listBusinesses, listChartOfAccounts, createChartAccount } from "../src/vyaparos/business-service.js";

const ownerId = "10000000-0000-4000-8000-000000000001";
const businessId = "20000000-0000-4000-8000-000000000001";

function fakePool(responses = []) {
  const calls = [];
  const client = {
    async query(sql, params = []) {
      calls.push({ sql: sql.replace(/\s+/g, " ").trim(), params });
      const next = responses.shift();
      if (next instanceof Error) throw next;
      return next || { rows: [] };
    },
    release() { calls.push({ sql: "release", params: [] }); }
  };
  return { calls, connect: async () => client, query: client.query };
}

test("business creation is transactional and verifies trigger-created active OWNER membership", async () => {
  const pool = fakePool([
    { rows: [] },
    { rows: [{ id: businessId, display_name: "SRI Books", legal_name: null, base_currency: "INR", timezone: "Asia/Kolkata", status: "ACTIVE", created_at: "2027-01-01T00:00:00Z" }] },
    { rows: [{ role: "OWNER", status: "ACTIVE" }] },
    { rows: [] }
  ]);
  const result = await createBusiness(pool, ownerId, { display_name: " SRI Books ", base_currency: "INR" });
  assert.equal(result.role, "OWNER");
  assert.equal(pool.calls[0].sql, "begin");
  assert.equal(pool.calls.at(-2).sql, "commit");
  assert.equal(pool.calls.at(-1).sql, "release");
});

test("business creation rolls back if OWNER membership was not created", async () => {
  const pool = fakePool([
    { rows: [] },
    { rows: [{ id: businessId, display_name: "SRI Books", base_currency: "INR", timezone: "Asia/Kolkata" }] },
    { rows: [] },
    { rows: [] }
  ]);
  await assert.rejects(createBusiness(pool, ownerId, { display_name: "SRI Books", base_currency: "INR" }), /OWNER_MEMBERSHIP_NOT_CREATED/);
  assert.ok(pool.calls.some(call => call.sql === "rollback"));
  assert.ok(!pool.calls.some(call => call.sql === "commit"));
});

test("invalid business inputs fail before acquiring a database connection", async () => {
  let connected = false;
  const pool = { connect: async () => { connected = true; throw new Error("unexpected"); } };
  await assert.rejects(createBusiness(pool, ownerId, { display_name: "", base_currency: "INR" }), /INVALID_BUSINESS_DISPLAY_NAME/);
  await assert.rejects(createBusiness(pool, ownerId, { display_name: "Valid", base_currency: "XYZ" }), /INVALID_BASE_CURRENCY_CODE/);
  await assert.rejects(createBusiness(pool, ownerId, { display_name: "Valid", base_currency: "INR", timezone: "Mars/Olympus" }), /INVALID_BUSINESS_TIMEZONE/);
  await assert.rejects(createBusiness(pool, ownerId, { display_name: "Valid", base_currency: "INR", legal_name: 42 }), /INVALID_BUSINESS_LEGAL_NAME/);
  await assert.rejects(createBusiness(pool, ownerId, { display_name: "Valid", base_currency: "INR", timezone: 7 }), /INVALID_BUSINESS_TIMEZONE/);
  assert.equal(connected, false);
});

test("business list is always scoped to the authenticated account's active memberships", async () => {
  const pool = fakePool([{ rows: [{ id: businessId, role: "OWNER" }] }]);
  const rows = await listBusinesses(pool, ownerId);
  assert.equal(rows.length, 1);
  assert.match(pool.calls[0].sql, /m\.account_id=\$1/);
  assert.match(pool.calls[0].sql, /m\.status='ACTIVE'/);
});

test("chart reads lock active membership and filter rows by business_id in one transaction", async () => {
  const pool = fakePool([
    { rows: [] },
    { rows: [{ role: "VIEWER" }] },
    { rows: [{ id: "account-1", business_id: businessId, account_code: "1000" }] },
    { rows: [] }
  ]);
  const rows = await listChartOfAccounts(pool, ownerId, businessId);
  assert.equal(rows.length, 1);
  assert.equal(pool.calls[0].sql, "begin");
  assert.match(pool.calls[1].sql, /status='ACTIVE'.*for share/);
  assert.match(pool.calls[2].sql, /where business_id=\$1/);
  assert.deepEqual(pool.calls[2].params, [businessId]);
  assert.equal(pool.calls[3].sql, "commit");
});

test("non-members cannot read another business chart and the read transaction rolls back", async () => {
  const pool = fakePool([{ rows: [] }, { rows: [] }, { rows: [] }]);
  await assert.rejects(listChartOfAccounts(pool, ownerId, businessId), /BUSINESS_ACCESS_DENIED/);
  assert.ok(pool.calls.some(call => call.sql === "rollback"));
  assert.ok(!pool.calls.some(call => call.sql === "commit"));
});

test("only active OWNER, ADMIN or BOOKKEEPER can create chart accounts", async () => {
  const denied = fakePool([{ rows: [] }, { rows: [{ role: "VIEWER" }] }, { rows: [] }]);
  await assert.rejects(createChartAccount(denied, ownerId, businessId, { account_code: "1000", account_name: "Cash", account_type: "ASSET" }), /BUSINESS_ROLE_FORBIDDEN/);
  assert.ok(denied.calls.some(call => call.sql === "rollback"));
  const allowed = fakePool([
    { rows: [] },
    { rows: [{ role: "OWNER" }] },
    { rows: [{ id: "account-1", business_id: businessId, account_code: "1000", account_name: "Cash", account_type: "ASSET" }] },
    { rows: [] }
  ]);
  const row = await createChartAccount(allowed, ownerId, businessId, { account_code: "1000", account_name: "Cash", account_type: "ASSET" });
  assert.equal(row.account_code, "1000");
  assert.ok(allowed.calls.some(call => call.sql === "commit"));
});


test("business base currency uses the shared supported-currency validator and normalizes case", async () => {
  const pool = fakePool([
    { rows: [] },
    { rows: [{ id: businessId, display_name: "SRI Books", base_currency: "INR", timezone: "Asia/Kolkata" }] },
    { rows: [{ role: "OWNER", status: "ACTIVE" }] },
    { rows: [] }
  ]);
  await createBusiness(pool, ownerId, { display_name: "SRI Books", base_currency: "inr" });
  assert.equal(pool.calls[1].params[2], "INR");
});
