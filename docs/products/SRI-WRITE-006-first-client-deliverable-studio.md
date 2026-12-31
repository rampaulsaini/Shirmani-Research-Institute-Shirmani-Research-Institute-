# SRI-WRITE-006 — First Client Deliverable Studio

**Status:** browser-local enquiry-drafting prototype; not commercially ready  
**Source audited:** `products/concrete/SRI-WRITE-006-first-client-deliverable-studio.html`  
**Audit basis:** static source inspection only; browser execution and acceptance tests have not been performed.

## Verified features in the current HTML

- Service selection with three displayed pilot-package descriptions and a custom-scope option.
- Enquiry form fields for service, goal, topic, language, word limit, preferred deadline, budget, optional contact, and sources / requirements.
- Native required validation on the goal and topic fields.
- Generates a plain-text enquiry draft from the entered fields.
- Displays the generated text using `textContent`.
- Copy action attempts the Clipboard API and provides manual-copy guidance if clipboard access is unavailable or fails.
- TXT export uses a browser-generated Blob and temporary object URL.
- Reset clears the form and restores the initial output message.
- Self-contained HTML with inline CSS and JavaScript; no build step is evident in this file.

## Explicit limitations verified by source inspection

- No connected LLM or automatic research.
- No independent fact verification or citation verification.
- No structured research-report generator or completed customer deliverable.
- No audience, constraints, or revision-allowance form fields.
- No release checklist or checklist counter.
- No print / Save PDF control is present in the current HTML.
- No server persistence, CRM, email/WhatsApp sending, invoicing, checkout, or payment processing is present.
- The page does not record orders, payment settlement, delivery acceptance, or customer feedback.
- Displayed pilot prices and package descriptions are not proof of owner-approved final commercial terms. Other SRI materials have shown inconsistent package/price descriptions; do not quote, publish, or alter prices until one canonical owner-approved schedule exists.

## Reproducible manual acceptance test plan

Run only in a local or approved review environment. Do not enter real customer data or secrets.

Use a fixed synthetic test brief:
- Service: Research Summary
- Goal: Prepare a concise overview of website security for a small business
- Topic: Website Security for Small Businesses
- Language: Hindi
- Word limit: 800 words
- Deadline: leave blank
- Budget: 999
- Contact: qa@example.invalid
- Sources / requirements: one public test URL

| ID | Test | Expected result | Status |
|---|---|---|---|
| WR006-T01 | Submit with Topic empty | Native required validation blocks submission | NOT RUN |
| WR006-T02 | Submit with Goal empty | Native required validation blocks submission | NOT RUN |
| WR006-T03 | Submit complete fixed brief | Draft contains every field and enquiry-not-order wording | NOT RUN |
| WR006-T04 | Leave optional fields blank | Draft uses the stated fallback text | NOT RUN |
| WR006-T05 | Copy with clipboard permission | Clipboard receives generated draft; visible result does not falsely claim success on failure | NOT RUN |
| WR006-T06 | Copy with clipboard unavailable/denied | Manual-copy guidance is displayed | NOT RUN |
| WR006-T07 | Download TXT | Browser downloads a readable UTF-8 text file | NOT RUN |
| WR006-T08 | Reset after generation | Fields and output return to initial state | NOT RUN |
| WR006-T09 | Enter HTML-like text in fields | Text is displayed as text, not executed as markup | NOT RUN |
| WR006-T10 | Inspect browser network activity | No form content is transmitted to an unapproved external endpoint | NOT RUN |
| WR006-T11 | Test mobile and desktop viewports | Form remains readable and operable without horizontal overflow | NOT RUN |
| WR006-T12 | Test supported browsers and keyboard-only operation | Controls work and focus is visible/usable | NOT RUN |

## Release and commercial-readiness gates

Passing the manual tests is necessary but not sufficient. Before any commercial-ready claim:
1. Record repeatable test evidence, browser/device versions, and defects.
2. Confirm a real customer-ready output can be produced with documented human fact-checking and source-rights review.
3. Approve one canonical scope, language, word limit, turnaround, revision policy, exclusions, support/refund terms, and price.
4. Verify a workable enquiry → written quote/approval → payment proof → delivery → acceptance/support process.
5. Complete privacy, security, accessibility, and customer handoff review.
6. Obtain owner approval before publication, pricing changes, customer contact, checkout/payment setup, or production deployment.

**Classification:** PROTOTYPE. The HTML is an enquiry-drafting tool, not a connected sales system or an automated research service.
