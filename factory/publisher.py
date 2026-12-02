#!/usr/bin/env python3
"""Build a publication index that never exposes unapproved draft artifact paths."""
import json
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "generated"


def build_index(root: Path = ROOT) -> dict:
    out = root / "generated"
    draft_count = sum(1 for pattern in ("book-*.md", "research-paper-draft-*.md") for _ in out.glob(pattern))
    return {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "status": "NO_APPROVED_PUBLICATIONS",
        "items": [],
        "quarantined_draft_count": draft_count,
        "safety": "Generated research outputs remain internal drafts; no public publication is approved.",
        "canonical_source": "source-units.jsonl",
    }


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    index = build_index(ROOT)
    (OUT / "publication-index.json").write_text(
        json.dumps(index, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print("publication index:", index["quarantined_draft_count"], "drafts quarantined")


if __name__ == "__main__":
    main()
