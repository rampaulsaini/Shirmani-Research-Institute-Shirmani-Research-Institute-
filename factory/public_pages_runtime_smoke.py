#!/usr/bin/env python3
"""Verify only the minimal buyer-facing GitHub Pages surface is deployed."""
from __future__ import annotations

import json
import os
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urljoin
from urllib.request import Request, urlopen

BASE = os.environ.get("PAGES_URL", "").strip()
if not BASE.startswith(("https://", "http://")):
    raise SystemExit("PAGES_RUNTIME_SMOKE_FAIL: PAGES_URL must be HTTP(S)")
BASE = BASE.rstrip("/") + "/"


def fetch(route: str) -> bytes:
    last_error = "no response"
    for attempt in range(1, 7):
        url = urljoin(BASE, route)
        request = Request(url, headers={
            "User-Agent": "SHIRMANI-Buyer-Pages-Smoke/1.0",
            "Cache-Control": "no-cache, no-store, max-age=0",
        })
        try:
            with urlopen(request, timeout=20) as response:
                body = response.read()
                if response.status != 200 or not body:
                    raise SystemExit(f"PAGES_RUNTIME_SMOKE_FAIL: {route} HTTP {response.status} or empty body")
                print(f"ROUTE_PASS {route or '/'} status={response.status} bytes={len(body)}")
                return body
        except HTTPError as exc:
            last_error = f"HTTP {exc.code}"
        except (URLError, TimeoutError, OSError) as exc:
            last_error = str(exc)
        if attempt < 6:
            time.sleep(5)
    raise SystemExit(f"PAGES_RUNTIME_SMOKE_FAIL: route={route or '/'} error={last_error}")


home = fetch("")
catalogue_page = fetch("products.html")
feed_raw = fetch("generated/product-catalog-public.json")
for marker in ("Evidence-checked product catalogue", "0 autonomous offers"):
    if marker.casefold() not in home.decode("utf-8", errors="replace").casefold():
        raise SystemExit(f"PAGES_RUNTIME_SMOKE_FAIL: buyer entry missing marker {marker!r}")
for marker in ("0 approved autonomous offers", "ग्राहक enquiry और भुगतान मार्ग बंद हैं"):
    if marker.casefold() not in catalogue_page.decode("utf-8", errors="replace").casefold():
        raise SystemExit(f"PAGES_RUNTIME_SMOKE_FAIL: catalogue page missing marker {marker!r}")
try:
    feed = json.loads(feed_raw.decode("utf-8"))
except (UnicodeDecodeError, json.JSONDecodeError) as exc:
    raise SystemExit(f"PAGES_RUNTIME_SMOKE_FAIL: public catalogue feed invalid: {exc}")
if not isinstance(feed.get("offers"), list) or feed.get("offer_count") != len(feed["offers"]):
    raise SystemExit("PAGES_RUNTIME_SMOKE_FAIL: public catalogue count mismatch")
if feed.get("admission_status") not in ("NO_APPROVED_AUTONOMOUS_OFFERS", "APPROVED_OFFERS_AVAILABLE"):
    raise SystemExit("PAGES_RUNTIME_SMOKE_FAIL: unexpected catalogue admission status")
if feed.get("offer_count") == 0 and feed.get("admission_status") != "NO_APPROVED_AUTONOMOUS_OFFERS":
    raise SystemExit("PAGES_RUNTIME_SMOKE_FAIL: empty catalogue has inconsistent admission status")
print(json.dumps({
    "gate": "BUYER_PAGES_RUNTIME_SMOKE",
    "result": "PASS",
    "routes_checked": ["/", "/products.html", "/generated/product-catalog-public.json"],
    "approved_offer_count": feed["offer_count"],
    "truth_boundary": "HTTP reachability and catalogue consistency do not establish a sale, payment, or delivery."
}, ensure_ascii=False))
