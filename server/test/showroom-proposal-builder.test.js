import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import vm from "node:vm";
import { fileURLToPath } from "node:url";
import { dirname, resolve } from "node:path";

const here = dirname(fileURLToPath(import.meta.url));
const html = readFileSync(resolve(here, "../../showroom/client-proposal-scope-builder.html"), "utf8");
const match = html.match(/<script>([\s\S]*?)<\/script>/);
assert.ok(match, "proposal builder script exists");

function harness() {
  const ids = [...html.matchAll(/\bid=["']([^"']+)["']/g)].map((m) => m[1]);
  const elements = Object.fromEntries([...new Set(ids)].map((id) => [id, {
    value: "", textContent: "", onclick: null, onchange: null,
  }]));
  elements.service.value = "article";
  elements.language.value = "Hindi";
  elements.words.value = "700";
  elements.days.value = "3";
  elements.revisions.value = "1";
  elements.client.value = "Test Client";
  elements.topic.value = "Improve the clarity of the service page";
  elements.sources.value = "https://example.org/source";
  elements.terms.value = "50% advance after written acceptance";
  const document = { getElementById: (id) => elements[id] ?? null };
  const context = {
    document,
    navigator: { clipboard: { writeText: async () => {} } },
    alert: () => {},
    URL: { createObjectURL: () => "blob:test", revokeObjectURL: () => {} },
    Blob: class Blob { constructor(parts, options) { this.parts = parts; this.options = options; } },
  };
  vm.runInNewContext(match[1], context);
  return { elements, context };
}

test("generates a scoped proposal using the entered topic, fee and delivery time", () => {
  const { elements } = harness();
  elements.generate.onclick();
  assert.match(elements.out.textContent, /Improve the clarity of the service page/);
  assert.match(elements.out.textContent, /Indicative proposed fee: ₹999/);
  assert.match(elements.out.textContent, /Proposed delivery: 3 days/);
  assert.match(elements.status.textContent, /Draft generated locally/);
});

test("refuses an empty topic and clears any previously generated proposal", () => {
  const { elements } = harness();
  elements.generate.onclick();
  assert.ok(elements.out.textContent.includes("Improve the clarity"));
  elements.topic.value = "   ";
  elements.generate.onclick();
  assert.equal(elements.out.textContent, "No proposal generated. Complete the required fields.");
  assert.match(elements.status.textContent, /Enter the client/);
});

test("rejects out-of-range word counts and delivery times", () => {
  for (const [field, value] of [["words", "10001"], ["words", "0"], ["days", "366"], ["days", "0"]]) {
    const { elements } = harness();
    elements[field].value = value;
    elements.generate.onclick();
    assert.equal(elements.out.textContent, "No proposal generated. Complete the required fields.");
    assert.match(elements.status.textContent, /valid length/);
  }
});

test("rejects negative and non-finite fee overrides", () => {
  for (const value of ["-1", "Infinity", "NaN"]) {
    const { elements } = harness();
    elements.budget.value = value;
    elements.generate.onclick();
    assert.equal(elements.out.textContent, "No proposal generated. Complete the required fields.");
    assert.match(elements.status.textContent, /valid non-negative fee/);
  }
});

test("does not allow copying or downloading stale output after validation fails", async () => {
  const { elements } = harness();
  elements.generate.onclick();
  elements.topic.value = "";
  elements.generate.onclick();
  await elements.copy.onclick();
  elements.download.onclick();
  assert.equal(elements.out.textContent, "No proposal generated. Complete the required fields.");
  assert.match(elements.status.textContent, /Enter the client/);
});
