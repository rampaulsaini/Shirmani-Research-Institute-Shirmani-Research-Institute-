"""Bounded, read-only checks of explicitly allowlisted employer career pages.

This module records page evidence only. It never submits forms or contacts employers.
Unknown hosts, robots denial, redirects, non-public IPs and oversized responses fail closed.
"""
from __future__ import annotations

import hashlib
import html
import ipaddress
import json
import re
import socket
import urllib.error
import urllib.parse
import urllib.request
import urllib.robotparser
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path

USER_AGENT = "ShirmaniAutomissionOpportunityDiscovery/1.0"
MAX_PAGE_BYTES = 1_000_000
TIMEOUT_SECONDS = 12
ALLOWED_HOSTS = {
    "timescribe.in", "www.timescribe.in",
    "webindiainc.zohorecruit.in",
    "buzzmelt.com", "www.buzzmelt.com",
    "keywordsstudios.com", "www.keywordsstudios.com",
    "hindutone.com", "www.hindutone.com",
    "bahikhata.com", "www.bahikhata.com",
}
TERMS = ("writer", "writing", "translator", "translation", "research", "editor", "content")


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
        self.links = []
        self.title_parts = []
        self.in_title = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag.lower() == "title":
            self.in_title = True
        if tag.lower() == "a" and attrs.get("href"):
            self.links.append(attrs["href"])

    def handle_endtag(self, tag):
        if tag.lower() == "title":
            self.in_title = False

    def handle_data(self, data):
        value = re.sub(r"\s+", " ", data).strip()
        if value:
            self.parts.append(value)
            if self.in_title:
                self.title_parts.append(value)


def _valid_public_url(url: str) -> bool:
    try:
        p = urllib.parse.urlsplit(url)
        return (p.scheme == "https" and p.hostname in ALLOWED_HOSTS
                and not p.username and not p.password and not p.port or
                (p.scheme == "https" and p.hostname in ALLOWED_HOSTS
                 and not p.username and not p.password and p.port == 443))
    except ValueError:
        return False


def _public_dns(host: str) -> bool:
    try:
        addresses = {item[4][0] for item in socket.getaddrinfo(host, 443, type=socket.SOCK_STREAM)}
        return bool(addresses) and all(ipaddress.ip_address(a).is_global for a in addresses)
    except (OSError, ValueError):
        return False


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def _network_fetch(url: str):
    host = urllib.parse.urlsplit(url).hostname or ""
    if not _valid_public_url(url) or not _public_dns(host):
        raise ValueError("host_or_address_not_allowlisted")
    opener = urllib.request.build_opener(NoRedirect)
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "text/html,text/plain"})
    try:
        with opener.open(request, timeout=TIMEOUT_SECONDS) as response:
            body = response.read(MAX_PAGE_BYTES + 1)
            return response.status, dict(response.headers), body
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return 404, dict(exc.headers or {}), b""
        raise


def _robots_allows(url: str, fetcher) -> bool:
    p = urllib.parse.urlsplit(url)
    robots_url = f"https://{p.netloc}/robots.txt"
    try:
        status, _, body = fetcher(robots_url)
        if status == 404:
            return True
        if status != 200 or len(body) > 100_000:
            return False
        parser = urllib.robotparser.RobotFileParser()
        parser.set_url(robots_url)
        parser.parse(body.decode("utf-8", errors="replace").splitlines())
        return parser.can_fetch(USER_AGENT, url)
    except Exception:
        return False


def inspect_page(url: str, fetcher=_network_fetch):
    checked_at = datetime.now(timezone.utc).isoformat()
    if not _valid_public_url(url):
        return {"url": url, "status": "BLOCKED_HOST_NOT_ALLOWLISTED", "checked_at": checked_at}
    if not _robots_allows(url, fetcher):
        return {"url": url, "status": "BLOCKED_ROBOTS_OR_ROBOTS_UNAVAILABLE", "checked_at": checked_at}
    try:
        status, headers, body = fetcher(url)
        if status != 200:
            return {"url": url, "status": f"HTTP_{status}", "checked_at": checked_at}
        if len(body) > MAX_PAGE_BYTES:
            return {"url": url, "status": "BLOCKED_RESPONSE_TOO_LARGE", "checked_at": checked_at}
        content_type = str(headers.get("Content-Type", headers.get("content-type", ""))).lower()
        if "text/html" not in content_type and "text/plain" not in content_type:
            return {"url": url, "status": "BLOCKED_UNSUPPORTED_CONTENT_TYPE", "checked_at": checked_at}
        source = body.decode("utf-8", errors="replace")
        parser = PageParser()
        parser.feed(source)
        text = html.unescape(" ".join(parser.parts))
        lowered = text.casefold()
        matched = [term for term in TERMS if term in lowered]
        if not matched:
            return {"url": url, "status": "FETCHED_NO_SRI_TERMS", "checked_at": checked_at,
                    "sha256": hashlib.sha256(body).hexdigest()}
        links = []
        for raw in parser.links:
            absolute = urllib.parse.urljoin(url, raw)
            if _valid_public_url(absolute):
                links.append(absolute)
        return {
            "url": url, "status": "FETCHED_REVIEW_REQUIRED", "checked_at": checked_at,
            "title": " ".join(parser.title_parts)[:240],
            "matched_terms": matched,
            "text_excerpt": text[:1200],
            "sha256": hashlib.sha256(body).hexdigest(),
            "same_allowlist_links": list(dict.fromkeys(links))[:30],
            "evidence_status": "PAGE_FETCHED_NOT_INDEPENDENTLY_VERIFIED",
            "automatic_action": False,
        }
    except Exception as exc:
        return {"url": url, "status": "FETCH_ERROR", "error": type(exc).__name__,
                "checked_at": checked_at}


def build_page_report(config_path="income/opportunity-sources.json", fetcher=_network_fetch):
    config = json.loads(Path(config_path).read_text(encoding="utf-8"))
    results = []
    for item in config.get("watch_pages", []):
        if item.get("enabled") is True:
            url = item.get("url", "")
            if _valid_public_url(url):
                results.append(inspect_page(url, fetcher=fetcher))
    return {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "mode": "READ_ONLY_ALLOWLISTED_PAGE_EVIDENCE",
        "page_count": len(results),
        "pages": results,
        "verified_opportunity_count": 0,
        "income_count": 0,
        "safety": {"human_review_required": True, "forms_submitted": False,
                   "messages_sent": False, "payments_made": False},
    }


def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="income/opportunity-sources.json")
    parser.add_argument("--output", default="artifacts/opportunity-discovery/official-pages.json")
    args = parser.parse_args()
    report = build_page_report(args.config)
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\\n", encoding="utf-8")
    print(json.dumps({
        "page_count": report["page_count"],
        "fetched_for_review": sum(1 for p in report["pages"] if p["status"] == "FETCHED_REVIEW_REQUIRED"),
        "verified_opportunity_count": 0,
        "income_count": 0,
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
