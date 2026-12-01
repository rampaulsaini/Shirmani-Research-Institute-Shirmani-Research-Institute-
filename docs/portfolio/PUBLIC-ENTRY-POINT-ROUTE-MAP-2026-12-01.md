# Public entry-point and navigation disposition map — 2026-12-01

## Main entry

`index.html` is a short landing page titled “SHIRMANI Research Institute — Public Showroom”. Its five prominent links are:
- `supreme-clean-showroom.html` — current primary showroom route;
- `first-paid-pilot-offer.html` — proposed service pilot;
- `showroom-public-interface.html` — previous showroom;
- `income-action-center.html` — internal income operations;
- `public-interface-v3.html` — previous broad public interface.

The current landing page is not yet a product-only storefront. It mixes the primary showroom with legacy interfaces and internal operations.

## Route dispositions

| Entry/page | Current role observed | Recommended disposition |
|---|---|---|
| `index.html` | Main public entry; points to showroom, pilot offer, prior interfaces, and income operations | REWORK as one clean product-only storefront entry; keep legacy/internal links out of buyer navigation |
| `supreme-clean-showroom.html` | Primary showroom; links to first pilot, service offers, live rack, discovery, research, trust/payment, factory dashboard, global customer operations, Heart-View research studio, source ledger, README/archive, prior interfaces | REWORK; retain only admitted products and a scoped enquiry route publicly; move operations/research/archive links to operator navigation |
| `products.html` | Generated product catalogue; contains unapproved offer cards, conflicting proposed service prices, external store routes, research resource, and 8 free micro-tools | Replace with the fail-closed catalogue in PR #3851; show only admitted autonomous offers |
| `public-interface-v3.html` | Social Hub, 156-channel directory, account area, eight tools, education, archive, research, charter, preview and operations links | ARCHIVE / PRIVATE as a legacy broad interface; do not use as commercial storefront |
| `showroom.html` | 94-page showroom family entry; links to outreach workbench, production rack, production dashboards, product demo, character/presentation demos, review/quality, funding/payment pages | REWORK; split customer products from operator dashboards, funding/support, and demonstrations |
| `services-writing-research.html` | Hindi/English writing and research service description; consented enquiry form, email/WhatsApp drafts, sample and repository links | PRIVATE / REVIEW REQUIRED until scope, price, privacy lifecycle, QC and delivery evidence are reconciled |
| `first-paid-pilot-offer.html` | Proposed pilot offer, contact routes, payment instructions and checkout/payment links | PRIVATE / REVIEW REQUIRED; do not present as autonomous checkout or confirmed order until price, provider, settlement, and delivery are verified |
| `income-action-center.html`, `income-client-pipeline.html`, `factory-dashboard.html`, `production-*.html` | Internal lead, production, fulfilment, QC and income operations | KEEP internal; remove from customer-facing product navigation |
| `research.html`, `research-paper.html`, `citations.html`, `omniverse-digital-archive.html`, `platform-charter.html`, `education-suite.html`, `justice-suite.html` | Research, archive, governance, education and mission content | KEEP/archive according to their own purpose, but exclude from commercial product catalogue and storefront navigation |
| `heart-view-preview.html`, `shirmani-live-character*.html`, presentation and voice rehearsal pages | Demonstrations and presentation prototypes | REWORK / PRIVATE until real integrations, capability tests, rights and delivery evidence pass |

## High-priority public-navigation problems

1. **Multiple front doors:** the short `index.html` points to the showroom, prior showroom, prior public interface, and internal income operations.
2. **Legacy channel placeholders:** `public-interface-v3.html` exposes a 156-channel directory, many of whose links are generic platform homepages labelled Pending. These are not SRI products or connected social accounts.
3. **Product/demo mixing:** `products.html` mixes external-store items, free browser tools, a free research resource, proposed service prices, and enquiry-only routes.
4. **Internal controls exposed to buyers:** showroom and product pages link to production racks, telemetry, review queues, factory controls, income pipelines, and dashboards.
5. **Payment and order ambiguity:** pilot and showroom pages expose payment routes, but the public enquiry system explicitly does not create an order or payment. Manual release and payment evidence must remain separate from order status.
6. **Non-commercial mission content:** research, education, justice, archive, and charter content may remain valuable, but should not be presented as products unless each is converted into a tested, priced, buyer-qualified digital deliverable.

## Recommended buyer-facing information architecture

The public commercial surface should have only:

1. **Products & Services:** only offers admitted by the strict gate in PR #3851.
2. **How delivery works:** exact input, output, quality process, delivery format, privacy and support.
3. **Scope enquiry:** a consented form that clearly states it is an enquiry, not an order or payment.
4. **Trust & policies:** privacy, data retention/deletion, licensing, refunds, support, and evidence standards.

Everything else belongs in an authenticated/private operator workspace, a separate research/education archive, or a legacy archive route. Do not delete these sources as part of the first navigation cleanup.

## Release sequence

- First merge/review the commercial admission policy and fail-closed catalogue gate only after all required checks and owner review.
- Then create a separate storefront-navigation PR that points the root entry to the clean catalogue and scoped enquiry route.
- Keep internal dashboards reachable to operators but remove them from public buyer navigation.
- Test every local link, mobile layout, accessibility, enquiry consent, and empty-catalogue state before any Pages release.
- Only after public de-listing is stable should a separate file-by-file archive/removal proposal be prepared.
