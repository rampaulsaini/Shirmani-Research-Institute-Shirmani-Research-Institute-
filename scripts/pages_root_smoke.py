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
    ("evidence-gated product catalog", BASE + "/products.html", ("0 approved autonomous offers", "अभी कोई उत्पाद स्वचालित बिक्री के लिए प्रमाणित नहीं है")),
    ("legacy global sales desk route", BASE + "/showroom/global-product-sales-desk.html", ("<html",)),
    ("legacy first-client pilot desk route", BASE + "/showroom/first-client-pilot-desk.html", ("<html",)),
    ("legacy writing and research service route", BASE + "/services/writing-research-enquiry.html", ("<html",)),
    ("retired product order page", BASE + "/product-order.html", ("यह पुराना order route निष्क्रिय है", "कोई enquiry, order, payment")),
    ("retired public showroom", BASE + "/showroom.html", ("पुराना Public Showroom निष्क्रिय है", "कोई enquiry, order, payment")),
    ("retired dynamic product page", BASE + "/showroom-product.html", ("पुराना Product Detail पृष्ठ निष्क्रिय है", "कोई enquiry, order, payment")),
    ("retired production showroom", BASE + "/supreme-public-production-showroom.html", ("निष्क्रिय", "कोई enquiry, order, payment")),
    ("retired production portal", BASE + "/supreme-public-production-portal.html", ("निष्क्रिय", "कोई enquiry, order, payment")),
    ("retired public production page", BASE + "/public-production-live.html", ("निष्क्रिय", "कोई enquiry, order, payment")),
    ("retired funding appeal", BASE + "/funding-appeal.html", ("निष्क्रिय", "कोई enquiry, order, payment")),
    ("retired digital archive payment route", BASE + "/omniverse-digital-archive.html", ("निष्क्रिय", "कोई enquiry, order, payment")),
    ("retired marking hub", BASE + "/supreme-marking-hub.html", ("निष्क्रिय", "कोई enquiry, order, payment")),
    ("retired legacy index", BASE + "/legacy-index.html", ("निष्क्रिय", "कोई enquiry, order, payment")),
    ("retired production mission control", BASE + "/production-mission-control.html", ("निष्क्रिय", "कोई enquiry, order, payment")),
    ("retired PWA showroom", BASE + "/supreme-clean-showroom.html", ("निष्क्रिय", "कोई enquiry, order, payment")),
    ("retired supreme showroom", BASE + "/supreme-showroom.html", ("निष्क्रिय", "कोई enquiry, order, payment")),
    ("retired showroom public route", BASE + "/showroom-public.html", ("निष्क्रिय", "कोई enquiry, order, payment")),
    ("retired public showroom route", BASE + "/public-showroom.html", ("निष्क्रिय", "कोई enquiry, order, payment")),
    ("retired public service interface", BASE + "/showroom-public-interface.html", ("निष्क्रिय", "कोई enquiry, order, payment")),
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
    ("retired first paid pilot offer", BASE + "/first-paid-pilot-offer.html", ("यह पुराना सेवा-पृष्ठ अब सक्रिय नहीं है", "कोई enquiry, order या payment स्वीकार नहीं किया जाता")),
    ("income client pipeline", BASE + "/income-client-pipeline.html", ("Client Pipeline & Delivery Tracker", "Measurable pipeline", "Add a real prospect / customer")),
    ("legacy income client outreach desk route", BASE + "/income-client-outreach-desk.html", ("<html",)),
    ("live production state JSON", BASE + "/generated/live-production-state.json", ('"schema_version"', '"concrete_repository_assets"', '"dispatch_released"', '"payment_claimed"', '"truth_boundary"')),
    ("independent verification state JSON", BASE + "/generated/independent-verification-status.json", ('"queue_total"', '"verified_records"', '"verification_policy": "FAIL_CLOSED"', '"human_review_required_for_verified_promotion": true')),
    ("retired writing and research enquiry", BASE + "/writing-research-enquiry.html", ("यह पुराना सेवा-पृष्ठ अब सक्रिय नहीं है", "कोई enquiry, order या payment स्वीकार नहीं किया जाता")),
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
