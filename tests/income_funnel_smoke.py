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
        catalog_source, catalog = load("products.html")
        offer_source, offer = load("first-paid-pilot-offer.html")
        sales_desk_source, sales_desk = load("showroom/global-product-sales-desk.html")
        enquiry_source, enquiry = load("writing-research-enquiry.html")
        showroom_source, showroom = load("showroom-public-interface.html")
        income_source, _ = load("income-action-center.html")
        outreach_source, outreach = load("global-client-outreach-workbench.html")
        pipeline_source, _ = load("income-client-pipeline.html")
        showroom_pipeline_source, _ = load("showroom/income-first-client-pipeline.html")
    except (AssertionError, OSError, UnicodeError) as exc:
        print(f"INCOME FUNNEL SMOKE CHECK: FAILED\n- {exc}")
        return 1

    # The buyer front door now exposes only the fail-closed product catalogue.
    index_routes = [urlsplit(link).path for link in index.links]
    if index_routes != ["products.html"]:
        errors.append(f"index.html must link only to products.html; found: {index_routes}")
    for retired_route in (
        "first-paid-pilot-offer.html",
        "showroom-public-interface.html",
        "income-action-center.html",
        "public-interface-v3.html",
        "supreme-clean-showroom.html",
    ):
        if retired_route in index_routes:
            errors.append(f"Buyer entry must not expose legacy/internal route: {retired_route}")
    if "अभी 0 autonomous offers बिक्री के लिए स्वीकृत हैं" not in index_source:
        errors.append("index.html must disclose that zero autonomous offers are approved")
    if "<form" in index_source.casefold() or any("enquiry" in route.casefold() or "payment" in route.casefold() for route in index_routes):
        errors.append("Buyer entry must not collect enquiries or payment before privacy/delivery gates pass")

    # The public catalogue itself must be fail-closed and must not expose old draft prices.
    for marker in (
        "0 approved autonomous offers",
        "अभी कोई उत्पाद स्वचालित बिक्री के लिए प्रमाणित नहीं है",
        "ग्राहक enquiry और भुगतान मार्ग बंद हैं",
    ):
        if marker.casefold() not in catalog_source.casefold():
            errors.append(f"Public catalogue is missing fail-closed status marker: {marker}")
    for draft_price in ("₹499 proposed", "₹999 proposed", "₹1,499 proposed", "₹1,999 proposed", "₹2,999 proposed"):
        if draft_price.casefold() in catalog_source.casefold():
            errors.append(f"Unapproved proposed price remains in public catalogue: {draft_price}")
    if "writing-research-enquiry.html" in catalog_source:
        errors.append("Public catalogue must not reopen enquiry before privacy/deletion readiness")

    # Legacy direct offer and enquiry URLs are retired; neither may collect data
    # or expose draft prices/contact CTAs while privacy and delivery gates remain open.
    for retired_route, source in (
        ("first-paid-pilot-offer.html", offer_source),
        ("writing-research-enquiry.html", enquiry_source),
    ):
        if "यह पुराना सेवा-पृष्ठ अब सक्रिय नहीं है" not in source:
            errors.append(f"{retired_route} must display the retirement notice")
        for forbidden in ("<form", "wa.me/", "mailto:", "₹999", "₹1,999", "₹2,999"):
            if forbidden.casefold() in source.casefold():
                errors.append(f"{retired_route} still exposes a retired offer/enquiry element: {forbidden}")

    # Outreach must use the same prices as the canonical first-client offer.
    # Editing is ₹999, website/blog copy is ₹2,999, and source-based research is ₹1,999.
    if "Source-linked Research Summary — proposed ₹1,999 pilot" not in outreach_source:
        errors.append("Outreach research-summary price must match the canonical ₹1,999 offer")
    if "Website / Blog Content — proposed ₹2,999 pilot" not in outreach_source:
        errors.append("Outreach website/blog price must match the canonical ₹2,999 offer")
    if "Hindi/English Writing & Editing — proposed ₹999 pilot" not in outreach_source:
        errors.append("Outreach editing price must match the canonical ₹999 offer")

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
    # Legacy public showroom and sales-desk routes must not expose unapproved offers.
    for route, source, marker in (
        ("showroom/global-product-sales-desk.html", sales_desk_source, "पुराना Global Product Sales Desk निष्क्रिय है"),
        ("showroom-public-interface.html", showroom_source, "पुराना public showroom interface निष्क्रिय है"),
    ):
        if "noindex,nofollow" not in source.casefold() or marker.casefold() not in source.casefold():
            errors.append(f"{route} must be a noindex retirement notice")
        for forbidden in ("<form", "wa.me/", "mailto:", "₹999", "₹1,999", "₹2,999", "upi://pay", "paypal.me/"):
            if forbidden.casefold() in source.casefold():
                errors.append(f"{route} still exposes an unapproved commercial control: {forbidden}")

    if errors:
        print("INCOME FUNNEL SMOKE CHECK: FAILED")
        for error in errors:
            print(f"- {error}")
        return 1

    print("INCOME FUNNEL SMOKE CHECK: PASS")
    print("Buyer entry, fail-closed public catalogue, privacy-first enquiry closure, legacy funnel source regression, and payment-evidence controls are present.")
    print("This source-level gate does not verify live message delivery, customer acceptance, dispatch, payment, or deployed Pages output.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
