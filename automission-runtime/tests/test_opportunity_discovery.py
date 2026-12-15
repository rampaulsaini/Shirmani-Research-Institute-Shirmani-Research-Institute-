import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from opportunity_discovery import build_report, parse_feed, safe_https_url


RSS = """<?xml version="1.0"?>
<rss version="2.0"><channel><item>
<title>Content Writer vacancy and translation project</title>
<link>https://example.org/notice/1</link>
<description><![CDATA[Apply details at https://department.gov.in/notice/1]]></description>
<guid>notice-1</guid><pubDate>Tue, 15 Dec 2026 10:00:00 GMT</pubDate>
</item><item><title>Duplicate Content Writer vacancy</title>
<link>https://example.org/notice/1</link><guid>notice-1</guid>
</item></channel></rss>"""


def test_only_https_urls_are_accepted():
    assert safe_https_url("https://example.org/feed") == "https://example.org/feed"
    assert safe_https_url("http://example.org/feed") == ""
    assert safe_https_url("https://user:pass@example.org/feed") == ""


def test_rss_items_are_discovery_only_and_not_verified():
    items = parse_feed(RSS, "https://feeds.example.org/rss")
    assert len(items) == 1
    item = items[0]
    assert item["channel"] == "employment"
    assert item["source_trust"] == "SECONDARY_DISCOVERY_ONLY"
    assert item["official_reference_found"] is True
    assert item["evidence_status"] == "OFFICIAL_REFERENCE_PRESENT_NOT_VERIFIED"
    assert item["status"] == "REVIEW_REQUIRED"
    assert item["automatic_action"] is False


def test_report_never_claims_verified_opportunities_or_income():
    report = build_report(
        ["https://feeds.example.org/rss"],
        fetcher=lambda _: RSS,
    )
    assert report["candidate_count"] == 1
    assert report["verified_opportunity_count"] == 0
    assert report["income_count"] == 0
    assert report["safety"]["applications_messages_bids_payments_and_publication_performed"] is False


def test_unavailable_source_is_explicit():
    report = build_report(["https://feeds.example.org/rss"], fetcher=lambda _: (_ for _ in ()).throw(TimeoutError()))
    assert report["status"] == "SOURCE_UNAVAILABLE"
    assert report["source_reports"][0]["status"] == "UNAVAILABLE"


ATOM = """<?xml version="1.0"?>
<feed xmlns="http://www.w3.org/2005/Atom"><entry>
<title>Freelance research project</title>
<link rel="alternate" href="https://example.org/project/2"/>
<summary>Research project contract opportunity</summary>
<id>project-2</id><updated>2026-12-15T10:00:00Z</updated>
</entry></feed>"""


def test_atom_feed_with_namespace_is_supported():
    items = parse_feed(ATOM, "https://feeds.example.org/atom")
    assert len(items) == 1
    assert items[0]["channel"] == "freelancing"
    assert items[0]["status"] == "REVIEW_REQUIRED"
