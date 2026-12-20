#!/usr/bin/env python3
"""Offline regression checks for SRI-RES-004 Sample 001.

This validates internal consistency of the authored Markdown sample only.
It does not fetch sources, authenticate source truth, inspect PDFs, or replace
independent human review.
"""
from __future__ import annotations

import re
import sys
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python test_sri_res_004_sample_001.py <sample-markdown>")
        return 2

    text = Path(sys.argv[1]).read_text(encoding="utf-8")
    checks: list[str] = []

    def check(condition: bool, message: str) -> None:
        require(condition, message)
        checks.append(message)

    check("220.10 GW" in text, "installed capacity headline is present")
    check("105.65 GW" in text and "50.04 GW" in text, "solar and wind components are present")
    check("11.58 GW" in text and "5.10 GW" in text and "47.73 GW" in text,
          "bio-power, small hydro and large hydro components are present")

    components = sum(map(Decimal, ("105.65", "50.04", "11.58", "5.10", "47.73")))
    check(components == Decimal("220.10"), "capacity components sum to 220.10 GW")

    numerator = Decimal("409127.35")
    denominator = Decimal("1829697.94")
    calculated = (numerator / denominator * Decimal(100)).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    )
    check(calculated == Decimal("22.36"), "CEA generation share rounds to 22.36%")
    check("409,127.35 MU" in text and "1,829,697.94 MU" in text,
          "CEA generation numerator and denominator are present")
    check("255,009.19 MU" in text and "154,118.16 MU" in text,
          "narrow RE and large-hydro-plus-import components are distinguished")

    check("including large hydro and Bhutan imports" in text,
          "inclusive generation scope is explicitly stated")
    check("Installed capacity is a power rating (GW)" in text
          and "generation is energy produced over time (BU)" in text,
          "capacity and generation units are distinguished")
    check("https://www.cea.nic.in/api/dashboardReports/view-pdf/en/670ce4ca-8683-42b7-86f8-ec15b34a8dea" in text,
          "official CEA report URL is present")
    check("INTERNAL SAMPLE" in text and "NOT CUSTOMER-READY" in text,
          "sample remains explicitly unreleased")
    check("[ ] Independent second reviewer" in text,
          "independent human review remains an open release gate")
    check("[ ] Final formatting, Hindi translation and PDF export inspected." in text,
          "format and PDF inspection remain open release gates")

    print(f"PASS: {len(checks)}/{len(checks)} offline regression checks")
    for item in checks:
        print(f"- {item}")
    print("LIMIT: content consistency only; no source retrieval, PDF visual check, Android test, or human review.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
