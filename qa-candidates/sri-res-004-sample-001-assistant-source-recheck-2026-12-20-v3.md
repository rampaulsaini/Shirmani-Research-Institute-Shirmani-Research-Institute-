# SRI-RES-004 Sample 001 — source recheck addendum v3 (2026-12-20)

## Scope
Follow-up to the existing assistant source recheck and offline regression run. This note records a fresh retrieval of the official Central Electricity Authority (CEA) Annual Report 2024-25 and the outcome of attempting to inspect its PDF page image.

## Official source retrieval
- Publisher: Central Electricity Authority, Ministry of Power, Government of India.
- Document: Annual Report 2024-25.
- Official PDF: https://www.cea.nic.in/api/dashboardReports/view-pdf/en/b6d7113c-66ed-4f96-bf9d-5249395cbbf7
- Relevant report section: 2.8 and 2.9; printed report pages 20–21 (PDF page numbering may differ).
- Official report text retrieved at: https://www.cea.nic.in/api/dashboardReports/view-pdf/en/b6d7113c-66ed-4f96-bf9d-5249395cbbf7#page=25

The retrieved official report text states:
- Installed RE capacity including Large Hydro as at 31 March 2025: 220.10 GW.
- Components: wind 50.04 GW; solar 105.65 GW; bio power 11.58 GW; small hydro 5.10 GW; large hydro 47.73 GW.
- FY 2024-25 RE generation excluding Large Hydro and Bhutan imports: 255,009.19 MU.
- Large Hydro generation including Bhutan imports: 154,118.16 MU.
- Total RE generation including Large Hydro and Bhutan imports: 409,127.35 MU.
- Total generation: 1,829,697.94 MU.
- Reported RE share: 22.36%.

## Recalculation
409,127.35 / 1,829,697.94 × 100 = 22.3603765986%, which rounds to 22.36%.

The five installed-capacity components sum to 220.10 GW.

## Visual inspection attempt
The PDF page-image/screenshot request was attempted for the relevant page, but the document endpoint was not accessible to the visual-inspection tool. Therefore PDF visual inspection is **NOT COMPLETED**. This is an access/tool limitation, not a finding that the PDF is defective.

## Regression evidence
GitHub Actions offline regression run:
https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/actions/runs/50600532511

Run conclusion: SUCCESS. The log explicitly reports PASS: 13/13 offline regression checks. These are content consistency checks against the sample file; they do not fetch external sources, inspect the PDF page image, test Android, or provide human review.

## Release gates — remain open
- PDF visual inspection: NOT COMPLETED (tool could not access PDF for screenshot).
- Physical Android acceptance: NOT COMPLETED.
- Independent human reviewer scorecard: NOT COMPLETED.
- Commercial/customer acceptance: NOT VERIFIED.
- Product sale readiness: NOT APPROVED.

## Conclusion
The sample's cited numerical values and scope distinctions are supported by the retrieved official CEA report text, and arithmetic/content regression passed. This is an assistant-led desk recheck, not independent human verification. Keep the sample unreleased and do not represent RES-004 as READY_FOR_SALE on this evidence alone.
