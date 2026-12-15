from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from official_page_discovery import inspect_page, _valid_public_url


def fake_fetch(url):
    if url.endswith("/robots.txt"):
        return 200, {"Content-Type": "text/plain"}, b"User-agent: *\nAllow: /"
    return 200, {"Content-Type": "text/html"}, (
        b"<html><title>Hindi Content Writer</title><body>Paid freelance writing role "
        b"<a href='/apply'>Apply details</a></body></html>"
    )


def test_only_explicit_allowlisted_https_hosts_are_accepted():
    assert _valid_public_url("https://timescribe.in/hi/careers")
    assert not _valid_public_url("http://timescribe.in/careers")
    assert not _valid_public_url("https://evil.example/careers")
    assert not _valid_public_url("https://timescribe.in:8443/careers")
    assert not _valid_public_url("https://user@timescribe.in/careers")


def test_robots_denial_fails_closed():
    def denied(url):
        if url.endswith("/robots.txt"):
            return 200, {}, b"User-agent: *\nDisallow: /"
        raise AssertionError("page must not be fetched when robots denies")
    result = inspect_page("https://timescribe.in/hi/careers", fetcher=denied)
    assert result["status"] == "BLOCKED_ROBOTS_OR_ROBOTS_UNAVAILABLE"


def test_page_capture_is_evidence_not_verification_or_action():
    result = inspect_page("https://timescribe.in/hi/careers", fetcher=fake_fetch)
    assert result["status"] == "FETCHED_REVIEW_REQUIRED"
    assert result["title"] == "Hindi Content Writer"
    assert result["evidence_status"] == "PAGE_FETCHED_NOT_INDEPENDENTLY_VERIFIED"
    assert result["automatic_action"] is False
    assert result["sha256"]
    assert result["same_allowlist_links"] == ["https://timescribe.in/apply"]


def test_robots_unavailable_fails_closed():
    def unavailable(url):
        raise TimeoutError()
    result = inspect_page("https://timescribe.in/hi/careers", fetcher=unavailable)
    assert result["status"] == "BLOCKED_ROBOTS_OR_ROBOTS_UNAVAILABLE"
