# SRI Product Source Follow-up Audit — SP-0041 to SP-0050
Date: 2026-12-17
Branch: `public/sri-work-history-register`
Status: READ-ONLY STATIC SOURCE REVIEW; NOT RUNTIME QA

## Scope and method
Inspected ten additional HTML product pages, SP-0041–SP-0050, from the public repository default branch. Recorded each page's title, interactive controls, declared JavaScript functions, size and blob SHA. Inspected the implementations of `runQuantum`, `runData`, `runSeo` and `runPackage`. No browser execution, API testing, accessibility testing or Android testing was performed. This is a targeted 10/5,000 sample (0.2%), not a full catalogue audit.

## Inventory
| ID | Product title | Visible action | Inputs | Bytes | Blob SHA |
|---|---|---|---|---:|---|
| SP-0041 | Starter AI Prompt Tools | Build production package | Production brief | 6,896 | `05d130911c0cd3f0583749bd1b84cee2a0ae8f5f` |
| SP-0042 | Quick ML/NLP Tools | Analyze NLP | Text material | 6,843 | `c64e3d3942cc3c120f59d2e96339f328f14fc392` |
| SP-0043 | Pro Quantum-Inspired | Run quantum-inspired classical simulation | Gate selector | 6,937 | `26535d5af28e0fe70b3e7a2d41a61d3f508636d8` |
| SP-0044 | Studio Engineering | Run calculator | Two numeric fields + operator | 6,966 | `257a7f2ffb1f745ef3d7391e020c1f0540abb145` |
| SP-0045 | Mini Knowledge | Analyze NLP | Text material | 6,812 | `9193136660b73e7dde754992a88c0ae68bad43c8` |
| SP-0046 | Advanced Calendar & Time | Build plan | Topic + notes | 6,936 | `52bda678178f8a4096d97b6709ba2e95c221a8a6` |
| SP-0047 | Smart Files & Formats | Inspect data | JSON or CSV text | 6,897 | `34ae64c5ba1cb38e888f5be20577810a2f155233` |
| SP-0048 | Express Marketing | Build SEO package | Title + description | 6,854 | `2f738790f124a682f50bf42131cb098cc5ffb49f` |
| SP-0049 | Creator Creator Tools | Build production package | Production brief | 6,882 | `d25e42807ba033271eda2ecb0b84a5ee94844b0e` |
| SP-0050 | Research Nature & Earth | Build production package | Production brief | 6,931 | `1ef32ad06351e466c2f78d21e5c4c96992235a7b` |

## Shared-code evidence
All ten pages declare the same 11 functions: `runCalc`, `runText`, `runSeo`, `runData`, `runVisual`, `runPlan`, `runResearch`, `runPackage`, `runQuantum`, `newGame`, and `move`. Page-specific titles/buttons therefore do not establish separate category-specific engines.

## Material findings
1. **SP-0041 AI Prompt Tools:** the visible action is the shared `runPackage()` function. The inspected source does not call an AI model or external inference API. It is a generic brief-to-stage-list package builder, not evidence of an AI prompt execution product.
2. **SP-0042 ML/NLP and SP-0045 Knowledge:** their “Analyze NLP” action uses the shared `runText()` function, already identified as basic text counting. No ML/NLP inference or knowledge retrieval is evidenced.
3. **SP-0043 Quantum-Inspired:** `runQuantum()` emits a JSON record containing the selected gate, `hardware:'NONE'`, and `status:'PRODUCED'`. This is a labelled record, not a demonstrated quantum or classical circuit simulation. The status field overstates the demonstrated operation.
4. **SP-0047 Files & Formats:** UI promises “JSON or CSV”, but `runData()` only attempts `JSON.parse`. On failure it returns a count of non-empty lines and still labels the result `DATA_INSPECTION` / `PRODUCED`; no CSV parser is evidenced.
5. **SP-0048 Marketing:** `runSeo()` simply returns the supplied title and description truncated to 160 characters. No keyword analysis, search-engine preview validation, structured data, scoring or SEO research is evidenced.
6. **SP-0046 Calendar & Time:** its controls are topic/notes and its button builds a generic plan; no date/time computation or calendar integration is evidenced.
7. **SP-0044 Engineering:** its visible action is the shared calculator. It inherits the calculator validation, overflow and precision concerns already documented for SP-0001; category title does not add engineering-specific functionality.
8. **SP-0049 Creator Tools and SP-0050 Nature & Earth:** the visible action uses the generic package builder. No creator-specific output or environmental data/research function is evidenced.

## Commercial disposition
- No newly inspected page qualifies as release-ready from this evidence.
- SP-0041, SP-0042, SP-0043, SP-0045, SP-0046, SP-0047, SP-0048, SP-0049 and SP-0050 are BLOCKED as their category-specific product claims are not supported by the inspected implementation.
- SP-0044 is a calculator reuse candidate only; it is not independently cleared.
- Listed catalogue prices are not validated market prices and do not demonstrate demand, sales or income.

## Next required evidence
1. Inspect the remaining product families with stratified sampling and/or automated static analysis of all 5,000 HTML pages.
2. Build a function-to-product mapping so shared generic handlers cannot be mistaken for independent category engines.
3. Repair category mismatches and misleading `PRODUCED` states in an isolated review branch, after owner approval where required.
4. Run actual desktop and Android browser tests, accessibility checks, link checks and independent review before any pilot offer.
5. Only after a product passes should comparable existing buyers/users be researched for that exact product category.

## Change boundary
No product source, catalogue, price, dispatch, payment, deployment, workflow or customer outreach changed. No runtime test was run. PR #3912 remains an unmerged draft.
