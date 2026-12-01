# Public Payment and Funding Route Audit — 2026-12-01

## Scope and evidence boundary

Source-level inspection of the repository default branch on 2026-12-01. This is not a live browser/deployment check, provider-account verification, bank-statement review, or proof of a received/settled payment. The inspected pages expose payment/funding instructions; that alone does not establish a sale, donation, recipient ownership, or settlement.

## Confirmed public payment/funding surfaces

| Route | Source-level finding | Commercial classification |
|---|---|---|
| `product-order.html` | Previously exposed UPI intent, PayPal, support QR, and WhatsApp order acknowledgement whenever a record had `PRICE_APPROVED` plus a positive amount. | Legacy product-order route; now paused by the buyer-entry follow-up PR. |
| `public-production-live.html` | Shows UPI VPA, UPI intent link, PayPal recipient instructions, QR, and a link to the funding center. | Platform-wide funding/support, not product checkout. |
| `funding-appeal.html` | Explicitly presents a “LIVE PUBLIC ENTRY” UPI QR, UPI intent, PayPal support link and public funding appeal. | Voluntary funding/support; not a product sale. |
| `supreme-public-production-portal.html` | Shows UPI VPA, UPI intent, QR, PayPal and public funding/payment labels. | Mixed public funding/payment surface; no product-specific checkout reconciliation demonstrated. |
| `omniverse-digital-archive.html` | Archive page includes a payment/support section with UPI and PayPal. | Archive/support route; not a product checkout. |
| `production-activation.html` | Lists paid audio/digital items with prices and external-store links, and claims external payment/order routes are present. | Potential product candidates, but store asset, live availability, terms, recipient, payment reconciliation and delivery remain unverified in this audit. |

## Required separation

1. A voluntary contribution/funding route must never be described as a product purchase or counted as product revenue without the corresponding transaction and accounting evidence.
2. A listed external-store product is only a candidate until the exact item, asset rights, working preview, checkout recipient, current price, fulfilment route, refund terms, and delivery evidence are independently checked.
3. The strict autonomous catalogue admission gate in the base PR requires buyer-need, deliverable, functional and delivery tests, rights, privacy, cost model, commercial terms, verified checkout, support runbook and release approval. The legacy `PRICE_APPROVED` flag is not a substitute.
4. The buyer-entry follow-up PR pauses `product-order.html`; it does **not** retire the other funding/archive/production-activation routes listed above.
5. Before public release, create a separate reviewed change to remove or retire non-product funding CTAs from the buyer-facing public surface while preserving source/history. Do not delete archives or external-store assets in this first pass.
6. Do not alter payment recipient details, initiate a transaction, or claim a payment has been received as part of this audit.

## Current disposition

- Product-only homepage/catalogue: draft PR, not merged/deployed.
- Legacy direct enquiry/pilot routes: retired in draft PR, not merged/deployed.
- Legacy `product-order.html`: now paused in the same draft PR; CI must pass on its exact head.
- Other direct funding/support and production-activation routes: **still present in default-branch source; separate follow-up required**.
- Verified customer order/payment/accepted delivery evidence established by this audit: **none**.
