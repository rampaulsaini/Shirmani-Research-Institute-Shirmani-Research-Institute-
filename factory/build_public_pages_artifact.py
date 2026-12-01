#!/usr/bin/env python3
"""Build GitHub Pages from a tiny, explicit buyer-facing publication manifest."""
from __future__ import annotations

import json
import shutil
from html.parser import HTMLParser
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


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


def _validated_manifest(root: Path) -> list[str]:
    manifest_path = root / "factory" / "public_pages_manifest.json"
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise SystemExit(f"PUBLIC_ARTIFACT_FAIL: publication manifest unreadable: {exc}")
    if not isinstance(manifest, dict):
        raise SystemExit("PUBLIC_ARTIFACT_FAIL: publication manifest must be an object")
    allowed = manifest.get("allowed_files")
    if manifest.get("schema_version") != 1 or not isinstance(allowed, list) or not allowed:
        raise SystemExit("PUBLIC_ARTIFACT_FAIL: invalid publication manifest")
    if any(not isinstance(path, str) or not path for path in allowed):
        raise SystemExit("PUBLIC_ARTIFACT_FAIL: manifest paths must be non-empty strings")

    canonical: list[str] = []
    for relative in allowed:
        path = PurePosixPath(relative)
        if (
            path.is_absolute()
            or relative != path.as_posix()
            or any(part in ("", ".", "..") for part in path.parts)
            or "\\" in relative
        ):
            raise SystemExit(f"PUBLIC_ARTIFACT_FAIL: non-canonical manifest path: {relative!r}")
        canonical.append(relative)
    if len(canonical) != len(set(canonical)) or len(canonical) != len({p.casefold() for p in canonical}):
        raise SystemExit("PUBLIC_ARTIFACT_FAIL: manifest paths must be unique, including case")
    return canonical


def build_public_pages_artifact(root: Path = ROOT, destination: Path | None = None) -> list[str]:
    root = Path(root).resolve()
    destination_arg = Path(destination) if destination is not None else root / "_site"
    if not destination_arg.is_absolute():
        destination_arg = root / destination_arg
    # Never recursively delete a caller-selected directory. The only permitted
    # destination is the dedicated staging directory inside this repository root.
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

    feed_path = destination / "generated" / "product-catalog-public.json"
    try:
        feed = json.loads(feed_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise SystemExit(f"PUBLIC_ARTIFACT_FAIL: public catalogue feed invalid: {exc}")
    if not isinstance(feed, dict):
        raise SystemExit("PUBLIC_ARTIFACT_FAIL: public catalogue feed must be an object")
    offers = feed.get("offers")
    if not isinstance(offers, list) or feed.get("offer_count") != len(offers):
        raise SystemExit("PUBLIC_ARTIFACT_FAIL: catalogue offer_count does not match offers")
    if not isinstance(feed.get("admission_status"), str):
        raise SystemExit("PUBLIC_ARTIFACT_FAIL: catalogue admission status missing")

    # Every local href/src in the published HTML must resolve inside this artifact.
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
        "truth_boundary": "Only the manifest paths are deployed; repository history and Git blobs remain separately public."
    }, ensure_ascii=False))
    return actual


if __name__ == "__main__":
    build_public_pages_artifact()
