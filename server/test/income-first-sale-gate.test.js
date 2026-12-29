import assert from "node:assert/strict";
import fs from "node:fs";
import test from "node:test";

const read = path => fs.readFileSync(new URL(path, import.meta.url), "utf8");

test("public sale enquiry endpoints share consent, validation, duplicate suppression and audit", () => {
  const source = read("../src/index.js");
  assert.ok(source.includes('app.post("/api/enquiry", dbRequired, enquiryLimiter, (req, res) => saveClientEnquiry(req, res, { legacy: true }))'));
  assert.ok(source.includes('app.post("/v1/enquiries", dbRequired, enquiryLimiter, (req, res) => saveClientEnquiry(req, res))'));
  assert.equal(source.split('app.post("/api/enquiry"').length - 1, 1, "legacy endpoint must be registered once");
  assert.equal(source.split('app.post("/v1/enquiries"').length - 1, 1, "current endpoint must be registered once");

  const handlerStart = source.indexOf("async function saveClientEnquiry(");
  const handlerEnd = source.indexOf('app.post("/v1/enquiries"', handlerStart);
  assert.ok(handlerStart >= 0 && handlerEnd > handlerStart, "shared enquiry handler must exist");
  const handler = source.slice(handlerStart, handlerEnd);
  for (const contract of [
    "body.consent !== true",
    "VALID_CONTACT_REQUIRED",
    "pg_advisory_xact_lock",
    "from client_enquiries",
    "interval '24 hours'",
    "insert into client_enquiries",
    "insert into audit_events",
    "No order or payment was created."
  ]) assert.ok(handler.includes(contract), "missing shared enquiry contract: " + contract);
  assert.doesNotMatch(handler, /payment\\s*=\\s*["']VERIFIED/);
});

test("public showroom exposes one featured SRI-SVC-001 pilot and posts only to the service API", () => {
  const html = read("../../showroom-public-interface.html");
  for (const contract of [
    "Shirmani Research Institute — Supreme Showroom",
    "SRI-SVC-001",
    "Hindi / English Writing",
    "₹999",
    "Scope",
    "Deadline",
    "Revisions",
    "9622254967@ptyes",
    "sainirampaul60@gmail.com",
    "https://shirmani-social-api-node.onrender.com/api/enquiry",
    "mobile: phone",
    "name=\"consent\"",
    "Open service desk"
  ]) assert.ok(html.includes(contract), "missing showroom sale-gate contract: " + contract);
  assert.ok(html.includes("result.duplicate"), "duplicate response must be visible to the customer");
});

test("payment proof instructions require human account matching and keep evidence private", () => {
  const doc = fs.readFileSync(new URL("../../docs/payment-proof-format.md", import.meta.url), "utf8");
  for (const contract of [
    "UPI or PayPal transaction screenshot",
    "Transaction ID / UTR",
    "bank SMS",
    "actual credited transaction",
    "authorized human reviewer",
    "Do not upload unredacted bank evidence",
    "customer acceptance"
  ]) assert.ok(doc.includes(contract), "missing payment-proof contract: " + contract);
});



test("sale-gate migrations define private payment, delivery and acceptance evidence", () => {
  const payment = fs.readFileSync(new URL("../sql/migrations/003_private_income_proof.sql", import.meta.url), "utf8");
  const delivery = fs.readFileSync(new URL("../sql/migrations/004_delivery_acceptance_evidence.sql", import.meta.url), "utf8");
  for (const contract of [
    "create table if not exists paid_orders",
    "order_id uuid not null unique",
    "verification_status text not null default 'pending'",
    "verified_by uuid references accounts(id)",
    "screenshot_url text not null"
  ]) assert.ok(payment.includes(contract), "missing payment migration contract: " + contract);
  for (const contract of [
    "delivery_reference text",
    "delivered_at timestamptz",
    "customer_acceptance_reference text",
    "customer_accepted_at timestamptz",
    "orders_delivery_reference_private_check",
    "orders_acceptance_reference_private_check"
  ]) assert.ok(delivery.includes(contract), "missing delivery migration contract: " + contract);
});

test("sale-gate API enforces owner bank match before paid, delivery before acceptance", () => {
  const source = read("../src/index.js");
  assert.ok(source.includes('app.post("/api/owner/orders/:orderId/payment-proof"'));
  assert.ok(source.includes('app.post("/api/owner/payment-proofs/:proofId/verify"'));
  assert.ok(source.includes('confirm_bank_match !== true'));
  assert.ok(source.includes("verification_status='verified'"));
  assert.ok(source.includes("verification_method='owner_bank_statement'"));
  assert.ok(source.includes("where id=$2 and status='paid'"));
  assert.ok(source.includes("where id=$2 and status='fulfilled'"));
  assert.ok(source.includes("ORDER_MUST_BE_PAID_BEFORE_DELIVERY"));
  assert.ok(source.includes("ORDER_MUST_BE_DELIVERED_BEFORE_ACCEPTANCE"));
});
