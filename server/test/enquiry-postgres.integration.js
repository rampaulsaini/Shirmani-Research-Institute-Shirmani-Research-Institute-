import test from "node:test";
import assert from "node:assert/strict";
import { spawn } from "node:child_process";
import { fileURLToPath } from "node:url";
import pg from "pg";
import jwt from "jsonwebtoken";

const { Pool } = pg;
const ownerId = "00000000-0000-4000-8000-000000000001";
const otherId = "00000000-0000-4000-8000-000000000002";
const secret = "ci-only-integration-secret-not-for-deployment";
const port = 18787;
const email = "ci-buyer@example.invalid";
const ownerAccountEmail = "ci-owner@example.invalid";

test("PostgreSQL-backed enquiry API persists consented leads and keeps owner inbox private", async () => {
  assert.ok(process.env.DATABASE_URL, "DATABASE_URL must point to the disposable CI PostgreSQL service");
  const db = new Pool({ connectionString: process.env.DATABASE_URL, max: 2 });
  const cwd = fileURLToPath(new URL("../", import.meta.url));
  let server;

  try {
    await db.query("delete from client_enquiries where email=$1", [email]);
    await db.query("delete from privacy_requests where account_id=$1", [ownerId]);
    await db.query(
      "insert into accounts(id,email,password_hash) values($1,$2,$3) on conflict(id) do nothing",
      [ownerId, ownerAccountEmail, "ci-only-placeholder-hash"]
    );
    server = spawn(process.execPath, ["src/index.js"], {
      cwd,
      env: {
        ...process.env,
        NODE_ENV: "test",
        PORT: String(port),
        DATABASE_URL: process.env.DATABASE_URL,
        JWT_SECRET: secret,
        OWNER_ACCOUNT_ID: ownerId,
        OWNER_EMAIL: ""
      },
      stdio: ["ignore", "pipe", "pipe"]
    });

    let ready = false;
    let lastError = "";
    for (let attempt = 0; attempt < 40; attempt += 1) {
      if (server.exitCode !== null) break;
      try {
        const response = await fetch(`http://127.0.0.1:${port}/health`);
        if (response.ok) { ready = true; break; }
        lastError = `health status ${response.status}`;
      } catch (error) { lastError = error.message; }
      await new Promise(resolve => setTimeout(resolve, 250));
    }
    assert.equal(ready, true, `API did not become ready: ${lastError}`);

    const base = `http://127.0.0.1:${port}`;
    const payload = {
      name: "Disposable CI Buyer",
      email,
      service: "CI integration test",
      language: "English",
      topic: "Synthetic test enquiry",
      consent: false
    };

    const rejected = await fetch(`${base}/v1/enquiries`, {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify(payload)
    });
    assert.equal(rejected.status, 400);
    assert.equal((await rejected.json()).error, "CONSENT_REQUIRED");

    const accepted = await fetch(`${base}/v1/enquiries`, {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify({ ...payload, consent: true })
    });
    assert.equal(accepted.status, 201);
    const created = await accepted.json();
    assert.match(created.id, /^[0-9a-f-]{36}$/i);
    assert.match(created.message, /No order or payment has been created/);

    const stored = await db.query(
      "select id,email,consent_at from client_enquiries where email=$1",
      [email]
    );
    assert.equal(stored.rowCount, 1);
    assert.equal(stored.rows[0].id, created.id);
    assert.ok(stored.rows[0].consent_at);

    const orders = await db.query("select count(*)::int as count from orders");
    assert.equal(orders.rows[0].count, 0, "a public enquiry must not create an order");
    const transactions = await db.query("select count(*)::int as count from transactions");
    assert.equal(transactions.rows[0].count, 0, "a public enquiry must not create a payment transaction");

    const unauthenticated = await fetch(`${base}/v1/owner/enquiries`);
    assert.equal(unauthenticated.status, 401);

    const otherToken = jwt.sign({ sub: otherId }, secret, {
      issuer: "shirmani-social-api",
      expiresIn: "5m"
    });
    const forbidden = await fetch(`${base}/v1/owner/enquiries`, {
      headers: { authorization: `Bearer ${otherToken}` }
    });
    assert.equal(forbidden.status, 403);

    const ownerToken = jwt.sign({ sub: ownerId }, secret, {
      issuer: "shirmani-social-api",
      expiresIn: "5m"
    });
    const inbox = await fetch(`${base}/v1/owner/enquiries`, {
      headers: { authorization: `Bearer ${ownerToken}` }
    });
    assert.equal(inbox.status, 200);
    const inboxBody = await inbox.json();
    assert.equal(inboxBody.access, "owner_only");
    assert.ok(inboxBody.items.some(item => item.id === created.id));

 
    const privacyRequest = await fetch(`${base}/v1/privacy-requests`, {
      method: "POST",
      headers: { "content-type": "application/json", authorization: `Bearer ${ownerToken}` },
      body: JSON.stringify({ request_type: "delete", details: "Synthetic CI privacy request" })
    });
    assert.equal(privacyRequest.status, 202);
    const privacyBody = await privacyRequest.json();
    assert.equal(privacyBody.status, "requested");

    const privacyUnauthenticated = await fetch(`${base}/v1/owner/privacy-requests`);
    assert.equal(privacyUnauthenticated.status, 401);
    const privacyForbidden = await fetch(`${base}/v1/owner/privacy-requests`, {
      headers: { authorization: `Bearer ${otherToken}` }
    });
    assert.equal(privacyForbidden.status, 403);
    const privacyInbox = await fetch(`${base}/v1/owner/privacy-requests`, {
      headers: { authorization: `Bearer ${ownerToken}` }
    });
    assert.equal(privacyInbox.status, 200);
    const privacyInboxBody = await privacyInbox.json();
    assert.equal(privacyInboxBody.access, "owner_only");
    assert.ok(privacyInboxBody.items.some(item => item.id === privacyBody.id));
  } finally {
    if (server && server.exitCode === null) {
      server.kill("SIGTERM");
      await new Promise(resolve => {
        const fallback = setTimeout(resolve, 2000);
        server.once("exit", () => { clearTimeout(fallback); resolve(); });
      });
    }
    await db.query("delete from client_enquiries where email=$1", [email]).catch(() => {});
    await db.query("delete from privacy_requests where account_id=$1", [ownerId]).catch(() => {});
    await db.query("delete from accounts where id=$1", [ownerId]).catch(() => {});
    await db.end();
  }
});
