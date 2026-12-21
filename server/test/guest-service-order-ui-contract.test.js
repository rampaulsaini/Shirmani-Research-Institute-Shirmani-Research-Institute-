import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";

const page = fs.readFileSync(new URL("../../showroom/service-operations-desk.html", import.meta.url), "utf8");
const acceptancePage = fs.readFileSync(new URL("../../service-order-acceptance.html", import.meta.url), "utf8");

test("service operations desk connects only to the guest service lifecycle API", () => {
  for (const route of [
    "/v1/auth/login",
    "/v1/owner/enquiries?limit=100",
    "/api/owner/service-orders?limit=100",
    "/api/owner/enquiries/",
    "/payment-proof",
    "/service-payment-proofs/",
    "/acceptance-invitations",
    "/api/service-order-acceptance"
  ]) assert.ok(page.includes(route), "missing route contract: " + route);
});

test("guest order actions fail closed until the deployed API and migrations are ready", () => {
  assert.ok(page.includes("/api/ready"));
  assert.ok(page.includes("/api/status"));
  assert.ok(page.includes('s.tables.guest_service_orders==="READY"'));
  assert.ok(page.includes('s.tables.guest_service_payment_proofs==="READY"'));
  assert.ok(page.includes("guestLifecycleReady"));
  assert.ok(page.includes("Guest service-order migrations"));
});

test("owner credentials and bearer token are not persisted in browser storage", () => {
  assert.ok(page.includes("let accessToken="));
  assert.ok(!page.includes("localStorage"));
  assert.ok(!page.includes("sessionStorage"));
  assert.ok(!page.includes("document.cookie"));
});

test("customer acceptance token is posted in the request body, never embedded in a URL", () => {
  assert.ok(page.includes('call("/api/service-order-acceptance"'));
  assert.ok(page.includes("JSON.stringify({token:token,accepted:true})"));
  assert.ok(!/service-order-acceptance\?token=/.test(page));
  assert.ok(!page.includes("acceptance-invitations?token="));
});

test("the interface discloses private evidence and owner-attested payment limits", () => {
  assert.ok(page.includes("यह पृष्ठ ग्राहक दस्तावेज़ upload या सुरक्षित storage नहीं करता"));
  assert.ok(page.includes("स्वतंत्र audit या payment-provider verification नहीं"));
  assert.ok(page.includes("owner_recorded_consent_claim"));
  assert.ok(page.includes("not customer-authenticated"));
  assert.ok(page.includes("owner-recorded consent assertion"));
  assert.ok(page.includes("token possession"));
  assert.ok(page.includes("कानूनी पहचान सत्यापित नहीं करता"));
});

test("dynamic enquiry and order fields are escaped before HTML rendering", () => {
  assert.ok(page.includes("const safe=value=>"));
  assert.ok(page.includes("safe(item.topic)"));
  assert.ok(page.includes("safe(item.email||item.phone"));
});


test("customer receives a separate acceptance page without owner controls or PII collection", () => {
  assert.ok(page.includes('new URL("../service-order-acceptance.html",location.href)'));
  assert.ok(acceptancePage.includes("/api/service-order-acceptance"));
  assert.ok(acceptancePage.includes("/api/service-order-acceptance/preview"));
  assert.ok(acceptancePage.includes("पहले order की शर्तें देखें"));
  assert.ok(acceptancePage.includes("terms_integrity"));
  assert.ok(acceptancePage.includes("JSON.stringify({token:previewedToken,accepted:true})"));
  assert.ok(acceptancePage.includes("/api/service-order-acceptance/preview"));
  assert.ok(acceptancePage.includes("पहले order की शर्तें देखें"));
  assert.ok(acceptancePage.includes("terms_integrity"));
  assert.ok(!acceptancePage.includes("ownerPassword"));
  assert.ok(!acceptancePage.includes("ownerEmail"));
  assert.ok(!acceptancePage.includes("localStorage"));
  assert.ok(!acceptancePage.includes("sessionStorage"));
  assert.ok(!acceptancePage.includes("service-order-acceptance?token="));
  assert.ok(acceptancePage.includes("कानूनी पहचान का स्वतंत्र सत्यापन नहीं"));
});
