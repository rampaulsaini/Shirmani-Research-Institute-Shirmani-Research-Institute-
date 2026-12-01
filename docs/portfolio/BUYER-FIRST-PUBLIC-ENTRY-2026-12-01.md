# Buyer-first public entry — 2026-12-01

## Change
- Replaced the root-page redirect to the mixed showroom with a direct buyer entry.
- Buyer navigation now points only to the filtered product catalogue, the explicitly human-reviewed Writing & Research service, and a readiness/status page.
- Added `buyer-readiness.html` to disclose payment, delivery, privacy, and autonomous-operation blockers.
- Existing dashboards, demos, archives, research pages, and legacy interfaces remain in the repository; this change does not delete them.

## Accuracy and safety
- The catalogue is expected to show zero autonomous offers until the admission gate is satisfied.
- Writing & Research is not represented as an autonomous AI service; its current pilot remains subject to human scope/price review.
- The readiness page is not misrepresented as a legal privacy policy or terms of sale.
- It warns against submitting sensitive data because anonymous-enquirer deletion/redaction and retention controls are not yet complete.
- No payment links, customer data, production settings, workflow schedules, or deployment configuration are changed.

## Release gate
Keep this as a draft PR stacked on the catalogue-admission PR. Do not merge or deploy until the parent PR is reviewed and merged, then re-run checks and independently inspect the rendered public pages.
