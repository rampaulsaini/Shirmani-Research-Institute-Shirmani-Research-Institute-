#!/usr/bin/env python3
"""Offline regression checks for SRI-RES-004 Sample 001.

Validates consistency of the authored Markdown only. It does not fetch sources,
authenticate source truth, inspect PDFs, or replace independent human review.
"""
from __future__ import annotations

import re
import sys
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def capture(pattern: str, text: str, label: str) -> Decimal:
    match = re.search(pattern, text, flags=re.IGNORECASE)
    require(match is not None, f"{label} can be extracted from the sample")
    return Decimal(match.group(1).replace(",", ""))


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python test_sri_res_004_sample_001.py <sample-markdown>")
        return 2

    text = Path(sys.argv[1]).read_text(encoding="utf-8")
    checks: list[str] = []

    def check(condition: bool, message: str) -> None:
        require(condition, message)
        checks.append(message)

    capacity = capture(r"capacity.*?\*\*([0-9.]+) GW", text, "capacity headline")
    check(capacity == Decimal("220.10"), "installed capacity headline equals 220.10 GW")

    components_line = re.search(
        r"main components: solar ([0-9.]+) GW, wind ([0-9.]+) GW, "
        r"bio-power ([0-9.]+) GW, small hydro ([0-9.]+) GW and "
        r"large hydro ([0-9.]+) GW", text, flags=re.IGNORECASE
    )
    check(components_line is not None, "all five capacity components can be extracted")
    component_total = sum(Decimal(value) for value in components_line.groups())
    check(component_total == capacity, "five capacity components sum to the headline")

    numerator = capture(r"Numerator:\s*([0-9,]+\.?[0-9]*) MU", text, "generation numerator")
    denominator = capture(r"Denominator:\s*([0-9,]+\.?[0-9]*) MU", text, "generation denominator")
    calculated = (numerator / denominator * Decimal(100)).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    )
    check(numerator == Decimal("409127.35"), "CEA inclusive generation numerator matches recorded value")
    check(denominator == Decimal("1829697.94"), "CEA total generation denominator matches recorded value")
    check(calculated == Decimal("22.36"), "percentage recalculates to 22.36%")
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
