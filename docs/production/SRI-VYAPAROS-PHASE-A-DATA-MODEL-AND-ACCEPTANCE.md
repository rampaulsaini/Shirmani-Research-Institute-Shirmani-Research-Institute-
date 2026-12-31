# SRI VyaparOS — Phase A Data Model & Acceptance Contract

**Parent specification:** `docs/production/SRI-VYAPAROS-PRODUCT-AND-ARCHITECTURE-SPEC.md`  
**Date:** 2026-12-31  
**Status:** REVIEW DESIGN ONLY — no database schema has been applied and no application code has been written.

## 1. Phase A boundary

Phase A is a single-business, single-currency accounting core using synthetic data only. It is not yet a multi-tenant SaaS, GST filing system, payroll system, bank-payment system or production bookkeeping service.

Do not import real customer books until the accounting rules, privacy model, backup/restore and independent review gates pass.

## 2. Proposed logical records

These are logical entities, not approved SQL migrations.

| Entity | Purpose | Required controls |
|---|---|---|
| business_profile | Business identity, base currency, financial year, locale | One active profile in Phase A; currency and financial-year rules locked once posted entries exist |
| account | Chart of accounts | Unique code per business; account type; active/inactive; prevent posting to prohibited parent/control accounts |
| party | Customer, supplier or both | Stable internal ID; optional contact fields; no inferred customer records |
| item | Goods/services master | SKU/code uniqueness; unit; goods/service classification; active flag |
| voucher | Document header | Type, date, number, status DRAFT/POSTED/REVERSED, narration, created/posted metadata |
| voucher_line | Debit/credit lines | Positive amount, account, optional party/item references; balanced voucher total |
| posting_batch | Atomic posting boundary | Idempotency key; all-or-nothing posting; source voucher reference |
| bill_open_item | Bill-wise receivable/payable | Original amount, outstanding amount, due date, party and voucher link |
| settlement_allocation | Receipt/payment applied to bill | Cannot over-allocate; immutable after posting except by reversal |
| inventory_movement | Stock quantity movement | Item, date, source voucher, signed quantity, unit cost and valuation layer |
| audit_event | Append-only change history | Actor, timestamp, action, entity ID, reason, request/correlation ID; no secret or full payment credentials |
| export_job | Customer-requested data export | Scope, format, start/end, status and integrity checksum |
| backup_manifest | Backup verification | Schema version, creation time, row counts, checksum and restore-test reference |

## 3. Voucher types and accounting treatment

The posting engine must map each voucher type to explicit, reviewable debit/credit rules. The examples below are conceptual only; account mapping is configured and reviewed for each business.

- Sales: debit customer/cash/bank receivable; credit sales income. Tax lines are excluded from Phase A until reviewed tax rules are approved.
- Purchase: debit purchase/expense/stock as configured; credit supplier/cash/bank payable.
- Receipt: debit cash/bank; credit customer receivable or other explicitly selected account.
- Payment: debit supplier/expense/other explicitly selected account; credit cash/bank.
- Contra: transfer between cash/bank accounts with equal debit and credit.
- Journal: balanced adjustment with mandatory narration and restricted permission.
- Opening balance: controlled setup-only voucher with a reconciliation report.

A quotation or unposted invoice is not an accounting transaction. Only a validated, explicitly posted voucher affects the ledger.

## 4. Non-negotiable posting contract

1. A voucher is DRAFT until all required fields and lines validate.
2. Posting occurs in one database transaction.
3. Total debit equals total credit exactly at the supported currency precision.
4. Every line references an active, postable account.
5. A posting request has a unique idempotency key. Retrying the same request returns the original posting result and does not create another posting.
6. If any line, constraint or audit write fails, the entire posting rolls back.
7. Posted vouchers are immutable. Corrections require a linked reversal and a new replacement voucher.
8. Reports read posted entries only and include a clear date range and generation timestamp.
9. A report can drill down to voucher and line IDs.
10. All dates are interpreted in the configured business timezone; stored timestamps use a consistent UTC representation.
11. No negative amount is accepted as a shortcut for reversing a debit/credit line.
12. No AI-generated entry can post without an authorized human review and confirmation.

## 5. Core report definitions

- Day Book: posted vouchers by business date, with totals and drill-down.
- General Ledger: opening balance + posted movements + closing balance per account.
- Trial Balance: debit and credit closing balances; aggregate debit must equal aggregate credit.
- Profit & Loss: income and expense accounts for a stated period, using configured account classifications.
- Balance Sheet: asset, liability and equity balances at a stated date; period result must reconcile with equity treatment.
- Receivables / Payables: open bill amounts less posted allocations; must reconcile to the relevant control accounts.
- Cash / Bank Book: posted cash and bank movements only; never imply bank confirmation.

Each report must disclose excluded drafts, unposted documents and unreconciled imports.

## 6. Deterministic synthetic test fixture

Use one synthetic business and the following test-only accounts:

- 1000 Cash (asset)
- 1100 Bank (asset)
- 1200 Customer Receivable (asset/control)
- 2000 Supplier Payable (liability/control)
- 3000 Owner Capital (equity)
- 4000 Sales Income (income)
- 5000 Operating Expense (expense)

Test transactions (no tax):

1. Opening capital: Dr Cash ₹10,000 / Cr Owner Capital ₹10,000.
2. Cash sale: Dr Cash ₹2,000 / Cr Sales Income ₹2,000.
3. Credit sale: Dr Customer Receivable ₹3,000 / Cr Sales Income ₹3,000.
4. Customer receipt: Dr Bank ₹1,000 / Cr Customer Receivable ₹1,000.
5. Cash expense: Dr Operating Expense ₹500 / Cr Cash ₹500.
6. Supplier payable: Dr Operating Expense ₹700 / Cr Supplier Payable ₹700.
7. Supplier payment: Dr Supplier Payable ₹300 / Cr Bank ₹300.

Expected balances after all seven postings:

| Account | Debit balance | Credit balance |
|---|---:|---:|
| Cash | ₹11,500 | ₹0 |
| Bank | ₹700 | ₹0 |
| Customer Receivable | ₹2,000 | ₹0 |
| Supplier Payable | ₹0 | ₹400 |
| Owner Capital | ₹0 | ₹10,000 |
| Sales Income | ₹0 | ₹5,000 |
| Operating Expense | ₹1,200 | ₹0 |
| **Total** | **₹15,400** | **₹15,400** |

Expected net profit for this simplified fixture: ₹3,800 (income ₹5,000 less expenses ₹1,200). Expected receivables ₹2,000 and payables ₹400.

These expected values must be independently recalculated in tests, not copied from application output.

## 7. Required negative and resilience tests

- One-paisa imbalance: reject.
- Zero, negative, NaN, Infinity and malformed amount: reject.
- Inactive or non-postable account: reject.
- Missing party where voucher rules require one: reject.
- Same idempotency key submitted twice: exactly one posting.
- Simulated failure after writing the first line: rollback all lines and voucher state.
- Attempt to edit a posted voucher: reject; reversal workflow required.
- Attempt to over-allocate a receipt/payment: reject.
- Draft voucher: no ledger/report effect.
- Invalid date outside permitted financial year: reject or require controlled adjustment workflow.
- User without posting permission: reject.
- Tampered tenant/business identifier: reject (mandatory before any multi-business release).
- Export/restore: same record counts, debit/credit totals and report totals after restore.
- Concurrent posting: no duplicate numbering, lost updates or partial balances.

## 8. Acceptance evidence to retain

For each test case retain:
- test ID and requirement ID,
- fixture input,
- expected output,
- actual output,
- pass/fail,
- application commit and test-run identifier,
- database migration/schema version,
- environment and timestamp,
- reviewer and unresolved defect reference.

A test is PASS only when actual output is captured and matches expected output. A written plan, static code inspection or CI badge alone is not a passing runtime test.

## 9. Open decisions — must be settled before implementation

- Supported currency precision and rounding policy.
- Financial-year start, timezone and backdated-entry policy.
- Voucher numbering and duplicate handling.
- Chart-of-accounts defaults and account classification.
- Cash/accrual basis and report conventions.
- Inventory costing method for Phase B.
- Data retention, export, backup encryption and recovery objectives.
- Single-user vs multi-user access model.
- Whether Phase A is offline-first or server-backed; do not promise both without architecture tests.

**Current status:** logical model and test contract drafted only. No SQL schema, migration, database write, executable accounting engine, browser test, customer record or commercial release exists.
