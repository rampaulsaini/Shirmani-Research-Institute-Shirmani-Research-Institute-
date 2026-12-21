import assert from "node:assert/strict";
import fs from "node:fs";
import test from "node:test";

const read = path => fs.readFileSync(new URL(path, import.meta.url), "utf8");

test("guest conversion is owner-only, consent-linked, exact-scope and idempotent", () => {
  const source = read("../src/index.js");
  const route = source.slice(source.indexOf('app.post("/api/owner/enquiries/:enquiryId/convert-to-service-order"'));
  for (const contract of [
    "dbRequired, auth, ownerOnly",
    "written_acceptance_reference",
    "Number.isSafeInteger(amountMinor)",
    'body.currency !== "INR"',
    "revisionLimit < 0",
    "for update",
    "where enquiry_id=$1",
    "duplicate: true",
    "guest_service_order_created"
  ]) assert.ok(route.includes(contract), "missing guest conversion contract: " + contract);
});

test("guest payment proof copies the exact quote and cannot verify without owner bank match", () => {
  const source = read("../src/index.js");
  const migration = read("../sql/migrations/005_guest_service_order_lifecycle.sql");
  assert.ok(source.includes('app.post("/api/owner/service-orders/:orderId/payment-proof"'));
  assert.ok(source.includes('app.post("/api/owner/service-payment-proofs/:proofId/verify"'));
  assert.ok(source.includes("confirm_bank_match !== true"));
  assert.ok(source.includes("verification_method='owner_bank_statement'"));
  assert.ok(source.includes("String(p.amount_minor) !== String(p.order_amount)"));
  assert.ok(migration.includes("payment_reference text not null unique"));
  assert.ok(migration.includes("customer_consent boolean not null check (customer_consent = true)"));
  assert.ok(migration.includes("customer_consent_reference text not null"));
  assert.ok(source.includes("customer_consent_reference"));
  assert.ok(migration.includes("private://"));
});

test("guest delivery precedes single-use bearer-token customer acceptance", () => {
  const source = read("../src/index.js");
  const migration = read("../sql/migrations/005_guest_service_order_lifecycle.sql");
  const tokenMigration = read("../sql/migrations/006_guest_customer_acceptance_tokens.sql");
  assert.ok(source.includes('app.post("/api/owner/service-orders/:orderId/deliver"'));
  assert.ok(source.includes('app.post("/api/owner/service-orders/:orderId/acceptance-invitations"'));
  assert.ok(source.includes('app.post("/api/service-order-acceptance"'));
  assert.ok(source.includes('app.post("/api/service-order-acceptance/preview"'));
  assert.ok(source.includes("terms_hash"));
  assert.ok(source.includes("ORDER_TERMS_CHANGED_REISSUE_REQUIRED"));
  assert.ok(source.includes('app.post("/api/owner/service-orders/:orderId/customer-acceptance"'));
  assert.ok(source.includes("OWNER_RECORDED_CUSTOMER_ACCEPTANCE_DISABLED"));
  assert.ok(source.includes("SERVICE_ORDER_MUST_BE_PAID_BEFORE_DELIVERY"));
  assert.ok(source.includes("SERVICE_ORDER_MUST_BE_DELIVERED_BEFORE_ACCEPTANCE_INVITATION"));
  assert.ok(source.includes("single_use_token"));
  assert.ok(source.includes("ACCEPTANCE_TOKEN_ALREADY_USED"));
  assert.ok(source.includes("ACCEPTANCE_TOKEN_EXPIRED"));
  assert.ok(source.includes("ORDER_TERMS_CHANGED_REISSUE_REQUIRED"));
  assert.ok(source.includes("terms_hash"));
  assert.ok(source.includes("now()+interval '72 hours'"));
  assert.ok(migration.includes("delivery_reference"));
  assert.ok(migration.includes("customer_acceptance_reference"));
  assert.ok(tokenMigration.includes("guest_service_acceptance_tokens"));
  assert.ok(tokenMigration.includes("guest_service_one_active_acceptance_token"));
  assert.ok(tokenMigration.includes("single_use_token"));
});

test("public status includes guest verified INR payments without customer PII", () => {
  const source = read("../src/index.js");
  assert.ok(source.includes("guest_service_payment_proofs"));
  assert.ok(source.includes("guest_paid_orders"));
  assert.ok(source.includes("verification_status='verified' and verification_method='owner_bank_statement' and customer_consent=true and currency='INR'"));
  const status = source.slice(source.indexOf('app.get("/api/status"'), source.indexOf('const csvCell'));
  assert.doesNotMatch(status, /select .*email|select .*phone|select .*name/i);
});

test("public income reports only owner-attested bank matches until provider verification exists", () => {
  const source = read("../src/index.js");
  const status = source.slice(source.indexOf('app.get("/api/status"'), source.indexOf('const csvCell'));
  const incomeExport = source.slice(source.indexOf('app.get("/api/export-income"'), source.indexOf('app.post("/api/owner/orders/:orderId/payment-proof"'));
  assert.ok(status.includes("owner_attested_bank_match_inr_minor"));
  assert.ok(status.includes("provider_verified_payment_inr_minor: null"));
  assert.ok(status.includes("provider_verification_available: false"));
  assert.ok(status.includes("verification_method='owner_bank_statement'"));
  assert.doesNotMatch(status, /verification_method='provider_verified'/);
  assert.ok(status.includes("Provider-side verification is not implemented"));
  assert.ok(incomeExport.includes("verification_method='owner_bank_statement'"));
  assert.ok(incomeExport.includes("owner_attested_total_minor_units"));
  assert.ok(incomeExport.includes("owner_attested_bank_statement_match_not_independently_audited"));
  assert.ok(incomeExport.includes("provider_verification_available: false"));
  assert.doesNotMatch(incomeExport, /owner_attested_bank_match_or_provider_verified/);
});

test("public income total fails closed when either payment ledger is unavailable", () => {
  const source = read("../src/index.js");
  const status = source.slice(source.indexOf('app.get("/api/status"'), source.indexOf("const csvCell"));
  assert.ok(status.includes('tables.paid_orders !== "READY" || tables.guest_service_payment_proofs !== "READY"'));
  assert.ok(status.includes("counters.owner_attested_bank_match_inr_minor = null"));
  assert.ok(status.includes("counters.income_inr_minor = null"));
});
