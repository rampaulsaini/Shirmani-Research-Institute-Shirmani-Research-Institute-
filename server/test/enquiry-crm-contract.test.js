import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";

const source = fs.readFileSync(new URL("../src/index.js", import.meta.url), "utf8");

test("legacy and current enquiry endpoints share one consent-gated intake handler", () => {
  assert.match(source, /app\.post\("\/v1\/enquiries", dbRequired, enquiryLimiter, \(req, res\) => saveClientEnquiry\(req, res\)\)/);
  assert.match(source, /app\.post\("\/api\/enquiry", dbRequired, enquiryLimiter, \(req, res\) => saveClientEnquiry\(req, res, \{ legacy: true \}\)\)/);
  assert.match(source, /async function saveClientEnquiry\(/);
  assert.equal(source.split('app.post("/api/enquiry"').length - 1, 1, "legacy endpoint must be registered exactly once");
  assert.equal(source.split('app.post("/v1/enquiries"').length - 1, 1, "current endpoint must be registered exactly once");
  assert.equal((source.match(/app\\.post\\("\\/api\\/enquiry"/g) || []).length, 1, "legacy endpoint must be registered exactly once");
  assert.equal((source.match(/app\\.post\\("\\/v1\\/enquiries"/g) || []).length, 1, "current endpoint must be registered exactly once");
  assert.match(source, /if \(body\.consent !== true\)/);
  assert.match(source, /pg_advisory_xact_lock\(hashtext\(\$1\)\)/);
  assert.match(source, /created_at > now\(\) - interval '24 hours'/);
  assert.match(source, /owner_enquiry_status_changed/);
  assert.match(source, /public_enquiry_received/);
  assert.match(source, /No order or payment has been created/);
});

test("duplicate suppression locks both supplied contact identifiers deterministically", () => {
  assert.match(source, /email \? "email:" \+ email : null/);
  assert.match(source, /phone \? "phone:" \+ phone\.replace\(\/\\D\/g, ""\) : null/);
  assert.match(source, /\.filter\(Boolean\)\.sort\(\)/);
  assert.match(source, /lower\(email\)=lower\(\$1\)/);
  assert.match(source, /regexp_replace\(coalesce\(phone,''\),'\[\^0-9\]','','g'\)/);
});

test("owner-only enquiry status changes use an allowlist and atomic audit record", () => {
  assert.match(source, /app\.patch\("\/v1\/owner\/enquiries\/:id\/status", dbRequired, auth, ownerOnly/);
  assert.match(source, /new", "reviewing", "qualified", "quote_sent", "accepted", "declined", "closed"/);
  assert.match(source, /select status from client_enquiries where id=\$1 for update/);
  assert.match(source, /update client_enquiries set status=\$2,updated_at=now\(\)/);
  assert.match(source, /insert into audit_events\(actor_id,event_type,target_type,target_id,metadata\)/);
  assert.match(source, /owner_enquiry_status_changed/);
  assert.match(source, /await client\.query\("commit"\)/);
  assert.match(source, /await client\.query\("rollback"\)/);
  assert.match(source, /access: "owner_only", audit_recorded: true/);
  assert.match(source, /INVALID_ENQUIRY_STATUS_UPDATE/);
  assert.match(source, /const enquiryStatusTransitions = \{/);
  assert.match(source, /quote_sent: \["accepted", "declined", "closed"\]/);
  assert.match(source, /INVALID_ENQUIRY_STATUS_TRANSITION/);
});
