# SRI VyaparOS — Existing Finance Asset Audit

**Audit date:** 2026-12-31  
**Related specification:** `docs/production/SRI-VYAPAROS-PRODUCT-AND-ARCHITECTURE-SPEC.md`  
**Scope:** Existing SRI finance-related assets discovered in the connected GitHub repository and ChatGPT Library. This is a read-only evidence audit plus a recommendation; no workbook bytes, source code, prices, listings, databases or deployments were changed.

## 1. Key decision

Do not start by duplicating the existing SRI bookkeeping workbook or StockFlow concept. SRI already has a substantial spreadsheet-based bookkeeping candidate and a registered inventory/reorder workbook. These are useful design inputs and potential separate products, but neither is a complete TallyPrime-class application.

Recommended two-track approach:

- **Near-term, income-first:** finish the release gates for existing SRI-FIN-001 Bookkeeping Kit and recover/verify the SRI-FIN-004 StockFlow artifact. Do not sell either until its own QA, documentation, rights, terms, support and owner approval gates pass.
- **Longer-term VyaparOS:** design and build a separate transactional application only after the accounting rules, chart of accounts, product segment and technical architecture are reviewed. Reuse proven workflows and synthetic test cases, not unverified workbook formulas as the application engine.

## 2. SRI-FIN-001 — Small Business Bookkeeping Kit

### Located candidate
- File: `SRI_FIN001_v13_supplier-advance-separated_QA-candidate.xlsx`
- Library size: 135,975 bytes
- Candidate SHA-256 recorded in its QA documents: `041d97d39a03e6786a80b1054c2dad283950502fe8e0e2f9f4f6f975e104db79`
- 8 protected worksheets; 3,933 formula cells; 0 external workbook links, as recorded in the 29 Dec QA note.
- Core sheets include Sales Register, Expense Register, Cash & Bank Book, General Ledger, Dashboard, P&L Summary and GST document preparation.
- Ledger has Journal ID, account code/name, debit, credit, entry check and per-journal balance check.
- The workbook separates customer overpayments and supplier advances from ordinary receivables/expenses.

### Existing test evidence
The 29 Dec QA note records synthetic LibreOffice recalculation tests for valid/partial/overpaid sales, customer overpayment, duplicate invoice exclusion, future-dated sale exclusion, valid/overpaid expenses, supplier advance separation, duplicate supplier bill exclusion, future-dated cash and invalid ledger line. It records zero formula-error cells after recalculation.

### Important unresolved gates
- This is LibreOffice synthetic regression evidence, not Microsoft Excel 2019 or Microsoft 365 acceptance.
- The independent Excel review pack remains a protocol; its cases are NOT TESTED until a reviewer records exact build and observed outputs.
- Static validation inspection found no controlled dropdowns for expense category, payment mode, cash/bank account, or ledger account code/name. Do not invent accounting taxonomies or account mappings without owner/accountant approval.
- Spreadsheet protection is an accidental-edit guard, not a security boundary.
- No independent reviewer sign-off, final customer guide, rights/provenance clearance, license/refund/support terms, verified checkout/settlement, final pricing approval or release approval is established.
- The workbook is bookkeeping support only. It does not file GST returns, calculate tax liability, determine ITC eligibility, certify accounts or replace a qualified professional.

**Classification:** FUNCTIONALLY TESTED IN A LIMITED LIBREOFFICE SYNTHETIC SCOPE; NOT INDEPENDENTLY VERIFIED; NOT COMMERCIAL-READY; HOLD.

## 3. SRI-FIN-004 — StockFlow Inventory & Reorder Control

The SRI income-first product register records:
- Product ID: SRI-FIN-004
- Title: StockFlow Inventory & Reorder Control Workbook
- Artifact filename: `SRI_FIN_004_StockFlow_Inventory_Reorder_Control.xlsx`
- Scope claim: 500 SKUs and 1,500 stock movements; reorder and negative-stock flags.
- Prior register note: structural and formula QC passed; sales not verified; proposed price is not an approved price.

The exact named workbook was not located in the Library listing/search results available during this audit. This is **ASSET LOCATION NOT VERIFIED**, not proof that the file does not exist. Recover the exact artifact and its latest QA evidence before any rebuild or release decision.

## 4. Adjacent existing finance artifacts

The product register also lists:
- SRI-FIN-002 Bank Reconciliation Workpaper & Unmatched Items Tracker.
- SRI-FIN-003 Vendor Bill Control & Accounts Payable Ageing Tracker.
- SRI-FIN-005 CloseReady Month-End Evidence & CA Handoff Pack.
- SRI-FIN-006 Invoice-to-Cash Receivables & Follow-up Tracker.
- SRI-FIN-007 Project Margin & Job Cost Tracker.
- SRI-FIN-008 ProcureMatch PO / GRN / Supplier Invoice Control.

These are separate workbooks/workpapers, not proof of a unified transactional accounting application. Some have LibreOffice or structural QC records, but each needs its own exact candidate, current hash, test scope and release gates.

## 5. VyaparOS architecture implications

1. Treat FIN-001 as a workflow and test-fixture source, not as the software database or accounting engine.
2. Use the FIN-001 synthetic cases to seed domain tests only after accountant review of accounting treatment.
3. A future application must use a transactional posting engine with atomic balanced journals, immutable posted-entry history, reversals, idempotency, permission checks and auditable report drill-down.
4. The inventory module must maintain movement-based stock balances and reconcile stock ledger to accounting control accounts; FIN-004 must be recovered before reusing its detailed rules.
5. Keep GST, e-invoicing, payroll, bank/payment execution and statutory filing outside the initial release until separately validated.
6. Build only a thin, testable Phase A slice first; avoid feature-count expansion.

## 6. Next single technical action

Recover the exact SRI-FIN-004 StockFlow workbook and its latest QA report, then compare its actual formulas, validations and test coverage with the proposed inventory model. Do not recreate StockFlow from its register description alone.

## 7. Truth boundary

This audit does not establish a finished VyaparOS application, Excel 2019/365 compatibility, statutory accounting compliance, commercial readiness, a customer list, buyer intent, orders, payment settlement or income. No customer contact, publication, price change, merge, production deployment or production data mutation occurred.
