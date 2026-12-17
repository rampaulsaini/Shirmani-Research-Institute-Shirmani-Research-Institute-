#!/usr/bin/env python3
"""Fail-closed validation for the small Cloudflare Pages income-first site."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1] / "cloudflare-site"
INDEX = ROOT / "index.html"
MAX_FILES = 20_000
MAX_FILE_BYTES = 25 * 1024 * 1024

if not INDEX.is_file() or INDEX.stat().st_size == 0:
    raise SystemExit("FAIL: cloudflare-site/index.html missing or empty")

files = [p for p in ROOT.rglob("*") if p.is_file()]
if len(files) > MAX_FILES:
    raise SystemExit(f"FAIL: {len(files)} files exceeds Cloudflare Pages Free limit {MAX_FILES}")

oversized = [p for p in files if p.stat().st_size > MAX_FILE_BYTES]
if oversized:
    raise SystemExit("FAIL: files exceed 25 MiB: " + ", ".join(str(p.relative_to(ROOT)) for p in oversized))

html = INDEX.read_text(encoding="utf-8")
required = [
    "SRI-SVC-001",
    "₹999",
    "mailto:sainirampaul60@gmail.com",
    "https://wa.me/918082935186",
    "लिखित सहमति",
]
missing = [item for item in required if item not in html]
if missing:
    raise SystemExit("FAIL: required storefront content missing: " + ", ".join(missing))

forbidden = [
    r"onrender\.com",
    r"api\.render\.com",
    r"fetch\s*\(",
    r"XMLHttpRequest",
    r"stripe\.com",
    r"razorpay",
]
for pattern in forbidden:
    if re.search(pattern, html, flags=re.IGNORECASE):
        raise SystemExit(f"FAIL: unexpected backend/payment dependency found: {pattern}")

if not re.search(r"<title>[^<]+</title>", html, flags=re.IGNORECASE):
    raise SystemExit("FAIL: document title missing")
if not re.search(r"<h1\b", html, flags=re.IGNORECASE):
    raise SystemExit("FAIL: primary heading missing")

print(f"PASS: {len(files)} file(s), {sum(p.stat().st_size for p in files)} bytes")
print("PASS: static-only storefront; no Render/API/checkout dependency")
