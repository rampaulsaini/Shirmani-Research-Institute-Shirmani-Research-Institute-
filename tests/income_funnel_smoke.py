#!/usr/bin/env python3
"""Fail-closed checks for the only approved public buyer path.

This checks repository source only; it does not prove deployment, buyer demand,
message delivery, payment settlement, fulfilment, or customer acceptance.
"""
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


def read(relative: str) -> str:
    path = ROOT / relative
    if not path.is_file():
        raise AssertionError(f"Missing required file: {relative}")
    return path.read_text(encoding="utf-8")


def main() -> int:
    errors: list[str] = []
    try:
        index_source = read("index.html")
        catalogue_source = read("products.html")
        feed = json.loads(read("generated/product-catalog-public.json"))
    except (OSError, UnicodeError, json.JSONDecodeError, AssertionError) as exc:
        print(f"INCOME FUNNEL SMOKE CHECK: FAILED\n- {exc}")
        return 1

    index = LinksAndText()
    index.feed(index_source)
    routes = [urlsplit(link).path for link in index.links]
    if routes != ["products.html"]:
        errors.append(f"index.html must link only to products.html; found {routes!r}")

    for marker in (
        "अभी 0 autonomous offers बिक्री के लिए स्वीकृत हैं",
        "Evidence-checked product catalogue",
    ):
        if marker.casefold() not in index_source.casefold():
            errors.append(f"index.html is missing buyer-entry truth marker: {marker}")

    for marker in (
        "0 approved autonomous offers",
        "अभी कोई उत्पाद स्वचालित बिक्री के लिए प्रमाणित नहीं है",
        "ग्राहक enquiry और भुगतान मार्ग बंद हैं",
    ):
        if marker.casefold() not in catalogue_source.casefold():
            errors.append(f"products.html is missing fail-closed marker: {marker}")

    for price in ("₹499 proposed", "₹999 proposed", "₹1,499 proposed", "₹1,999 proposed", "₹2,999 proposed"):
        if price.casefold() in catalogue_source.casefold():
            errors.append(f"Unapproved proposed price remains in public catalogue: {price}")

    if not isinstance(feed, dict) or feed.get("offer_count") != 0 or feed.get("offers") != []:
        errors.append("generated/product-catalog-public.json must contain exactly zero approved offers")

    public_entry_forbidden = (
        "<form", "upi://pay", "paypal.me/", "wa.me/", "mailto:",
        "9622254967@ptyes", "sainirampaul60@gmail.com",
    )
    for label, source in (("index.html", index_source), ("products.html", catalogue_source)):
        for token in public_entry_forbidden:
            if token.casefold() in source.casefold():
                errors.append(f"{label} exposes a disabled contact/payment control: {token}")

    retired_routes = (
        "contact.html",
        "funding-proposal.html",
        "first-revenue-launch.html",
        "production-activation.html",
        "income-action-center.html",
        "first-paid-pilot-offer.html",
        "writing-research-enquiry.html",
        "product-order.html",
        "funding-appeal.html",
        "public-production-live.html",
        "supreme-public-production-portal.html",
        "omniverse-digital-archive.html",
        "showroom.html",
        "showroom-product.html",
        "legacy-index.html",
        "production-mission-control.html",
        "public-interface-v3.html",
        "services-writing-research.html",
        "services/writing-research-enquiry.html",
        "showroom-public-interface.html",
        "showroom-public.html",
        "showroom-supreme-public-view.html",
        "showroom/first-client-pilot-desk.html",
        "showroom/global-product-sales-desk.html",
        "showroom/public-order-scope-builder.html",
        "showroom/public-product-showroom.html",
        "showroom/revenue-first-service-desk.html",
        "showroom/public-production-board.html",
        "showroom/income-first-client-pipeline.html",
        "supreme-clean-showroom.html",
        "supreme-marking-hub.html",
        "supreme-public-production-showroom.html",
        "supreme-showroom.html",
        "public-showroom.html",
        "writing-research-portfolio.html",
        "writing-research-sales.html",
    )
    for relative in retired_routes:
        try:
            source = read(relative).casefold()
        except (OSError, UnicodeError, AssertionError) as exc:
            errors.append(str(exc))
            continue
        if "noindex,nofollow" not in source:
            errors.append(f"{relative} must be noindex,nofollow")
        if not any(word in source for word in ("निष्क्रिय", "सार्वजनिक buyer route नहीं है", "retired", "paused")):
            errors.append(f"{relative} must show an explicit retirement notice")
        for token in public_entry_forbidden + ("<form", "₹999", "₹1,999", "₹2,999", "PRICE_APPROVED"):
            if token.casefold() in source:
                errors.append(f"{relative} still exposes a retired contact/payment/price control: {token}")

    if errors:
        print("INCOME FUNNEL SMOKE CHECK: FAILED")
        for error in errors:
            print(f"- {error}")
        return 1

    print("INCOME FUNNEL SMOKE CHECK: PASS")
    print(f"Retired legacy routes checked: {len(retired_routes)}")
    print("Buyer entry: index.html -> products.html; approved offers: 0")
    print("Truth boundary: no source test proves a sale, payment, dispatch, or customer acceptance.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
