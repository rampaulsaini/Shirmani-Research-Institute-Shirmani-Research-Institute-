"""Regression test: newly discovered REVIEW_REQUIRED opportunities must be claimable."""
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
        pending = store.pending()
        assert len(pending) == 1, "REVIEW_REQUIRED opportunity was omitted from pending queue"
        assert pending[0]["id"] == opportunity_id
        assert pending[0]["status"] == "REVIEW_REQUIRED"
        assert store.claim(pending[0]) is True, "review-required item should be atomically claimable"
        assert store.claim(pending[0]) is False, "same item must not be claimed twice"
        print("AUTOMISSION_REVIEW_REQUIRED_QUEUE_OK")


if __name__ == "__main__":
    main()
