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


## Direct-URL and payment-route follow-up — 2026-12-01

A second source-level pass checked direct routes and payment-related links rather than only the root homepage. This is a source inspection of the repository default branch and PR #3853 head; it is not a live deployment/browser confirmation.

### Confirmed legacy routes still contain active sales/enquiry material in PR #3853 head

- `writing-research-enquiry.html`: contains a consented enquiry form that POSTs to `/v1/enquiries`, plus email/WhatsApp draft actions and proposed ₹999 / ₹2,999 service prices. The form's API response says no order or payment is created.
- `first-paid-pilot-offer.html`: contains proposed ₹999 / ₹1,999 / ₹2,999 offers, UPI/PayPal payment instructions, a ₹999 Razorpay link, and email/WhatsApp contact drafts. Provider ownership, settlement, order reconciliation, and delivery are not established by this page.
- `portfolio/writing-research-sample.html` and `showroom/writing-research-sample-portfolio.html` link directly to the enquiry/pilot routes.
- The PR #3853 homepage removes links to these legacy pages, but the pages themselves remain addressable by direct URL. Hiding a link does not retire a route.

### Additional public payment surfaces found on the default branch

A GitHub source search found payment/support routes including `public-production-live.html`, `funding-appeal.html`, `showroom.html`, `supreme-public-production-portal.html`, and `omniverse-digital-archive.html`. These expose UPI and/or PayPal support/funding instructions. They are not proof of product checkout, paid orders, or settlement and must be classified separately from a commercial product catalogue. Do not silently treat donation/funding routes as product sales.

The default-branch `product-order.html` also contains a dynamic UPI payment-intent builder and WhatsApp order-acknowledgement flow. Its actual release condition and data source require a separate source review; it must not be assumed safe merely because it is a generic order page.

### Release blockers and safe disposition

1. Keep all public enquiry, payment, order, and fulfilment paths closed or clearly non-transactional until the anonymous-enquiry retention/deletion gap, approved commercial terms, payment-provider verification/reconciliation, and tested delivery evidence are resolved.
2. Before retiring legacy routes, inspect inbound links and tests. Replace customer-facing legacy pages with a clear retired/paused notice and one canonical buyer-entry link; preserve source/history and do not delete files in the first pass.
3. Update smoke tests to assert that retired routes contain no active forms, proposed prices, UPI intents, Razorpay/PayPal checkout, or WhatsApp/email sales CTAs. Tests must not continue to require the legacy offers they are meant to retire.
4. Audit public funding/support surfaces separately. Any decision to retain, relabel, or retire them must distinguish voluntary support from payment for a product or service.
5. Verify deployed GitHub Pages output only after a reviewed merge and authorized release; repository source and passing CI do not prove the deployed site has changed.

**Current disposition:** no merge or deployment. PR #3851 has the fail-closed catalogue change in its current head; PR #3853 still leaves direct legacy sales/enquiry routes in its head and has an older base snapshot. These are separate issues and both need resolution before a public storefront release.


### Dynamic order-page gate review

The default-branch `product-order.html` hides its payment section by default and displays it only when the selected product record has `commercial_status === "PRICE_APPROVED"` and a positive finite `price_inr`. If that condition is met, it creates a UPI intent with the amount prefilled and reveals a WhatsApp order-acknowledgement action. Otherwise it labels the amount indicative/quote-required and keeps payment hidden.

The corresponding `factory/supreme_public_production_sync.py` copies the same `commercial_status` and price from `generated/1000-digital-products.json` into the public production overlay. Its `has_approved_price()` function checks only the status string and positive finite amount. The unit test proves this boolean logic using a synthetic approved record; it does not prove that any real product has a properly authorized owner approval, verified checkout recipient, complete commercial terms, or working fulfilment.

**Risk:** this older `PRICE_APPROVED` flag is a separate and weaker activation path than the evidence-backed admission contract introduced in PR #3851. A product could potentially expose an amount-prefilled UPI intent if the source record is marked `PRICE_APPROVED`, without the order page itself checking the full buyer-need, rights, privacy, cost, payment-provider, support, delivery-test, and release-approval evidence set.

**Required resolution:** reconcile or replace the legacy `PRICE_APPROVED` path so that `product-order.html`, `showroom.html`, the production overlay, and every order/payment CTA consume the same strict admission result. Until then, keep the generic product-order/payment route closed; do not infer that a unit test of the status flag authorizes real payment collection.


### Follow-up PR status correction

The earlier stacked buyer-entry PR #3853 was closed unmerged and explicitly superseded by [Draft PR #3857](https://github.com/rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-/pull/3857). PR #3857 is based on the current PR #3851 catalogue-gate head (`76427a33eeb3b12cc8e7c434d159aa76815a9697`) rather than the older base snapshot. Its current head retires both direct legacy URLs with a noindex notice, removes their forms, draft prices, payment links, and contact CTAs, and updates smoke tests to reject those elements.

At the time of this check, all five workflow runs associated with PR #3857 head `2549f551334777cb9d0c32126f76e3236e1ff4cc` completed successfully: Workflow Noise Audit — Read Only, Income Funnel Smoke Gate, Public Interface Smoke Check, Public Surface Security Layer, and Public link integrity. This remains source/CI evidence only; the PR is still draft, unmerged, and undeployed.

The legacy `product-order.html` / `PRICE_APPROVED` bypass risk documented above is **not** shown as fixed by PR #3857 and remains a separate blocker.


## Legacy public payment surfaces — expanded audit and follow-up PR

A repository code search for direct UPI payment intents identified these public HTML surfaces on the default branch:

- `product-order.html`: product-specific UPI amount builder, PayPal link, WhatsApp order-acknowledgement CTA; it trusted only the legacy `PRICE_APPROVED` flag and a positive amount.
- `showroom.html`: generic UPI/PayPal funding QR plus a 5,000-item legacy rack, proposed writing/research pilot card, and buy links.
- `funding-appeal.html`: generic public UPI/PayPal support routes and QR.
- `public-production-live.html`: production telemetry page with generic UPI/PayPal links and QR.
- `supreme-public-production-portal.html`: public portal with generic UPI/PayPal payment links and QR.
- `omniverse-digital-archive.html`: public archive with generic UPI/PayPal support links.

Draft PR #3859 retires all six pages with `noindex,nofollow` notices, removes their direct payment/contact controls without deleting source/history, and changes the legacy production-sync to always emit `QUOTE_REQUIRED`, `payment_enabled: false`, and null price fields. It also adds unit/runtime/root-route smoke assertions. PR #3859 is stacked on PR #3857, which is stacked on PR #3851; none should be treated as deployed until the stack is reviewed and merged in dependency order.

### Remaining non-payment service/enquiry surfaces

A separate source review found these pages still publicly addressable on the default branch and still expose proposed service prices or browser-local enquiry/email/WhatsApp drafting controls:

- `services/writing-research-enquiry.html`
- `services-writing-research.html`
- `showroom/public-order-scope-builder.html`

These do not directly collect payment or submit a server-side order in the inspected versions, but they continue to advertise unapproved proposed prices and enable manual contact/enquiry drafting. The root homepage no longer links to the retired root-level pilot/enquiry routes; however, direct nested URLs remain. The anonymous server-backed enquiry retention/deletion gap remains a separate blocker. Do not reopen or promote these routes until the offer, privacy, scope, price and delivery evidence are approved.

**Evidence boundary:** GitHub source search and file inspection only. No live browser deployment, provider settlement, customer transaction, or production customer-data audit was performed.


### Follow-up: unapproved service-entry routes retired in PR #3859

PR #3859 was expanded after inspecting nested routes. In addition to the six payment/showroom/funding routes listed above, it now retires these public-facing legacy service and enquiry routes with `noindex,nofollow` notices and removes their forms, proposed prices, and email/WhatsApp draft actions:

- `services/writing-research-enquiry.html`
- `services-writing-research.html`
- `writing-research-sales.html`
- `writing-research-portfolio.html`
- `showroom/public-order-scope-builder.html`
- `showroom/first-client-pilot-desk.html`
- `showroom/revenue-first-service-desk.html`
- `showroom/global-product-sales-desk.html`

The same PR updates the unit, deployed-runtime and Pages root smoke checks for these retirements. Source inspection at head `99c43d3375dc384da1b3274be899628e5a64228d` confirmed all 14 retired routes have `noindex,nofollow` and contain none of the searched direct payment/contact markers (`upi://pay`, `paypal.me/`, `wa.me/`, `mailto:`, published UPI VPA, or email recipient). This is repository-source evidence, not a live deployed-site check.

**Still not covered:** the repository contains many additional showroom/demo/production pages (the prior inventory counted 94 showroom pages and 1,000 generated concrete product pages). These remain a separate public-surface review; the PR does not delete them or claim they are all private. The canonical buyer page continues to show zero approved autonomous offers until the strict admission evidence is complete.


### Final expanded buyer-surface pass — 26 legacy routes and PWA entry

The audit found additional alternate public entry points that still exposed old service offers, catalogue-derived prices, product-order paths, or production/demo interfaces. PR #3859 now retires these seven pages too:

- `supreme-clean-showroom.html`
- `public-showroom.html`
- `supreme-showroom.html`
- `showroom-supreme-public-view.html`
- `showroom-public-interface.html`
- `public-interface-v3.html`
- `showroom-public.html`

It also retires three more direct product-showroom routes:

- `supreme-public-production-showroom.html`
- `showroom/public-product-showroom.html`
- `supreme-marking-hub.html`

The PR therefore covers **26 legacy public routes** in total, counting the two root-level pilot/enquiry pages already retired by its parent PR #3857. The current PR head also updates `manifest.webmanifest` and `sw.js` so the installed PWA launches `index.html`, caches `products.html`, and uses the canonical buyer entry as its offline fallback rather than the retired Heart-View showroom.

Regression coverage has been rewritten accordingly: public-interface checks now enforce `noindex,nofollow`, retirement notices, and absence of old offers/forms/payment/contact actions instead of requiring unapproved pilot prices to remain visible. The root Pages smoke and deployed runtime smoke now include the retired routes.

**Remaining scope:** this does not retire every demo, research, education, production, or internal operations page in the repository. Such pages remain a separate classification/access-control task; `noindex` is not authentication or privacy protection. The public product catalogue still correctly reports zero approved autonomous offers.
