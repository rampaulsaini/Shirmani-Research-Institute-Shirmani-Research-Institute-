# SRI VyaparOS — Phase A Accounting Engine Contract & Test Vectors

**Status:** REVIEW CONTRACT + IMPLEMENTED PURE-DOMAIN PROTOTYPE — persistence and full acceptance remain incomplete.  
**Parent product specification:** `docs/production/SRI-VYAPAROS-PRODUCT-AND-ARCHITECTURE-SPEC.md`  
**Scope:** single-business, single-currency, manual bookkeeping core; no tax/GST engine, inventory valuation, payroll, bank sync or payment execution.

## 1. Non-negotiable accounting rules

1. Use integer minor currency units for all stored and calculated monetary values. For INR, ₹1 = 100 paise. Never use binary floating-point as the source of truth for money.
2. Each journal entry contains at least two lines and must balance exactly: sum(debits) = sum(credits).
3. A line has exactly one positive side: debit OR credit. Zero, negative, NaN, Infinity, decimal paise and ambiguous amounts are rejected.
4. A posted entry is immutable. Corrections are new, linked reversal/adjustment entries; never overwrite posted history.
5. Draft entries do not affect reports. Only successfully posted entries do.
6. Posting is atomic: all lines, account checks, period checks, idempotency and journal header commit together or none commit.
7. An idempotency key is unique within a business. A repeated request with the same key and same canonical payload returns the original result; same key with a different payload is rejected as a conflict.
8. Every posting records actor, timestamp, business, source reference, idempotency key and canonical payload hash. No secret or unnecessary personal data in audit logs.
9. Reports are derived from posted journal lines, not separately maintained totals.
10. Financial year, base currency, timezone and date policy are explicit business settings; never infer them silently.
11. No automatic tax calculation in Phase A. Tax fields must be absent or explicitly marked outside scope, not guessed.
12. A report must disclose date range, basis (posted entries only), currency and any excluded/unverified records.

## 2. Minimum domain contract

### Account

- `account_id`: stable unique identifier.
- `code`: unique within business.
- `name`: required non-empty display name.
- `type`: one of `ASSET`, `LIABILITY`, `EQUITY`, `INCOME`, `EXPENSE`.
- `normal_balance`: derived from type unless a reviewed exception is explicitly supported.
- `is_active`: inactive accounts cannot receive new postings.
- `system_role`: optional controlled mapping for core accounts; never rely on a user-editable display name to classify accounts.

### Journal entry

- `entry_id`: stable identifier.
- `business_id`: required tenant/business boundary.
- `entry_number`: unique within the business and configured financial year.
- `entry_date`: valid ISO calendar date, inside an open accounting period.
- `status`: `DRAFT`, `POSTED`, or `REVERSED`.
- `description`: bounded plain text.
- `source_type` and `source_id`: optional link to invoice, receipt, purchase or import source.
- `idempotency_key`: required for posting API calls.
- `lines[]`: account, debit_minor, credit_minor, optional bounded narration.
- `posted_at`, `posted_by`, `payload_hash`: populated only on successful posting.

### Audit event

Append-only event with business, actor, event type, target ID, timestamp, reason, correlation/idempotency key and payload hash. Avoid duplicating full customer PII in the audit stream.

## 3. Phase A report definitions

- **General Ledger:** opening balance + posted movements + closing balance for each account.
- **Day Book:** posted entries by date, with drill-down to journal lines.
- **Trial Balance:** debit and credit closing balances by account; aggregate debit must equal aggregate credit.
- **Profit & Loss:** income less expenses for a specified period; no draft or unposted values.
- **Balance Sheet:** assets = liabilities + equity + current-period retained result, using a documented period-close policy.
- **Receivables / Payables:** control-account balances and linked party allocations only when bill-wise sub-ledger functionality has passed its own tests. Until then, show only control-account ledger totals and do not imply invoice-level ageing.
- **Cash Flow:** defer until classification and reconciliation policy is explicitly specified and tested; do not label a simple cash ledger as a full cash-flow statement.

## 4. Deterministic test dataset

All values below are synthetic INR amounts. Minor units are paise. Use a fresh test business and these accounts:

| Code | Account | Type | Normal balance |
|---|---|---|---|
| 1000 | Cash | ASSET | DEBIT |
| 1100 | Accounts Receivable | ASSET | DEBIT |
| 2000 | Accounts Payable | LIABILITY | CREDIT |
| 3000 | Owner Capital | EQUITY | CREDIT |
| 4000 | Sales Revenue | INCOME | CREDIT |
| 5000 | Operating Expense | EXPENSE | DEBIT |

Post these entries in order:

### JE-001 — Owner capital introduced

- Debit Cash: 1,000,000 paise (₹10,000.00)
- Credit Owner Capital: 1,000,000 paise (₹10,000.00)

### JE-002 — Cash sale

- Debit Cash: 100,000 paise (₹1,000.00)
- Credit Sales Revenue: 100,000 paise (₹1,000.00)

### JE-003 — Credit sale

- Debit Accounts Receivable: 250,000 paise (₹2,500.00)
- Credit Sales Revenue: 250,000 paise (₹2,500.00)

### JE-004 — Expense purchased on credit

- Debit Operating Expense: 75,000 paise (₹750.00)
- Credit Accounts Payable: 75,000 paise (₹750.00)

### JE-005 — Customer receipt against receivable

- Debit Cash: 100,000 paise (₹1,000.00)
- Credit Accounts Receivable: 100,000 paise (₹1,000.00)

### JE-006 — Supplier payment

- Debit Accounts Payable: 30,000 paise (₹300.00)
- Credit Cash: 30,000 paise (₹300.00)

## 5. Expected results after JE-006

| Account | Expected closing balance | Side |
|---|---:|---|
| Cash | ₹11,700.00 | Debit |
| Accounts Receivable | ₹1,500.00 | Debit |
| Accounts Payable | ₹450.00 | Credit |
| Owner Capital | ₹10,000.00 | Credit |
| Sales Revenue | ₹3,500.00 | Credit |
| Operating Expense | ₹750.00 | Debit |

- Trial Balance total debits: ₹13,950.00.
- Trial Balance total credits: ₹13,950.00.
- Profit & Loss revenue: ₹3,500.00.
- Profit & Loss expense: ₹750.00.
- Net result for the test period: profit ₹2,750.00.
- Balance Sheet: assets ₹13,200.00 = liabilities ₹450.00 + owner capital ₹10,000.00 + current-period result ₹2,750.00.
- Draft entries, failed postings and duplicate idempotent retries must not change these totals.

## 6. Required negative / resilience tests

| Test | Input / operation | Expected outcome |
|---|---|---|
| A01 | Journal with one line | Reject; no posting |
| A02 | Debit total differs by 1 paise | Reject; no posting |
| A03 | Line has both debit and credit positive | Reject; no posting |
| A04 | Negative amount | Reject; no posting |
| A05 | Fractional paise / floating monetary input | Reject at boundary or convert only through an explicit, tested decimal parser |
| A06 | NaN / Infinity / malformed amount | Reject |
| A07 | Unknown or inactive account | Reject |
| A08 | Entry date in closed period | Reject |
| A09 | Draft included in report query | Exclude |
| A10 | Same idempotency key + same payload | Return same original posting; no duplicate |
| A11 | Same idempotency key + changed payload | Conflict; no second posting |
| A12 | Failure between journal header and line persistence | Transaction rollback; no partial journal |
| A13 | Attempt to edit posted journal | Reject; require reversal/adjustment |
| A14 | Reversal | Original remains visible; equal/opposite linked entry is posted; reports reconcile |
| A15 | Cross-business account reference | Reject; tenant isolation preserved |
| A16 | Report for empty period | Zero balances with clear period/currency labels, not fabricated activity |
| A17 | Large valid amount near configured limit | Exact result; no overflow or rounding drift |
| A18 | Concurrent duplicate posting | Exactly one posting; all retries resolve to same result |
| A19 | Backup then restore | Same journal count, account balances, trial balance and report totals |
| A20 | Unauthorized actor posts or exports | Deny; audit denied action without leaking financial data |

## 7. Rounding and input policy

- Store posted amounts as integer minor units.
- Parse user-entered decimal strings using a decimal-safe parser.
- Define one documented rounding policy before adding tax, discounts, foreign currency or fractional quantity calculations.
- Never silently round a journal line during posting.
- Any conversion from a higher precision source must record the source precision and applied rule.
- Currency is fixed per business for Phase A; multi-currency is deferred.

## 8. Definition of done for the first engine milestone

The milestone is not complete until:

1. The pure domain functions reject invalid entries and calculate balances from posted entries only.
2. All deterministic vectors above reproduce exact expected balances.
3. All negative tests A01–A20 pass in automated tests.
4. Database integration tests prove atomic posting, unique idempotency and tenant isolation.
5. Migration tests pass on an empty database and on the prior supported schema.
6. Browser/API tests prove draft/post/reversal/report workflows.
7. A qualified accounting reviewer signs off on the test cases and sample reports.
8. Test evidence records exact commit, runtime versions, command, exit code and report artifact.

A passing pure-function test is not database persistence proof. A passing database test is not production deployment proof. A deployed build is not customer acceptance or commercial readiness.

## 9. Current evidence boundary

At this review snapshot:
- The inspected `main` branch had no dedicated accounting-engine source module.
- A pure-domain implementation now exists on review branch `review/sri-vyaparos-foundation-2026-12-31` at `server/src/accounting/ledger.js`.
- The canonical candidate implements journal validation/post-result construction, reversals, Trial Balance, Profit & Loss and Balance Sheet calculations using synthetic in-memory inputs.
- `server/test/accounting-ledger.test.js` covers the six-entry deterministic vector, balancing, invalid amounts, account ownership, idempotency, posted-only reporting, reversals, period carry-forward, loss handling and selected overflow/scope checks.
- Latest recorded Node CI run [52994410417](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/52994410417) passed 78 tests for its tested code revision. This is unit/syntax CI evidence only; it is not database, API, browser, production or commercial acceptance.
- A separate legacy in-memory class remains at `server/src/vyaparos-ledger.js`, with its own legacy test. A 19-file scan of `server/src` and `server/test` found each implementation referenced only by its own test file; neither was found wired into the HTTP API. See `SRI-VYAPAROS-LEDGER-REFERENCE-AUDIT-2026-12-31.md`.
- `server/package.json` contains a generic Express/PostgreSQL API foundation; this does not establish ledger persistence or database atomicity.
- The inspected primary Neon branch had no application tables. A separate validation branch had 27 tables and 2 views, but no migration-history table was identified; exact applied migration IDs/order remain NOT VERIFIED.
- The existing `server/sql/schema.sql` baseline has unresolved structural and duplicate-definition concerns. It must not be applied to production.
- SRI-WEB-002 remains a browser-local invoice/quotation prototype, not a general ledger.
- No accounting migration, production database write, customer data import, production deployment or customer integration has been made.

**Next implementation boundary:** reconcile and validate the legacy schema/migration history, then design accounting persistence and transaction tests separately. Do not add accounting tables or alter existing API schema until the baseline and business-tenant model are accepted and disposable-PostgreSQL tests pass.

A passing pure-function test is not database persistence proof. A passing database test is not production deployment proof. A deployed build is not customer acceptance or commercial readiness.
