#!/usr/bin/env python3
"""Build a fail-closed four-file GitHub Pages artifact for the single pilot enquiry."""
from __future__ import annotations

import json
import re
import shutil
from html.parser import HTMLParser
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_ALLOWED_FILES = (
    "index.html",
    "products.html",
    "first-paid-pilot-offer.html",
    "generated/product-catalog-public.json",
)
FORBIDDEN_TAGS = {"script", "iframe", "frame", "frameset", "object", "embed", "form", "base", "video", "audio", "source"}
FORBIDDEN_ATTRS = {"srcdoc", "srcset", "action", "formaction"}


class LocalLinkParser(HTMLParser):
    """Reject active embedded content and collect local href/src links."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.links: list[str] = []
        self.in_style = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag = tag.lower()
        if tag in FORBIDDEN_TAGS:
            raise SystemExit(f"PUBLIC_ARTIFACT_FAIL: forbidden HTML element: {tag}")
        values = {key.lower(): value or "" for key, value in attrs}
        for key, value in values.items():
            if key.startswith("on") or key in FORBIDDEN_ATTRS:
                raise SystemExit(f"PUBLIC_ARTIFACT_FAIL: forbidden HTML attribute: {key}")
            if re.search(r"(?i)(?:javascript|vbscript|data)\s*:", value):
                raise SystemExit(f"PUBLIC_ARTIFACT_FAIL: active content URL in {tag}[{key}]")
            if re.search(r"(?i)(?:url\s*\(|@import)", value):
                raise SystemExit(f"PUBLIC_ARTIFACT_FAIL: external CSS resource in {tag}[{key}]")
        if tag == "meta" and values.get("http-equiv", "").strip().lower() == "refresh":
            raise SystemExit("PUBLIC_ARTIFACT_FAIL: meta refresh is forbidden")
        if tag == "link" and "stylesheet" in values.get("rel", "").lower().split():
            stylesheet = urlsplit(values.get("href", ""))
            if stylesheet.scheme or stylesheet.netloc:
                raise SystemExit("PUBLIC_ARTIFACT_FAIL: remote stylesheet is forbidden")
        if tag == "style":
            self.in_style = True
        for key in ("href", "src"):
            value = values.get(key)
            if value:
                parts = urlsplit(value)
                if key == "src" and (parts.scheme or parts.netloc):
                    raise SystemExit("PUBLIC_ARTIFACT_FAIL: remote embedded resource is forbidden")
                self.links.append(value)

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == "style":
            self.in_style = False

    def handle_data(self, data: str) -> None:
        if self.in_style and re.search(r"(?i)(?:url\s*\(|@import)", data):
            raise SystemExit("PUBLIC_ARTIFACT_FAIL: remote CSS resource is forbidden")


def _validated_manifest(root: Path) -> list[str]:
    manifest_path = root / "factory" / "public_pages_manifest.json"
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise SystemExit(f"PUBLIC_ARTIFACT_FAIL: publication manifest unreadable: {exc}")
    if not isinstance(manifest, dict):
        raise SystemExit("PUBLIC_ARTIFACT_FAIL: publication manifest must be an object")
    allowed = manifest.get("allowed_files")
    if manifest.get("schema_version") != 1 or not isinstance(allowed, list):
        raise SystemExit("PUBLIC_ARTIFACT_FAIL: invalid publication manifest")
    for relative in allowed:
        if not isinstance(relative, str) or not relative:
            raise SystemExit("PUBLIC_ARTIFACT_FAIL: manifest paths must be non-empty strings")
        path = PurePosixPath(relative)
        if path.is_absolute() or relative != path.as_posix() or any(part in ("", ".", "..") for part in path.parts) or "\\" in relative:
            raise SystemExit(f"PUBLIC_ARTIFACT_FAIL: non-canonical manifest path: {relative!r}")
    if tuple(allowed) != REQUIRED_ALLOWED_FILES:
        raise SystemExit("PUBLIC_ARTIFACT_FAIL: manifest differs from the fixed four-file allowlist")
    return list(REQUIRED_ALLOWED_FILES)


def _validate_pilot_feed(feed_path: Path) -> None:
    try:
        feed = json.loads(feed_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise SystemExit(f"PUBLIC_ARTIFACT_FAIL: public catalogue feed invalid: {exc}")
    offers = feed.get("offers") if isinstance(feed, dict) else None
    if not isinstance(offers, list) or feed.get("offer_count") != 1 or len(offers) != 1:
        raise SystemExit("PUBLIC_ARTIFACT_FAIL: exactly one pilot enquiry must be public")
    offer = offers[0]
    checks = {
        "id": "SRI-SVC-001",
        "commercial_status": "PILOT_ENQUIRY_ONLY",
        "public_visibility": "PUBLIC_PILOT_ENQUIRY",
        "asset_evidence": "PUBLIC_OFFER_PAGE_IN_MAIN_SOURCE",
        "offer_page": "first-paid-pilot-offer.html",
        "dispatch": "NO_AUTOMATIC_DISPATCH",
        "income_status": "UNVERIFIED",
    }
    for key, expected in checks.items():
        if offer.get(key) != expected:
            raise SystemExit(f"PUBLIC_ARTIFACT_FAIL: pilot feed {key} must equal {expected!r}")
    if offer.get("price_inr") != 999 or "proposed" not in str(offer.get("price_note", "")).lower():
        raise SystemExit("PUBLIC_ARTIFACT_FAIL: pilot price must remain explicitly proposed")
    if offer.get("sales_verified") is not False or offer.get("payment_verified") is not False:
        raise SystemExit("PUBLIC_ARTIFACT_FAIL: no unverified sales/payment claim may be published")


def build_public_pages_artifact(root: Path = ROOT, destination: Path | None = None) -> list[str]:
    root = Path(root).resolve()
    destination_arg = Path(destination) if destination is not None else root / "_site"
    if not destination_arg.is_absolute():
        destination_arg = root / destination_arg
    if destination_arg.resolve() != root / "_site" or destination_arg.is_symlink():
        raise SystemExit("PUBLIC_ARTIFACT_FAIL: unsafe staging destination")
    destination = root / "_site"
    allowed = _validated_manifest(root)

    if destination.exists():
        if destination.is_symlink() or not destination.is_dir():
            raise SystemExit("PUBLIC_ARTIFACT_FAIL: staging destination must be a real directory")
        shutil.rmtree(destination)
    destination.mkdir(parents=True)

    for relative in allowed:
        source = root
        for part in PurePosixPath(relative).parts:
            source = source / part
            if source.is_symlink():
                raise SystemExit(f"PUBLIC_ARTIFACT_FAIL: symlinked source path: {relative}")
        resolved_source = source.resolve()
        if not resolved_source.is_relative_to(root) or not resolved_source.is_file():
            raise SystemExit(f"PUBLIC_ARTIFACT_FAIL: missing or unsafe source: {relative}")
        target = destination / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(resolved_source, target)

    _validate_pilot_feed(destination / "generated" / "product-catalog-public.json")

    for relative in allowed:
        if not relative.endswith(".html"):
            continue
        parser = LocalLinkParser()
        parser.feed((destination / relative).read_text(encoding="utf-8"))
        for link in parser.links:
            parts = urlsplit(link)
            if parts.scheme or parts.netloc or link.startswith("#"):
                continue
            target_path = unquote(parts.path)
            if not target_path:
                continue
            target = (destination / relative).parent.joinpath(target_path).resolve()
            if not target.is_relative_to(destination):
                raise SystemExit(f"PUBLIC_ARTIFACT_FAIL: link escapes artifact: {relative} -> {link}")
            if target.is_dir():
                target = target / "index.html"
            if not target.is_file():
                raise SystemExit(f"PUBLIC_ARTIFACT_FAIL: broken local link: {relative} -> {link}")

    actual = sorted(str(path.relative_to(destination)) for path in destination.rglob("*") if path.is_file())
    expected = sorted(allowed)
    if actual != expected:
        raise SystemExit(
            "PUBLIC_ARTIFACT_FAIL: staged paths differ from manifest; "
            f"unexpected={sorted(set(actual)-set(expected))}, missing={sorted(set(expected)-set(actual))}"
        )
    print(json.dumps({
        "gate": "PUBLIC_PAGES_ALLOWLIST_ARTIFACT",
        "result": "PASS",
        "files": actual,
        "approved_offer_count": 0,
        "pilot_enquiry_count": 1,
        "truth_boundary": "One enquiry-only pilot; no approved checkout, dispatch, sale or payment is claimed."
    }, ensure_ascii=False))
    return actual


if __name__ == "__main__":
    build_public_pages_artifact()
