# SRI Finance Product Workbook QA — 2026-12-17

## Scope and method
Read-only inspection of three current Library customer/QA workbooks. Original files were not modified. Temporary test copies were populated with synthetic data and recalculated with LibreOffice; results below are functional smoke tests, not independent accounting certification, security audit, or compatibility testing across Excel/Google Sheets/mobile.

## Exact artifacts inspected
- FIN-006: `SRI_FIN_006_Customer_Clean_QA_v5.xlsx` (253,839 bytes; Library file ID `file_0000000014f88211a64748f530ac1517`).
- FIN-007: `SRI_FIN_007_Customer_Clean_QA_v4.xlsx` (165,375 bytes; Library file ID `file_0000000034c08211b3cef391f8607ffb`).
- FIN-001: `SRI_FIN_001_QA_COPY_controls-v2.xlsx` (100,926 bytes; Library file ID `file_00000000dec481faa189c648417a726d`).

## Structural inspection
| Product | Sheets | Formula cells | Data-validation rules | Hidden sheets | External links |
|---|---:|---:|---:|---:|---:|
| FIN-006 | 7 | 11,271 | 21 | 0 | 0 |
| FIN-007 | 8 | 7,040 | 22 | 0 | 0 |
| FIN-001 | 8 | 3,327 | 10 | 0 | 0 |

All three files request full recalculation on open. Formula cells contain no stored Excel error literals in the inspected source copies. Empty input templates naturally have many blank cached formula results; that is not proof of successful recalculation.

## Synthetic positive-path smoke tests
- FIN-006: customer C001, invoice ₹10,000, allocated receipt ₹4,000. Recalculated customer lookup, due date, applied amount ₹4,000, balance ₹6,000, receipt match and receipt data checks; dashboard showed one invoice, ₹10,000 billed, ₹4,000 received, ₹6,000 balance.
- FIN-007: project budget ₹20,000, direct cost ₹2,000, 10 hours × ₹100 cost rate, invoice ₹10,000 and receipt ₹4,000. Recalculated total cost ₹3,000, outstanding ₹6,000, gross profit ₹7,000, margin 70%, and invoice status Part Paid.
- FIN-001: sale ₹10,000 + 18% GST, ₹4,000 received; expense ₹2,000 + 18% GST, ₹1,000 paid; sample double-entry journal ₹1,000 each side. Recalculated invoice total ₹11,800, balance ₹7,800, expense total ₹2,360, expense balance ₹1,360, and journal status BALANCED.

## Negative-path smoke tests and findings
- FIN-006: deliberately mismatched customer receipt of ₹12,000 against a ₹10,000 invoice. Receipt row correctly showed CUSTOMER MISMATCH / CHECK INVOICE MATCH; invoice balance became -₹2,000 and collection status OVERPAID - REVIEW. **Defect:** invoice-level Data Check remained OK despite the overpayment and linked receipt mismatch. This weakens the advertised single-point data-quality review and must be fixed and retested before sale approval.
- FIN-007: ₹12,000 receipts against a ₹10,000 invoice correctly produced negative balance -₹2,000 and status OVERPAID - REVIEW.
- FIN-001: ₹13,000 received against ₹11,800 invoice total correctly produced OVERPAID - REVIEW; deliberately unbalanced journal correctly showed UNBALANCED for both journal lines.

## Commercial readiness decision
- FIN-006: **NOT RELEASE-READY** — one reproducible invoice-level data-check defect. Receipt-level flags exist, but they do not cure the invoice summary control gap.
- FIN-007: **PROMISING QA CANDIDATE; NOT RELEASE-APPROVED** — basic project-cost, time, invoice and receipt path plus overpayment status passed smoke tests. Further edge cases, project/invoice ID integrity, budget and margin semantics, app compatibility, accessibility and customer usability remain unverified.
- FIN-001: **PROMISING QA CANDIDATE; NOT RELEASE-APPROVED** — basic GST arithmetic, receipt/balance, expense, and journal-balance smoke tests passed. Tax logic, reconciliation, duplicate and invalid-input edge cases, GST applicability, and compatibility require qualified review and broader tests. It is explicitly a bookkeeping aid, not a tax/accounting certification tool.

## Next actions (read-only until owner approval for product edits)
1. Prioritize FIN-007 for the next deeper test pass; it has the cleanest tested management workflow in this sample.
2. Build a repeatable synthetic test matrix for blank/duplicate/unknown IDs, negative and zero values, future dates, partial/multiple receipts, overpayments, refunds/credit notes, 500-row boundary, and cross-sheet orphan records.
3. For FIN-006, prepare a proposed formula/control correction so invoice Data Check flags overpayment and linked receipt exceptions; do not alter the customer original without approval.
4. Do not mark any of these products published, sold, delivered, or fully verified. No customer outreach, dispatch, payment, merge, or deployment occurred in this review.

## Evidence limitation
These are three selected workbook files, not an audit of the full 5,000-item catalogue. LibreOffice synthetic tests do not establish Microsoft Excel, Google Sheets, mobile, tax, legal, privacy, or real-customer acceptance. No personal or real customer financial data was used.
