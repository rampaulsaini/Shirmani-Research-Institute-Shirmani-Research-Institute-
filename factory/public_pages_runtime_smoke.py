#!/usr/bin/env python3
"""Check the deployed GitHub Pages runtime, not just the pre-deploy workspace."""
from __future__ import annotations

import hashlib
import json
import os
import time
from datetime import datetime, timezone
from urllib.error import HTTPError, URLError
from urllib.parse import urljoin, urlsplit, urlunsplit, parse_qsl, urlencode
from urllib.request import Request, urlopen

BASE = os.environ.get("PAGES_URL", "").strip()
if not BASE.startswith(("https://", "http://")):
    raise SystemExit("PAGES_RUNTIME_SMOKE_FAIL: PAGES_URL must be an HTTP(S) URL")
BASE = BASE.rstrip("/") + "/"

ROUTES = (
    "",
    "showroom/public-product-showroom.html",
    "showroom-public.html",
    "showroom/shirmani-supreme-character-studio.html",
    "showroom/shirmani-supreme-heart-view-preview.html",
    "product-order.html",
    "showroom/public-order-scope-builder.html",
    "showroom/global-product-sales-desk.html",
    "writing-research-enquiry.html",
    "writing-research-sales.html",
    "services-writing-research.html",
    "writing-research-portfolio.html",
    "global-outreach-and-service-sales-workbench.html",
    "outreach-income-workbench.html",
    "showroom/first-client-deliverable-studio.html",
    "generated/live-production-state.json",
    "generated/product-qc-gate.json",
    "generated/pages-artifact-manifest.json",
    "generated/public-production-asset-overlay.json",
    "generated/public-production-index.html",
    "generated/public-production-catalog.json",
    "generated/public-production-module-index.json",
)


def fetch(route: str) -> tuple[bytes, str]:
    url = urljoin(BASE, route)
    last_error = "no response"
    last_url = url
    last_status = "no response"
    last_content_type = "unknown"
    last_body_snippet = ""
    for attempt in range(1, 9):
        try:
            # GitHub Pages/CDN can briefly serve an older deployment after the
            # deploy action reports success. Give every request a unique query
            # key as well as Cache-Control so the smoke gate checks the newest
            # published representation rather than a cached JSON response.
            parts = urlsplit(url)
            query = dict(parse_qsl(parts.query, keep_blank_values=True))
            query["_shirmani_runtime_smoke"] = f"{time.time_ns()}-{attempt}"
            request_url = urlunsplit(
                (parts.scheme, parts.netloc, parts.path, urlencode(query), parts.fragment)
            )
            request = Request(
                request_url,
                headers={
                    "User-Agent": "SHIRMANI-Pages-Runtime-Smoke/1.0",
                    "Cache-Control": "no-cache, no-store, max-age=0",
                    "Pragma": "no-cache",
                },
            )
            last_url = request_url
            with urlopen(request, timeout=20) as response:
                body = response.read()
                last_status = str(response.status)
                last_content_type = response.headers.get("Content-Type", "unknown")
                last_body_snippet = body[:240].decode("utf-8", errors="replace").replace("\n", " ")
                if response.status != 200:
                    last_error = f"HTTP {response.status}"
                elif not body:
                    last_error = "empty response"
                else:
                    print(
                        f"ROUTE_HTTP route={route or '/'} status={response.status} "
                        f"requested_url={request_url} final_url={response.geturl()} "
                        f"content_type={last_content_type} bytes={len(body)}"
                    )
                    return body, last_content_type
        except HTTPError as exc:
            last_url = exc.geturl()
            last_status = str(exc.code)
            last_content_type = exc.headers.get("Content-Type", "unknown")
            try:
                last_body_snippet = exc.read(240).decode("utf-8", errors="replace").replace("\n", " ")
            except OSError:
                last_body_snippet = ""
            last_error = f"HTTP {exc.code}"
        except (URLError, TimeoutError, OSError) as exc:
            last_error = str(exc)
        if attempt < 8:
            time.sleep(8)
    raise SystemExit(
        f"PAGES_RUNTIME_SMOKE_FAIL: route={route or '/'} base_url={BASE} "
        f"last_url={last_url} status={last_status} content_type={last_content_type} "
        f"body_snippet={last_body_snippet!r} error={last_error}"
    )


responses = {}
for route in ROUTES:
    body, content_type = fetch(route)
    responses[route] = body
    print(f"ROUTE_PASS {route or '/'} bytes={len(body)} content_type={content_type}")

# Exercise the customer-facing commercial path as part of the deployed smoke:
# product pages must gate payment on an explicitly approved price, and the
# enquiry builder must clearly disclose that it does not send or confirm orders.
order_html = responses["product-order.html"].decode("utf-8", errors="replace")
for required in ('function approvedPrice(p)', 'p.commercial_status==="PRICE_APPROVED"', "PAYMENT PAUSED"):
    if required not in order_html:
        raise SystemExit(f"PAGES_RUNTIME_SMOKE_FAIL: product-order.html missing commercial guard {required!r}")
enquiry_html = responses["showroom/public-order-scope-builder.html"].decode("utf-8", errors="replace")
for required in ("Enquiry draft only", "not sent", "no payment recorded"):
    if required.lower() not in enquiry_html.lower():
        raise SystemExit(f"PAGES_RUNTIME_SMOKE_FAIL: public order scope builder missing truth disclosure {required!r}")

# Verify the actual public income path as well as the production catalogue.
# These checks prove that the pages are reachable and contain the expected
# human-operated contact paths and honest capability boundaries; they do not
# prove a customer replied, a sale occurred, or payment was received.
commercial_checks = {
    "services-writing-research.html": (
        "mailto:sainirampaul60@gmail.com",
        "wa.me/918082935186",
        "proposed starting",
    ),
    "writing-research-sales.html": (
        "writing-research-enquiry.html",
        "not verified market rates",
    ),
    "writing-research-portfolio.html": (
        "illustrative",
        "writing-research-enquiry.html",
    ),
    "global-outreach-and-service-sales-workbench.html": (
        "does not contact customers",
        "does not verify bank receipts",
    ),
    "outreach-income-workbench.html": (
        "nothing is sent automatically",
        "no backend",
    ),
    "showroom/first-client-deliverable-studio.html": (
        "does not independently research the web",
        "does not accept payments",
    ),
}
for route, required_markers in commercial_checks.items():
    html = responses[route].decode("utf-8", errors="replace").lower()
    for marker in required_markers:
        if marker.lower() not in html:
            raise SystemExit(
                f"PAGES_RUNTIME_SMOKE_FAIL: {route} missing commercial-path marker {marker!r}"
            )
print(json.dumps({
    "gate": "PUBLIC_INCOME_FUNNEL_SMOKE",
    "result": "PASS",
    "commercial_routes_checked": len(commercial_checks),
    "truth_boundary": "route/content checks do not establish customer response, order, payment or delivery",
}, ensure_ascii=False))


def read_json(route: str) -> dict:
    try:
        value = json.loads(responses[route].decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise SystemExit(f"PAGES_RUNTIME_SMOKE_FAIL: invalid deployed JSON {route}: {exc}")
    if not isinstance(value, dict):
        raise SystemExit(f"PAGES_RUNTIME_SMOKE_FAIL: deployed JSON {route} must be an object")
    return value


live = read_json("generated/live-production-state.json")
expected_live_sha256 = os.environ.get("EXPECTED_LIVE_STATE_SHA256", "").strip()
expected_live_generated_at = os.environ.get("EXPECTED_LIVE_STATE_GENERATED_AT", "").strip()
actual_live_sha256 = hashlib.sha256(responses["generated/live-production-state.json"]).hexdigest()
actual_live_generated_at = str(live.get("generated_at", ""))
print(
    "PUBLIC_STATE_FINGERPRINT "
    f"expected_generated_at={expected_live_generated_at or 'NOT_PROVIDED'} "
    f"expected_sha256={expected_live_sha256 or 'NOT_PROVIDED'} "
    f"actual_generated_at={actual_live_generated_at or 'MISSING'} "
    f"actual_sha256={actual_live_sha256}"
)
# GitHub Pages can acknowledge a deployment before every edge serves the
# new artifact. Retry only the public-state fingerprint check; do not rebuild,
# regenerate products, or weaken the equality requirement.
FINGERPRINT_PROPAGATION_ATTEMPTS = 24
FINGERPRINT_PROPAGATION_INTERVAL_SECONDS = 10

if expected_live_sha256 and actual_live_sha256 != expected_live_sha256:
    for attempt in range(1, FINGERPRINT_PROPAGATION_ATTEMPTS + 1):
        print(
            "PUBLIC_STATE_PROPAGATION_WAIT "
            f"attempt={attempt}/{FINGERPRINT_PROPAGATION_ATTEMPTS} "
            f"expected_sha256={expected_live_sha256} actual_sha256={actual_live_sha256}"
        )
        if attempt == FINGERPRINT_PROPAGATION_ATTEMPTS:
            break
        time.sleep(FINGERPRINT_PROPAGATION_INTERVAL_SECONDS)
        refreshed_body, _ = fetch("generated/live-production-state.json")
        refreshed_sha256 = hashlib.sha256(refreshed_body).hexdigest()
        if refreshed_sha256 == expected_live_sha256:
            responses["generated/live-production-state.json"] = refreshed_body
            live = read_json("generated/live-production-state.json")
            actual_live_sha256 = refreshed_sha256
            actual_live_generated_at = str(live.get("generated_at", ""))
            print(
                "PUBLIC_STATE_FINGERPRINT_MATCH "
                f"attempt={attempt + 1}/{FINGERPRINT_PROPAGATION_ATTEMPTS} "
                f"generated_at={actual_live_generated_at} sha256={actual_live_sha256}"
            )
            break
        actual_live_sha256 = refreshed_sha256
        try:
            refreshed_live = json.loads(refreshed_body.decode("utf-8"))
            actual_live_generated_at = str(refreshed_live.get("generated_at", ""))
        except (UnicodeDecodeError, json.JSONDecodeError):
            actual_live_generated_at = "INVALID_JSON"
    if actual_live_sha256 != expected_live_sha256:
        raise SystemExit(
            "PAGES_RUNTIME_SMOKE_FAIL: deployed live-production-state.json did not reach "
            "the pre-upload artifact fingerprint within "
            f"{FINGERPRINT_PROPAGATION_ATTEMPTS * FINGERPRINT_PROPAGATION_INTERVAL_SECONDS} seconds; "
            "deployment ordering/artifact contents may be inconsistent "
            f"(expected_generated_at={expected_live_generated_at or 'NOT_PROVIDED'}, "
            f"actual_generated_at={actual_live_generated_at or 'MISSING'}, "
            f"expected_sha256={expected_live_sha256}, actual_sha256={actual_live_sha256})"
        )
target = int(os.environ.get("PRODUCT_TARGET", "5000"))
overlay = read_json("generated/public-production-asset-overlay.json")
qc = read_json("generated/product-qc-gate.json")
manifest = read_json("generated/pages-artifact-manifest.json")

# The deployed QC result must describe the same production build as the
# deployed asset overlay and live status. A successful HTTP deployment alone
# must never leave a stale or contradictory QC count publicly visible.
qc_catalog = qc.get("catalog_count")
qc_produced = qc.get("produced_count")
qc_passed = qc.get("qc_passed")
qc_failed = qc.get("qc_failed")
overlay_produced = overlay.get("produced_count")
if qc_catalog != target or live.get("catalog_identities") != target:
    raise SystemExit(
        "PAGES_RUNTIME_SMOKE_FAIL: deployed QC/live catalog target mismatch "
        f"(target={target}, qc_catalog={qc_catalog}, live_catalog={live.get('catalog_identities')!r})"
    )
if not isinstance(overlay_produced, int) or qc_produced != overlay_produced:
    raise SystemExit(
        "PAGES_RUNTIME_SMOKE_FAIL: deployed QC produced_count does not match overlay "
        f"(qc={qc_produced!r}, overlay={overlay_produced!r})"
    )
if not isinstance(qc_passed, int) or not isinstance(qc_failed, int):
    raise SystemExit("PAGES_RUNTIME_SMOKE_FAIL: deployed QC counters must be integers")
if qc_passed < 0 or qc_failed < 0 or qc_passed + qc_failed != qc_produced:
    raise SystemExit(
        "PAGES_RUNTIME_SMOKE_FAIL: deployed QC pass/fail counters do not reconcile "
        f"(produced={qc_produced!r}, passed={qc_passed!r}, failed={qc_failed!r})"
    )
expected_release = "QC_PASS_READY_FOR_DISPATCH" if qc_failed == 0 else "QC_REVIEW_REQUIRED"
if qc.get("release_state") != expected_release:
    raise SystemExit(
        "PAGES_RUNTIME_SMOKE_FAIL: deployed QC release_state contradicts failure count "
        f"(expected={expected_release}, actual={qc.get('release_state')!r})"
    )
expected_qc_state = (
    "QC_PASSED" if qc_passed == target and qc_failed == 0
    else "QC_REVIEW_REQUIRED" if qc_failed > 0
    else "READY_FOR_QC"
)
for key, expected in (
    ("qc_catalog_count", target),
    ("qc_produced_count", qc_produced),
    ("qc_passed", qc_passed),
    ("qc_failed", qc_failed),
):
    if live.get(key) != expected:
        raise SystemExit(
            f"PAGES_RUNTIME_SMOKE_FAIL: deployed live {key} does not match QC "
            f"(live={live.get(key)!r}, qc={expected!r})"
        )
if live.get("qc_state") != expected_qc_state:
    raise SystemExit(
        "PAGES_RUNTIME_SMOKE_FAIL: deployed live qc_state contradicts QC counters "
        f"(expected={expected_qc_state}, actual={live.get('qc_state')!r})"
    )
print(json.dumps({
    "gate": "PUBLIC_QC_RUNTIME_CONSISTENCY",
    "result": "PASS",
    "catalog_count": qc_catalog,
    "produced_count": qc_produced,
    "qc_passed": qc_passed,
    "qc_failed": qc_failed,
    "qc_state": expected_qc_state,
    "truth_boundary": "Deterministic structural QC is not independent verification, customer acceptance, dispatch, sale, or payment."
}, ensure_ascii=False))
expected_overlay_sha256 = os.environ.get("EXPECTED_OVERLAY_SHA256", "").strip()
actual_overlay_sha256 = hashlib.sha256(responses["generated/public-production-asset-overlay.json"]).hexdigest()
if expected_overlay_sha256 and actual_overlay_sha256 != expected_overlay_sha256:
    raise SystemExit(
        "PAGES_RUNTIME_SMOKE_FAIL: deployed overlay does not match the pre-upload workspace fingerprint "
        f"(expected={expected_overlay_sha256}, actual={actual_overlay_sha256})"
    )
manifest_files = manifest.get("required_files")
if not isinstance(manifest_files, list):
    raise SystemExit("PAGES_RUNTIME_SMOKE_FAIL: Pages artifact manifest required_files must be a list")
for item in manifest_files:
    if not isinstance(item, dict) or not isinstance(item.get("path"), str):
        raise SystemExit("PAGES_RUNTIME_SMOKE_FAIL: malformed Pages artifact manifest entry")
    route = item["path"]
    if route not in responses:
        raise SystemExit(f"PAGES_RUNTIME_SMOKE_FAIL: manifest route was not fetched: {route}")
    body = responses[route]
    actual = hashlib.sha256(body).hexdigest()
    if len(body) != item.get("bytes") or actual != item.get("sha256"):
        raise SystemExit(
            f"PAGES_RUNTIME_SMOKE_FAIL: deployed artifact mismatch for {route}; "
            f"expected_bytes={item.get('bytes')} actual_bytes={len(body)} "
            f"expected_sha256={item.get('sha256')} actual_sha256={actual}"
        )
print(json.dumps({
    "gate": "PAGES_ARTIFACT_DEPLOYED_FINGERPRINT",
    "result": "PASS",
    "manifest_run_id": manifest.get("run_id"),
    "verified_files": len(manifest_files),
    "overlay_sha256": actual_overlay_sha256,
    "truth_boundary": "Public deployed bytes are compared with the pre-upload workspace manifest; the Actions ZIP is not directly inspected."
}, ensure_ascii=False))
catalog = read_json("generated/public-production-catalog.json")
modules = read_json("generated/public-production-module-index.json")

for route, payload in (
    ("generated/live-production-state.json", live),
    ("generated/public-production-asset-overlay.json", overlay),
    ("generated/public-production-catalog.json", catalog),
    ("generated/public-production-module-index.json", modules),
):
    stamp = payload.get("generated_at")
    if not isinstance(stamp, str):
        raise SystemExit(f"PAGES_RUNTIME_SMOKE_FAIL: {route} has no generated_at timestamp")
    try:
        parsed = datetime.fromisoformat(stamp.replace("Z", "+00:00"))
        if parsed.tzinfo is None:
            raise ValueError("timezone required")
    except ValueError as exc:
        raise SystemExit(f"PAGES_RUNTIME_SMOKE_FAIL: invalid timestamp in {route}: {exc}")
    age = (datetime.now(timezone.utc) - parsed.astimezone(timezone.utc)).total_seconds()
    if age < -300 or age > 7200:
        raise SystemExit(f"PAGES_RUNTIME_SMOKE_FAIL: stale/future deployed file {route}, age_seconds={int(age)}")

produced = overlay.get("produced_count")
overlay_rows = overlay.get("products")
if live.get("catalog_identities") != target:
    raise SystemExit(f"PAGES_RUNTIME_SMOKE_FAIL: deployed live catalog target is {live.get('catalog_identities')!r}, expected {target}")
if overlay.get("product_count") != target:
    raise SystemExit(f"PAGES_RUNTIME_SMOKE_FAIL: deployed overlay target is {overlay.get('product_count')!r}, expected {target}")
if not isinstance(produced, int) or not isinstance(overlay_rows, list) or produced != len(overlay_rows):
    raise SystemExit("PAGES_RUNTIME_SMOKE_FAIL: deployed overlay produced_count does not match its products rows")
catalog_lanes = catalog.get("lanes")
catalog_results = catalog.get("cycle_results")
if not isinstance(catalog_lanes, dict) or not isinstance(catalog_results, int):
    raise SystemExit("PAGES_RUNTIME_SMOKE_FAIL: deployed production catalog has an unexpected schema")
if sum(value for value in catalog_lanes.values() if isinstance(value, int)) != catalog_results:
    raise SystemExit("PAGES_RUNTIME_SMOKE_FAIL: deployed production catalog lane counts do not match cycle_results")
module_rows = modules.get("modules")
if not isinstance(module_rows, dict) or modules.get("module_count") != len(module_rows):
    raise SystemExit("PAGES_RUNTIME_SMOKE_FAIL: deployed module index count does not match its modules")
if live.get("public_production_assets") != produced:
    raise SystemExit("PAGES_RUNTIME_SMOKE_FAIL: deployed live status and overlay produced_count disagree")
if live.get("independent_verification_claimed", 0) != 0:
    raise SystemExit("PAGES_RUNTIME_SMOKE_FAIL: production asset count must not imply independent verification")

print(json.dumps({
    "gate": "PAGES_RUNTIME_SMOKE",
    "result": "PASS",
    "base_url": BASE,
    "routes_checked": len(ROUTES),
    "catalog_target": target,
    "public_production_assets": produced,
    "independent_verification_claimed": live.get("independent_verification_claimed", 0),
    "truth_boundary": "public HTTP reachability and JSON consistency do not establish live-avatar, payment, sales, or independent QC readiness",
}, ensure_ascii=False))
