import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { spawn } from "node:child_process";
import net from "node:net";
import { randomUUID } from "node:crypto";
import pg from "pg";
import jwt from "jsonwebtoken";

const here = path.dirname(fileURLToPath(import.meta.url));
const databaseUrl = process.env.TEST_DATABASE_URL;
const secret = "sri-crm-integration-test-secret";
const { Pool } = pg;

test("PostgreSQL-backed enquiry intake and owner CRM lifecycle", { skip: !databaseUrl, timeout: 60_000 }, async t => {
  const db = new Pool({ connectionString: databaseUrl, max: 4 });
  let serverProcess;
  let baseUrl;
  try {
    const sqlFiles = [
      "../sql/schema.sql",
      "../sql/migrations/002_platform_hardening.sql",
      "../sql/migrations/003_private_income_proof.sql",
      "../sql/migrations/004_delivery_acceptance_evidence.sql",
      "../sql/migrations/004_yatharth_genesis_account_registry.sql",
      "../sql/migrations/005_yatharth_public_verification.sql"
    ];
    for (const file of sqlFiles) {
      const sql = fs.readFileSync(path.resolve(here, file), "utf8");
      await db.query(sql);
    }

    const ownerId = randomUUID();
    const memberId = randomUUID();
    await db.query(
      "insert into accounts(id,email,password_hash) values($1,$2,$3),($4,$5,$6)",
      [ownerId, "crm-owner-integration@example.invalid", "unused-test-hash",
       memberId, "crm-member-integration@example.invalid", "unused-test-hash"]
    );

    const portProbe = net.createServer();
    await new Promise((resolve, reject) => portProbe.listen(0, "127.0.0.1", resolve).once("error", reject));
    const port = portProbe.address().port;
    await new Promise(resolve => portProbe.close(resolve));
    baseUrl = "http://127.0.0.1:" + port;

    serverProcess = spawn(process.execPath, ["src/index.js"], {
      cwd: path.resolve(here, ".."),
      env: {
        ...process.env,
        NODE_ENV: "test",
        PORT: String(port),
        DATABASE_URL: databaseUrl,
        JWT_SECRET: secret,
        OWNER_ACCOUNT_ID: ownerId,
        CORS_ORIGIN: "http://127.0.0.1"
      },
      stdio: ["ignore", "pipe", "pipe"]
    });
    let startupOutput = "";
    serverProcess.stdout.on("data", chunk => { startupOutput += chunk.toString(); });
    serverProcess.stderr.on("data", chunk => { startupOutput += chunk.toString(); });

    let ready = false;
    for (let attempt = 0; attempt < 80; attempt++) {
      if (serverProcess.exitCode !== null) throw new Error("API exited before startup: " + startupOutput);
      try {
        const response = await fetch(baseUrl + "/health");
        if (response.status === 200) { ready = true; break; }
      } catch {}
      await new Promise(resolve => setTimeout(resolve, 250));
    }
    assert.equal(ready, true, "API did not become healthy: " + startupOutput);

    const ownerToken = jwt.sign({ sub: ownerId }, secret, { issuer: "shirmani-social-api" });
    const memberToken = jwt.sign({ sub: memberId }, secret, { issuer: "shirmani-social-api" });
    const headers = { "content-type": "application/json" };
    const payload = {
      name: "Integration Test",
      email: "crm-first@example.invalid",
      phone: "+91 98765 43210",
      service: "Hindi/English Writing",
      language: "Hindi",
      topic: "Proofreading pilot",
      consent: true
    };

    await t.test("consent is mandatory and invalid requests create no lead", async () => {
      const response = await fetch(baseUrl + "/v1/enquiries", {
        method: "POST", headers, body: JSON.stringify({ ...payload, consent: false })
      });
      assert.equal(response.status, 400);
      assert.equal((await response.json()).error, "CONSENT_REQUIRED");
      const count = await db.query("select count(*)::int as count from client_enquiries");
      assert.equal(count.rows[0].count, 0);
    });

    let enquiryId;
    await t.test("both public routes share intake and duplicate protection", async () => {
      const first = await fetch(baseUrl + "/v1/enquiries", {
        method: "POST", headers, body: JSON.stringify(payload)
      });
      assert.equal(first.status, 201);
      const firstBody = await first.json();
      enquiryId = firstBody.id;
      assert.equal(firstBody.status, "new");
      assert.match(firstBody.message, /No order or payment/);

      const duplicateByPhone = await fetch(baseUrl + "/api/enquiry", {
        method: "POST", headers,
        body: JSON.stringify({ ...payload, email: "different-address@example.invalid", phone: "+91-9876543210" })
      });
      assert.equal(duplicateByPhone.status, 200);
      const duplicateBody = await duplicateByPhone.json();
      assert.equal(duplicateBody.duplicate, true);
      assert.equal(duplicateBody.id, enquiryId);

      const counts = await db.query("select (select count(*) from client_enquiries)::int as enquiries, (select count(*) from audit_events where event_type='public_enquiry_received')::int as audit");
      assert.equal(counts.rows[0].enquiries, 1);
      assert.equal(counts.rows[0].audit, 1);
      const orders = await db.query("select count(*)::int as count from orders");
      assert.equal(orders.rows[0].count, 0);
    });

    await t.test("status endpoint rejects anonymous and non-owner callers", async () => {
      const anonymous = await fetch(baseUrl + "/v1/owner/enquiries/" + enquiryId + "/status", {
        method: "PATCH", headers, body: JSON.stringify({ status: "reviewing" })
      });
      assert.equal(anonymous.status, 401);

      const member = await fetch(baseUrl + "/v1/owner/enquiries/" + enquiryId + "/status", {
        method: "PATCH", headers: { ...headers, authorization: "Bearer " + memberToken },
        body: JSON.stringify({ status: "reviewing" })
      });
      assert.equal(member.status, 403);
    });

    await t.test("owner can advance only valid lifecycle transitions and each change is audited", async () => {
      const ownerHeaders = { ...headers, authorization: "Bearer " + ownerToken };
      const invalidJump = await fetch(baseUrl + "/v1/owner/enquiries/" + enquiryId + "/status", {
        method: "PATCH", headers: ownerHeaders, body: JSON.stringify({ status: "accepted" })
      });
      assert.equal(invalidJump.status, 409);

      for (const status of ["reviewing", "qualified", "quote_sent", "accepted"]) {
        const response = await fetch(baseUrl + "/v1/owner/enquiries/" + enquiryId + "/status", {
          method: "PATCH", headers: ownerHeaders,
          body: JSON.stringify({ status, note: "Integration test transition" })
        });
        assert.equal(response.status, 200);
        const body = await response.json();
        assert.equal(body.status, status);
        assert.equal(body.access, "owner_only");
        assert.equal(body.audit_recorded, true);
      }
      const audit = await db.query(
        "select count(*)::int as count from audit_events where event_type='owner_enquiry_status_changed' and target_id=$1",
        [enquiryId]
      );
      assert.equal(audit.rows[0].count, 4);
    });
  } finally {
    if (serverProcess && serverProcess.exitCode === null) {
      serverProcess.kill("SIGTERM");
      await new Promise(resolve => {
        const timer = setTimeout(() => { serverProcess.kill("SIGKILL"); resolve(); }, 3000);
        serverProcess.once("exit", () => { clearTimeout(timer); resolve(); });
      });
    }
    await db.end();
  }
});
