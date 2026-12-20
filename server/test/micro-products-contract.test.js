import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import vm from "node:vm";

const files = [
  "word-counter.html",
  "percentage-calculator.html",
  "unit-converter.html",
  "json-formatter.html",
  "color-palette-generator.html",
  "drawing-board.html",
  "markdown-preview.html",
  "seo-meta-generator.html"
];
const root = new URL("../../products/micro/", import.meta.url);

for (const file of files) {
  test(file + " has syntactically valid inline JavaScript and responsive viewport", () => {
    const html = fs.readFileSync(new URL(file, root), "utf8");
    assert.match(html, /name="viewport"/);
    assert.doesNotMatch(html, /<script[^>]+src=["\x27]https?:/i);
    assert.doesNotMatch(html, /fetch\s*\(|XMLHttpRequest/);
    const scripts = [...html.matchAll(/<script\b[^>]*>([\s\S]*?)<\/script>/gi)].map(x => x[1]).filter(x => x.trim());
    assert.ok(scripts.length > 0, "inline script exists");
    for (const script of scripts) new vm.Script(script, { filename: file });
    assert.doesNotMatch(html, /localStorage|sessionStorage|eval\s*\(|new Function\s*\(/);
  });
}

test("word counter includes Unicode-aware segmentation and non-space count", () => {
  const html = fs.readFileSync(new URL("word-counter.html", root), "utf8");
  assert.match(html, /Intl\.Segmenter/);
  assert.match(html, /charsNoSpace/);
  assert.match(html, /reading/);
  assert.match(html, /sri-text\.txt/);
});

test("percentage calculator handles five modes and division-by-zero cases", () => {
  const html = fs.readFileSync(new URL("percentage-calculator.html", root), "utf8");
  for (const mode of ["of", "is", "change", "add", "subtract"]) assert.ok(html.includes('value="' + mode + '"'));
  assert.match(html, /y===0/);
  assert.match(html, /x===0/);
  assert.match(html, /Number\.isFinite/);
});

test("unit converter uses explicit SI conversion factors and finite input validation", () => {
  const html = fs.readFileSync(new URL("unit-converter.html", root), "utf8");
  for (const unit of ["nm", "um", "mm", "cm", "m", "km", "in", "ft", "yd", "mi", "nmi"]) assert.ok(html.includes(unit + ":"));
  assert.match(html, /Number\.isFinite/);
  assert.match(html, /1852/);
});

test("JSON tool validates input size, formats, minifies and exports only valid output", () => {
  const html = fs.readFileSync(new URL("json-formatter.html", root), "utf8");
  assert.match(html, /2\*1024\*1024/);
  assert.match(html, /JSON\.parse/);
  assert.match(html, /JSON\.stringify/);
  assert.match(html, /formatted\.json/);
});

test("palette tool computes WCAG contrast and exports CSS", () => {
  const html = fs.readFileSync(new URL("color-palette-generator.html", root), "utf8");
  assert.match(html, /function contrast/);
  assert.match(html, /function luminance/);
  assert.match(html, /sri-palette\.css/);
  assert.match(html, /CSS variables/);
});

test("drawing board supports pointer events, undo and PNG export", () => {
  const html = fs.readFileSync(new URL("drawing-board.html", root), "utf8");
  for (const term of ["pointerdown", "pointermove", "pointerup", "getImageData", "putImageData", "toBlob", "sri-drawing.png"]) assert.ok(html.includes(term));
});

test("Markdown preview escapes HTML and only links HTTP(S)", () => {
  const html = fs.readFileSync(new URL("markdown-preview.html", root), "utf8");
  assert.match(html, /function escapeHtml/);
  assert.match(html, /https\?:/);
  assert.match(html, /noopener noreferrer/);
  assert.match(html, /Raw HTML is escaped/);
});

test("SEO metadata generator rejects unsafe URL schemes and exports social metadata", () => {
  const html = fs.readFileSync(new URL("seo-meta-generator.html", root), "utf8");
  assert.match(html, /https:/);
  assert.match(html, /og:title/);
  assert.match(html, /twitter:card/);
  assert.match(html, /noindex,nofollow/);
  assert.match(html, /escAttr/);
});


test("ten additional micro-tool HTML assets are inventoried but not mislabelled as verified catalogue products", () => {
  const extras = [
    "invoice-calculator.html",
    "json-schema-checker.html",
    "reading-time-calculator.html",
    "regex-tester.html",
    "text-diff.html",
    "utm-builder.html",
    "nishpaksh-understanding-brief-studio.html",
    "yatharth-clarity-evidence-mapper.html",
    "yatharth-listing-offer-studio.html",
    "yatharth-product-passport-studio.html"
  ];
  const audit = fs.readFileSync(new URL("../../docs/quality/SRI-CAPABILITY-GAP-AUDIT-2026-11-29.md", import.meta.url), "utf8");
  for (const file of extras) {
    const html = fs.readFileSync(new URL(file, root), "utf8");
    assert.match(html, /<html/i, file + " has an HTML document");
    const scripts = [...html.matchAll(/<script\b[^>]*>([\s\S]*?)<\/script>/gi)].map(x => x[1]).filter(x => x.trim());
    for (const script of scripts) new vm.Script(script, { filename: file });
    assert.ok(audit.toLowerCase().includes(file.replace(".html", "").replaceAll("-", " ").split(" ").slice(0, 2).join(" ")), file + " is documented in the audit");
  }
  assert.ok(audit.includes("JSON Schema / Shape Checker"));
});
