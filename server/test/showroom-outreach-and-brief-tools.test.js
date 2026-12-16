import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import vm from "node:vm";
import { fileURLToPath } from "node:url";
import { dirname, resolve } from "node:path";

const here = dirname(fileURLToPath(import.meta.url));
const root = resolve(here, "../..");
const files = {
  sprint: readFileSync(resolve(root, "showroom/revenue-first-outreach-sprint.html"), "utf8"),
  kit: readFileSync(resolve(root, "showroom/research-to-client-outreach-kit.html"), "utf8"),
  heart: readFileSync(resolve(root, "showroom/heart-view-research-brief-builder.html"), "utf8"),
};

function harness(html) {
  const ids = [...html.matchAll(/\bid=["']([^"']+)["']/g)].map((m) => m[1]);
  const elements = Object.fromEntries([...new Set(ids)].map((id) => [id, {
    id, value: "", textContent: "", onclick: null, listeners: {},
    addEventListener(type, fn) { this.listeners[type] = fn; },
  }]));
  const stored = new Map();
  const navigations = [];
  const alerts = [];
  const downloads = [];
  const context = {
    document: {
      getElementById: (id) => elements[id] ?? null,
      createElement: () => ({ click() { downloads.push(this.download); } }),
    },
    navigator: { clipboard: { writeText: async (value) => { context.copied = value; } } },
    localStorage: {
      getItem: (key) => stored.has(key) ? stored.get(key) : null,
      setItem: (key, value) => stored.set(key, value),
      removeItem: (key) => stored.delete(key),
    },
    location: { set href(value) { navigations.push(value); }, get href() { return ""; } },
    URL: { createObjectURL: () => "blob:test", revokeObjectURL: () => {} },
    Blob: class Blob { constructor(parts, options) { this.parts = parts; this.options = options; } },
    alert: (message) => alerts.push(message),
    confirm: () => true,
    Date,
    Math,
    encodeURIComponent,
  };
  const script = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map((m) => m[1]).join("\n");
  assert.ok(script.trim(), "page script exists");
  vm.runInNewContext(script, context);
  return { el: elements, context, stored, navigations, alerts, downloads };
}

test("outreach sprint requires a valid user-entered public recipient and never hardcodes one", () => {
  const h = harness(files.sprint);
  h.el.mailto.onclick();
  assert.equal(h.navigations.length, 0);
  assert.match(h.alerts.at(-1), /valid public business email/i);
  h.el.recipient.value = "editor@example.org";
  h.el.mailto.onclick();
  assert.match(h.navigations[0], /^mailto:editor%40example.org\?/);
  assert.doesNotMatch(h.navigations[0], /sainirampaul60/i);
});

test("outreach sprint computes scoreboard from entered evidence counters", () => {
  const h = harness(files.sprint);
  h.el.target.value = "20";
  h.el.researched.value = "5";
  h.el.sent.value = "4";
  h.el.replies.value = "2";
  h.el.revenue.value = "0";
  h.el.researched.listeners.input();
  assert.equal(h.el.coverage.textContent, "25%");
  assert.equal(h.el.replyRate.textContent, "50%");
  assert.equal(h.el.revenueMetric.textContent, "₹0");
});

test("outreach kit refuses incomplete prospect and creates a scoped draft for complete inputs", () => {
  const h = harness(files.kit);
  h.el.draft.onclick();
  assert.match(h.alerts.at(-1), /organisation, official source URL/i);
  h.el.org.value = "Example Foundation";
  h.el.url.value = "https://example.org";
  h.el.need.value = "Its public report needs an accessible Hindi summary.";
  h.el.draft.onclick();
  assert.match(h.el.output.textContent, /Example Foundation/);
  assert.match(h.el.output.textContent, /proposed; subject to written agreement|fee to be agreed/i);
});

test("outreach kit saves prospects locally and exports no claim of automatic contact", () => {
  const h = harness(files.kit);
  h.el.org.value = "Example Foundation";
  h.el.url.value = "https://example.org";
  h.el.save.onclick();
  const saved = [...h.stored.values()][0];
  assert.match(saved, /Example Foundation/);
  assert.equal(h.el.count.textContent, "1 saved prospect");
  assert.match(files.kit, /does not send email\/WhatsApp/);
});

test("heart-view brief blocks empty topic and does not create a false research report", () => {
  const h = harness(files.heart);
  h.el.make.onclick();
  assert.match(h.el.status.textContent, /enter a topic/i);
  assert.equal(h.el.output.textContent, "Your brief will appear here.");
});

test("heart-view brief labels generated work as draft and states research was not completed", () => {
  const h = harness(files.heart);
  h.el.topic.value = "Compare three website content approaches";
  h.el.make.onclick();
  assert.match(h.el.output.textContent, /WORK ORDER DRAFT/);
  assert.match(h.el.output.textContent, /no research has been completed by this page/i);
  assert.match(h.el.status.textContent, /not a completed research report/i);
});
