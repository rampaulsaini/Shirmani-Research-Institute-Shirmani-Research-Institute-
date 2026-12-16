import assert from "node:assert/strict";
import fs from "node:fs";
import test from "node:test";

const read = path => fs.readFileSync(new URL(path, import.meta.url), "utf8");

test("CRM migration creates auditable enquiry events and versioned proposals", () => {
  const migration = read("../sql/migrations/007_crm_enquiry_proposal_lifecycle.sql");
  for (const contract of [
    "begin;",
    "public.client_enquiries",
    "public.accounts",
    "create table if not exists client_enquiry_events",
    "references client_enquiries(id) on delete restrict",
    "create table if not exists service_proposals",
    "create table if not exists service_proposal_events",
    "create or replace function sri_reject_crm_audit_mutation()",
    "client_enquiry_events_immutable",
    "service_proposal_events_immutable",
    "unique(enquiry_id, version)",
    "'DRAFT','READY_TO_SHARE','SHARED','ACCEPTED','DECLINED','WITHDRAWN'",
    "shared_evidence_reference",
    "acceptance_evidence_reference",
    "commit;"
  ]) assert.ok(migration.includes(contract), "missing CRM migration contract: " + contract);
});

test("owner CRM routes are authenticated, owner-only, and evidence-gated", () => {
  const source = read("../src/index.js");
  const start = source.indexOf("// Owner-managed CRM lifecycle.");
  const end = source.indexOf('app.post("/v1/auth/register"', start);
  assert.ok(start >= 0 && end > start, "owner CRM routes must exist before account registration");
  const routes = source.slice(start, end);
  for (const contract of [
    'app.get("/v1/owner/enquiries/:id/events", dbRequired, auth, ownerOnly',
    'app.patch("/v1/owner/enquiries/:id", dbRequired, auth, ownerOnly',
    'app.get("/v1/owner/enquiries/:id/proposals", dbRequired, auth, ownerOnly',
    'app.post("/v1/owner/enquiries/:id/proposals", dbRequired, auth, ownerOnly',
    'app.get("/v1/owner/proposals/:id/events", dbRequired, auth, ownerOnly',
    'app.patch("/v1/owner/proposals/:id", dbRequired, auth, ownerOnly',
    "insert into service_proposal_events",
    "client_enquiry_events",
    "service_proposals",
    "INVALID_ENQUIRY_STATUS_TRANSITION",
    "INVALID_PROPOSAL_STATUS_TRANSITION",
    "SHARING_EVIDENCE_REQUIRED",
    "ACCEPTANCE_EVIDENCE_REQUIRED",
    "ENQUIRY_MUST_HAVE_SHARED_PROPOSAL",
    "owner_attested_record",
    "no message was sent and no payment/order was created"
  ]) assert.ok(routes.includes(contract), "missing owner CRM contract: " + contract);
  assert.doesNotMatch(routes, /sendMail|nodemailer|fetch\s*\(/i, "CRM routes must not send external messages");
});
