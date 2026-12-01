# Product-only portfolio reset — 2026-12-01

## Decision

SRI's public-facing platform is a commercial delivery system, not a general-purpose social network, idea archive, research exhibition, or collection of unfinished demos.

The public catalogue may contain only digital products, tools, and AI-enabled services that pass the buyer-need and commercial-readiness gates below. The target market is organisations and laboratories in India and internationally, including government, non-government, and private institutions. Geographic reach is an ambition, not a claim of existing customers, coverage, or delivery capacity.

## The buyer-first rule

A product candidate is eligible only when there is evidence that its intended buyer already purchases or uses the same category of digital product, tool, or AI service and has a specific unmet need that SRI can satisfy better.

Evidence must identify:
- the buyer segment and organisation type;
- the existing product/tool/service category already in use or purchased;
- the concrete workflow, quality, speed, reliability, privacy, or cost problem;
- the buyer's requested outcome and acceptance criteria;
- the source and date of the evidence, plus the basis on which it may be used.

Do not infer a buyer need from a broad industry trend, scraped personal profile, social follower count, or an AI-generated score. Do not send unsolicited messages or import personal contact data without an appropriate source, lawful basis, and human review. This policy does not authorise third-party contact.

## Public-catalogue admission gates

Every listing must have a versioned product passport containing:

1. **Buyer and problem:** exact institutional buyer type, current substitute, and documented need.
2. **Deliverable:** concrete output, supported formats, scope, exclusions, and acceptance criteria.
3. **Capability truth:** distinguish a static template, browser-local tool, scripted utility, connected AI feature, and human-delivered service. Never label a template as AI.
4. **Quality:** reproducible test cases, representative benchmark, error handling, accessibility/security checks appropriate to the product, and a human quality review where required.
5. **Commercial terms:** one reconciled price, currency, scope, delivery time, revision/support limits, cost-to-serve, and refund/cancellation terms.
6. **Operational readiness:** delivery process, capacity, versioning, support owner, incident path, and rollback.
7. **Privacy and rights:** data minimisation, explicit consent where needed, retention/deletion path, source/licence/IP review, and no exposure of secrets or customer evidence.
8. **Evidence state:** separate prototype, tested, pilot-ready, offered, ordered, paid, delivered, and customer-accepted states. A workflow run, catalogue record, enquiry, quote, or customer screenshot alone is not a sale or independent verification.

A listing that fails any mandatory gate is not publicly offered as a ready product. It may remain in a private work queue only if it has a specific route to close the gap.

## Portfolio disposition

Use four mutually exclusive dispositions for every existing page, file, tool, workflow, dataset, and service record:

- **KEEP — Commercial:** passes all public-catalogue gates and has a named buyer segment and deliverable.
- **KEEP — Internal infrastructure:** required to create, secure, test, deliver, support, account for, or protect commercial products. Keep it out of the public product catalogue.
- **REWORK / PRIVATE:** potentially useful, but capability, buyer demand, quality, cost, privacy, licensing, or delivery is not yet proven. Hide it from public product navigation until it passes.
- **ARCHIVE / REMOVE:** duplicate, abandoned, unrelated, misleading, superseded, or unsupported material with no dependency or retention reason. First remove it from public navigation and scheduled production; only delete source after dependency, retention, backup, and rollback checks.

A non-commercial internal control is not automatically waste. Security, consent, privacy, payment reconciliation, audit evidence, quality control, deployment controls, and backups are platform prerequisites and must not be deleted merely because customers do not buy them directly.

## Current known portfolio snapshot

This is a preliminary source inspection, not a complete repository or cross-repository inventory:

- The public public-interface-v3.html currently exposes social-channel placeholders, social hub/account navigation, research and archive links, education-suite links, platform-charter links, progress/automission dashboards, and an eight-tool section. These are not all commercial products; several are navigation placeholders, internal operations, research/archive material, or prototype tools.
- README-described tools include SRI-WRITE-006 (browser-local writing/research deliverable scaffold), SRI-WRITE-007 (template-based bilingual website-copy starter), SRI-PRES-002 (text rehearsal/cue tool), a browser-local Production Control Centre, and a browser-local Product Release Pack Builder. Their current descriptions explicitly limit or disclaim connected AI, publishing, payment, independent research, or sales functions. They must not be presented as production AI services or fully validated commercial products.
- SRI-SVC-001 Hindi/English Writing & Research is a proposed ₹999 pilot with a 500-word cap, proposed two-working-day turnaround, and one consolidated revision. It is a candidate offer, not proof of a paid order, completed delivery, customer acceptance, or independently verified income. Its scope, price consistency, enquiry persistence, privacy lifecycle, and live delivery process still require validation before scaling.
- Existing public enquiry and payment-evidence systems are not the same as an order, payment, delivery, or customer acceptance. Keep these controls internal and preserve their privacy/security safeguards while testing them.

## Immediate operating sequence

1. Freeze new public catalogue expansion and new speculative tool creation.
2. Inventory all public entry points, catalogue feeds, product manifests, social/channel placeholders, scheduled generation workflows, and linked repositories.
3. For every entry, record its source path, dependencies, public visibility, commercial disposition, buyer evidence, capability type, and deletion/retention risk.
4. Remove non-commercial and unready items from public navigation/catalogue through a reviewable, reversible change; do not delete their source during the first pass.
5. Retain only the small set of offers that pass all admission gates. If none passes, show no false ready-product catalogue; show a clearly labelled pilot enquiry route instead.
6. Test the resulting public experience on mobile and desktop, check every link and form, verify that no placeholder channel or unsupported AI/sales claim remains, and keep the change in a draft pull request until checks pass.
7. Only after the inventory and dependency review, propose source deletion in a separate change with a file-by-file manifest and rollback reference.

## Non-negotiable safeguards

- No production database migrations, customer-data deletion, payment changes, external contact, outbound publishing, or third-party commitments as part of catalogue cleanup.
- No mass deletion based on filenames, folder names, workflow counts, or AI classification alone.
- Preserve audit history and evidence needed for accounting, customer rights, security, legal compliance, and incident recovery.
- Never expose private payment details, customer contact data, credentials, tokens, or transaction evidence in public pages or commits.
- Report verified buyer demand, paid orders, delivered work, and accepted outcomes separately. Never convert targets or generated artifacts into revenue claims.

## Success measure

The public platform becomes a small, clear, trustworthy storefront backed by a private, efficient production system: each public listing solves a documented existing-buyer problem, produces a testable deliverable, meets a measurable quality bar, has a sustainable lower total cost, and can be delivered repeatedly without unsupported claims.
