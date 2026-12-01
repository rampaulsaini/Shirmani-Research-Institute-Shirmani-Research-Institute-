#!/usr/bin/env python3
"""Check deployed GitHub Pages routes and income-offer price markers.

This checks deployed HTTP responses, not merely source-file presence. Each URL,
UTC timestamp, status, redirect destination and content-marker result is printed.
"""
from __future__ import annotations

import os
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from html.parser import HTMLParser
from urllib.parse import urlparse

BASE = os.environ.get(
    "PAGES_BASE_URL",
    "https://rampaulsaini.github.io/Shirmani-Research-Institute-Shirmani-Research-Institute-",
).rstrip("/")

ROUTES = [
    ("public root", BASE + "/", ("<html",)),
    ("direct index", BASE + "/index.html", ("<html",)),
    ("public product showroom", BASE + "/showroom/public-product-showroom.html", ("<html",)),
    ("character studio", BASE + "/showroom/heart-view-character-studio.html", ("<html",)),
    ("human presentation studio", BASE + "/showroom/shirmani-human-presentation-studio.html", ("<html",)),
    ("product demo production desk", BASE + "/showroom/product-demo-video-production-desk.html", ("<html",)),
    ("public product catalog", BASE + "/products.html", ("SHIRMANI — Approved Digital Products & Services", "0 approved autonomous offers")),
    ("global service and sales desk retired", BASE + "/showroom/global-product-sales-desk.html", ("SHIRMANI — Global Sales Desk Paused", "पुराना Global Product Sales Desk निष्क्रिय है")),
    ("first-client pilot desk retired", BASE + "/showroom/first-client-pilot-desk.html", ("SHIRMANI — First Client Pilot Desk Paused", "पुराना First Client Pilot Desk निष्क्रिय है")),
    ("writing and research service enquiry retired", BASE + "/services/writing-research-enquiry.html", ("SHIRMANI — Service Enquiry Paused", "पुराना service enquiry route निष्क्रिय है")),
    ("product order route retired", BASE + "/product-order.html", ("SHIRMANI — Orders Paused", "ऑर्डर और भुगतान अस्थायी रूप से बंद हैं")),
    ("legacy public showroom retired", BASE + "/showroom.html", ("SHIRMANI — Legacy Showroom Retired", "पुराना public showroom निष्क्रिय है")),
    ("legacy Heart-View showroom retired", BASE + "/supreme-clean-showroom.html", ("SHIRMANI — Legacy Heart-View Showroom Retired", "पुराना Heart-View showroom निष्क्रिय है")),
    ("legacy public showroom retired", BASE + "/public-showroom.html", ("SHIRMANI — Public Showroom Retired", "पुराना public showroom निष्क्रिय है")),
    ("legacy Supreme showroom retired", BASE + "/supreme-showroom.html", ("SHIRMANI — Supreme Showroom Retired", "पुराना Supreme Showroom निष्क्रिय है")),
    ("legacy Supreme public view retired", BASE + "/showroom-supreme-public-view.html", ("SHIRMANI — Supreme Public View Retired", "पुराना Supreme Public View निष्क्रिय है")),
    ("legacy public showroom interface retired", BASE + "/showroom-public-interface.html", ("SHIRMANI — Public Showroom Interface Retired", "पुराना public showroom interface निष्क्रिय है")),
    ("legacy public interface v3 retired", BASE + "/public-interface-v3.html", ("SHIRMANI — Public Interface v3 Retired", "पुराना public interface v3 निष्क्रिय है")),
    ("legacy showroom hub retired", BASE + "/showroom-public.html", ("SHIRMANI — Public Showroom Retired", "पुराना public showroom निष्क्रिय है")),
    ("legacy public production showroom retired", BASE + "/supreme-public-production-showroom.html", ("SHIRMANI — Public Production Showroom Retired", "पुराना Public Production Showroom निष्क्रिय है")),
    ("legacy public product showroom retired", BASE + "/showroom/public-product-showroom.html", ("SHIRMANI — Public Product Showroom Retired", "पुराना Public Product Showroom निष्क्रिय है")),
    ("legacy Supreme Marking Hub retired", BASE + "/supreme-marking-hub.html", ("SHIRMANI — Supreme Marking Hub Retired", "पुराना Supreme Marking Hub निष्क्रिय है")),
    ("writing and research service page retired", BASE + "/services-writing-research.html", ("SHIRMANI — Writing & Research Route Paused", "पुराना Writing & Research service page निष्क्रिय है")),
    ("writing and research sales page retired", BASE + "/writing-research-sales.html", ("SHIRMANI — Writing & Research Sales Paused", "पुराना Writing & Research sales page निष्क्रिय है")),
    ("writing and research portfolio archived", BASE + "/writing-research-portfolio.html", ("SHIRMANI — Writing & Research Portfolio Archived", "पुराना public Writing & Research portfolio निष्क्रिय है")),
    ("public order scope builder retired", BASE + "/showroom/public-order-scope-builder.html", ("SHIRMANI — Public Order Builder Paused", "पुराना public order/scope builder निष्क्रिय है")),
    ("revenue first service desk retired", BASE + "/showroom/revenue-first-service-desk.html", ("SHIRMANI — Revenue-First Service Desk Paused", "पुराना Revenue-First Service Desk निष्क्रिय है")),
    ("legacy funding appeal retired", BASE + "/funding-appeal.html", ("SHIRMANI — Funding Route Paused", "पुराना public funding route निष्क्रिय है")),
    ("legacy public telemetry route retired", BASE + "/public-production-live.html", ("SHIRMANI — Public Telemetry Route Paused", "पुराना public telemetry/payment route निष्क्रिय है")),
    ("legacy production portal retired", BASE + "/supreme-public-production-portal.html", ("SHIRMANI — Public Portal Paused", "पुराना public production portal निष्क्रिय है")),
    ("legacy omniverse archive retired", BASE + "/omniverse-digital-archive.html", ("SHIRMANI — Public Archive Route Paused", "पुराना public archive/support route निष्क्रिय है")),
    (
        "income-first revenue control center",
        BASE + "/revenue-first-control-center.html",
        (
            "उत्पादन से वास्तविक आय तक",
            "₹999 · Writing / Editing pilot",
            "₹1,999 · Research summary",
            "₹2,999 · Website/blog pack",
        ),
    ),
    ("first paid pilot route retired", BASE + "/first-paid-pilot-offer.html", ("यह पुराना सेवा-पृष्ठ अब सक्रिय नहीं है", "कोई enquiry, order या payment स्वीकार नहीं किया जाता")),
    ("income client pipeline", BASE + "/income-client-pipeline.html", ("Client Pipeline & Delivery Tracker", "Measurable pipeline", "Add a real prospect / customer")),
    ("income client outreach desk", BASE + "/income-client-outreach-desk.html", ("Client Outreach & Delivery Desk", "Current service offer", "Seven-day measurable sprint")),
    ("live production state JSON", BASE + "/generated/live-production-state.json", ('"schema_version"', '"concrete_repository_assets"', '"dispatch_released"', '"payment_claimed"', '"truth_boundary"')),
    ("independent verification state JSON", BASE + "/generated/independent-verification-status.json", ('"queue_total"', '"verified_records"', '"verification_policy": "FAIL_CLOSED"', '"human_review_required_for_verified_promotion": true')),
    ("writing and research route retired", BASE + "/writing-research-enquiry.html", ("यह पुराना सेवा-पृष्ठ अब सक्रिय नहीं है", "कोई enquiry, order या payment स्वीकार नहीं किया जाता")),
]

class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title = False
        self.title_text = []

    def handle_starttag(self, tag, attrs):
        if tag.lower() == "title":
            self.title = True

    def handle_endtag(self, tag):
        if tag.lower() == "title":
            self.title = False

    def handle_data(self, data):
        if self.title:
            self.title_text.append(data.strip())


def check(label: str, url: str, markers: tuple[str, ...]) -> bool:
    stamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "Shirmani-Pages-SmokeCheck/1.1 (+GitHub Actions)"},
    )
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            status = response.status
            final_url = response.geturl()
            body = response.read(2_000_000).decode("utf-8", errors="replace")
        parser = PageParser()
        parser.feed(body)
        title = " ".join(parser.title_text) or "(no title)"
        # JSON serializers may legally emit compact or pretty-printed JSON.
        # Preserve strict marker checks while ignoring whitespace-only differences.
        compact_body = re.sub(r"\s+", "", body).lower()
        missing_markers = [
            marker for marker in markers
            if marker.lower() not in body.lower()
            and re.sub(r"\s+", "", marker).lower() not in compact_body
        ]
        content_ok = not missing_markers
        same_site = urlparse(final_url).netloc == urlparse(BASE).netloc
        ok = 200 <= status < 300 and content_ok and same_site
        print(
            f"[{'PASS' if ok else 'FAIL'}] {label} | checked_at={stamp} | "
            f"url={url} | http_status={status} | final_url={final_url} | "
            f"title={title!r} | content_marker_ok={content_ok} | "
            f"missing_markers={missing_markers!r} | same_site_redirect={same_site}"
        )
        return ok
    except urllib.error.HTTPError as exc:
        print(
            f"[FAIL] {label} | checked_at={stamp} | url={url} | "
            f"http_status={exc.code} | final_url={exc.geturl()} | error={exc.reason}"
        )
    except Exception as exc:
        print(
            f"[FAIL] {label} | checked_at={stamp} | url={url} | "
            f"error={type(exc).__name__}: {exc}"
        )
    return False


def main() -> int:
    print(
        f"GitHub Pages deployed-root smoke check | base={BASE} | "
        f"started_at={datetime.now(timezone.utc).isoformat(timespec='seconds')}"
    )
    results = [check(label, url, markers) for label, url, markers in ROUTES]
    passed = sum(results)
    print(
        f"SUMMARY: {passed}/{len(results)} routes passed; "
        f"finished_at={datetime.now(timezone.utc).isoformat(timespec='seconds')}"
    )
    if passed != len(results):
        print(
            "FAILURE: deployed Pages route checks failed. A source file existing "
            "in Git does not prove successful deployment.",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
