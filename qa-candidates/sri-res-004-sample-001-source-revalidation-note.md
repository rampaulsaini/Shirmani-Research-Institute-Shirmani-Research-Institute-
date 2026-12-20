# RES-004 Sample 001 — Source Revalidation Note

Date: 2026-12-20
Pack: `qa-candidates/sri-res-004-sample-research-pack-india-renewable-energy-fy2024-25.md`
Branch: `research/sri-res-004-sample-pack-renewables-v1`

## Revalidation performed

The two cited source records were reopened during this review.

### SRC-002 — MNRE / Press Information Bureau

Official page: https://www.pib.gov.in/PressReleasePage.aspx?PRID=2120729&lang=1&reg=1

The official PIB page identifies MNRE as the issuing ministry and gives publication date 10 April 2025. Its text states:
- 29.52 GW annual RE capacity addition in FY 2024–25.
- Total installed RE capacity 220.10 GW as of 31 March 2025.
- Solar 105.65 GW; wind 50.04 GW; bioenergy 11.58 GW; small hydro 5.10 GW.

The sample's corresponding claims and figures match this official page. Note that the page headline rounds the addition to “30 GW”; the body gives the precise 29.52 GW. The sample correctly uses the precise body figure.

### SRC-001 — Central Electricity Authority

Official PDF URL: https://www.cea.nic.in/api/dashboardReports/view-pdf/en/b6d7113c-66ed-4f96-bf9d-5249395cbbf7#page=25

The CEA PDF endpoint could not be opened directly by the browser reader during this revalidation. However, the indexed text result for the same official CEA URL exposed sections 2.8 and 2.9 and the complete FY 2024–25 table. It reports:
- 220.10 GW installed RE capacity including large hydro, comprising wind 50.04 GW, solar 105.65 GW, bio-power 11.58 GW, small hydro 5.10 GW and large hydro 47.73 GW.
- RE generation excluding large hydro and Bhutan imports: 255,009.19 MU.
- Large hydro generation including Bhutan imports: 154,118.16 MU.
- Total RE generation including large hydro and Bhutan imports: 409,127.35 MU.
- Total generation: 1,829,697.94 MU.
- Reported RE share on that inclusive basis: 22.36%.

Indexed official source record: https://www.cea.nic.in/api/dashboardReports/view-pdf/en/b6d7113c-66ed-4f96-bf9d-5249395cbbf7#page=25

## Arithmetic check

`409,127.35 / 1,829,697.94 × 100 = 22.358...%`, which rounds to 22.36%.

`409,127.35 MU = 409.12735 BU`, which rounds to 409.13 BU.

## Review outcome

- C1 installed capacity 220.10 GW: matches MNRE official page and CEA indexed official report text.
- C2 component figures: match MNRE page and CEA indexed official report text.
- C3 29.52 GW annual addition: matches MNRE body text; headline is rounded.
- C4 409.13 BU / 22.36%: matches CEA indexed official table; basis includes large hydro and Bhutan imports.

## Limitations of this revalidation

This is a further source revalidation by the same assistant, **not a second-person independent review**. The CEA PDF itself was not visually inspected because the direct PDF endpoint failed in the browser reader; its indexed text was inspected instead. No underlying data files or generation records were audited. No PDF export of the SRI sample itself was generated or visually inspected. Therefore the human second-review gate remains open.

## Decision

No numerical correction to the sample pack is indicated by the source revalidation. Retain status **INTERNAL SAMPLE — DRAFT — HUMAN SECOND REVIEW REQUIRED — NOT CUSTOMER-READY**.
