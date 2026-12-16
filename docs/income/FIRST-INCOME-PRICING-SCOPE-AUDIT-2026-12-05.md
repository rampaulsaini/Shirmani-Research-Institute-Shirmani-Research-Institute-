# First-income offer consistency audit — 2026-12-05

## Purpose

Record the current contradictions across active SRI writing/research sales surfaces before any customer quote is sent. This is an audit record, not approval of a price, a commercial commitment, or evidence of a sale.

## Inspection basis

The following files were fetched from the repository default branch on 2026-12-05:

| File | Displayed proposed price / scope | Finding |
|---|---|---|
| `services-writing-research.html` | Editing ₹999 / up to 500 words; Article/Web Copy ₹2,999 / up to 1,000 words; Research Brief ₹1,999 / 800–1,200 words, up to 3 sources | Main service page; labels rates indicative/proposed |
| `first-paid-pilot-offer.html` | ₹999 / up to 500 words, one language, one revision, target 2 working days | Separate pilot scope; explicitly says proposed |
| `showroom/writing-research-service.html` | ₹999 / 800–1,200 words or equivalent agreed brief; target 2 business days; up to 3 sources | Broad pilot scope conflicts with 500-word pilot |
| `editing-proofreading-sample.html` | ₹499 / up to 700 words | Conflicts with main page and pilot |
| `income-outreach-kit.md` | Editing ₹499 / 700 words; Article ₹999 / 1,000 words; Research ₹1,499 / 800–1,200 words, 3–5 sources | Contains a pricing consistency rule, but menu conflicts with current main page |
| `revenue/first-client-revenue-execution-pack.md` | Writing polish ₹499 / 800 words; Research ₹1,499 / up to 5 sources; Website/blog draft ₹999 / 1,000 words | Scope differs from outreach kit and main page |
| `institutional-outreach-kit.html` | Editing ₹499; Article ₹999; Research ₹1,499 | Draft generator still embeds legacy menu |
| `showroom/revenue-quote-calculator.html` | Editing ₹499; Article ₹999; Research ₹1,499; content pack ₹2,999; estimate scales by word count | Calculator values do not match main service menu; formula can create misleading estimates outside defined scope |

## Confirmed conclusions

1. No single price/scope menu is consistently represented across these active surfaces.
2. All reviewed prices are described as proposed/indicative or draft; none is proof of customer acceptance, an order, or realised revenue.
3. The quote calculator's linear per-word estimate is not a validated pricing rule and must not be treated as a binding quote.
4. The enquiry forms and draft generators do not themselves prove that a message was sent, an order accepted, or payment received.
5. Historical records should remain intact. Do not silently rewrite historical snapshots or claim retrospective approval.

## Commercial safety gate

Until an authorised canonical offer is chosen:

- Do not send a fixed-price quote copied from any one page.
- Do not accept payment against a scope that has not been confirmed in writing.
- Use a custom-scope enquiry only; explicitly mark the price as “to be confirmed after brief review”.
- Confirm deliverable, language, word/section limit, source limits, exclusions, deadline, revision count, payment timing, cancellation/refund terms, and final amount in writing.
- Start production only after the scope and payment terms are agreed.
- Record payment as PAID only after checking the actual transaction evidence.

## Recommended next implementation (not applied in this audit)

1. Select one canonical entry-level service and define exact measurable scope.
2. Select whether the three-service menu is retained or whether the pilot is the only public offer.
3. Approve exact prices and turnaround times explicitly.
4. Make one canonical data source or content block authoritative for all active sales pages, outreach generators, and quote tools.
5. Remove unsupported linear per-word pricing; calculator should produce a draft quote only within approved scope or route to manual review.
6. Add automated consistency checks that fail when price/scope values diverge across active files.
7. Run link, HTML, form, and smoke tests on the branch before any merge or deployment.

## Not performed

- No live sales page was changed by this audit.
- No price was approved or changed.
- No customer, prospect, or third party was contacted.
- No tender, application, or proposal was submitted.
- No paid service, deployment, or infrastructure upgrade was initiated.
- No payment or income is claimed.

## Decision required before public alignment

The owner must approve the canonical offer(s), exact price(s), word/source limits, turnaround, revision count, and payment/cancellation terms. Until then, preserve the current public pages and use custom-scope review only.
