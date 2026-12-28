# SRI-WEB-001 — Review-Branch QA Notes

**Date:** 2026-12-28  
**Branch:** `sri-web-001-qa-fixes-2026-12-28`  
**Base:** `main`  
**Status:** Source-level patch committed; browser QA NOT RUN; not approved for sale or release.

## Scope of this change

This review-branch change is intentionally narrow:

1. The generated standalone website now shows a Hindi fallback message when the services list is empty.
2. The generated website and live preview show a WhatsApp contact button only when the normalized number contains 10–15 digits.
3. Invalid-length numbers now receive a clear prompt to enter 10–15 digits including the country calling code.

No public price, offer, catalogue status, hosting, backend, payment, enquiry storage, or production deployment was changed.

## Source-level checks completed

- Confirmed the source file is present and readable.
- Confirmed the existing HTML escaping helper is used for user-entered text inserted into generated markup.
- Confirmed the empty-services fallback exists in both generated output and preview.
- Confirmed the WhatsApp length bound (10–15 digits) exists in generated output and preview.
- Confirmed the preview WhatsApp link retains `target="_blank"` and `rel="noopener"`.

These are source inspections only, not execution or browser test results.

## Required manual QA before any commercial claim

- [ ] Open the product on a current Android mobile browser.
- [ ] Open the product on a desktop browser.
- [ ] Test empty services; verify the fallback is visible in preview and downloaded HTML.
- [ ] Test one service and multiple services; verify rendering and line breaks.
- [ ] Test business names/about text containing `< > & " '`; verify they render as text, not markup.
- [ ] Test WhatsApp numbers with 9, 10, 15 and 16 digits; verify button appears only for 10–15 digits.
- [ ] Verify a valid WhatsApp link opens the expected destination and prefilled text.
- [ ] Download the HTML, open it offline, and verify layout and content.
- [ ] Test Clipboard on a supported secure context and verify fallback message when unavailable.
- [ ] Check keyboard navigation, visible focus, labels, contrast, and narrow-screen overflow.
- [ ] Obtain owner review of the exact deliverable, limitations, support terms, and approved price.

## Known limitations

- The number-length check does not prove that a phone number is assigned, reachable, or valid for WhatsApp.
- The output remains a static HTML file; hosting/domain, backend enquiry capture, database, analytics, login, payment, and automated support are not included.
- Language selection is not implemented; generated pages declare Hindi.
- No independent customer acceptance, security audit, accessibility audit, or cross-browser execution evidence exists.

## Release gate

Do not label this product Commercial-Ready, publish a paid offer, quote unapproved pricing, or create buyer prospect lists until manual QA is completed and the owner approves the exact scope and commercial terms.
