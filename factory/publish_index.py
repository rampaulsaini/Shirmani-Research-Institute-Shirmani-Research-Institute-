#!/usr/bin/env python3
"""Publish only explicitly approved Markdown artifacts to the public Pages index."""
import json
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "generated"

# Empty until a reviewed commercial/publication admission workflow is implemented.
# Draft books, research papers, verses, and certificates are not public products.
PUBLIC_MARKDOWN_ALLOWLIST: set[str] = set()


def build_index(root: Path = ROOT) -> dict:
    out = root / "generated"
    entries = []
    for name in sorted(PUBLIC_MARKDOWN_ALLOWLIST):
        path = out / name
        if path.is_file():
            entries.append({
                "title": path.stem,
                "path": str(path.relative_to(root)),
                "url_path": "/" + str(path.relative_to(root)).replace("\\", "/"),
                "status": "APPROVED_PUBLICATION",
            })
    return {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "status": "INDEXED" if entries else "NO_APPROVED_PUBLICATIONS",
        "base": "GitHub Pages",
        "entries": entries,
        "research_policy": "Generated research drafts are private/internal artifacts until independently reviewed and explicitly approved for publication.",
    }


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    index = build_index(ROOT)
    (OUT / "pages-index.json").write_text(
        json.dumps(index, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print("pages index:", len(index["entries"]), "approved publications")


if __name__ == "__main__":
    main()
