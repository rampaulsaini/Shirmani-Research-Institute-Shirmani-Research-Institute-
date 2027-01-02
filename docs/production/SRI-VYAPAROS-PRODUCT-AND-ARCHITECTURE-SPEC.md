# SRI VyaparOS — Product & Architecture Foundation

**Working title:** SRI VyaparOS (name not final; do not publish or market yet)  
**Product class:** Business accounting and operations software  
**Reference category:** Accounting / inventory / business management suites, including TallyPrime  
**Date:** 2026-12-31  
**Status:** REVIEW SPECIFICATION ONLY — NOT IMPLEMENTED, NOT TESTED, NOT COMMERCIAL-READY

## 1. Product objective

Build an original SRI business-management application for small businesses that makes day-to-day bookkeeping, billing, stock control and financial understanding easier, more transparent and safer. The goal is not to copy TallyPrime's interface, branding, source code or proprietary workflows. TallyPrime is a category benchmark only.

A claim that SRI VyaparOS is "better" is prohibited until comparative, repeatable tests and real user acceptance establish the specific dimensions in which it performs better.

## 2. First customer segment

Initial design target: Indian micro and small traders / retailers with one business, one location, a small catalogue and straightforward sales/purchase workflows.

This is a product-design hypothesis, not evidence of SRI demand or a customer list. No buying intent is inferred from businesses using TallyPrime or another accounting product.

## 3. Product principles

1. Correctness before feature count.
2. Every posted accounting transaction must balance: total debits = total credits.
3. Drafts and posted entries are distinct; posted records are never silently overwritten.
4. Corrections use traceable reversal / adjustment entries with actor, timestamp and reason.
5. No invented tax rate, GST classification, bank transaction, payment status or customer record.
6. Every important report must drill down to the underlying source transactions.
7. Clear warnings for incomplete, inconsistent or unverified data.
8. Export and backup must be usable; the customer must not be locked in.
9. Accessibility, mobile usability, understandable Hindi and English terminology.
10. AI may extract or suggest; a human must review and approve accounting-impacting entries.

## 4. Proposed phased scope

### Phase A — Accounting core (first implementation milestone)

- Business profile, financial year and base currency configuration.
- Chart of accounts and ledger creation with validation.
- Double-entry journal engine and voucher types.
- Sales, purchase, receipt, payment, contra and journal vouchers.
- Customer / supplier party records.
- Invoice and quotation generation linked to accounting entries only after explicit posting.
- Receivables and payables with bill-wise allocation.
- Trial balance, general ledger, day book, profit & loss, balance sheet and cash-flow reports.
- CSV export and a documented backup / restore format.
- Demo company and synthetic test data only.

### Phase B — Inventory

- Items, units, categories and opening balances.
- Stock in / stock out, sales and purchase linkage.
- Stock valuation method selected explicitly and applied consistently.
- Stock summary, movement history, reorder warnings.
- One location first; multi-location only after Phase A and single-location stock reconciliation pass.

### Phase C — Controls and usability

- Role-based permissions and approval thresholds.
- Append-only audit events for create, edit, post, reverse, export and restore.
- Backup integrity checks and restore rehearsal.
- Keyboard-first workflows, Hindi/English language support and responsive mobile layouts.
- Guided setup, validation messages and explainable reports.

### Phase D — Integrations (separate approval and compliance gate)

- Bank statement import and suggested matching; no automatic payment execution.
- GST calculation / reports only after reviewed requirements and tax-expert validation.
- GST portal, e-invoice, e-way bill, payroll, payment gateway, WhatsApp and cloud sync are NOT in Phase A.
- No statutory filing or payment claim until official integration, current-law review, security review and end-to-end certification are complete.

### Phase E — Carefully bounded AI assistance

- OCR / document extraction into a review queue.
- Suggested ledger / item mapping with confidence and source snippet.
- Duplicate and anomaly warnings.
- No autonomous posting, tax filing, payment, deletion or customer messaging.
- Every AI suggestion must be editable, rejectable and traceable to its source.

## 5. Accounting invariants and acceptance tests

The accounting engine is not accepted unless all tests pass:

- Every posted journal balances to the smallest supported currency unit.
- Invalid, missing, negative or non-finite amounts are rejected.
- A failed multi-line posting leaves no partial transaction.
- Duplicate submission is idempotent and cannot create duplicate postings.
- Draft transactions do not affect posted reports.
- Reversal preserves the original entry and links the correction.
- Date boundaries, financial-year closing and opening balances reconcile.
- Trial balance debit and credit totals agree.
- Profit & loss and balance sheet reconcile to the same ledger dataset.
- Sales / purchase posting updates the intended ledgers exactly once.
- Bill-wise receipts / payments cannot settle more than the outstanding amount without an explicit controlled exception.
- Stock quantity and valuation reconcile to opening + inward - outward movements.
- Import rejects malformed rows and reports every rejected row without silently dropping data.
- Backup restore reproduces the same ledger totals and record counts.
- Access control blocks unauthorized reads and writes.
- Audit events identify who did what, when, to which record and why.

Use deterministic synthetic fixtures and property-based tests for accounting invariants. Record expected results and actual outputs. A green unit-test suite alone is not production readiness.

## 6. Security, privacy and reliability requirements

- Least-privilege access, secure session handling and server-side authorization.
- Validate and normalize all inputs; encode output; protect against injection and cross-site scripting.
- Encrypt data in transit and at rest where supported by the selected deployment architecture.
- Never store passwords, OTPs, card data or banking credentials in application logs.
- Keep secrets outside the repository.
- Tenant isolation must be tested before multi-business hosting.
- Audit logs must not expose unnecessary personal or financial data.
- Define retention, deletion, export and incident-response procedures before live customer data.
- Test backup restore, concurrency, failure recovery and data migration.
- No production database writes, external integrations or public deployment as part of this specification.

## 7. Architecture proposal (subject to technical proof)

- Domain layer: accounting rules, voucher validation, posting, reversal, inventory movements and report calculations.
- Application layer: use cases, permissions, approval and idempotency.
- Persistence layer: relational database with transactions, constraints and versioned migrations.
- Interface layer: responsive web application with Hindi / English UI.
- Import / export layer: validated CSV and human-readable backup package.
- Test layer: unit, property, integration, migration, security and browser acceptance tests.

Do not select a cloud provider, database topology or paid dependency until cost, security, offline requirements and operational ownership are reviewed. Prefer free and reversible development paths initially.

## 8. Existing SRI assets — reuse candidates, not a finished suite

- SRI-WEB-002 Invoice & Quotation Maker is a browser-local prototype. Its own specification states it has no server persistence, payment collection, GST portal integration, e-invoicing, accounting sync or automated numbering. It may be reused only after code review and acceptance testing.
- **SRI-FIN-001 Bookkeeping Kit v13 is located** in the Library as `SRI_FIN001_v13_supplier-advance-separated_QA-candidate.xlsx` (SHA-256 `041d97d39a03e6786a80b1054c2dad283950502fe8e0e2f9f4f6f975e104db79`). Direct byte-level inspection confirms 8 sheets and 3,933 formula cells. Its tabs cover sales, expenses, cash/bank, a basic general ledger, dashboard, P&L and a GST document hand-off checklist. It is a valuable workflow/test-fixture reference, not a transactional application database.
- The workbook's existing validations include dates, non-negative amounts and duplicate invoice checks; the Ledger account-code/name fields, Expense category, Cash & Bank account and payment mode do not have controlled dropdown lists. Do not invent accounting taxonomy or auto-map entries. Its protection is an accidental-edit guard, not a security boundary. Existing QA evidence is synthetic LibreOffice-only; Microsoft Excel 2019 / Microsoft 365 acceptance and independent reviewer sign-off remain pending.
- The exact named SRI-FIN-004 StockFlow workbook was not found in the Library search performed for this review. Treat its asset location and detailed formulas as NOT VERIFIED until recovered; do not rebuild it from a product-register description.
- Existing invoice calculators are not a general ledger or inventory system.

## 9. Explicit exclusions from this milestone

- No copying of TallyPrime proprietary code, UI assets, documentation or branding.
- No claim of TallyPrime feature parity or superiority.
- No GST filing, tax advice, statutory assurance, payroll compliance or bank-payment execution.
- No production deployment, customer data import, live database mutation, payment setup, publication, pricing or customer outreach.
- No customer list is created by this project specification.

## 10. Release gates

1. Architecture and accounting rules reviewed.
2. Phase A implementation on a review branch.
3. Automated accounting invariants and security tests pass.
4. Browser QA on supported desktop and physical mobile devices.
5. Independent accounting professional reviews sample books and reports.
6. Backup / restore and migration rehearsal passes.
7. User acceptance with synthetic data and documented defects.
8. Owner approves exact scope, price, support, privacy terms and release target.
9. Only then may commercial readiness be assessed.

**Current evidence state:** product concept and review specification only. No executable SRI VyaparOS implementation, QA result, deployment, customer use, sale or income is established.
