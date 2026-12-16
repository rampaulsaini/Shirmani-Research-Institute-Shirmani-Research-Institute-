import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import vm from "node:vm";

const page = fs.readFileSync(new URL("../../social-app.html", import.meta.url), "utf8");
const client = fs.readFileSync(new URL("../../social-app-api.js", import.meta.url), "utf8");

test("social member UI loads API integration and provides authentication controls", () => {
  assert.ok(page.includes('id="memberAuthForm"'));
  assert.ok(page.includes('id="memberAuthMode"'));
  assert.ok(page.includes('id="memberLogout"'));
  assert.ok(page.includes('<script src="social-app-api.js"></script>'));
});

test("social client connects member authentication and profile API", () => {
  assert.ok(client.includes('"/v1/auth/register"'));
  assert.ok(client.includes('"/v1/auth/login"'));
  assert.ok(client.includes('"/v1/profile/"+encodeURIComponent(account.id)'));
  assert.ok(client.includes('"Authorization":"Bearer "+token'));
});

test("social session token remains in tab memory and requests omit browser credentials", () => {
  assert.ok(client.includes("let token=null,account=null,profile=null"));
  assert.ok(client.includes('credentials:"omit"'));
  assert.ok(client.includes('cache:"no-store"'));
  assert.ok(client.includes("token=null;account=null;profile=null"));
  assert.ok(!client.includes("localStorage.setItem"));
  assert.ok(!client.includes("sessionStorage.setItem"));
});

test("public publishing stays disabled until approval controls exist", () => {
  assert.ok(!client.includes("/v1/feed"));
  assert.ok(!client.includes("/v1/posts"));
  assert.ok(page.includes("Public publishing approval workflow तैयार और सत्यापित होने तक बंद है।"));
  assert.ok(page.includes("स्थानीय Draft सहेजें"));
});

test("social API client parses as valid JavaScript", () => {
  assert.doesNotThrow(() => new vm.Script(client));
});

test("owner moderation UI uses only authenticated owner endpoints and safe text rendering", () => {
  assert.ok(page.includes('id="ownerModerationPanel" hidden'));
  assert.ok(page.includes('id="loadPendingPosts"'));
  assert.ok(client.includes('"/v1/owner/posts/pending"'));
  assert.ok(client.includes('"/v1/owner/posts/"+encodeURIComponent(post.id)+"/review"'));
  assert.ok(client.includes("node.textContent=content"));
  assert.ok(client.includes('$("ownerModerationPanel").hidden=true'));
  assert.ok(client.includes('$("ownerModerationPanel").hidden=false'));
  assert.ok(client.includes("await loadPendingPosts()"));
});
