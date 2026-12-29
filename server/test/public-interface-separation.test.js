import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";

test("public showroom navigation does not expose internal workspace entry points", () => {
  const showroom = fs.readFileSync(new URL("../../supreme-clean-showroom.html", import.meta.url), "utf8");
  const publicIndex = fs.readFileSync(new URL("../../index.html", import.meta.url), "utf8");

  for (const internalPath of [
    "factory-dashboard.html",
    "global-customer-operations.html",
    "universal-discovery.html",
    "income-action-center.html",
    "public-interface-v3.html",
    "README.md"
  ]) {
    assert.ok(!showroom.includes('href="' + internalPath + '"'), "Public showroom must not link to " + internalPath);
    assert.ok(!publicIndex.includes('href="' + internalPath + '"'), "Public index must not link to " + internalPath);
  }

  assert.ok(showroom.includes('href="#first-pilot"'));
  assert.ok(showroom.includes('href="#live-rack"'));
  assert.ok(showroom.includes('href="showroom/heart-view-explainer-research-studio.html"'));
  assert.ok(showroom.includes('href="showroom/research-brief-source-ledger.html"'));
});
