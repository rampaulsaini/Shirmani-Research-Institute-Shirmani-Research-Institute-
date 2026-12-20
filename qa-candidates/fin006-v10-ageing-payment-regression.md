# FIN-006 v10 — Ageing and Payment-Mix Regression Report

Date: 2026-12-20
Branch: `qa/fin006-v10-ageing-payment-regression`
Status: Isolated QA evidence only; NOT READY FOR SALE; NOT APPROVED FOR PRODUCTION.

## Source workbook

Library source: `FIN006_QA_v10-followup-completeness-gate.xlsx`
SHA-256: `142208688458a4f4f66ac6ee35938b643b68ef529b6384f57974ccf36905ead4`
Seven sheets: Start Here, Dashboard, Customer Master, Invoice Register, Receipt Allocation, Follow-up Log, Lists.

## Regression method

A disposable copy was populated with seven synthetic invoices for one synthetic customer. Due dates were chosen to exercise the five ageing buckets using the test date 2026-12-20. Synthetic receipts exercised partial payment, full payment and overpayment. The copy was recalculated using LibreOffice headless; the original Library source remained unchanged.

The regression is not an Excel runtime test and does not represent actual customer, bank or accounting records.

## Results

| Scenario | Expected | Observed |
|---|---:|---:|
| Current outstanding | 60 | 60 |
| 1–30 days outstanding | 100 | 100 |
| 31–60 days outstanding | 75 | 75 |
| 61–90 days outstanding | 100 | 100 |
| 90+ days outstanding | 100 | 100 |
| Fully paid invoice balance | 0 | 0 |
| 120 receipt applied to 100 invoice | 20 overpayment review | 20 overpayment review |

Dashboard:
- Valid invoices: 7
- Total invoiced: 700
- Receipts allocated: 285
- Net outstanding balance: 415
- Positive receivables, excluding overpayment: 435
- Overpayments separately: 20
- Reconciliation check: 0
- Invoice data / duplicate flags: 0
- Customer duplicate IDs: 0
- Receipt duplicate / invalid amount flags: 0
- Follow-up duplicate Log IDs: 0
- Receipt data quality flags: 0
- Formula error cells in recalculated output: 0

All seven invoice rows returned Record ID Check = OK, Duplicate Invoice Check = OK and Data Check = OK. All four receipt rows returned Invoice Match Check = OK, Receipt ID Check = OK, Amount Check = OK and Receipt Data Check = OK.

## Reproducible artifact evidence

Disposable input file: `FIN006_v10_ageing_mix_regression_disposable.xlsx`
Input SHA-256: `85e0e903dddd9e0136f07072bf57dcda8afd39e3f4bf76672c425d674bfabee5`

LibreOffice-recalculated disposable output:
`FIN006_v10_ageing_mix_regression_disposable.xlsx`
Output SHA-256: `928a2e95ab957a009a964e59f8fb19d640d274905a8fb8c5f0750ca2af06586f`

The disposable files are QA artifacts, not customer deliverables and not a production release.

## Remaining release gates

1. Independent human review of formulas, assumptions, instructions and customer usability.
2. Actual Microsoft Excel open/recalculate/save/reopen test, including validation lists, formula results and layout.
3. Rights/provenance confirmation for all workbook components, templates and included material.
4. Customer-clean sample pack and explicit limitations/support policy.
5. Owner-approved price, order, payment-proof, delivery and acceptance process.
6. Owner approval before publication, listing, customer contact or any payment/payout configuration.

Do not describe this as statutory accounting, GST compliance, tax advice, audit, ERP posting, bank reconciliation or payment processing. Reconcile against source documents and the actual bank independently.

## Decision

The ageing/payment-mix regression passed in a disposable LibreOffice test copy. This narrows one QA uncertainty; it does not certify Microsoft Excel compatibility, independent review, rights, customer acceptance or commercial readiness.

**FIN-006 remains NOT READY FOR SALE and NOT APPROVED FOR PRODUCTION.**
No production workbook, production branch, deployment, listing, payment setting or customer communication was changed.
