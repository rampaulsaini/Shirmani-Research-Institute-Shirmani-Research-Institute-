# SRI QA Acceptance Matrix — SP-0001 / SP-0002 / SP-0004
Status: test plan only. No browser/device test results are implied by this file.
Scope: isolated QA candidates on their own branches. Do not merge, deploy, publish, or change production without owner approval.

## Evidence rules
- Record browser name/version, OS/device, test date, candidate branch, commit SHA, input, observed output, and PASS/FAIL/BLOCKED.
- A source-code inspection is not a browser test.
- A test passes only when the observed result matches the expected result below.
- Do not claim cross-browser compatibility from a single runtime.
- Keep test inputs local; do not submit customer data.

## SP-0004 — JSON Utility
Candidate: qa/sp-0004-json-tool-v1 / qa-candidates/sp-0004-json-tool-v1.html

| ID | Input/action | Expected |
|---|---|---|
| J01 | Validate `{"a":1,"b":[true,null]}` | Valid status; summary shows one object, one array, one number, one boolean, one null. |
| J02 | Format compact valid JSON | Output is parseable JSON with indentation; parsed value unchanged. |
| J03 | Minify formatted valid JSON | Output is parseable JSON with no formatting whitespace outside strings; parsed value unchanged. |
| J04 | Invalid JSON: `{"a":}` | Invalid status; no success output; error information shown. |
| J05 | Invalid JSON with multiline input | Error feedback is useful; do not require identical line/column wording across JS engines. |
| J06 | Empty input | Invalid status; no success status or stale summary. |
| J07 | String containing spaces/braces: `{"s":"a } b"}` | String remains unchanged after format/minify. |
| J08 | Copy output | Copies exactly the displayed output when clipboard permission/context permits; otherwise clear fallback message. |
| J09 | Download output | Downloads a .json file whose contents parse to the same value; object URL remains valid through the browser download hand-off. |
| J10 | Edit input after a valid run | UI clearly indicates re-validation is needed; stale output must not be presented as current validated input. |
| J11 | Large but reasonable JSON (e.g. 1 MB) | No crash or frozen UI; record duration and memory/behavior if measurable. |
| J12 | Keyboard-only navigation | All controls reachable and operable; focus visible. |
| J13 | Download valid JSON repeatedly | Each download completes with the expected bytes; temporary object URLs are revoked after the download hand-off, without broken or empty files. |
| J14 | Input larger than 2,000,000 characters | Tool rejects processing with a clear safe-limit message; no partial/stale output remains. |
| J15 | JSON nesting deeper than 100 levels | Tool blocks formatting/summary safely with a clear depth-limit message; page remains responsive. |
| J16 | JSON with more than 100,000 values | Tool blocks summary/formatting with a clear node-limit message; no recursive stack overflow or stale output. |

## SP-0002 — Unicode Text Counter
Candidate: qa/sp-0002-unicode-counter-v1 / qa-candidates/sp-0002-unicode-counter-v1.html

| ID | Input/action | Expected |
|---|---|---|
| T01 | Empty string | 0 character units (graphemes with Intl.Segmenter; code points in fallback), 0 words, 0 lines, 0 sentences, 0 reading minutes. |
| T02 | `Hello, world!` | 13 UTF-16 code units; 2 words; 1 sentence; 1 line. |
| T03 | `😀` | 1 grapheme; UTF-16 code units = 2. |
| T04 | `क्ष` | Grapheme result follows Intl.Segmenter grapheme segmentation; record exact runtime result and compare against Unicode grapheme behavior. |
| T05 | `नमस्ते दुनिया` | 2 word-like segments under Hindi locale; grapheme count not equal to UTF-16 code units. |
| T06 | `A\nB\n` | 3 lines (trailing newline creates final empty line). |
| T07 | Whitespace-only input | 0 words and 0 sentences; line count follows documented newline rule. |
| T08 | `First. दूसरा वाक्य।` | Sentence segmentation records both language sentence boundaries where supported; record runtime result. |
| T09 | Paste emoji ZWJ sequence (family emoji) | One user-perceived grapheme when supported by Intl.Segmenter; no crash. |
| T10 | Force fallback by disabling/mocking Intl.Segmenter in a test harness | UI explicitly labels the character count as Unicode code points (fallback), not grapheme clusters; results may differ and must not be labeled equivalent. |
| T11 | Long text (at least 100,000 characters) | No crash; record response time. |
| T12 | Edit text then analyze | All metrics refresh and match current input. |
| T13 | Analyze, edit text, then copy report before re-analysis | Old metrics are invalidated; copy is blocked with an instruction to analyze again; no silent re-analysis occurs. |
| T14 | Force fallback and enter `क्ष`, `é`, and a family emoji sequence | Character-count label states Unicode code points (fallback); output is not described as user-perceived graphemes; word/sentence fallback limitations remain visible. |

## SP-0001 — Safe Calculator
Candidate: qa/sp-0001-calculator-v1 / qa-candidates/sp-0001-safe-calculator-v1.html

| ID | Inputs/action | Expected |
|---|---|---|
| C01 | 10 + 5 | 15 |
| C02 | 10 - 15 | -5 |
| C03 | -4 × 2.5 | -10 |
| C04 | 1 ÷ 4 | 0.25 |
| C05 | 10 ÷ 0 | Clear error; no numeric result. |
| C06 | 10 modulo 0 | Clear error; no numeric result. |
| C07 | Empty first or second field | Validation error; no implicit conversion to zero. |
| C08 | 0 + 0 | 0 |
| C09 | Very large finite operands whose product overflows | Reject non-finite result. |
| C10 | 0.1 + 0.2 | Display raw JS Number result honestly; do not claim decimal-exact arithmetic. |
| C11 | Copy before calculation | No stale/false success; clear instruction. |
| C12 | Copy after valid calculation | Copies displayed numeric result where clipboard is available; otherwise clear fallback. |
| C13 | Keyboard-only operation | Inputs and controls accessible with visible focus. |
| C14 | Calculate, then edit either operand or operator, then copy | Previous result is invalidated; copy cannot present stale result as current. |

## Release gate
No candidate becomes READY_FOR_SALE until:
1. All applicable tests above pass in at least one documented real browser/device runtime.
2. High-impact defects are corrected and retested.
3. A second review checks scope, limitations, privacy, accessibility, and customer-facing claims.
4. The exact version/commit is frozen and owner approval is obtained before any listing, publication, deployment, or customer delivery.

Current status at authoring: PLAN ONLY; actual browser test results: NONE RECORDED; READY_FOR_SALE certification: NOT GRANTED.
