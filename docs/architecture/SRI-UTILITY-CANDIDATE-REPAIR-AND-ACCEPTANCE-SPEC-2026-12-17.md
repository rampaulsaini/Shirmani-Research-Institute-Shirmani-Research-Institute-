# SRI Utility Candidates — Repair Specification and Acceptance Tests
Date: 2026-12-17
Status: PROPOSED — NOT IMPLEMENTED
Branch: `public/sri-work-history-register`
PR #3912: open, draft, unmerged.

## Purpose
Convert the source-QA findings for SP-0001, SP-0002 and SP-0004 into explicit acceptance gates. This document does not authorize code changes and does not claim that any candidate is ready for sale.

## Global requirements (all three)
- Work in an isolated review branch; never edit the current `main` product pages directly.
- Keep each tool browser-local and disclose that user input is processed in the browser unless a future backend is separately designed and approved.
- No external AI/API calls, tracking, analytics, account creation, or upload of user input.
- Accessible labels, keyboard operation, visible focus, meaningful error text, and responsive mobile layout.
- Avoid silent coercion or silent fallback. Invalid input must produce an explicit, understandable error.
- No unsupported claims in product title, description, QR passport, showroom, price or sales copy.
- Add deterministic automated tests and a manual Android browser acceptance record.
- A green unit-test suite alone is not release approval.

## SP-0001 Calculator — proposed behavior
### Input contract
- Both operands required; trim whitespace before validation.
- Accept finite decimal numbers only; reject empty strings, non-numeric values, NaN and Infinity.
- Addition, subtraction, multiplication and division supported.
- Remainder operation must reject divisor zero with a clear error.
- Division by zero must reject with a clear error; never display a sentinel string mixed into numeric output.
- Reject results that are not finite.
- Define display precision (proposed: preserve full JS numeric result internally and display at most 10 fractional decimal places, with trailing zeros removed). Document floating-point limitations.
- Do not claim financial/accounting-grade decimal arithmetic.

### Minimum tests
| ID | Input | Expected |
|---|---|---|
| CALC-01 | 10 + 5 | 15 |
| CALC-02 | 10 - 5 | 5 |
| CALC-03 | -2 × 3 | -6 |
| CALC-04 | 10 / 4 | 2.5 |
| CALC-05 | 10 / 0 | Explicit validation error |
| CALC-06 | 10 % 0 | Explicit validation error |
| CALC-07 | blank operand | Required-field error |
| CALC-08 | `abc` | Numeric-input error |
| CALC-09 | `1e309` | Non-finite input error |
| CALC-10 | `0.1 + 0.2` | Display policy applied; no misleading long float |
| CALC-11 | negative operands | Correct signed result |
| CALC-12 | very large finite operands whose result overflows | Result-overflow error |

## SP-0002 Text Counter — proposed behavior
### Metric contract
- Character count means Unicode grapheme clusters (user-perceived characters), not UTF-16 code units. Prefer `Intl.Segmenter`; if unavailable, disclose a defined fallback or block unsupported browser rather than silently claiming grapheme accuracy.
- Word count means non-empty whitespace-separated tokens; explicitly state this is not a linguistic word count.
- Normalize CRLF and CR line endings to LF before line counting.
- Empty/whitespace-only text: 0 words; define empty text as 0 lines.
- A trailing newline represents a final empty line only if the UI explicitly documents that line-count convention; recommended default: count physical lines consistently and explain the rule.
- No input content is sent to a server.

### Minimum tests
| ID | Input | Expected |
|---|---|---|
| TEXT-01 | empty string | 0 characters, 0 words, 0 lines |
| TEXT-02 | `hello world` | 11 graphemes, 2 tokens, 1 line |
| TEXT-03 | repeated spaces and tabs | 2 tokens for `hello   world\t!` |
| TEXT-04 | LF line breaks | Correct physical line count |
| TEXT-05 | CRLF line breaks | Same line count as equivalent LF input |
| TEXT-06 | CR-only line breaks | Same line count as equivalent LF input |
| TEXT-07 | emoji `😀` | 1 grapheme |
| TEXT-08 | family emoji sequence | 1 grapheme where Segmenter supports it |
| TEXT-09 | Hindi conjunct / combining sequence | Count user-perceived grapheme clusters |
| TEXT-10 | punctuation-only tokens | Count according to whitespace-token rule |
| TEXT-11 | trailing newline | Match documented line policy |
| TEXT-12 | maximum supported input size | Clear limit message or responsive completion |

## SP-0004 JSON Inspector — proposed behavior
### Input contract
- Either remove CSV from the UI promise or implement CSV as a separate explicit mode. Do not label a line counter as CSV inspection.
- JSON mode: accept valid JSON values (object, array, string, number, boolean, null); show formatted output and parsed top-level type.
- On invalid JSON, show the parser's useful message and, where available, line/column. Never label invalid input `PRODUCED`.
- Clearly distinguish syntax parsing from schema validation, duplicate-key detection, security scanning, or data-quality validation; those are not included unless separately implemented.
- Set a documented maximum input size and handle parser failures without freezing the page.
- No server upload or external API call.

### Minimum tests
| ID | Input | Expected |
|---|---|---|
| JSON-01 | `{"a":1}` | Valid object |
| JSON-02 | `[1,true,null]` | Valid array |
| JSON-03 | `"hello"` | Valid string |
| JSON-04 | `42` | Valid number |
| JSON-05 | `false` | Valid boolean |
| JSON-06 | `null` | Valid null |
| JSON-07 | empty input | Required-input error |
| JSON-08 | malformed object | Syntax error with useful location |
| JSON-09 | trailing comma | Invalid JSON error |
| JSON-10 | comments in JSON | Invalid JSON error |
| JSON-11 | CSV in JSON mode | Clear unsupported-format message |
| JSON-12 | whitespace-only | Required-input error |
| JSON-13 | input over size limit | Clear size-limit error |
| JSON-14 | deeply nested valid JSON | Graceful behavior within documented limits |
| JSON-15 | duplicate keys | Document JSON.parse behavior; do not claim duplicate-key detection |

## Shared acceptance gate
1. Automated tests cover every listed case and run successfully in CI.
2. Actual browser tests on desktop and Android Chrome verify the visible UI, not only pure functions.
3. Keyboard-only operation, labels, focus visibility, contrast and screen-reader error announcements are checked.
4. No broken relative links; QR display degrades gracefully when CDN unavailable.
5. Copy/download/export features are included only if implemented and tested; otherwise the product listing must not promise them.
6. A short user guide, sample inputs/outputs, privacy statement, limitation list and acceptance checklist exist.
7. Independent reviewer signs off the test evidence and product passport matches the exact release commit.
8. Only after all gates pass may the product be considered for a small paid pilot. Owner approval remains required for public release, dispatch, pricing changes and external customer contact.

## Proposed sequence
1. SP-0001 calculator validation and arithmetic tests.
2. SP-0002 Unicode/line-ending semantics and tests.
3. SP-0004 JSON/CSV contract and tests.
4. Shared browser/mobile/accessibility review.
5. Create a verified shortlist only for products that pass.

## Current status
All three candidates remain BLOCKED / NOT RELEASE-READY. This document is a proposed specification only. No product code, catalogue, prices, dispatch, payment, deployment, or outreach changed.
