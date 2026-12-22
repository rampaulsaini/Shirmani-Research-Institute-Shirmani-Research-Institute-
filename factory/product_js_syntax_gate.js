"use strict";
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const root = path.resolve(process.cwd(), "products/production");
const expected = Number(process.env.PRODUCT_TARGET || "5000");
if (!fs.existsSync(root)) throw new Error("Missing products/production directory");
const files = fs.readdirSync(root).filter((name) => /^sp-\\d+\\.html$/i.test(name)).sort();
if (files.length !== expected) {
  throw new Error(`Product page count mismatch: ${files.length}/${expected}`);
}

let checked = 0;
const failures = [];
for (const file of files) {
  const html = fs.readFileSync(path.join(root, file), "utf8");
  const scripts = [...html.matchAll(/<script\\b([^>]*)>([\\s\\S]*?)<\\/script>/gi)];
  let inlineScripts = 0;
  for (const match of scripts) {
    if (/\\bsrc\\s*=/.test(match[1] || "")) continue;
    const source = match[2] || "";
    if (!source.trim()) continue;
    inlineScripts += 1;
    try {
      new vm.Script(source, { filename: file + "#inline-" + inlineScripts });
      checked += 1;
    } catch (error) {
      failures.push({ file, error: error.message });
    }
  }
  if (inlineScripts !== 1) {
    failures.push({ file, error: "Expected exactly one inline script; found " + inlineScripts });
  }
}

if (failures.length) {
  console.error("PRODUCT_JS_SYNTAX_FAIL", JSON.stringify({
    pages: files.length, scripts_checked: checked, failures: failures.length,
    examples: failures.slice(0, 30)
  }, null, 2));
  process.exit(1);
}
console.log("PRODUCT_JS_SYNTAX_PASS", JSON.stringify({
  pages: files.length, inline_scripts_checked: checked, syntax_errors: 0
}));
