import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import vm from "node:vm";

const page = fs.readFileSync(new URL("../../social-app.html", import.meta.url), "utf8");
const client = fs.readFileSync(new URL("../../social-app-api.js", import.meta.url), "utf8");

test("social member UI loads the API integration and provides member authentication controls", () => {
  assert.ok(page.includes('id="memberAuthForm"'));
  assert.ok(page.includes('id="memberAuthMode"'));
  assert.ok(page.includes('id="memberLogout"'));
  assert.ok(page.includes('<script src="social-app-api.js"></script>'));
});

test("social client connects account authentication and profile without bypassing publication approval", () => {
  assert.ok(client.includes('"/v1/auth/register"'));
  assert.ok(client.includes('"/v1/auth/login"'));
  assert.ok(client.includes('"/v1/profile/"+encodeURIComponent(account.id)'));
  assert.ok(client.includes('"Authorization":"Bearer "+token'));
  assert.doesNotMatch(client, /\\/v1\\/(feed|posts)/);
  assert.ok(page.includes("Public publishing approval workflow तैयार और सत्यापित होने तक बंद है।"));
  assert.ok(page.includes("स्थानीय Draft सहेजें"));
});

test("social session token remains in tab memory and requests do not send browser credentials", () => {
  assert.ok(client.includes("let token=null,account=null,profile=null,remotePosts=[]"));
  assert.ok(client.includes('credentials:"omit"'));
  assert.ok(client.includes('cache:"no-store"'));
  assert.ok(client.includes("token=null;account=null;profile=null"));
  assert.doesNotMatch(client, /localStorage\s*\.\s*setItem|sessionStorage\s*\.\s*setItem/);
});

test("public post and profile forms require authentication and handle API errors without false success", () => {
  assert.ok(client.includes('if(!token||!account){status("Public post करने से पहले सदस्य Login करें।")'));
  assert.ok(client.includes('if(!token||!account){status("Profile API में update करने के लिए Login करें।")'));
  assert.ok(client.includes('Post प्रकाशित नहीं हुई:'));
  assert.ok(client.includes('Profile update नहीं हुई:'));
});

test("social API client parses as valid JavaScript", () => {
  assert.doesNotThrow(() => new vm.Script(client));
});
