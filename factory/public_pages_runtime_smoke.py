#!/usr/bin/env python3
"""Verify only the four allowlisted public buyer routes after deployment."""
from __future__ import annotations

import json
import os
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urljoin, urlsplit, urlunsplit, parse_qsl, urlencode
from urllib.request import Request, urlopen

BASE = os.environ.get("PAGES_URL", "").strip()
if not BASE.startswith(("https://", "http://")):
    raise SystemExit("PAGES_RUNTIME_SMOKE_FAIL: PAGES_URL must be an HTTP(S) URL")
BASE = BASE.rstrip("/") + "/"
ROUTES = (
    "index.html",
    "products.html",
    "first-paid-pilot-offer.html",
    "generated/product-catalog-public.json",
)


def fetch(route: str) -> tuple[bytes, str]:
    url = urljoin(BASE, route)
    last_error = "no response"
    for attempt in range(1, 7):
        try:
            parts = urlsplit(url)
            query = dict(parse_qsl(parts.query, keep_blank_values=True))
            query["_sri_smoke"] = f"{time.time_ns()}-{attempt}"
            request_url = urlunsplit((parts.scheme, parts.netloc, parts.path, urlencode(query), parts.fragment))
            request = Request(request_url, headers={
                "User-Agent": "SRI-Public-Pilot-Smoke/1.0",
                "Cache-Control": "no-cache, no-store, max-age=0",
                "Pragma": "no-cache",
            })
            with urlopen(request, timeout=20) as response:
                body = response.read()
                content_type = response.headers.get("Content-Type", "unknown")
                if response.status == 200 and body:
                    print(f"ROUTE_PASS {route} status=200 bytes={len(body)} content_type={content_type}")
                    return body, content_type
                last_error = f"HTTP {response.status} or empty body"
        except HTTPError as exc:
            last_error = f"HTTP {exc.code}"
        except (URLError, TimeoutError, OSError) as exc:
            last_error = str(exc)
        if attempt < 6:
            time.sleep(5)
    raise SystemExit(f"PAGES_RUNTIME_SMOKE_FAIL: route={route} error={last_error}")


responses = {route: fetch(route)[0] for route in ROUTES}
index_html = responses["index.html"].decode("utf-8", errors="replace")
products_html = responses["products.html"].decode("utf-8", errors="replace")
pilot_html = responses["first-paid-pilot-offer.html"].decode("utf-8", errors="replace")
for marker in ("products.html", "first-paid-pilot-offer.html", "SRI-SVC-001"):
    if marker not in index_html:
        raise SystemExit(f"PAGES_RUNTIME_SMOKE_FAIL: index.html missing {marker!r}")
for marker in ("Hindi/English Writing & Editing Pilot", "₹999", "proposed", "first-paid-pilot-offer.html"):
    if marker not in products_html:
        raise SystemExit(f"PAGES_RUNTIME_SMOKE_FAIL: products.html missing {marker!r}")
for marker in ("SRI-SVC-001", "₹999", "500 words", "2 working days", "written agreement", "not an accepted order"):
    if marker.lower() not in pilot_html.lower():
        raise SystemExit(f"PAGES_RUNTIME_SMOKE_FAIL: pilot page missing {marker!r}")
if "Research Summary</h3>" in pilot_html or "Website / Blog Draft</h3>" in pilot_html:
    raise SystemExit("PAGES_RUNTIME_SMOKE_FAIL: unapproved secondary service packages are still public")

try:
    feed = json.loads(responses["generated/product-catalog-public.json"].decode("utf-8"))
except (UnicodeDecodeError, json.JSONDecodeError) as exc:
    raise SystemExit(f"PAGES_RUNTIME_SMOKE_FAIL: public catalogue JSON invalid: {exc}")
offers = feed.get("offers") if isinstance(feed, dict) else None
if not isinstance(feed, dict) or feed.get("offer_count") != 1 or not isinstance(offers, list) or len(offers) != 1:
    raise SystemExit("PAGES_RUNTIME_SMOKE_FAIL: public catalogue must contain exactly one pilot enquiry")
offer = offers[0]
if (
    offer.get("id") != "SRI-SVC-001"
    or offer.get("commercial_status") != "PILOT_ENQUIRY_ONLY"
    or offer.get("dispatch") != "NO_AUTOMATIC_DISPATCH"
    or offer.get("income_status") != "UNVERIFIED"
    or offer.get("sales_verified") is not False
    or offer.get("payment_verified") is not False
):
    raise SystemExit("PAGES_RUNTIME_SMOKE_FAIL: pilot truth/dispatch gate changed")
print(json.dumps({
    "gate": "PUBLIC_INCOME_FIRST_PILOT_RUNTIME",
    "result": "PASS",
    "routes_checked": len(ROUTES),
    "public_pilot_enquiries": 1,
    "approved_paid_offers": 0,
    "sales_verified": False,
    "payment_verified": False,
    "truth_boundary": "Route checks do not establish customer response, order, delivery or received income."
}, ensure_ascii=False))
