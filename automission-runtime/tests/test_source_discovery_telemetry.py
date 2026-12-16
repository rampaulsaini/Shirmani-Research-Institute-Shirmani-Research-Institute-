import sys
from pathlib import Path
from unittest.mock import patch

RUNTIME = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RUNTIME))

import sources


def test_discovery_reports_fetch_errors_without_leaking_source_urls():
    feed_ok = "https://example.test/good.json?token=secret"
    feed_bad = "https://example.test/bad.json?token=secret"
    payload = [{"title": "Writing project", "channel": "freelancing",
                "url": "https://example.test/job/1"}]

    def fake_fetch(url):
        if url == feed_bad:
            raise TimeoutError("private URL and token must not be logged")
        return payload

    with patch.dict("os.environ", {"AUTOMISSION_SOURCE_FEEDS": f"{feed_ok},{feed_bad}"}), \
         patch.object(sources, "fetch_json", side_effect=fake_fetch):
        items = sources.discover()
        report = sources.discovery_report()

    assert len(items) == 1
    assert report["configured_sources"] == 2
    assert report["sources_fetched"] == 1
    assert report["source_errors"] == 1
    assert report["records_seen"] == 1
    assert report["items_returned"] == 1
    assert report["errors"] == [{"source_index": 2, "error_type": "TimeoutError"}]
    assert "secret" not in str(report)
    assert "example.test" not in str(report)


def test_discovery_counts_invalid_records_and_rejects_invalid_payload():
    feed = "https://example.test/feed.json"
    payload = [{"title": "Valid", "channel": "freelancing"}, "not-an-object",
               {"title": "Missing channel"}]

    with patch.dict("os.environ", {"AUTOMISSION_SOURCE_FEEDS": feed}), \
         patch.object(sources, "fetch_json", return_value=payload):
        items = sources.discover()
        report = sources.discovery_report()

    assert len(items) == 1
    assert report["records_seen"] == 3
    assert report["records_rejected"] == 2
    assert report["source_errors"] == 0


def test_discovery_handles_non_list_items_payload_as_rejected():
    with patch.dict("os.environ", {"AUTOMISSION_SOURCE_FEEDS": "https://example.test/feed.json"}), \
         patch.object(sources, "fetch_json", return_value={"items": "not-a-list"}):
        assert sources.discover() == []
        report = sources.discovery_report()

    assert report["records_rejected"] == 1
    assert report["items_returned"] == 0
