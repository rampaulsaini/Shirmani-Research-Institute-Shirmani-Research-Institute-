#!/usr/bin/env python3
"""Verify only the strict buyer-facing GitHub Pages artifact is deployed.

The allowlisted Pages artifact contains exactly:
  /index.html
  /products.html
  /generated/product-catalog-public.json
The root URL resolves to index.html. Legacy showroom, contact, payment,
operations, generated-draft, and product-module paths are not deployment targets.
"""
from __future__ import annotations

import os
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from urllib.parse import urlparse

BASE = os.environ.get(
    "PAGES_BASE_URL",
    "https://rampaulsaini.github.io/Shirmani-Research-Institute-Shirmani-Research-Institute-",
).rstrip("/")

ROUTES = [
    ("public root", BASE + "/", ("Evidence-checked product catalogue", "0 autonomous offers")),
    ("direct buyer index", BASE + "/index.html", ("Evidence-checked product catalogue", "0 autonomous offers")),
    ("approved product catalogue", BASE + "/products.html", ("SHIRMANI — Approved Digital Products & Services", "0 approved autonomous offers")),
    ("public catalogue feed", BASE + "/generated/product-catalog-public.json", ('"offer_count": 0', '"offers": []', "NO_APPROVED_AUTONOMOUS_OFFERS")),
]


def check(label: str, url: str, markers: tuple[str, ...]) -> bool:
    stamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Shirmani-Pages-SmokeCheck/2.0 (+GitHub Actions)",
            "Cache-Control": "no-cache, no-store, max-age=0",
            "Pragma": "no-cache",
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=25) as response:
            status = response.status
            final_url = response.geturl()
            body = response.read(2_000_000).decode("utf-8", errors="replace")
        compact = re.sub(r"\s+", "", body).casefold()
        missing = [
            marker for marker in markers
            if marker.casefold() not in body.casefold()
            and re.sub(r"\s+", "", marker).casefold() not in compact
        ]
        same_site = urlparse(final_url).netloc == urlparse(BASE).netloc
        ok = 200 <= status < 300 and not missing and same_site
        print(
            f"[{'PASS' if ok else 'FAIL'}] {label} | checked_at={stamp} | "
            f"url={url} | http_status={status} | final_url={final_url} | "
            f"missing_markers={missing!r} | same_site_redirect={same_site}"
        )
        return ok
    except urllib.error.HTTPError as exc:
        print(f"[FAIL] {label} | checked_at={stamp} | url={url} | http_status={exc.code} | error={exc.reason}")
    except Exception as exc:
        print(f"[FAIL] {label} | checked_at={stamp} | url={url} | error={type(exc).__name__}: {exc}")
    return False


def main() -> int:
    print(
        f"GitHub Pages strict buyer-artifact smoke check | base={BASE} | "
        f"started_at={datetime.now(timezone.utc).isoformat(timespec='seconds')}"
    )
    results = [check(label, url, markers) for label, url, markers in ROUTES]
    passed = sum(results)
    print(
        f"SUMMARY: {passed}/{len(results)} allowlisted endpoints passed; "
        f"finished_at={datetime.now(timezone.utc).isoformat(timespec='seconds')}"
    )
    if passed != len(results):
        print(
            "FAILURE: deployed strict buyer artifact checks failed. "
            "Source presence does not prove deployment or buyer/payment readiness.",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
