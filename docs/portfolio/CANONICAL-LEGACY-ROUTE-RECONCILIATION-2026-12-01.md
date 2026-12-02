# Canonical Legacy Commercial Route Retirement — 2026-12-01

## Status

This is a reconciliation workspace only. It is based on the current PR #3857 head
`6e4495dd0740dc9bbd2de61f9309f5baddc75596`, not on either divergent child PR.
No production deployment, merge, force-push, history rewrite, customer-data mutation,
or permanent source deletion is authorized by this branch.

## Why the two child PRs cannot be merged independently

- PR #3858 branch: `fix/close-legacy-payment-order-routes-2026-12-01`
- PR #3859 branch: `fix/retire-legacy-order-and-showroom-payments-2026-12-01`
- Both compare against the current #3857 head as `diverged`, with 6 commits behind.
- #3858 is 45 commits ahead of the current #3857 head; #3859 is 56 commits ahead.
- Both PRs report `mergeable=false` / dirty.
- Their file sets overlap on 21 paths. They must be reconciled onto this current parent, not merged one after another as-is.

## Reconciliation inventory

### Shared paths — select one reconciled implementation and retest

```
factory/public_pages_runtime_smoke.py
factory/supreme_public_production_sync.py
funding-appeal.html
manifest.webmanifest
omniverse-digital-archive.html
product-order.html
public-production-live.html
public-showroom.html
scripts/pages_root_smoke.py
showroom-public-interface.html
showroom-public.html
showroom.html
supreme-clean-showroom.html
supreme-marking-hub.html
supreme-public-production-portal.html
supreme-public-production-showroom.html
supreme-showroom.html
sw.js
tests/income_funnel_smoke.py
tests/public_interface_smoke.py
tests/public_production_status_test.py
```

Do not copy one branch wholesale without checking the shared-file diff. In particular,
keep the payment gate fail-closed: legacy `PRICE_APPROVED` flags must never enable
checkout, and old rows must remain quote-required until an explicit strict catalogue
binding and verified payment/delivery flow exist.

### Unique to #3858 — retain or explicitly disposition

```
404.html
docs/portfolio/PUBLIC-COMMERCIAL-ROUTE-RETIREMENT-2026-12-01.md
first-paid-pilot-offer.html
legacy-index.html
production-mission-control.html
robots.txt
showroom-product.html
sitemap.xml
writing-research-enquiry.html
```

The 404 and sitemap changes are useful for the canonical buyer entry. The first-paid
pilot route must not advertise or accept orders while the ₹999 pilot remains unverified.
The mission-control route may be retired from the public buyer surface, but its source
and operational evidence must not be irreversibly deleted.

### Unique to #3859 — retain or explicitly disposition

```
income-command-center.html
public-interface-v3.html
services-writing-research.html
services/writing-research-enquiry.html
showroom-supreme-public-view.html
showroom/first-client-pilot-desk.html
showroom/global-product-sales-desk.html
showroom/public-order-scope-builder.html
showroom/public-product-showroom.html
showroom/revenue-first-service-desk.html
writing-research-portfolio.html
writing-research-sales.html
```

The legacy service, sales, portfolio, order-builder and showroom pages should not remain
public buyer-entry routes unless a specific current offer independently passes admission.
The 74 KB `income-command-center.html` needs a separate disposition decision: its change
in #3859 is only one line and it is not clearly retired by the PR description.

## Telemetry preservation boundary

The current `main` version of `public-interface-v3.html` is a 41 KB operational/public
interface containing status and telemetry sections. Replacing it with a retirement notice
must not be described as deleting telemetry safely. Preserve the operational source/evidence
in the repository or a separately maintained internal artifact, and ensure the buyer-facing
Pages build does not publish it. The current strict Pages allowlist from #3861 contains only
`index.html`, `products.html`, and `generated/product-catalog-public.json`; this is the
publication boundary, not access control for a public Git repository.

## Evidence and security findings

- The #3858 `robots.txt` only provides crawler guidance. It is not access control.
- A noindex notice does not remove a file from a public repository or its Git history.
- The #3861 allowlisted Pages artifact is materially safer than publishing repository root,
  but it does not make Git blobs, raw URLs, forks, or old commits private.
- A default-branch `generated/book-001.md` was found accessible and contains email-pattern
  and payment-link-pattern content. Treat this as public repository exposure requiring a
  separate content/credential/privacy audit; do not assume Pages exclusion fixes it.
- Customer enquiry retention/deletion, consent, access controls, rights, QC, fulfilment,
  payment settlement, and accepted delivery remain separate release gates.

## Canonical acceptance gates

1. Rebase/reconcile all intended route changes onto the current #3857 head without force-pushing.
2. Preserve all unique changes listed above or document why a path is obsolete.
3. Keep all old sales/payment/order/enquiry routes inert and free of live contact/payment CTAs.
4. Preserve internal operational source and evidence; keep it out of the buyer-facing Pages artifact.
5. Keep the strict catalogue fail-closed. An empty approved-offer list is valid; do not fabricate offers.
6. Run unit, route, link, PWA cache, Pages artifact, and deployed-runtime smoke tests on the final canonical head.
7. Verify actual public repository exposure separately from the Pages artifact.
8. Keep the PR draft until the evidence is complete. Do not merge or deploy on the strength of sibling-branch CI.

## Current disposition

This document records the reconciliation decision and evidence inventory only.
No route files have been copied, retired, deleted, or deployed by this commit.

## Critical shared-file comparison — fail-closed choice

A direct source comparison of `factory/supreme_public_production_sync.py` found a meaningful
difference:

- #3858 keeps the legacy product `offer`, `price_inr`, and `offer_price_inr` values in
  the public production overlay. Its current function returns `False` for price approval,
  but its row schema still carries a `READY_FOR_ORDER` / `PRICE_APPROVED` conditional
  branch and legacy price fields.
- #3859 always emits `sale_state=QUOTE_REQUIRED` and
  `commercial_status=QUOTE_REQUIRED`, sets `payment_enabled=false`, and writes both
  approved price fields as null.

For the canonical branch, use the stricter #3859 behavior as the starting point, then
add tests that assert no legacy price, offer price, or order-ready state leaks into the
public overlay. Do not accept the #3858 implementation as-is.

## Telemetry and large-page disposition

- The #3859 change to `income-command-center.html` is a single navigation-link change
  from the legacy sales page to `products.html`; it does not retire the 74 KB page.
- The #3859 change to `public-interface-v3.html` replaces a 41 KB operational/public
  interface with a 27-line retirement notice. Its original main-branch content includes
  status/telemetry UI. Keep the original source/evidence recoverable and explicitly decide
  whether a separate non-buyer operations view is required before treating that UI as retired.
- #3858 also retires `production-mission-control.html`, which contains live production
  snapshot sections and legacy public showroom/funding links. The replacement for public
  buyers is the strict catalogue status; the underlying JSON production evidence remains
  separate and must not be marketed as independent verification or sales.
- The current Pages allowlist deliberately excludes these legacy pages, so they need not be
  deployed to keep source history intact. The public repository itself remains public.


## Additional default-branch exposure discovered after the first route union

A repository code-search pass found further active public surfaces outside the #3858/#3859
file sets. These are not covered by the current route union and must be dispositioned
before calling the public-surface audit complete:

```
contact.html
funding-proposal.html
first-revenue-launch.html
production-activation.html
income-action-center.html
showroom/public-production-board.html
showroom/income-first-client-pipeline.html
```

Source inspection confirmed that several of these pages currently contain live contact,
WhatsApp, UPI/payment, funding, or service-enquiry content. They are not included in the
three-file Pages allowlist, but their tracked Git files remain retrievable from a public
repository until separately retired or repository visibility/history is changed.

The same code-search pass found many generated corpus files containing repeated contact
and UPI identifiers, including `generated/book-001.md` and
`generated/research-paper-draft-001.md`. The inspected book file is approximately
223 KB and contains repeated contact/payment identifiers; the research draft also
contains contact/payment identifiers. These are draft/source artifacts, not admitted
commercial offers. Do not publish them through Pages. The generated-draft quarantine
workflow in #3861 tests Jekyll/Pages exclusion and the strict artifact allowlist; it does
not remove raw GitHub file access or purge historical Git blobs.

The #3861 sanitizer protects newly materialized text where it is invoked. It does not
retroactively redact every already-committed generated book, research draft, or existing
product page. Existing corpus handling therefore remains a separate audit/remediation item.

## Current public exposure boundary — precise wording

- Pages artifact isolation is a deploy-time control.
- `noindex`, `robots.txt`, and retired HTML notices are not repository access controls.
- A public repository exposes tracked files and Git history independently of Pages.
- Existing email, UPI, and phone identifiers found in source are not automatically classified
  as leaked credentials; they are contact/payment identifiers that require owner intent
  and exposure review. Do not publish their literal values in audit reports.
- Do not rewrite Git history or change repository visibility as part of this draft migration
  without a separate explicit, reviewed decision.


## Follow-up changes already staged on canonical PR #3862

The initial seven uncovered public routes have now been replaced on the canonical draft
branch with noindex retirement notices, with their original source retained in Git history:

```
contact.html
funding-proposal.html
first-revenue-launch.html
production-activation.html
income-action-center.html
showroom/public-production-board.html
showroom/income-first-client-pipeline.html
```

The public-interface smoke test now checks these routes for their retirement markers and
absence of legacy forms, email/WhatsApp, UPI/payment links, and old price flags. CI is still
the required independent check; source inspection alone is not a pass.
