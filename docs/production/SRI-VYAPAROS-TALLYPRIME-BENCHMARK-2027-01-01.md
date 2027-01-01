# SRI VyaparOS vs TallyPrime — Evidence-Based Benchmark

**Review date:** 2027-01-01  
**SRI review branch:** `review/sri-vyaparos-foundation-2026-12-31`  
**PR:** #4076 — OPEN / DRAFT / UNMERGED  
**Scope:** Read-only product comparison using SRI source/specification and Tally Solutions' public feature documentation. This is a planning scorecard, not a certification or market claim.

## 1. Decision rule

Do not describe SRI VyaparOS as equal to or better than TallyPrime unless the relevant workflow is implemented, repeatably tested end-to-end, independently reviewed where financial/tax correctness matters, and accepted by real users. A domain unit test is not proof of a usable accounting application.

Status labels:
- **PASS:** end-to-end customer workflow demonstrated with reproducible evidence.
- **PARTIAL:** a limited component exists, but the complete workflow is missing.
- **NOT BUILT:** the required product feature is not implemented.
- **NOT VERIFIED:** the evidence needed to classify it is unavailable.

## 2. Feature benchmark

| Capability | TallyPrime — official published capability | SRI VyaparOS evidence at review date | SRI status |
|---|---|---|---|
| Double-entry bookkeeping | Integrated sales, purchase, receipt, payment and ledger workflows | Pure in-memory domain engine has balanced-journal validation and unit tests; no durable store or customer API | PARTIAL |
| Sales and purchase vouchers | Integrated billing and accounting entries | Voucher types are described in design contract; no working customer workflow | NOT BUILT |
| Receipts, payments and bill-wise settlement | Bill-wise receivables/payables and settlement tracking | No persistent bill/open-item and allocation workflow | NOT BUILT |
| Trial balance / General Ledger | Accounting reports and drill-down | In-memory trial-balance and ledger domain functions; not connected to customer records | PARTIAL |
| Profit & Loss / Balance Sheet | Published financial statements and reports | In-memory report calculations exist in domain candidate; no end-to-end application data path | PARTIAL |
| GST calculations, returns and reconciliation | Tally documents GST return preparation/filing and portal reconciliation | GST deliberately outside initial release until tax-expert validation and official integration | NOT BUILT |
| e-Invoice / e-Way Bill | Connected e-invoice and e-way bill workflows | Explicitly excluded from Phase A; no integration or certification | NOT BUILT |
| Inventory, stock movement and valuation | Stock groups/categories, locations/godowns, batches, valuation and stock reports | Inventory is a later design phase; existing SRI StockFlow workbook is a separate asset, not integrated into VyaparOS | NOT BUILT |
| Bank statement import / reconciliation | Connected banking and bank reconciliation | No VyaparOS bank import or reconciliation workflow | NOT BUILT |
| Payroll | Payroll and statutory deduction capabilities | No payroll module in the reviewed implementation | NOT BUILT |
| Multi-company / group reporting | Tally publishes multi-company and group-company support | VyaparOS Phase A design is single-business; multi-company not implemented | NOT BUILT |
| User roles / access controls | Tally publishes security levels and role-based access | No customer-facing accounting authorization or tenant-isolation proof; SQL review candidate is not production schema | NOT BUILT |
| Remote/mobile access | Tally publishes remote access and mobile-browser reports | No VyaparOS customer UI or responsive application | NOT BUILT |
| AI document extraction | Tally documents AI-assisted document capture/review capability | AI is a future, human-approved design phase only | NOT BUILT |
| Multi-currency | Tally publishes foreign-currency transactions and exchange gain/loss handling | Domain layer can keep currency totals separate; Phase A product design is single-base-currency and no FX revaluation/conversion is implemented | PARTIAL |
| Audit trail / immutable correction | Tally publishes audit/edit-log capabilities | Domain prototype models reversal; no durable application audit trail or user attribution flow | PARTIAL |
| Backup / restore / export | Tally publishes backup, restore and data migration | Disposable PostgreSQL candidate tests include backup/restore; no customer-facing VyaparOS backup/export/restore workflow | NOT VERIFIED |

## 3. What SRI actually has today

1. A product/architecture specification marked review-only and not implemented as a complete application.
2. An in-memory double-entry domain-engine candidate with tests for balancing, validation, idempotency, reversal and selected reports.
3. A separate SQL accounting schema review with competing migration candidates; neither candidate is approved for shared/production application.
4. Disposable PostgreSQL CI tests for selected baseline/migration candidates. These tests do not establish that a live SRI customer accounting database exists.
5. Existing SRI finance spreadsheets/workbooks, which are separate products and must pass their own compatibility, rights, usability, documentation and commercial-release gates.

The current PR description explicitly states: in-memory only; no database persistence, API route, UI, multi-user support or production integration; not statutory accounting and not GST-compliance evidence.

## 4. Product conclusion

**Current comparison: SRI VyaparOS is not yet at parity with TallyPrime.** It is a technical foundation/prototype and product specification, not a saleable TallyPrime replacement.

The immediate product objective should be a narrow, correct Phase A workflow:
1. Create a business and its initial OWNER membership atomically.
2. Create a chart of accounts and parties.
3. Create and validate a draft voucher.
4. Post balanced journals in one database transaction.
5. Enforce authorization and tenant isolation on every read/write.
6. Make retries idempotent; preserve posted entries and use linked reversals.
7. Produce trial balance, General Ledger, P&L and Balance Sheet from persisted posted entries.
8. Export and restore synthetic business data and prove reconciliation.
9. Test on desktop and mobile with an independent accountant before any customer release.

Only after Phase A passes should inventory, GST, banking, payroll, integrations and AI be considered. GST/e-invoice claims require separate current-law and expert validation.

## 5. Explicit non-claims

This benchmark does not establish:
- SRI VyaparOS parity or superiority over TallyPrime.
- A finished, deployable or customer-ready VyaparOS product.
- GST/statutory compliance or accountant approval.
- A verified SRI customer list, customer demand, sales or settled income.
- Approval to merge, deploy, publish, price, contact customers or mutate a production database.

## 6. Tally reference sources

- Tally Solutions, Accounting Software: https://tallysolutions.com/accounting-software/
- Tally Solutions, GST Accounting Software: https://tallysolutions.com/accounting-software/gst/
- TallyHelp, TallyPrime Features and Capabilities: https://help.tallysolutions.com/tallyprime-get-started/
- Tally Solutions, TallyPrime Overview: https://tallysolutions.com/tally/what-is-tallyprime/

Tally's published capability statements are vendor documentation, not an independent performance evaluation. Feature availability can depend on edition, release, country, connected services and configuration.
