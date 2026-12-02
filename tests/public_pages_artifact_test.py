#!/usr/bin/env python3
"""Regression tests proving the Pages artifact is constructed only from its manifest."""
from __future__ import annotations

import json
import tempfile
from pathlib import Path

from factory.build_public_pages_artifact import build_public_pages_artifact


def make_fixture(root: Path) -> None:
    (root / "factory").mkdir(parents=True)
    (root / "generated").mkdir()
    (root / "factory" / "public_pages_manifest.json").write_text(json.dumps({
        "schema_version": 1,
        "allowed_files": ["index.html", "products.html", "generated/product-catalog-public.json"]
    }), encoding="utf-8")
    (root / "index.html").write_text('<a href="products.html">Catalogue</a>', encoding="utf-8")
    (root / "products.html").write_text('<a href="index.html">Home</a><a href="generated/product-catalog-public.json">Feed</a>', encoding="utf-8")
    (root / "generated" / "product-catalog-public.json").write_text(json.dumps({
        "schema_version": 2,
        "admission_status": "NO_APPROVED_AUTONOMOUS_OFFERS",
        "offer_count": 0,
        "offers": []
    }), encoding="utf-8")
    (root / "generated" / "customer-review-ledger.json").write_text('{"private":"must not ship"}', encoding="utf-8")
    (root / "generated" / "research-paper-draft-001.md").write_text("internal draft", encoding="utf-8")
    (root / "factory" / "internal-config.json").write_text('{"secret":"not deployed"}', encoding="utf-8")


def must_fail(root: Path, expected: str, destination: Path | None = None) -> None:
    try:
        build_public_pages_artifact(root, destination)
    except SystemExit as exc:
        assert expected in str(exc), (expected, str(exc))
    else:
        raise AssertionError(f"expected fail-closed error containing {expected!r}")


def main() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        make_fixture(root)
        destination = root / "_site"
        paths = build_public_pages_artifact(root, destination)
        expected = [
            "generated/product-catalog-public.json",
            "index.html",
            "products.html",
        ]
        assert paths == expected, paths
        assert sorted(str(p.relative_to(destination)) for p in destination.rglob("*") if p.is_file()) == expected
        assert not (destination / "generated" / "customer-review-ledger.json").exists()
        assert not (destination / "generated" / "research-paper-draft-001.md").exists()
        assert not (destination / "factory" / "internal-config.json").exists()

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        make_fixture(root)
        (root / "products.html").write_text('<a href="../outside.html">escape</a>', encoding="utf-8")
        must_fail(root, "link escapes artifact")

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        make_fixture(root)
        manifest = root / "factory" / "public_pages_manifest.json"
        payload = json.loads(manifest.read_text(encoding="utf-8"))
        payload["allowed_files"] = ["../outside.html"]
        manifest.write_text(json.dumps(payload), encoding="utf-8")
        must_fail(root, "non-canonical manifest path")

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        make_fixture(root)
        manifest = root / "factory" / "public_pages_manifest.json"
        payload = json.loads(manifest.read_text(encoding="utf-8"))
        payload["allowed_files"] = [{"path": "index.html"}]
        manifest.write_text(json.dumps(payload), encoding="utf-8")
        must_fail(root, "non-empty strings")

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        make_fixture(root)
        must_fail(root, "unsafe staging destination", root / "unsafe")

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        make_fixture(root)
        (root / "linked.html").write_text("do not copy through symlink", encoding="utf-8")
        (root / "index.html").unlink()
        (root / "index.html").symlink_to(root / "linked.html")
        must_fail(root, "symlinked source path")


    # The manifest is not allowed to widen the reviewed publication boundary.
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        make_fixture(root)
        manifest = root / "factory" / "public_pages_manifest.json"
        payload = json.loads(manifest.read_text(encoding="utf-8"))
        payload["allowed_files"].append("generated/research-paper-draft-001.md")
        manifest.write_text(json.dumps(payload), encoding="utf-8")
        must_fail(root, "fixed three-file allowlist")

    # No catalogue item can publish until an explicit evidence/approval gate exists.
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        make_fixture(root)
        feed = root / "generated" / "product-catalog-public.json"
        payload = json.loads(feed.read_text(encoding="utf-8"))
        payload["offer_count"] = 1
        payload["admission_status"] = "APPROVED"
        payload["offers"] = [{"id": "unverified"}]
        feed.write_text(json.dumps(payload), encoding="utf-8")
        must_fail(root, "no offer may publish")

    # Buyer pages must remain inert: no active embeds, forms, event handlers or remote CSS.
    for unsafe_html in (
        '<script>alert(1)</script>',
        '<form action="/collect"><input></form>',
        '<iframe src="https://example.invalid"></iframe>',
        '<a onclick="alert(1)" href="index.html">click</a>',
        '<meta http-equiv="refresh" content="0;url=https://example.invalid">',
        '<style>body{background:url(https://example.invalid/x)}</style>',
    ):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_fixture(root)
            (root / "index.html").write_text(unsafe_html, encoding="utf-8")
            must_fail(root, "forbidden" if any(x in unsafe_html for x in ("script", "form", "iframe", "onclick")) else "forbidden" if "refresh" in unsafe_html else "remote CSS")

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        make_fixture(root)
        (root / "index.html").write_text(
            '<link rel="stylesheet" href="https://example.invalid/site.css">',
            encoding="utf-8",
        )
        must_fail(root, "external stylesheet")

    print("PUBLIC_PAGES_ARTIFACT_TEST: PASS")


if __name__ == "__main__":
    main()
