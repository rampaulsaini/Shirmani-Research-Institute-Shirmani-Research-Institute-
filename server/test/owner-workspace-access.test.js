import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";

test("owner workspace gates private enquiry data behind API authentication", () => {
  const page = fs.readFileSync(new URL("../../owner-workspace.html", import.meta.url), "utf8");
  const publicIndex = fs.readFileSync(new URL("../../index.html", import.meta.url), "utf8");
  const publicShowroom = fs.readFileSync(new URL("../../supreme-clean-showroom.html", import.meta.url), "utf8");

  assert.ok(page.includes("/v1/auth/login"), "Owner page must authenticate through API login");
  assert.ok(page.includes("/v1/owner/enquiries"), "Private inbox must use owner-only API route");
  assert.ok(page.includes('data.access!=="owner_only"'), "Client must require owner-only response marker");
  assert.ok(page.includes('response.status===403'), "Client must deny non-owner accounts");
  assert.ok(page.includes("sessionStorage.setItem"), "Session token must be tab-session scoped");
  assert.ok(page.includes("sessionStorage.removeItem"), "Logout/denial must clear session token");
  assert.ok(!publicIndex.includes('href="owner-workspace.html"'));
  assert.ok(!publicShowroom.includes('href="owner-workspace.html"'));
  assert.ok(!page.includes("factory-dashboard.html"), "Do not link unprotected legacy dashboards from owner portal");
});
