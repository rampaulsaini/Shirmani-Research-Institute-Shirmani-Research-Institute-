#!/usr/bin/env python3
"""Check newly introduced static local HTML links in a pull request.

HTMLParser treats script/style bodies as raw text, so JavaScript-generated
asset paths are not mistaken for literal navigable HTML links.
"""
from __future__ import annotations

import os
import subprocess
import sys
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

LINK_ATTRS = {"href", "src", "poster", "action"}
SKIP_SCHEMES = {"http", "https", "mailto", "tel", "javascript", "data", "blob", "sms", "upi"}


def git(*args: str) -> str:
    return subprocess.check_output(["git", *args], text=True, stderr=subprocess.STDOUT)


class StaticLinkParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.links: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        for name, value in attrs:
            if name.lower() in LINK_ATTRS and value:
                self.links.append(value)

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.handle_starttag(tag, attrs)


def links_in(source: str) -> list[str]:
    parser = StaticLinkParser()
    parser.feed(source)
    parser.close()
    return parser.links


def is_local_target(page: Path, raw: str) -> tuple[Path | None, str | None]:
    value = raw.strip()
    if not value or value.startswith("#"):
        return None, None
    parsed = urlsplit(value)
    if parsed.scheme.lower() in SKIP_SCHEMES or parsed.netloc:
        return None, None
    path = unquote(parsed.path)
    if not path:
        return None, None
    candidate = Path(path.lstrip("/")) if path.startswith("/") else page.parent / path
    candidate = Path(os.path.normpath(str(candidate)))
    if candidate.is_dir():
        if path.endswith("/"):
            return candidate, None
        candidate = candidate / "index.html"
    if candidate.exists():
        return candidate, None
    if not candidate.suffix and (candidate / "index.html").exists():
        return candidate / "index.html", None
    return candidate, f"{page.as_posix()} -> {raw} (expected {candidate.as_posix()})"


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: check_public_links.py <base-sha>")
        return 2
    base = sys.argv[1]
    changed = git("diff", "--name-only", f"{base}...HEAD", "--", "*.html", "*.htm").splitlines()
    failures: list[str] = []
    checked = 0
    for name in changed:
        page = Path(name)
        if not page.is_file():
            continue
        current_links = Counter(links_in(page.read_text(encoding="utf-8")))
        try:
            baseline = git("show", f"{base}:{name}")
        except subprocess.CalledProcessError:
            baseline = ""
        added_links = current_links - Counter(links_in(baseline))
        for raw, count in added_links.items():
            target, error = is_local_target(page, raw)
            if target is None and error is None:
                continue
            checked += count
            if error:
                failures.append(error)
    print(f"Public link integrity: checked {checked} newly added static local link(s) across {len(changed)} changed HTML file(s).")
    if failures:
        print("\nBroken or unresolved local targets:")
        for failure in sorted(set(failures)):
            print(f"  - {failure}")
        print("\nFix the target or document why the link is generated externally before merging.")
        return 1
    print("PASS: all newly added static local HTML targets resolve to repository files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
