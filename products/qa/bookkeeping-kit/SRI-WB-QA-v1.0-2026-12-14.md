# Bookkeeping Kit — bounded QA supplement (2026-12-14)

**Checklist:** `SRI-WB-QA-v1.0`  
**Scoring:** 10 equally weighted checks; PASS = 1, PARTIAL = 0.5, NOT TESTED = 0. This is a bounded technical inspection score, not customer validation, statutory assurance, or overall sale-readiness.  
**Source:** Library original `Shirmani_Small_Business_Bookkeeping_Kit.xlsx`, 47,158 bytes, SHA-256 `776d9cf07e93b43296771e7542c4976ce7a558a4180b4658693a2fa5325ebff1`. Original left unchanged.  
**Pack:** `Shirmani_Small_Business_Bookkeeping_Kit_Pack.zip`, 32,920 bytes; archive contains the workbook and a 437-byte README only. No preview/sample PDF was present in that ZIP.

## Checklist and result

| # | Fixed check | Result | Evidence |
|---:|---|---|---|
| 1 | Workbook structure and instructions | PASS | 8 visible sheets: Dashboard, START HERE, Sales Register, Expense Register, Cash & Bank, Ledger, P&L Summary, GST Prep |
| 2 | Formula structure and internal references | PASS | 1,715 formulas; no external workbook links; no defined names |
| 3 | Recalculation and read-back | PASS | LibreOffice headless recalculated disposable copy; formula outputs read back and matched expected arithmetic |
| 4 | Blank-row behavior | PASS | Blank input rows leave calculated cells blank after recalculation |
| 5 | Bounded capacity | PASS | Formula ranges extend through row 204 in Sales, Expenses and Cash & Bank; row 204 test contributed to summary; row 205 has no copied formula |
| 6 | Input validation coverage | PARTIAL | GST rates constrained to decimal 0–1 in Sales F5:F204 and Expenses G5:G204; GST Prep status dropdown in C5:C100. No equivalent validation found for monetary inputs or identifiers |
| 7 | Formula error scan in disposable tests | PASS | No formula-error cells after LibreOffice recalculation in the two test copies |
| 8 | Static link/name/privacy scan | PASS | No external links or defined names found; no private test data was written into source |
| 9 | Print/export layout | PARTIAL | No explicit print areas found; print-page rendering and accessibility review not completed |
| 10 | Microsoft Excel 2019/365 compatibility | NOT TESTED | Only static inspection and LibreOffice Calc recalculation were performed; no Excel compatibility claim |

**Score:** 7 PASS + 2 PARTIAL + 1 NOT TESTED = **8/10 (80%)** under this fixed checklist. This is not a claim that the workbook is 80% complete or 80% customer-ready.

## Disposable test evidence

All inputs were added only to separate copies under `/mnt/data/qa_bookkeeping/`; neither the Library original nor the original ZIP was modified.

**Scenario A — valid transaction and cross-sheet reconciliation**

- Sales: taxable ₹1,000 at 18%; GST ₹180; invoice total ₹1,180; receipt ₹500; balance ₹680; status OPEN for the test due date.
- Expense: taxable ₹200 at 18%; GST ₹36; total ₹236.
- Cash & Bank: ₹500 in less ₹236 out = ₹264 running balance.
- Ledger: debit ₹100 and credit ₹100 = net ₹0.
- P&L read-back: sales ₹1,000; sales GST ₹180; expenses ₹200; expense GST ₹36; operating result ₹800; receivables ₹680; cash movement ₹264.
- Dashboard values matched P&L summary values.

**Scenario B — last supported input row**

- Sales Register row 204: taxable ₹250 at 5%; GST ₹12.50; total/balance ₹262.50.
- P&L sales and Dashboard sales both returned ₹250.
- Row 205 had no copied formula; this is outside the bounded 200-entry range.

## Limitations and unresolved checks

- Original workbook had formula cells but no cached formula results when opened with `openpyxl(data_only=True)`; the disposable LibreOffice recalculation generated usable read-back values. This is not evidence of Microsoft Excel recalculation.
- No duplicate invoice-ID or journal-ID detection was found in the inspected formulas/validations. Journal-ID typographical errors cannot be reliably detected automatically.
- Negative/invalid monetary values are not blocked by a corresponding validation rule in the inspected input ranges; assess the user's intended treatment before adding controls.
- No Chart of Accounts master was found in this workbook; none is assumed.
- No explicit print area was set. Visual print/PDF rendering, keyboard-only use, screen-reader behavior, and accessibility review remain untested.
- No real customer data was used; no live bank statement or accounting ledger was imported.
- This remains an administrative bookkeeping template only: not statutory accounting, CA certification, audit opinion, or GST filing software.
- The Library inventory/search did not surface the prior v1.4/v1.5/v1.6 QA copies or a StockFlow XLSX. The SRI GitHub main tree contained no `.xlsx` files. Those versions and StockFlow workbook remain **NOT INSPECTED / ACCESS NOT FOUND**, not complete.
- No correction was made because this pass did not establish a defect that should be changed without first resolving intended accounting behavior. No QA copy was committed or published.

## Next bounded step

If this workbook remains a candidate product, create a separate buyer pack only after the owner confirms its intended audience and the actual sales platform's fees/eligibility are verified. Do not publish, set a final price, or claim Excel compatibility from this LibreOffice-only test.
