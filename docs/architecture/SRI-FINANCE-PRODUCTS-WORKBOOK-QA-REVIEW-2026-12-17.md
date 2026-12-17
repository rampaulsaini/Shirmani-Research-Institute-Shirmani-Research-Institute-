# SRI Finance Products — Workbook Formula & Control QA Review
**Date:** 17 December 2026  
**Branch:** `public/sri-work-history-register`  
**Scope:** Read-only inspection and isolated test copies of three Library workbooks. Original Library files were not edited.

## Executive result

**Release decision: none of the three is independently cleared for sale or live financial use by this review.** FIN-006 and FIN-001 passed the limited scenarios below. FIN-007 has a confirmed date-control defect that rejects ordinary future project and invoice due dates; it must be corrected and retested before release.

## Source files inspected

| Product | Exact workbook | Bytes | SHA-256 |
|---|---|---:|---|
| FIN-006 Invoice-to-Cash / Receivables Tracker | `SRI_FIN_006_Customer_Clean_QA_v5.xlsx` | 253,839 | `b0a99b8969e652aa8c580b138da4c719192c6b90e1641b8ca3d12f7030351ad0` |
| FIN-007 Project Margin & Job Cost Tracker | `SRI_FIN_007_Customer_Clean_QA_v6.xlsx` | 311,504 | `122d8017811dc4f8d66d8f039de480ea1f133f0271b54dd6859ca27c6acf2c46` |
| FIN-001 Small Business Bookkeeping Kit | `SRI_FIN_001_QA_COPY_controls-v6.xlsx` | 118,520 | `b23c1d93b52a95b6bcd2fc2944180037d3cc8b9c0aa29a4f4ca47b9de661f24c` |

## Structural inspection

| Product | Visible sheets | Formula cells | Data validations | External links |
|---|---:|---:|---:|---:|
| FIN-006 | 7 | 11,271 | 21 | 0 |
| FIN-007 | 8 | 9,546 | 27 | 0 |
| FIN-001 | 8 | 3,529 | 15 | 0 |

All inspected sheets were visible. The workbooks contain formula-driven summaries and input checks. Structural inspection is not proof of correct accounting, compatibility in every spreadsheet application, or independent professional certification.

## Test method

- Created separate temporary copies; original Library files were not changed.
- Entered synthetic test records only; no customer or private financial data was used.
- Recalculated the copies using LibreOffice headless and read the resulting formula values.
- Tested a normal transaction path and selected invalid-input controls. This is a focused smoke test, not full regression, security, accessibility, mobile, or Excel-version certification.

## Results

### FIN-006 — limited scenarios passed

Synthetic scenario: invoice ₹10,000, receipt ₹4,000, customer credit days 30.

- Auto customer name populated.
- Due date calculated as 31 Dec 2026.
- Applied receipts ₹4,000; balance due ₹6,000.
- Collection status `OPEN`; ageing bucket `Current`.
- Invoice, receipt, and receipt-to-invoice checks returned `OK`.
- Negative test: receipt Customer ID deliberately differed from invoice Customer ID; workbook returned `CUSTOMER MISMATCH` and `CHECK INVOICE MATCH`.

**Disposition:** strongest candidate of these three for the next deeper product validation, but not yet release-approved. Remaining checks include more edge cases (split receipts, duplicate/unknown IDs, overpayment, date boundaries, ageing buckets, formula fill-down, and Excel/Sheets compatibility), usability, privacy, and customer handoff.

### FIN-007 — calculations work in the tested path; release blocker found

Synthetic scenario: project budget ₹20,000; direct cost ₹2,000; 10 labour hours × ₹100 cost rate; invoice ₹10,000; receipt ₹4,000.

- Direct costs ₹2,000; labour cost ₹1,000; total cost ₹3,000.
- Invoiced ₹10,000; received ₹4,000; outstanding ₹6,000.
- Gross profit ₹7,000; margin 70%; budget variance ₹17,000.
- Cost, receipt, and time-entry row checks returned `OK`.

**Confirmed defect:** ordinary future due dates are rejected. The Project due-date check flags a date later than TODAY() as `INVALID DUE DATE`; the Invoice due-date check does the same. Their date validation rules also cap the due date at TODAY(). Future due dates are a normal and necessary case for project planning and invoice terms. This is a product logic defect, not a test-data issue.

**Disposition:** **BLOCKED from sale/release** until the project and invoice due-date rules permit valid future dates, then the workbook is recalculated and regression-tested. Do not use this copy for live project or receivables decisions in the meantime.

### FIN-001 — limited scenarios passed

Synthetic scenario: sale taxable value ₹10,000 at 18% GST, receipt ₹4,000; expense taxable value ₹2,000 at 18% GST, paid ₹1,000; balanced two-line ledger journal.

- Sales GST ₹1,800; invoice total ₹11,800; balance due ₹7,800.
- Expense GST ₹360; expense total ₹2,360; balance due ₹1,360.
- Cash & Bank net movement ₹4,000.
- The two-line journal returned `BALANCED` for each line.
- Negative test: GST rate pasted as 1.8 (180%) returned `INVALID GST RATE`, showing the formula check catches this invalid pasted value even when input validation may be bypassed.

**Disposition:** limited smoke tests passed, but still not release-approved. It needs broader tests for journal balancing by Journal ID, duplicate bills/invoices, overpayments, cash reconciliation, blank/partial entries, GST edge cases, and independent accounting review. GST Prep is explicitly only a document checklist; the workbook does not file returns or calculate tax liability.

## Priority order

1. **FIN-006:** proceed to the next deeper QA round first; current limited smoke tests passed.
2. **FIN-001:** next, after FIN-006; retain clear bookkeeping-only / no tax-filing claims.
3. **FIN-007:** do not market or dispatch until the future-due-date defect is corrected and retested.

## Commercial and buyer status

This review does not establish sales, payments, customer delivery, customer acceptance, or independent accounting certification. No external buyer research or outreach was performed in this QA pass. Buyer research should begin only after a specific workbook passes product, compatibility, documentation, rights, privacy, and delivery checks. The target remains people and organizations already using comparable tools—not newly educated category buyers.

## Change and safety record

- Original Library workbooks unchanged.
- No workbook uploaded over an existing file or replaced.
- No repository source product modified.
- No customer contact, sale, payment, dispatch, publication, merge, or deployment.
- No personal or customer financial records used.
- No claim of full 5,000-catalogue readiness is made.

**Next technical action:** correct the FIN-007 future due-date validation and formula logic in a separate QA copy only, then rerun the same tests plus due-date boundary and regression cases. Do not replace the current customer copy or publish the correction without explicit owner approval.
