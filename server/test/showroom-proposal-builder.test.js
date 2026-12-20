import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import vm from "node:vm";
import { fileURLToPath } from "node:url";
import { dirname, resolve } from "node:path";

const here = dirname(fileURLToPath(import.meta.url));
const html = readFileSync(resolve(here, "../../showroom/client-proposal-scope-builder.html"), "utf8");
const script = html.match(/<script\b[^>]*>([\s\S]*?)<\/script\s*>/i)?.[1];
assert.ok(script, "proposal builder script exists");

function createHarness() {
  const ids = [...html.matchAll(/\bid=["']([^"']+)["']/g)].map((m) => m[1]);
  const elements = Object.fromEntries([...new Set(ids)].map((id) => [id, {
    value: "", textContent: "", onclick: null, onchange: null,
  }]));
  Object.assign(elements.service, { value: "article" });
  Object.assign(elements.language, { value: "Hindi" });
  Object.assign(elements.words, { value: "700" });
  Object.assign(elements.days, { value: "3" });
  Object.assign(elements.revisions, { value: "1" });
  Object.assign(elements.client, { value: "Test Client" });
  Object.assign(elements.topic, { value: "Improve the clarity of the service page" });
  Object.assign(elements.sources, { value: "https://example.org/source" });
  Object.assign(elements.terms, { value: "Terms to be agreed" });
  const context = {
    document: { getElementById: (id) => elements[id] ?? null },
    navigator: { clipboard: { writeText: async () => {} } },
    alert: () => {},
    URL: { createObjectURL: () => "blob:test", revokeObjectURL: () => {} },
    Blob: class Blob { constructor(parts, options) { this.parts = parts; this.options = options; } },
  };
  vm.runInNewContext(script, context);
  return elements;
}

test("generates proposal with entered topic, indicative fee and delivery time", () => {
  const el = createHarness();
  el.generate.onclick();
  assert.match(el.out.textContent, /Improve the clarity of the service page/);
  assert.match(el.out.textContent, /Indicative proposed fee: ₹999/);
  assert.match(el.out.textContent, /Proposed delivery: 3 days/);
  assert.match(el.status.textContent, /Draft generated locally/);
});

test("empty topic clears prior output and blocks proposal generation", () => {
  const el = createHarness();
  el.generate.onclick();
  el.topic.value = " ";
  el.generate.onclick();
  assert.equal(el.out.textContent, "No proposal generated. Complete the required fields.");
  assert.match(el.status.textContent, /Enter the client/);
});

test("rejects invalid word counts and delivery periods", () => {
  for (const [field, value] of [["words", "10001"], ["words", "0"], ["days", "366"], ["days", "0"]]) {
    const el = createHarness();
    el[field].value = value;
    el.generate.onclick();
    assert.equal(el.out.textContent, "No proposal generated. Complete the required fields.");
    assert.match(el.status.textContent, /valid length/);
  }
});

test("rejects negative and non-finite quote overrides", () => {
  for (const value of ["-1", "Infinity", "NaN"]) {
    const el = createHarness();
    el.budget.value = value;
    el.generate.onclick();
    assert.equal(el.out.textContent, "No proposal generated. Complete the required fields.");
    assert.match(el.status.textContent, /valid non-negative fee/);
  }
});

test("copy and download cannot reuse stale proposal after validation failure", async () => {
  const el = createHarness();
  el.generate.onclick();
  el.topic.value = "";
  el.generate.onclick();
  await el.copy.onclick();
  el.download.onclick();
  assert.equal(el.out.textContent, "No proposal generated. Complete the required fields.");
  assert.match(el.status.textContent, /Enter the client/);
});
