#!/usr/bin/env python3
"""Build GitHub Pages from a tiny, explicit buyer-facing publication manifest."""
from __future__ import annotations

import json
import shutil
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "factory" / "public_pages_manifest.json"


class LocalLinkParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.links: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        for key in ("href", "src"):
            value = values.get(key)
            if value:
                self.links.append(value)


def build_public_pages_artifact(root: Path = ROOT, destination: Path | None = None) -> list[str]:
    root = Path(root).resolve()
    destination = Path(destination or (root / "_site")).resolve()
    manifest_path = root / "factory" / "public_pages_manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    allowed = manifest.get("allowed_files")
    if manifest.get("schema_version") != 1 or not isinstance(allowed, list) or not allowed:
        raise SystemExit("PUBLIC_ARTIFACT_FAIL: invalid publication manifest")
    if len(allowed) != len(set(allowed)) or any(not isinstance(p, str) for p in allowed):
        raise SystemExit("PUBLIC_ARTIFACT_FAIL: manifest paths must be unique strings")

    if destination == root or root in destination.parents:
        # _site is the sole supported in-repository destination.
        if destination != root / "_site":
            raise SystemExit("PUBLIC_ARTIFACT_FAIL: unsafe staging destination")
    if destination.exists():
        shutil.rmtree(destination)
    destination.mkdir(parents=True)

    for relative in allowed:
        source = (root / relative).resolve()
        if not source.is_relative_to(root) or not source.is_file() or (root / relative).is_symlink():
            raise SystemExit(f"PUBLIC_ARTIFACT_FAIL: missing, symlinked, or unsafe source: {relative}")
        target = destination / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)

    feed_path = destination / "generated" / "product-catalog-public.json"
    try:
        feed = json.loads(feed_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise SystemExit(f"PUBLIC_ARTIFACT_FAIL: public catalogue feed invalid: {exc}")
    offers = feed.get("offers")
    if not isinstance(offers, list) or feed.get("offer_count") != len(offers):
        raise SystemExit("PUBLIC_ARTIFACT_FAIL: catalogue offer_count does not match offers")
    if not isinstance(feed.get("admission_status"), str):
        raise SystemExit("PUBLIC_ARTIFACT_FAIL: catalogue admission status missing")

    # Every local link in the published HTML must resolve inside this exact artifact.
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
        "approved_offer_count": len(offers),
        "truth_boundary": "Only the three manifest paths are deployed; repository history and Git blobs remain separately public."
    }, ensure_ascii=False))
    return actual


if __name__ == "__main__":
    build_public_pages_artifact()
