#!/usr/bin/env python3
"""Regression checks for the single public pilot enquiry and internal income-evidence controls."""
from __future__ import annotations

import json
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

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
        raise AssertionError(f"Missing required page: {relative}")
    source = path.read_text(encoding="utf-8")
    parser = LinksAndText()
    parser.feed(source)
    parser.close()
    return source, parser


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def main() -> int:
    try:
        index_source, index = load("index.html")
        products_source, products = load("products.html")
        offer_source, offer = load("first-paid-pilot-offer.html")
        income_source, _ = load("income-action-center.html")
        pipeline_source, _ = load("income-client-pipeline.html")
        showroom_pipeline_source, _ = load("showroom/income-first-client-pipeline.html")
        feed = json.loads((ROOT / "generated/product-catalog-public.json").read_text(encoding="utf-8"))
    except (AssertionError, OSError, UnicodeError, json.JSONDecodeError) as exc:
        print(f"INCOME FUNNEL SMOKE CHECK: FAILED\n- {exc}")
        return 1

    errors: list[str] = []
    index_routes = [urlsplit(link).path for link in index.links]
    for route in ("products.html", "first-paid-pilot-offer.html"):
        if route not in index_routes:
            errors.append(f"index.html is missing the canonical buyer route: {route}")

    products_routes = [urlsplit(link).path for link in products.links]
    if "first-paid-pilot-offer.html" not in products_routes:
        errors.append("products.html must lead to the SRI-SVC-001 pilot offer")

    # Exactly one enquiry-only pilot is public; all other unverified products and draft packages stay hidden.
    visible_cards = products_source.count('<article class="card">')
    if visible_cards != 1:
        errors.append(f"products.html must expose exactly one pilot card; found {visible_cards}")
    for marker in ("SRI-SVC-001", "₹999", "proposed", "500 words", "one language", "written agreement"):
        if marker.casefold() not in (index_source + products_source + offer_source).casefold():
            errors.append(f"Public pilot pages are missing truth/scope marker: {marker}")
    for marker in ("consolidated revision", "2 working days", "not an accepted order", "no generic funding", "no payment request"):
        if marker.casefold() not in offer_source.casefold():
            errors.append(f"Pilot offer is missing its scope/payment boundary: {marker}")

    if "Research Summary</h3>" in offer_source or "Website / Blog Draft</h3>" in offer_source:
        errors.append("Unapproved secondary service packages must not appear on the pilot page")
    if "upi:" in offer_source.casefold() or "paypal" in offer_source.casefold():
        errors.append("Public pilot enquiry must not expose generic/direct payment destinations before written order acceptance")

    offer_links = offer.links
    if not any(urlsplit(link).scheme == "mailto" for link in offer_links):
        errors.append("Pilot page must provide a user-initiated email enquiry draft")
    if not any("wa.me/" in link for link in offer_links):
        errors.append("Pilot page must provide a user-initiated WhatsApp enquiry draft")
    if "automatically" not in offer_source.casefold() or "message" not in offer_source.casefold():
        errors.append("Pilot page must disclose that contact messages are not sent automatically")

    offers = feed.get("offers") if isinstance(feed, dict) else None
    if not isinstance(feed, dict) or feed.get("offer_count") != 1 or not isinstance(offers, list) or len(offers) != 1:
        errors.append("Public catalogue JSON must contain exactly one pilot enquiry")
    else:
        pilot = offers[0]
        for key, expected in (
            ("id", "SRI-SVC-001"),
            ("commercial_status", "PILOT_ENQUIRY_ONLY"),
            ("public_visibility", "PUBLIC_PILOT_ENQUIRY"),
            ("dispatch", "NO_AUTOMATIC_DISPATCH"),
            ("income_status", "UNVERIFIED"),
        ):
            if pilot.get(key) != expected:
                errors.append(f"Public pilot feed {key} must equal {expected!r}")
        if pilot.get("price_inr") != 999 or "proposed" not in str(pilot.get("price_note", "")).casefold():
            errors.append("Pilot price must remain explicitly proposed")
        if pilot.get("sales_verified") is not False or pilot.get("payment_verified") is not False:
            errors.append("Pilot must not claim verified sale or payment")

    # Internal income records remain evidence-gated even though the operational workbench is not public Pages content.
    for marker in ('id="export"', "CSV प्रमाण-बैकअप डाउनलोड करें", "exported_at_utc", "not independently verified"):
        if marker.casefold() not in income_source.casefold():
            errors.append(f"Income Action Center is missing evidence/backup control: {marker}")
    for marker in (
        'id="paymentStatus"',
        'id="paymentRef"',
        "const hasPaymentProof=x=>",
        "Number(x.amount)>0",
        "const validImportedRecord=x=>",
        "Invalid payment records and duplicate IDs will be skipped.",
    ):
        if marker.casefold() not in pipeline_source.casefold():
            errors.append(f"Client pipeline is missing payment-evidence gate: {marker}")
    for marker in (
        "function normalizeContact(v)",
        "function normalizeOrg(v)",
        "const duplicate=contactKey?leads.find",
        "अलग device पर अपने-आप sync नहीं होगा",
        "संदेश अपने-आप नहीं भेजा जाता",
        'id="paymentRef"',
        "Number(x.amount)>0",
    ):
        if marker.casefold() not in showroom_pipeline_source.casefold():
            errors.append(f"Showroom pipeline is missing duplicate/payment/truth-boundary control: {marker}")

    if errors:
        print("INCOME FUNNEL SMOKE CHECK: FAILED")
        for error in errors:
            print(f"- {error}")
        return 1
    print("INCOME FUNNEL SMOKE CHECK: PASSED — one pilot enquiry only; no sale/payment claim.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
