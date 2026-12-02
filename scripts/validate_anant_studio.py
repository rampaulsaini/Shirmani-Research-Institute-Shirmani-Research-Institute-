#!/usr/bin/env python3
"""Fail-closed consistency checks for internal Anant Studio and public sale catalogue."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "factory" / "product-catalog.json"
MANIFEST = ROOT / "config" / "social-publishing-manifest.json"
SOCIAL_ACCOUNTS = ROOT / "config" / "social-accounts.json"
SCHEMA = ROOT / "schema" / "social-publishing-manifest.schema.json"
STUDIO_ID = "P-STUDIO-001"
PUBLIC_PILOT_ID = "SRI-SVC-001"
HIDDEN_STATUS = "HIDDEN_FROM_PUBLIC_CATALOG_UNVERIFIED"


def load(path: Path):
    if not path.is_file():
        raise SystemExit(f"FAIL: required file missing: {path.relative_to(ROOT)}")
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise SystemExit(f"FAIL: invalid JSON in {path.relative_to(ROOT)}: {exc}") from exc


def main() -> None:
    catalog = load(CATALOG)
    manifest = load(MANIFEST)
    social_directory = load(SOCIAL_ACCOUNTS).get("accounts", [])
    schema = load(SCHEMA)
    schema_required = set(schema.get("required", []))
    schema_properties = set(schema.get("properties", {}))
    manifest_keys = set(manifest)
    if not schema_required.issubset(schema_properties):
        raise SystemExit("FAIL: schema required keys are missing from schema properties")
    if schema.get("additionalProperties") is False and not manifest_keys.issubset(schema_properties):
        raise SystemExit("FAIL: manifest contains top-level fields not allowed by schema: " + ", ".join(sorted(manifest_keys - schema_properties)))
    if not schema_required.issubset(manifest_keys):
        raise SystemExit("FAIL: manifest is missing schema-required top-level fields")

    offers = [
        offer
        for lane in catalog.get("lanes", [])
        for offer in lane.get("offers", [])
        if isinstance(offer, dict)
    ]
    studio_matches = [offer for offer in offers if offer.get("id") == STUDIO_ID]
    pilot_matches = [offer for offer in offers if offer.get("id") == PUBLIC_PILOT_ID]
    errors = []
    if studio_matches:
        errors.append("Anant Studio must remain hidden from the public sale catalogue until media, rights, scope and price are independently verified")
    if len(offers) != 1 or len(pilot_matches) != 1:
        errors.append("SRI-SVC-001 must be the only public catalogue source record")
    if manifest.get("studio", {}).get("product_id") != STUDIO_ID:
        errors.append("manifest studio.product_id must retain the internal Anant Studio reference")
    if manifest.get("studio", {}).get("release_status") != "DEMO_PROPOSED":
        errors.append("Anant Studio must remain DEMO_PROPOSED")
    if manifest.get("studio", {}).get("voice_status") != "ORIGINAL_USER_AUDIO_REQUIRED":
        errors.append("voice must remain pending until original authorised audio exists")
    if manifest.get("catalog_product_status") != HIDDEN_STATUS:
        errors.append("Anant Studio must be marked hidden from the public catalog until verified")
    if pilot_matches:
        pilot = pilot_matches[0]
        if pilot.get("commercial_status") != "PILOT_ENQUIRY_ONLY":
            errors.append("SRI-SVC-001 must remain enquiry-only until written order acceptance")
        if pilot.get("price_inr") != 999 or "proposed" not in str(pilot.get("price_note", "")).lower():
            errors.append("SRI-SVC-001 price must remain explicitly proposed")
        if pilot.get("dispatch") != "NO_AUTOMATIC_DISPATCH":
            errors.append("SRI-SVC-001 must not auto-dispatch")
        if pilot.get("sales_verified") is not False or pilot.get("payment_verified") is not False:
            errors.append("SRI-SVC-001 must not claim verified sales or payment")

    publishing = manifest.get("publishing", {})
    if publishing.get("mode") != "DRY_RUN" or publishing.get("live_publish_enabled") is not False:
        errors.append("live publishing must remain disabled")
    if publishing.get("approval", {}).get("human_approval_required") is not True:
        errors.append("human content approval must be required")
    accounts = manifest.get("accounts", [])
    if not isinstance(accounts, list) or len(accounts) != 20:
        errors.append("expected the 20 existing account/link records; do not imply all are social accounts")
    source_by_url = {item.get("url"): item for item in social_directory if isinstance(item, dict)}
    manifest_by_url = {item.get("url"): item for item in accounts if isinstance(item, dict)}
    if len(manifest_by_url) != len(accounts):
        errors.append("manifest contains duplicate or invalid account records")
    if set(source_by_url) != set(manifest_by_url):
        errors.append("manifest URLs must exactly match config/social-accounts.json")
    for url, source in source_by_url.items():
        account = manifest_by_url.get(url)
        if not account:
            continue
        if account.get("platform") != source.get("platform"):
            errors.append(f"platform mismatch for {account.get('label', url)}")
        if account.get("source_api_status") != source.get("api_status"):
            errors.append(f"source API status mismatch for {account.get('label', url)}")
        if account.get("account_kind") == "external_store_link":
            if account.get("permission") != "NOT_APPLICABLE" or account.get("connection_status") != "NOT_A_SOCIAL_API":
                errors.append("external store must not be counted as a social API account")
        elif account.get("permission") != "PENDING_VERIFICATION" or account.get("connection_status") != "PENDING_VERIFICATION":
            errors.append(f"account permission/connection must remain pending: {account.get('label', 'unknown')}")
    if manifest.get("income_evidence", {}).get("payment_status") != "NO_PAYMENT_CLAIMED":
        errors.append("no payment may be claimed without provider/bank evidence")
    if errors:
        for error in errors:
            print("FAIL:", error)
        raise SystemExit(1)
    print("PASS: Anant Studio remains internal/demo-only and is excluded from the public sale catalogue.")
    print("PASS: SRI-SVC-001 is the only public pilot enquiry; price, sale and payment remain unverified.")
    print("PASS: social publishing remains DRY_RUN; all 20 link records match and permissions remain pending.")
    print("PASS: payment status remains NO_PAYMENT_CLAIMED.")


if __name__ == "__main__":
    main()
