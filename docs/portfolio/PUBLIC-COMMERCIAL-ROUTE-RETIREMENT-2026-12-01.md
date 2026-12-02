# Public Commercial Route Retirement — 2026-12-01

## Purpose

The canonical public entry is the evidence-gated `index.html` → `products.html` path. The current admission registry has zero approved autonomous offers. Therefore, legacy public pages must not expose proposed prices, enquiry collection, funding/payment links, manual order actions, or transaction acknowledgement.

## Routes changed to noindex retirement notices

- `first-paid-pilot-offer.html`
- `writing-research-enquiry.html`
- `showroom.html`
- `showroom-product.html`
- `product-order.html`
- `supreme-public-production-showroom.html`
- `supreme-public-production-portal.html`
- `public-production-live.html`
- `funding-appeal.html`
- `omniverse-digital-archive.html`
- `supreme-marking-hub.html`
- `legacy-index.html`
- `production-mission-control.html`
- `supreme-clean-showroom.html`
- `supreme-showroom.html`
- `showroom-public.html`
- `public-showroom.html`
- `showroom-public-interface.html`

The pages are not deleted. Their prior contents remain in Git history. Each current route links only to the canonical index and the catalogue status page.

## Payment and PWA controls

- Legacy UPI/PayPal/funding/payment surfaces listed above are closed.
- `factory/supreme_public_production_sync.py` never promotes the legacy `PRICE_APPROVED` flag to `payment_enabled=true`; rows remain `QUOTE_REQUIRED` until strict catalogue binding is implemented.
- `product-order.html` no longer reads product overlays or exposes payment instructions.
- `manifest.webmanifest` now starts at `index.html`.
- `sw.js` uses a new cache version and caches `index.html` plus `products.html`, invalidating the previous showroom app shell.
- `404.html` no longer routes visitors to legacy sales/showroom pages.
- `sitemap.xml` now lists only the canonical root, `index.html`, and `products.html`; `robots.txt` points to the correct repository sitemap and allows crawlers to read noindex retirement notices.

## Verification

Source inspection on the PR branch found no forms, UPI intents, PayPal checkout URLs, Razorpay links, WhatsApp/email CTAs, or proposed price strings in the 18 retired routes. Regression coverage was updated in:
- `tests/public_interface_smoke.py`
- `tests/income_funnel_smoke.py`
- `tests/public_production_status_test.py`
- `factory/public_pages_runtime_smoke.py`
- `scripts/pages_root_smoke.py`

These are source-level controls until the PR is reviewed, merged, and deployed. A successful smoke check does not prove payment settlement, buyer demand, order acceptance, or delivery.

## Remaining audit boundary

This change does not claim every legacy page, generated product module, service page, internal dashboard, or external store has been retired. Remaining direct service/outreach and generated-product routes require a separate inventory and classification before any wider cleanup. Do not mass-delete source files or disable unrelated production workflows as part of this PR.
