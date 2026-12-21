import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";

const page = fs.readFileSync(new URL("../../account-access.html", import.meta.url), "utf8");

test("member account page targets the deployed SRI API by default and allows explicit override", () => {
  assert.match(page, /apiBase=\(window\.SHIRMANI_AUTH_API_BASE\|\|\x27https:\/\/shirmani-social-api-node\.onrender\.com\x27\)/);
  assert.ok(page.includes("window.SHIRMANI_AUTH_API_BASE"));
  assert.ok(page.includes("'/v1/auth/register'"));
  assert.ok(page.includes("'/v1/auth/login'"));
});

test("successful auth keeps the bearer token in tab memory and loads the account profile", () => {
  assert.ok(page.includes("let mode='signup',sessionToken=null,account=null"));
  assert.ok(page.includes("'Authorization':'Bearer '+sessionToken"));
  assert.ok(page.includes("'/v1/profile/'+encodeURIComponent(account.id)"));
  assert.ok(page.includes("'/v1/profile/'+encodeURIComponent(account.id)"));
  assert.ok(page.includes("method:'PATCH'"));
  assert.doesNotMatch(page, /localStorage\s*\.\s*setItem|sessionStorage\s*\.\s*setItem/);
});

test("logout clears the in-memory token and the page is explicit about remaining auth limitations", () => {
  assert.ok(page.includes("sessionToken=null;account=null"));
  assert.ok(page.includes("server-side token revocation"));
  assert.ok(page.includes("email verification"));
  assert.ok(page.includes("credentials:'omit'"));
});
