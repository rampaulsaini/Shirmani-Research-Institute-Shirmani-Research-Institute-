# SRI Google Play Readiness — Public App

**Status:** Preparation checklist only  
**Related app PR:** #4020  
**Last reviewed:** 24 December 2026  
**Release status:** NOT RELEASED — this is not a Play Console submission or approval.

## Verified repository facts

- The proposed app entry is `sri-public-app.html`; the root page redirects to it.
- `manifest.webmanifest` declares a standalone PWA and references raster PNG icons at 192×192 and 512×512, plus the scalable SVG icon.
- Both PNG icon files are committed in this branch at `icons/sri-app-192.png` and `icons/sri-app-512.png`; `sw.js` includes both in the app-shell precache list. This verifies repository presence and references, not installability or final artwork quality on a device.
- The app does not claim customer accounts, in-app checkout, order tracking or automated fulfilment.
- The enquiry form has a separate API submission path and consent checkbox. The privacy notice describes enquiry fields, API/database processing and technical logs.
- PR #4020 remains a draft and is not merged or deployed.

## Work required before any Play Store release

### 1. Finish and verify the public web app
- [ ] Review and merge PR #4020 only after owner approval.
- [ ] Deploy through the approved GitHub Pages process; confirm the public URL serves the app over HTTPS.
- [ ] Test every in-app link and enquiry path on a real Android device.
- [ ] Test fresh install, update, offline launch, cache refresh and uninstall.
- [ ] Confirm service-worker scope and offline fallback behave as intended.
- [ ] Confirm the privacy notice matches actual API/database access, retention, deletion handling, processors and contact route.

### 2. Prepare install and store artwork
- [x] Add 192×192 and 512×512 PNG app icons to the repository and reference them in the manifest and service-worker precache. Device rendering still requires testing.
- [ ] Create the Play Store 512×512 high-resolution icon and required feature graphic/screenshots to current Play Console specifications.
- [ ] Validate manifest installability and Lighthouse/PWA diagnostics on the deployed HTTPS origin.

### 3. Choose an Android packaging route
- [ ] Decide between a Trusted Web Activity (TWA) wrapper and a native/hybrid Android app. A TWA is appropriate only if the deployed website is stable, HTTPS-enabled and passes Digital Asset Links verification.
- [ ] If using TWA, configure the final production origin, Android application ID, signing key, `/.well-known/assetlinks.json`, and Bubblewrap/build configuration.
- [ ] Build a signed Android App Bundle (AAB), retain signing credentials securely, and test the bundle on supported Android devices.
- [ ] Never commit signing keys, keystores, passwords, service credentials or private tokens to Git.

### 4. Organization account and public identity
- [ ] Before creating a Play Console organization account, confirm the legal organization identity, D-U-N-S record, payments profile and matching legal details.
- [ ] Review exactly which legal name, address, developer email and phone Google will display publicly.
- [ ] Do not use a fabricated address, borrowed identity, false D-U-N-S record or unapproved home-address disclosure.
- [ ] Obtain the owner's explicit approval of public-facing legal/contact details before account registration or verification.

### 5. Policy and store declarations
- [ ] Complete the Play Console Data safety form from verified data flows, including the enquiry API and hosting/database providers.
- [ ] Confirm the privacy policy URL is public, stable and consistent with actual data practices.
- [ ] Complete app access, target audience, content rating, ads, permissions and other declarations truthfully.
- [ ] Provide accurate store description and screenshots; do not claim features that are not implemented.
- [ ] Check current Play Console testing, production-access and target API requirements at submission time.

## Release gates

A successful GitHub workflow is not proof of device installability, a valid AAB, Play policy compliance, organization verification or store approval.

**No release is authorized by this checklist.** Publishing, account registration, public disclosure of legal address/contact details, signing, production deployment and Play Console submission require the relevant explicit owner approval.

## Additional public-contact and enquiry checks

- The writing/research enquiry page currently contains fixed email and WhatsApp destinations in its email-draft and WhatsApp-draft actions. Before merge or public release, the owner must confirm that both are approved SHIRMANI business contact channels and intended for public display. This checklist intentionally does not reproduce those contact details.

- The linked first-client pilot page contains fixed external contact and payment instructions, including UPI, PayPal and a hosted payment link. These are external destinations, not an in-app checkout. Before merge or release, the owner must verify control/ownership, recipient identity, amount and terms, and explicitly approve public display of each destination. A link opening or a processor page is not proof of payment, order acceptance or settled income.

- The enquiry form posts submitted name, email, phone, service and brief fields to the configured Render API endpoint only after the consent checkbox is selected. The API response is displayed as received only when the endpoint returns success; an enquiry is not an order, payment or settled income.
- Before release, verify the live endpoint, authenticated inbox access, retention/deletion handling, and that the privacy notice matches the deployed API behavior. A code-level endpoint reference alone is not proof that the live service is operational or correctly secured.

## Current blockers

1. App PR is draft/unmerged/unreleased.
2. Android device installation/offline tests are not evidenced.
3. PWA PNG icons are committed and referenced; Play Store listing artwork (high-resolution store icon, feature graphic and screenshots) is not evidenced.
4. No signed AAB is evidenced.
5. Play Console organization account and D-U-N-S verification are not evidenced.
6. Public legal address/contact disclosure decision is pending.
7. Fixed contact and external payment destinations on the linked pilot page need owner verification and explicit public-display approval; no payment settlement or receipt verification is evidenced.
