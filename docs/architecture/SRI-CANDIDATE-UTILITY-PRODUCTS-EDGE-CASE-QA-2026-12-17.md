# SRI Candidate Utility Products — Edge-Case Source QA — 2026-12-17

## Scope
Read-only review of the current `main` branch source for:
- `products/production/sp-0001.html` — calculator, blob SHA `9f8c1ec8734efe63384f9e28e699033c8e1b1f1a`
- `products/production/sp-0002.html` — text counter, blob SHA `76f4d38a67d90c432560a61fbc9a36c6bb09c5b2`
- `products/production/sp-0004.html` — JSON inspector, blob SHA `b563de427f56a4cf9ece949db61007c634f2ed1c`

This is source-code/logic QA only. No real browser automation, mobile testing, accessibility testing, customer trial, or runtime execution on a browser was performed. No repository source was changed.

## SP-0001 — Calculator

Implemented operations: addition, subtraction, multiplication, division and remainder. Inputs are coerced with unary `+`; no explicit validation or finite-number check is performed.

| Case | Source-level expected behavior | QA |
|---|---|---|
| 10 + 5 | 15 | Basic logic appears correct |
| 10 - 5 | 5 | Basic logic appears correct |
| 10 × 5 | 50 | Basic logic appears correct |
| 10 / 5 | 2 | Basic logic appears correct |
| 10 / 0 | string `DIV0` | Sentinel, but no user-friendly validation |
| 10 % 0 | NaN; JSON.stringify serializes NaN as null | Defect: misleading null result |
| Empty input | Unary plus converts empty string to 0 | Defect: silently treats missing input as zero |
| Non-numeric input | Unary plus yields NaN; JSON serialization emits null | Defect: no validation/error state |
| Very large values | Can yield Infinity; JSON serialization emits null | Defect: no overflow/finite check |
| Decimal precision | Uses binary floating point directly | Limitation: no decimal rounding policy |

**Decision:** useful prototype, not release-ready. Required fixes: required-field validation, finite-number validation, explicit divide/remainder-by-zero errors, decimal precision policy, accessible error messages, and unit/browser tests.

## SP-0002 — Text Counter

Implemented: `characters = t.length`, `words = (t.match(/\\S+/g)||[]).length`, `lines = t.split(/\\n/).length`.

| Case | Source-level expected behavior | QA |
|---|---|---|
| Empty string | 0 characters, 0 words, 1 line | Defect/ambiguous: blank input reported as one line |
| `hello world` | 11 UTF-16 code units, 2 whitespace-delimited tokens, 1 line | Basic Latin case correct |
| Multiple spaces/tabs | Whitespace token count | Reasonable simple word count |
| Newline at end | Adds an extra line | May surprise users; line policy undefined |
| CRLF input | Counts CR as a character; splits only on LF | Inconsistent line-ending handling |
| Emoji / supplementary Unicode | JavaScript UTF-16 code units, not grapheme clusters | Defect if marketed as user-perceived character count |
| Hindi combining marks / conjuncts | UTF-16 code units, not visible characters | Not linguistically accurate character count |
| Punctuation / hyphenated words | Counts whitespace-separated tokens | Word count definition is limited |
| Very large pasted text | No size limit or performance handling | Unverified / potential browser responsiveness issue |

**Decision:** narrow utility candidate only, not release-ready. Required fixes: define character metric (graphemes vs UTF-16 code units), normalize line endings, define blank/trailing-line behavior, explain word-count convention, test Hindi/Unicode/emoji, and add size/performance limits.

## SP-0004 — JSON Inspector

Implemented: `JSON.parse(x)`; on failure, emits `valid:false` and a count of non-empty lines. The UI placeholder says “JSON or CSV”, but CSV is not parsed. Invalid input still receives status `PRODUCED`.

| Case | Source-level expected behavior | QA |
|---|---|---|
| Valid JSON object | Parses and displays object | Basic path implemented |
| Valid array / string / number / boolean / null | JSON.parse accepts and displays it | Valid JSON, but no schema/type validation |
| Empty input | Invalid JSON; 0 non-empty rows | Error is not clearly surfaced |
| Malformed JSON | `valid:false`, non-empty line count | Not an inspection/diagnostic; parse error detail discarded |
| CSV input | JSON parse fails; returns non-empty row count | Defect: UI promises CSV but does not parse it |
| Whitespace-only input | Invalid JSON, 0 rows | No helpful error |
| Very large/deep JSON | Parse may consume substantial time/memory | No input-size/depth guard |
| Duplicate object keys | JSON.parse accepts and later duplicate value wins | No duplicate-key warning |
| JSON with trailing comma/comments | Rejected by JSON.parse | No syntax-location diagnostic |

**Decision:** basic JSON parser wrapper only, not a data inspection suite. Required fixes: remove CSV claim or implement a real CSV parser; show parse error message/position; clarify that no schema, duplicate-key, security or data-quality validation is performed; size limits and test suite required.

## Cross-product defects

All three pages use the same generic `out()` renderer and shared product passport. The output is a JSON string in a `<pre>`. No download/export, copy action, saved history, or user guide is present in the sampled source. The QR library is loaded from a public CDN; its failure path is not handled. Each sampled page links to `../product-demo.html`, a missing path in the current tree (the root-level `product-demo.html` does not satisfy this relative URL).

## Commercial decision

| Product | Current classification | Release decision |
|---|---|---|
| SP-0001 Calculator | Basic arithmetic prototype | BLOCKED |
| SP-0002 Text Counter | Basic text metrics prototype | BLOCKED |
| SP-0004 JSON Inspector | JSON.parse wrapper; CSV claim inaccurate | BLOCKED |

No candidate is approved for sale, dispatch, or customer delivery. They are potential low-scope repair candidates only. Their listed catalogue prices are not validated market prices and should not be represented as tested commercial pricing.

## Next validation gates
1. Implement the corrections above in a separate review branch only after owner approval.
2. Add automated unit tests for normal, boundary, invalid and Unicode inputs.
3. Run actual browser tests on desktop and Android/mobile, including keyboard and screen-reader accessibility.
4. Test offline/CDN failure and add copy/download/export if included in the offer.
5. Create clear instructions, sample inputs/outputs, privacy/data-retention statement, and customer acceptance criteria.
6. Only then consider a paid pilot and research existing users/buyers of comparable utilities.

No changes to product source, prices, catalogue, dispatch, payment, deployment or customer outreach were made by this review.
