#!/usr/bin/env python3
"""Fast integrity checks for the public showroom's customer-facing routes.

Run from the repository root: python3 tests/public_interface_smoke.py
This is not a browser rendering, accessibility, deployment, or security audit.
"""
from __future__ import annotations

from collections import Counter
import json
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
PAGES = (
    ROOT / "showroom-public.html",
    ROOT / "public-showroom.html",
    ROOT / "heart-view-preview.html",
    ROOT / "index.html",
    ROOT / "public-interface-v3.html",
    ROOT / "showroom-supreme-public-view.html",
    ROOT / "income-command-center.html",
    ROOT / "supreme-showroom.html",
    ROOT / "supreme-public-production-showroom.html",
    ROOT / "writing-research-enquiry.html",
    ROOT / "first-paid-pilot-offer.html",
    ROOT / "outreach-income-workbench.html",
    ROOT / "showroom.html",
    ROOT / "showroom-product.html",
    ROOT / "product-order.html",
    ROOT / "supreme-public-production-showroom.html",
    ROOT / "supreme-public-production-portal.html",
    ROOT / "public-production-live.html",
    ROOT / "funding-appeal.html",
    ROOT / "omniverse-digital-archive.html",
    ROOT / "supreme-marking-hub.html",
    ROOT / "legacy-index.html",
    ROOT / "production-mission-control.html",
    ROOT / "supreme-clean-showroom.html",
    ROOT / "supreme-showroom.html",
    ROOT / "showroom-public.html",
    ROOT / "public-showroom.html",
    ROOT / "showroom-public-interface.html",
)
REQUIRED_TEXT = {
    "showroom-public.html": (
        "यह पुराना public showroom निष्क्रिय है",
        "कोई enquiry, order, payment",
    ),
    "public-showroom.html": (
        "यह पुराना public showroom निष्क्रिय है",
        "कोई enquiry, order, payment",
    ),
    "heart-view-preview.html": (
        "Heart-View Preview",
        "Voice-to-Presentation Studio",
        "Lip-sync",
        "Live question-and-answer",
    ),
    "outreach-income-workbench.html": (
        "Outreach & Income Workbench",
        "Payment evidence ledger",
        "User-confirmed receipts",
        "I personally confirmed the payment arrived",
        "Quote accepted",
        "Payment confirmed",
        "Evidence-complete receipts",
        "quotedFee",
        "paidAmount",
        "paidDate",
        "receiptRef",
        "Won / paid",
    ),
}
REQUIRED_SHOWROOM_ROUTES = (
    "index.html",
    "products.html",
)


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: list[str] = []
        self.links: list[str] = []
        self.text_parts: list[str] = []
        self.label_for: list[str] = []
        self.input_ids: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attrs_dict = dict(attrs)
        if attrs_dict.get("id"):
            self.ids.append(attrs_dict["id"])
        if tag == "a" and attrs_dict.get("href"):
            self.links.append(attrs_dict["href"])
        if tag == "label" and attrs_dict.get("for"):
            self.label_for.append(attrs_dict["for"])
        if tag in {"input", "select", "textarea"} and attrs_dict.get("id"):
            self.input_ids.append(attrs_dict["id"])

    def handle_data(self, data: str) -> None:
        self.text_parts.append(data)


def parse_html(path: Path, errors: list[str], cache: dict[Path, PageParser]) -> PageParser | None:
    if path in cache:
        return cache[path]
    if not path.is_file():
        errors.append(f"Missing required page: {path.relative_to(ROOT)}")
        return None
    parser = PageParser()
    try:
        parser.feed(path.read_text(encoding="utf-8"))
        parser.close()
    except (OSError, UnicodeError) as exc:
        errors.append(f"Could not read {path.relative_to(ROOT)}: {exc}")
        return None
    cache[path] = parser
    duplicates = sorted(key for key, count in Counter(parser.ids).items() if count > 1)
    if duplicates:
        errors.append(f"{path.relative_to(ROOT)} has duplicate id(s): {', '.join(duplicates)}")
    return parser


def main() -> int:
    errors: list[str] = []
    parsed: dict[Path, PageParser] = {}

    for page in PAGES:
        parser = parse_html(page, errors, parsed)
        if parser is None:
            continue
        visible_text = " ".join(parser.text_parts)
        for phrase in REQUIRED_TEXT.get(page.name, ()):
            if phrase.casefold() not in visible_text.casefold():
                errors.append(f"{page.relative_to(ROOT)} is missing required navigation/content text: {phrase}")

    showroom = ROOT / "showroom-public.html"
    showroom_parser = parsed.get(showroom)
    if showroom_parser:
        local_paths = {
            unquote(urlsplit(href).path)
            for href in showroom_parser.links
            if not urlsplit(href).scheme and not urlsplit(href).netloc and urlsplit(href).path
        }
        for required in REQUIRED_SHOWROOM_ROUTES:
            if required not in local_paths:
                errors.append(f"showroom-public.html is missing a required customer route: {required}")

    # Public Interface v3 live telemetry contract (without recursively crawling its legacy links).
    public_v3 = ROOT / "public-interface-v3.html"
    if not public_v3.is_file():
        errors.append("Missing required public entry point: public-interface-v3.html")
    else:
        source = public_v3.read_text(encoding="utf-8")
        for required in (
            'id="cycles24h"', 'id="success24h"', 'id="failed24h"',
            'id="activeRuns"', 'id="productionFreshness"',
            'api.github.com/repos/', '/actions/runs?branch=main',
            'generated/live-production-state.json', 'NOT CONNECTED',
            'स्वतंत्र QC', 'शून्य नहीं माना गया',
        ):
            if required.casefold() not in source.casefold():
                errors.append(f"public-interface-v3.html is missing telemetry/truth-boundary requirement: {required}")
        if "setInterval(" in source:
            errors.append("public-interface-v3.html must not poll GitHub API continuously and risk exhausting unauthenticated rate limits")

    # Check the current canonical income funnel's direct links too. Keep this
    # deliberately one level deep: legacy pages linked from these entry points
    # are not recursively crawled, but every CTA target must exist in the repo.
    direct_customer_pages = (
        ROOT / "public-interface-v3.html",
        ROOT / "showroom-supreme-public-view.html",
        ROOT / "showroom/first-client-pilot-desk.html",
        ROOT / "income-action-center.html",
        ROOT / "showroom/global-product-sales-desk.html",
        ROOT / "services-writing-research.html",
        ROOT / "income-client-outreach-desk.html",
    )
    for page in direct_customer_pages:
        parse_html(page, errors, parsed)

    # Canonical supreme showroom: validate every relative route instead of
    # allowing a visually polished card to lead visitors to a 404 page.
    supreme_showroom = ROOT / "showroom-supreme-public-view.html"
    supreme_parser = parsed.get(supreme_showroom)
    if supreme_parser:
        for href in supreme_parser.links:
            parts = urlsplit(href)
            if parts.scheme or parts.netloc or not parts.path:
                continue
            target = (supreme_showroom.parent / unquote(parts.path)).resolve()
            if ROOT not in target.parents and target != ROOT:
                errors.append(f"showroom-supreme-public-view.html has a route outside the repository: {href}")
            elif not target.is_file():
                errors.append(f"showroom-supreme-public-view.html has a broken local route: {href}")

    # Legacy showroom/product/order routes are retired until strict commercial
    # admission, privacy, checkout, and delivery evidence are bound end-to-end.

    # The primary public entry must keep the paid-pilot path visible and honest.
    public_v3_source = (ROOT / "public-interface-v3.html").read_text(encoding="utf-8")
    for required in (
        "id=\"income-first\"",
        "₹999",
        "₹1,999",
        "₹2,999",
        "showroom/first-client-pilot-desk.html",
        "income-action-center.html",
        "wa.me/918082935186",
        "mailto:sainirampaul60@gmail.com",
        "वे अपने-आप संदेश नहीं भेजते",
        "ग्राहक की स्वीकृति",
    ):
        if required.casefold() not in public_v3_source.casefold():
            errors.append(f"public-interface-v3.html is missing income-funnel requirement: {required}")

    # Keep every customer-facing first-client offer aligned with the Revenue Control Center.
    canonical_offer_pages = (
        "revenue-first-control-center.html",
        "public-interface-v3.html",
        "showroom/first-client-pilot-desk.html",
        "services-writing-research.html",
        "income-action-center.html",
        "showroom/global-product-sales-desk.html",
        "income-client-outreach-desk.html",
        "global-client-outreach-workbench.html",
        "income-first.html",
        "showroom/revenue-first-service-desk.html",
        "first-client-proposal-kit.html",
        "income-client-pipeline.html",
        "showroom/income-first-client-pipeline.html",
    )
    for relative in canonical_offer_pages:
        offer_path = ROOT / relative
        if not offer_path.is_file():
            errors.append(f"Missing canonical customer offer page: {relative}")
            continue
        offer_source = offer_path.read_text(encoding="utf-8")
        for price in ("₹999", "₹1,999", "₹2,999"):
            if price not in offer_source:
                errors.append(f"{relative} is missing canonical proposed pilot price: {price}")
        for superseded in ("₹499", "₹1,499"):
            if superseded in offer_source:
                errors.append(f"{relative} still displays superseded pilot price: {superseded}")

    # The public catalogue is now evidence-gated, not a copy of draft pilot prices.
    catalogue_source = (ROOT / "products.html").read_text(encoding="utf-8")
    for required in (
        "0 approved autonomous offers",
        "अभी कोई उत्पाद स्वचालित बिक्री के लिए प्रमाणित नहीं है",
        "ग्राहक enquiry और भुगतान मार्ग बंद हैं",
    ):
        if required.casefold() not in catalogue_source.casefold():
            errors.append(f"products.html is missing fail-closed catalogue marker: {required}")
    for unapproved_price in ("₹499 proposed", "₹999 proposed", "₹1,499 proposed", "₹1,999 proposed", "₹2,999 proposed"):
        if unapproved_price.casefold() in catalogue_source.casefold():
            errors.append(f"products.html exposes an unapproved draft price: {unapproved_price}")
    if "writing-research-enquiry.html" in catalogue_source:
        errors.append("products.html must keep enquiry closed until privacy/deletion readiness passes")

    # Legacy direct buyer URLs must be inert retirement notices, not active offers.
    retired_routes = (
        "first-paid-pilot-offer.html",
        "writing-research-enquiry.html",
        "showroom.html",
        "showroom-product.html",
        "product-order.html",
        "supreme-public-production-showroom.html",
        "supreme-public-production-portal.html",
        "public-production-live.html",
        "funding-appeal.html",
        "omniverse-digital-archive.html",
        "supreme-marking-hub.html",
        "legacy-index.html",
        "production-mission-control.html",
        "supreme-clean-showroom.html",
        "supreme-showroom.html",
        "showroom-public.html",
        "public-showroom.html",
        "showroom-public-interface.html",
    )
    for retired_route in retired_routes:
        retired_source = (ROOT / retired_route).read_text(encoding="utf-8")
        for forbidden in (
            "<form", "wa.me/", "mailto:", "upi://pay", "paypal.me", "rzp.io",
            "₹999", "₹1,999", "₹2,999", "Generate proposal", "Build enquiry",
            "Order / Payment", "Buy / Order",
        ):
            if forbidden.casefold() in retired_source.casefold():
                errors.append(f"{retired_route} still exposes an active enquiry/offer/payment element: {forbidden}")
        if "यह पुराना" not in retired_source or "निष्क्रिय" not in retired_source:
            errors.append(f"{retired_route} must clearly identify itself as retired")

    # PWA and crawler entry points must use only the canonical buyer catalogue.
    manifest = json.loads((ROOT / "manifest.webmanifest").read_text(encoding="utf-8"))
    if manifest.get("id") != "./index.html" or manifest.get("start_url") != "./index.html":
        errors.append("PWA manifest must start at the canonical buyer-only index.html")
    service_worker = (ROOT / "sw.js").read_text(encoding="utf-8")
    for required in ('sri-pwa-shell-v2', '"./index.html"', '"./products.html"', 'caches.match("./index.html")'):
        if required not in service_worker:
            errors.append(f"Service worker is missing canonical buyer app-shell control: {required}")
    if "supreme-clean-showroom.html" in service_worker:
        errors.append("Service worker must not cache or fall back to the retired showroom")
    sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    if "Shirmani-Research-Institute-Shirmani-Research-Institute-" not in sitemap or "products.html" not in sitemap:
        errors.append("Sitemap must identify this repository and include the public product catalogue")
    if any(route in sitemap for route in ("funding-appeal.html", "product-order.html", "supreme-clean-showroom.html")):
        errors.append("Sitemap must not publish retired funding/order/showroom routes")
    robots = (ROOT / "robots.txt").read_text(encoding="utf-8")
    if "Shirmani-Research-Institute-Shirmani-Research-Institute-/sitemap.xml" not in robots:
        errors.append("robots.txt must reference this repository's canonical sitemap")

    # Institutional outreach must offer a manual email-app handoff while
    # rejecting non-email contacts; draft creation is not message delivery.
    outreach = ROOT / "institutional-outreach-kit.html"
    outreach_parser = parse_html(outreach, errors, parsed)
    if outreach_parser:
        outreach_source = outreach.read_text(encoding="utf-8")
        for required in (
            'id="openEmail"',
            "$('openEmail').addEventListener",
            "window.location.href='mailto:'+recipient",
            "सत्यापित सार्वजनिक ईमेल पता",
            "mailto:",
        ):
            if required.casefold() not in outreach_source.casefold():
                errors.append(f"institutional-outreach-kit.html is missing safe email handoff requirement: {required}")

    # The former production/income showroom is now a noindex retirement notice.
    retired_interface = (ROOT / "showroom-public-interface.html").read_text(encoding="utf-8")
    if "निष्क्रिय" not in retired_interface or "कोई enquiry, order, payment" not in retired_interface:
        errors.append("showroom-public-interface.html must remain retired and non-transactional")

    # Check every local target and every fragment on HTML pages, not only the
    # two pages that are the main focus of this smoke suite.
    checked_links = 0
    for page, parser in list(parsed.items()):
        for href in parser.links:
            target = urlsplit(href)
            if target.scheme or target.netloc or not target.path:
                continue
            checked_links += 1
            local_path = (page.parent / unquote(target.path)).resolve()
            if not local_path.is_relative_to(ROOT):
                errors.append(f"{page.relative_to(ROOT)} has a link escaping repository root: {href}")
                continue
            if not local_path.exists():
                errors.append(f"{page.relative_to(ROOT)} links to missing local target: {href}")
                continue
            if target.fragment and local_path.suffix.lower() in {".html", ".htm"}:
                target_parser = parse_html(local_path, errors, parsed)
                if target_parser and unquote(target.fragment) not in set(target_parser.ids):
                    errors.append(f"{page.relative_to(ROOT)} links to missing anchor: {href}")

    # Basic label association check on the primary public pages. This catches
    # regressions that can make forms harder to use with assistive technology.
    for page in PAGES:
        parser = parsed.get(page)
        if not parser:
            continue
        orphan_controls = sorted(set(parser.input_ids) - set(parser.label_for))
        # Some controls can have accessible names via aria-label; account for them
        # without trying to approximate the complete accessibility tree.
        source = page.read_text(encoding="utf-8")
        for control_id in orphan_controls:
            if f'id="{control_id}"' in source:
                import re
                pattern = rf'<(?:input|select|textarea)\b(?=[^>]*\bid="{re.escape(control_id)}")[^>]*aria-label='
                if re.search(pattern, source, flags=re.IGNORECASE):
                    continue
                errors.append(f"{page.relative_to(ROOT)} has a form control without a matching label/aria-label: {control_id}")

    if errors:
        print("PUBLIC INTERFACE SMOKE CHECK: FAILED")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"PUBLIC INTERFACE SMOKE CHECK: PASS ({len(parsed)} HTML pages parsed; {checked_links} local links checked)")
    print("Checked duplicate IDs, required customer routes, local targets/fragments, and basic form labels.")
    print("Note: this is not a browser, full accessibility, deployment, or provider-integration test.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
