import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";

const read = path => fs.readFileSync(new URL(path, import.meta.url), "utf8");

test("public enquiry form submits the expected consented lead payload", () => {
  const page = read("../../writing-research-enquiry.html");
  assert.match(page, /name="shirmani-api-base" content="https:\/\/shirmani-social-api-node\.onrender\.com"/);
  assert.match(page, /fetch\(apiBase\+"\/v1\/enquiries"/);
  assert.match(page, /method:"POST"/);
  for (const field of ["name","email","phone","service","language","topic","goal","word_count","deadline","budget","sources","notes","consent"]) {
    assert.match(page, new RegExp("\\b" + field + "\\s*:"));
  }
  assert.match(page, /if\(!\$\("consent"\)\.checked\)/);
  assert.match(page, /ENQUIRY NOT SENT/);
  assert.match(page, /No order or payment has been created/);
});

test("public enquiry API validates consent, contact, topic, language and honeypot", () => {
  const source = read("../src/index.js");
  assert.match(source, /app\.post\("\/v1\/enquiries", dbRequired, enquiryLimiter/);
  for (const contract of [
    /if \(honeypot\) return res\.status\(400\)/,
    /if \(!service \|\| !topic \|\| !\["Hindi", "English", "Hindi \+ English", "To be agreed"\]\.includes\(language\)\)/,
    /if \(body\.consent !== true\) return res\.status\(400\)/,
    /if \(\(!email && !phone\)/,
    /insert into client_enquiries\(name,email,phone,service,language,topic,goal,word_count,deadline,budget,sources,notes,consent_at\)/,
    /Enquiry received for human review\. No order or payment has been created\./
  ]) assert.match(source, contract);
  assert.doesNotMatch(source.slice(source.indexOf('app.post("/v1/enquiries"'), source.indexOf('// Private owner inbox')), /insert into orders|insert into transactions|payment_receipts/);
});

test("enquiry database schema stores consent and requires at least one contact channel", () => {
  const schema = read("../sql/schema.sql");
  const start = schema.indexOf("create table if not exists client_enquiries");
  const end = schema.indexOf("\n);", start);
  assert.notEqual(start, -1);
  assert.notEqual(end, -1);
  const table = schema.slice(start, end);
  for (const field of ["email text","phone text","service text not null","language text not null","topic text not null","consent_at timestamptz not null"]) {
    assert.ok(table.includes(field), "missing client_enquiries field: " + field);
  }
  assert.match(table, /check \(email is not null or phone is not null\)/);
});

test("private enquiry inbox requires authentication and owner authorization", () => {
  const source = read("../src/index.js");
  assert.match(source, /app\.get\("\/v1\/owner\/enquiries", dbRequired, auth, ownerOnly/);
  assert.match(source, /access: "owner_only"/);
});
