#!/usr/bin/env python3
"""Regression checks for the canonical public customer-to-income path.

Run from the repository root: python3 tests/income_funnel_smoke.py
This checks repository source only; it does not prove Pages deployment, message
delivery, customer agreement, dispatch, payment, or revenue.
"""
from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

ROOT = Path(__file__).resolve().parents[1]


class LinksAndText(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.links: list[str] = []
        self.text: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "a":
            href = dict(attrs).get("href")
            if href:
                self.links.append(href)

    def handle_data(self, data: str) -> None:
        self.text.append(data)


def load(relative: str) -> tuple[str, LinksAndText]:
    path = ROOT / relative
    if not path.is_file():
        raise AssertionError(f"Missing required income-funnel page: {relative}")
    source = path.read_text(encoding="utf-8")
    parser = LinksAndText()
    parser.feed(source)
    parser.close()
    return source, parser


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def main() -> int:
    errors: list[str] = []

    try:
        index_source, index = load("index.html")
        offer_source, offer = load("first-paid-pilot-offer.html")
        sales_desk_source, sales_desk = load("showroom/global-product-sales-desk.html")
        enquiry_source, enquiry = load("writing-research-enquiry.html")
        showroom_source, showroom = load("showroom-public-interface.html")
        income_source, _ = load("income-action-center.html")
        outreach_source, outreach = load("global-client-outreach-workbench.html")
        pipeline_source, _ = load("income-client-pipeline.html")
        showroom_pipeline_source, _ = load("showroom/income-first-client-pipeline.html")
        services_page_source, _ = load("services-writing-research.html")
        sales_page_source, _ = load("writing-research-sales.html")
        public_sales_source, _ = load("showroom-public.html")
        service_enquiry_source, _ = load("services/writing-research-enquiry.html")
        global_sales_source, _ = load("showroom/global-product-sales-desk.html")
        public_v3_source, _ = load("public-interface-v3.html")
        income_first_source, _ = load("income-first.html")
        service_desk_source, _ = load("showroom/revenue-first-service-desk.html")
        pilot_desk_source, _ = load("showroom/first-client-pilot-desk.html")
        proposal_kit_source, _ = load("first-client-proposal-kit.html")
        income_client_desk_source, _ = load("income-client-outreach-desk.html")
    except (AssertionError, OSError, UnicodeError) as exc:
        print(f"INCOME FUNNEL SMOKE CHECK: FAILED\n- {exc}")
        return 1

    # One canonical entry page must point to the live offer, showroom and income workspace.
    for route in (
        "first-paid-pilot-offer.html",
        "showroom-public-interface.html",
        "income-action-center.html",
    ):
        if route not in [urlsplit(link).path for link in index.links]:
            errors.append(f"index.html is missing canonical route: {route}")

    offer_text = " ".join(offer.text)
    for phrase in ("₹999", "500 words", "scope", "payment terms", "not an order", "sale"):
        if phrase.casefold() not in offer_text.casefold() and phrase.casefold() not in offer_source.casefold():
            errors.append(f"Sales desk is missing clear offer/truth-boundary text: {phrase}")

    # The public commercial entry is one enquiry-only pilot, not a multi-package menu.
    if "<h2>Starter offers</h2>" in offer_source:
        errors.append("Canonical pilot page must not expose the retired multi-package starter menu")
    if "SRI-SVC-001" not in offer_source or "₹999" not in offer_source:
        errors.append("Canonical pilot page must identify the single SRI-SVC-001 ₹999 proposed enquiry")
    if "₹1,999" in offer_source or "₹2,999" in offer_source:
        errors.append("Canonical pilot page still exposes an unapproved additional package")
    pilot_section = offer_source.split("<h2>One pilot offer</h2>", 1)
    if len(pilot_section) != 2:
        errors.append("Canonical page must contain the single pilot-offer section")
    else:
        pilot_card_region = pilot_section[1].split("</section>", 1)[0]
        if pilot_card_region.count('<article class="offer">') != 1:
            errors.append("Canonical pilot section must contain exactly one service offer")
    if "₹1,999" in (ROOT / "products.html").read_text(encoding="utf-8") or "₹2,999" in (ROOT / "products.html").read_text(encoding="utf-8"):
        errors.append("Public products page must not expose unapproved additional packages")

    offer_urls = offer.links
    if not any(urlsplit(link).scheme == "mailto" for link in offer_urls):
        errors.append("Sales desk has no email enquiry action")
    if not any("wa.me/" in link for link in offer_urls):
        errors.append("Sales desk has no WhatsApp enquiry action")
    if not any(phrase in offer_source.casefold() for phrase in ("no order is placed", "no order is claimed", "does not create an order")):
        errors.append("Canonical offer must disclose that it does not create/claim an order")
    if not any(phrase in offer_source.casefold() for phrase in ("no message is sent automatically", "does not send email/whatsapp", "do not automatically send")):
        errors.append("Canonical offer must disclose that contact drafts are not automatically sent")

    # Outreach must use the same prices as the canonical first-client offer.
    # Editing is ₹999, website/blog copy is ₹2,999, and source-based research is ₹1,999.
    if "Source-linked Research Summary — proposed ₹1,999 pilot" not in outreach_source:
        errors.append("Outreach research-summary price must match the canonical ₹1,999 offer")
    if "Website / Blog Content — proposed ₹2,999 pilot" not in outreach_source:
        errors.append("Outreach website/blog price must match the canonical ₹2,999 offer")
    if "SRI-SVC-001" not in outreach_source or "proposed ₹999 pilot" not in outreach_source:
        errors.append("Outreach must identify the single SRI-SVC-001 proposed ₹999 pilot")

    # Legacy offers may remain documented for future review, but must not be selectable.
    if '<option disabled>Source-linked Research Summary' not in outreach_source:
        errors.append("Legacy research offer must be disabled in the public outreach selector")
    if '<option disabled>Website / Blog Content' not in outreach_source:
        errors.append("Legacy website-copy offer must be disabled in the public outreach selector")
    active_enquiry = enquiry_source.split('<section class="panel" id="starter-offers">', 1)
    if len(active_enquiry) != 2:
        errors.append("Enquiry page must expose a clearly scoped active pilot section")
    else:
        active_enquiry = active_enquiry[1].split("</section>", 1)[0]
        if "SRI-SVC-001" not in active_enquiry or "₹999" not in active_enquiry:
            errors.append("Enquiry page active offer must be SRI-SVC-001 at proposed ₹999")
        active_offer_cards = active_enquiry.split('<p class="notice">', 1)[0]
        if "₹1,999" in active_offer_cards or "₹2,999" in active_offer_cards:
            errors.append("Legacy offers must not appear as active enquiry offer cards")

    # Every public-facing sales surface must keep legacy candidates out of active choices.
    service_active = services_page_source.split('<section class="card"><h2>वर्तमान सक्रिय पायलट</h2>', 1)
    if len(service_active) != 2:
        errors.append("Writing & Research Services page is missing the active pilot section")
    else:
        active_service_cards = service_active[1].split('<p class="note">', 1)[0]
        if "₹1,999" in active_service_cards or "₹2,999" in active_service_cards:
            errors.append("Writing & Research Services page exposes an unverified package as active")
    if "Pilot B" in sales_page_source or "Pilot C" in sales_page_source:
        errors.append("Writing sales page still exposes unverified Pilot B/C cards")
    if "Proposed · Web copy" in public_sales_source or "Proposed · Research" in public_sales_source:
        errors.append("Public showroom still exposes unverified web/research offers")
    if 'data-offer="research-summary"' in service_enquiry_source or 'data-offer="website-blog"' in service_enquiry_source:
        errors.append("Secondary services must not appear as active cards on the service enquiry page")
    if 'data-service="Website / Blog Content"' in global_sales_source or 'data-service="Research Summary"' in global_sales_source:
        errors.append("Global product sales desk still exposes inactive service actions")
    if "₹2,999</strong>" in public_v3_source or "₹1,999</strong>" in public_v3_source:
        errors.append("Public interface v3 still exposes inactive priced service cards")
    if "तीन सीमित paid-pilot सेवाएँ" in public_v3_source:
        errors.append("Public interface v3 still describes three active pilots")
    if "bilingual web-content sample, cited research summary" in income_client_desk_source:
        errors.append("Income sprint still prepares samples for inactive services")
    if "₹1,999</div>" in income_first_source or "₹2,999</div>" in income_first_source:
        errors.append("Income-first page still exposes inactive priced service cards")
    if "Research Summary — proposed ₹1,999 pilot" in service_desk_source or "Website / Blog Content — proposed ₹2,999 pilot" in service_desk_source:
        errors.append("Revenue-first service desk still offers inactive services")
    if 'data-pick="Research Summary"' in pilot_desk_source or 'data-pick="Website / Blog Content"' in pilot_desk_source:
        errors.append("First-client pilot desk still has selectable unverified offers")
    if 'value="Article / Website Copy"' in proposal_kit_source or 'value="Source-based Research Brief"' in proposal_kit_source:
        errors.append("Proposal kit still allows unverified packages to be selected")

    if '<option>Bilingual content adaptation</option>' in sales_page_source:
        errors.append("Writing sales page still allows an unverified bilingual adaptation choice")
    if '<option>अन्य digital product/service</option>' in income_first_source:
        errors.append("Income-first page still allows an unapproved custom service choice")
    if '<option>₹2,999 — Article / website copy</option>' in income_client_desk_source or '<option>₹1,999 — Source-based research brief</option>' in income_client_desk_source:
        errors.append("Income client outreach desk still allows unverified packages to be selected")

    # The income tracker must support a portable backup without presenting local entries as verified payments.
    for marker in ('id="export"', 'CSV प्रमाण-बैकअप डाउनलोड करें', 'exported_at_utc',
                   'new Uint8Array([0xEF,0xBB,0xBF])',
                   'not independently verified'):
        if marker.casefold() not in income_source.casefold():
            errors.append(f"Income Action Center is missing backup/truth-boundary marker: {marker}")

    # The client pipeline must not count work-stage labels as proof of payment.
    for marker in (
        'id="paymentStatus"',
        'id="paymentRef"',
        "const hasPaymentProof=x=>x.paymentStatus==='Payment received — reference recorded'&&String(x.paymentRef||'').trim().length>0",
        "q('p').textContent=data.filter(hasPaymentProof).length",
        "q('r').textContent='₹'+data.filter(hasPaymentProof).reduce",
        "Number(x.amount)>0",
        "const validImportedRecord=x=>",
        "!validImportedRecord(x)||ids.has(x.id)",
        "Invalid payment records and duplicate IDs will be skipped.",
    ):
        if marker.casefold() not in pipeline_source.casefold():
            errors.append(f"Client pipeline is missing payment-evidence gate: {marker}")
    if "q('p').textContent=data.filter(x=>paid.includes(x.stage)).length" in pipeline_source:
        errors.append("Client pipeline must not count paid jobs from stage labels alone")

    # The current showroom income pipeline must be included in the smoke gate.
    # Check its duplicate guard, local-only storage boundary, and honest payment/contact labels.
    for marker in (
        "function normalizeContact(v)",
        "function normalizeOrg(v)",
        "const duplicate=contactKey?leads.find",
        "normalizeContact(x.contact)===contactKey",
        "normalizeOrg(x.org)===orgKey",
        "x.service===record.service",
        "if(duplicate)",
        "localStorage.setItem(key,JSON.stringify(leads))",
        "अलग device पर अपने-आप sync नहीं होगा",
        "संदेश अपने-आप नहीं भेजा जाता",
        'id="paymentRef"',
        "x.stage==='Payment verified'",
        "Number(x.amount)>0",
    ):
        if marker.casefold() not in showroom_pipeline_source.casefold():
            errors.append(f"Current showroom income pipeline is missing duplicate/payment/truth-boundary control: {marker}")
    # Payment guidance must remain consent-first and must not prefill an amount.
    offer_lower = offer_source.casefold()
    if "payment — only after written agreement" not in offer_lower:
        errors.append("Canonical offer must label payment as occurring only after written agreement")
    if "पहले लिखित सहमति" not in offer_source:
        errors.append("Canonical offer must explain written consent before payment")
    upi_links = [link for link in offer_urls if urlsplit(link).scheme == "upi"]
    if not upi_links:
        errors.append("Canonical offer must expose the documented UPI payment-intent link")
    elif any("am" in parse_qs(urlsplit(link).query) for link in upi_links):
        errors.append("UPI payment intent must not prefill an amount before written agreement")
    if "paypal" not in offer_lower or "transaction reference" not in offer_lower:
        errors.append("Canonical offer must include PayPal guidance and transaction-reference follow-up")
    if "does not" not in offer_lower or "process payments" not in offer_lower:
        errors.append("Canonical offer must disclose that the static page does not process payments")

    enquiry_text = " ".join(enquiry.text)
    for phrase in ("WhatsApp", "लिखित", "भुगतान"):
        if phrase.casefold() not in enquiry_text.casefold() and phrase.casefold() not in enquiry_source.casefold():
            errors.append(f"Enquiry page is missing service/pricing/process text: {phrase}")
    if "mailto:" not in enquiry_source or "wa.me/" not in enquiry_source:
        errors.append("Enquiry page must provide email and WhatsApp draft actions")
    if "अपने-आप कोई संदेश नहीं भेजता" not in enquiry_source and "अपने आप कोई संदेश नहीं भेजता" not in enquiry_source:
        errors.append("Enquiry page must state that messages are not sent automatically")

    showroom_text = " ".join(showroom.text)
    if "Public Showroom" not in showroom_text:
        errors.append("Public showroom title/content is missing")
    if "dispatch" not in showroom_source.casefold():
        errors.append("Public showroom must expose dispatch state")

    if errors:
        print("INCOME FUNNEL SMOKE CHECK: FAILED")
        for error in errors:
            print(f"- {error}")
        return 1

    print("INCOME FUNNEL SMOKE CHECK: PASS")
    print("Canonical entry, one scoped pilot enquiry, email/WhatsApp draft routes, CSV tracker backup, and no-false-sale disclosures are present.")
    print("This source-level gate does not verify live message delivery, customer acceptance, dispatch, payment, or deployed Pages output.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
