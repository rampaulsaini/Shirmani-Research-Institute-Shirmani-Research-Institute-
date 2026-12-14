"""Review-required candidates are visible to operators but never auto-claimed."""
import sys
import tempfile
from pathlib import Path

RUNTIME = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RUNTIME))
from queue import QueueStore  # noqa: E402


def main():
    with tempfile.TemporaryDirectory() as td:
        store = QueueStore(Path(td) / "automission.db")
        item = {
            "source": "https://example.org/feed.json",
            "channel": "freelancing",
            "title": "Review a writing project",
            "description": "A sample project requiring human review",
            "url": "https://example.org/project/1",
            "evidence_url": "https://example.org/project/1",
            "status": "REVIEW_REQUIRED",
            "score": 20,
        }
        opportunity_id = store.upsert_opportunity(item)
        assert store.pending() == [], "unverified review item must not enter execution queue"
        review = store.review_required()
        assert len(review) == 1 and review[0]["id"] == opportunity_id
        assert review[0]["status"] == "REVIEW_REQUIRED"
        assert store.claim(review[0]) is False, "human-review item must not be auto-claimed"
        print("AUTOMISSION_HUMAN_REVIEW_QUEUE_OK")


if __name__ == "__main__":
    main()
