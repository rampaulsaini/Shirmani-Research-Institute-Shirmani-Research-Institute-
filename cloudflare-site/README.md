# SHIRMANI income-first static storefront

This folder is intentionally a small, static, commercial-service landing page for Cloudflare Pages Free.

## Why it is separate

The main repository contains roughly 30,845 tracked files and multiple gigabytes of generated/product assets. Cloudflare Pages Free has a 20,000-file-per-site limit and a 25 MiB per-file limit. Do not deploy the repository root.

## Cloudflare Pages settings

After this pull request is reviewed and merged, connect this GitHub repository in the Cloudflare dashboard:

- Product: Workers & Pages → Create application → Pages → Connect to Git
- Repository: `rampaulsaini/Shirmani-Research-Institute-Shirmani-Research-Institute-`
- Production branch: `main`
- Root directory: `cloudflare-site`
- Build command: leave empty (static HTML only)
- Build output directory: `.`
- Build system: no framework / static HTML
- Use the free plan only. Do not enable paid add-ons, Workers Paid, or billing upgrades.
- First verify on the free `.pages.dev` hostname. Do not change `shirmani.com` DNS during this setup.

Cloudflare account creation, GitHub authorization, project creation, and deployment cannot be completed from this repository alone. No Cloudflare credentials or account access are stored here.

## Scope and safety

- One small HTML file; no server, database, paid API, or Render dependency.
- WhatsApp and email links open a draft on the visitor's device. They do not send messages automatically.
- No enquiry is stored, no order is created, and no payment is processed by this page.
- The ₹999 pilot is a proposed price, not a guaranteed or accepted quote.
- Confirm scope, deliverables, deadline, revisions, and payment terms in writing before work starts.
- Never publish secrets or ask customers for OTPs, PINs, passwords, or bank credentials.

## Validation

Run:

```bash
python3 scripts/validate_cloudflare_site.py
```
