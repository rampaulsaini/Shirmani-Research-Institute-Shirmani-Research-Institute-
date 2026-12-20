# FIN-006 v10 — Workbook Structure and Formula-Coverage Audit

Date: 2026-12-20
Status: Private QA evidence only. NOT READY FOR SALE; not approved for production or customer delivery.

## Artifact inspected

- Library artifact: `FIN006_QA_v10-followup-completeness-gate.xlsx`
- Size: 346,863 bytes
- SHA-256: `142208688458a4f4f66ac6ee35938b643b68ef529b6384f57974ccf36905ead4`
- Seven sheets: Start Here, Dashboard, Customer Master, Invoice Register, Receipt Allocation, Follow-up Log, Lists.
- The original Library file was inspected read-only; no workbook cells were changed.

## Structural checks

- All seven sheets are visible.
- No hidden rows or columns were detected.
- No VBA project and no external workbook links were detected.
- Five defined names exist: ContactMethods, CustomerIDs, FollowUpOutcomes, InvoiceRecordIDs, PaymentMethods.
- Data validations exist on Customer Master, Invoice Register, Receipt Allocation and Follow-up Log.
- Formula calculation mode is automatic; full calculation on load and force full calculation are enabled.
- Dashboard contains one chart.
- Freeze panes and filters are present on the main entry sheets.

## Formula coverage

All formula cells in the following calculated columns are present for every stated data row, with one consistent row-relative formula pattern per column:

- Customer Master: 250 customer ID checks.
- Invoice Register: 500 rows × 10 formula columns = 5,000 formula cells.
- Receipt Allocation: 1,000 rows × 4 formula columns = 4,000 formula cells.
- Follow-up Log: 500 rows × 4 formula columns = 2,000 formula cells.
- Dashboard: 21 formula cells.
- Total: 11,271 formula cells.

No missing formula cells were found within those calculated-column ranges.

## Findings that block a clean customer release

1. **Stale version metadata:** The Start Here sheet still identifies the workbook as `SRI-FIN-006 | Version 1.0 | 10 November 2026`, although this is the v10 QA candidate with later formula-control changes. A customer could reasonably mistake its age/version and fail to identify which QA corrections are included.
2. **Stale internal QA label:** The Start Here sheet contains a heading `QA v5 control update`, followed by a separate `QA candidate v10` note. The old v5 label is historical and should be clearly marked as history or replaced with a concise current version/change record before release.
3. **Filters exclude helper-check columns:** Customer Master filter is A4:H254 while its check column I is outside the filter; Receipt Allocation filter is A4:J1004 while checks K:M are outside; Follow-up Log filter is A4:L504 while check M is outside. This does not break formulas, but makes it less convenient to filter directly by every validation/check status. Decide whether helper columns should be included in the filter range or remain outside by design.
4. **Data-validation caveat:** Some date and numeric validations define lower bounds, while the formulas perform additional upper-bound/type checks. Paste/import operations can bypass spreadsheet validation. The Start Here sheet already warns that pasted/imported data requires review; keep that warning prominent and test actual Excel behavior.
5. **No Excel runtime test:** This static audit used openpyxl to inspect workbook XML/structure. It does not establish Microsoft Excel 2019/Microsoft 365 calculation, chart, dropdown, formatting, print or user-interaction compatibility.
6. **No independent reviewer or rights clearance:** These remain separate release gates.

## Decision

Structural/formula coverage: PASS for the inspected static ranges.
Release metadata consistency: FAIL — version/date and QA-history labels are stale.
Customer release: **NOT READY FOR SALE**.

Recommended next QA-only change: prepare a version-labelled v10.1 release-candidate copy with a dated change log, explicitly preserving the source workbook and hash, then run the complete synthetic regression suite and Excel runtime test if an authorized Excel environment becomes available. Do not overwrite the Library original, merge into production, publish, list, contact buyers, set prices or configure payment.
