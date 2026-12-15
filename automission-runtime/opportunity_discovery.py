"""Free, read-only RSS opportunity discovery.

Every RSS result is a lead, not a verified opportunity. No applications,
messages, bids, payments, or other external actions are performed.
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse


USER_AGENT = "ShirmaniAutomissionOpportunityDiscovery/1.0"
MAX_FEED_BYTES = 2_000_000
CHANNEL_KEYWORDS = {
    "service_terms": (
        "content writer", "content writing", "writer", "writing", "copywriter",
        "blog", "article", "scriptwriter", "ghostwriter", "translation",
        "translator", "transcription", "localization", "research", "researcher",
        "website content", "web content", "seo content", "product description",
    ),
    "freelance_terms": ("freelance", "freelancer", "gig", "contract", "project"),
    "marketing_terms": ("seo", "digital marketing", "content marketing"),
}


class _TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []

    def handle_data(self, data):
        self.parts.append(data)


def clean_text(value: str) -> str:
    parser = _TextExtractor()
    parser.feed(html.unescape(value or ""))
    return re.sub(r"\s+", " ", " ".join(parser.parts)).strip()


def safe_https_url(value: str) -> str:
    value = (value or "").strip()
    parsed = urlparse(value)
    if parsed.scheme != "https" or not parsed.netloc or parsed.username or parsed.password:
        return ""
    return value


def _child_text(node, name: str) -> str:
    child = next((x for x in node if x.tag.rsplit("}", 1)[-1] == name), None)
    return "".join(child.itertext()).strip() if child is not None else ""


def _entry_fields(node, atom: bool = False):
    title = _child_text(node, "title")
    if atom:
        link = ""
        for child in node:
            if child.tag.rsplit("}", 1)[-1] == "link":
                rel = child.attrib.get("rel", "alternate")
                if rel == "alternate" or not link:
                    link = child.attrib.get("href", "")
        description = _child_text(node, "summary") or _child_text(node, "content")
        published = _child_text(node, "published") or _child_text(node, "updated")
        guid = _child_text(node, "id")
    else:
        link = _child_text(node, "link")
        description = _child_text(node, "description") or _child_text(node, "content:encoded")
        published = _child_text(node, "pubDate")
        guid = _child_text(node, "guid")
    return title, link, description, published, guid


def _official_links(text: str):
    urls = re.findall(r"https?://[^\s<>\"']+", html.unescape(text or ""))
    accepted = []
    for raw in urls:
        candidate = safe_https_url(raw.rstrip(").,;]>"))
        host = urlparse(candidate).hostname or ""
        if candidate and (host == "gov.in" or host.endswith(".gov.in") or host == "gem.gov.in" or host.endswith(".gem.gov.in")):
            accepted.append(candidate)
    return list(dict.fromkeys(accepted))


def classify(title: str, description: str):
    title_text = title.casefold()
    text = (title + " " + description).casefold()
    # Reject generic recruitment/vacancy notices unless the actual title names
    # a writing, translation, research, or website-content role. Incidental
    # words in a long job notice must not create a false SRI service match.
    vacancy_notice = any(term in title_text for term in (
        "recruitment", "vacancy", "vacancies", "job", "jobs", "government jobs",
        "apply online for", "apprentice", "junior officer", "faculty",
    ))
    title_has_service_role = any(term in title_text for term in (
        "content writer", "content writing", "writer", "copywriter",
        "translator", "translation", "transcription", "localization",
        "research assistant", "research writer", "research analyst",
        "researcher", "website content", "web content", "seo content",
    ))
    if vacancy_notice and not title_has_service_role:
        return None
    if not any(term in text for term in CHANNEL_KEYWORDS["service_terms"]):
        return None
    if any(term in text for term in CHANNEL_KEYWORDS["freelance_terms"]):
        return "freelancing"
    if any(term in text for term in CHANNEL_KEYWORDS["marketing_terms"]):
        return "ai_marketing"
    return "employment"


SRI_SERVICE_KEYWORDS = {
    "writing": ("content writer", "content writing", "writer", "writing", "copywriter", "blog", "article", "scriptwriter", "ghostwriter"),
    "translation": ("translation", "translator", "transcription", "localization", "hindi to english", "english to hindi", "hindi translator", "english translator", "hindi translation", "english translation"),
    "research": ("research", "researcher", "research summary", "market research", "desk research"),
    "website_content": ("website content", "web content", "seo content", "product description"),
}
LOW_FIT_FLAGS = ("internship", "unpaid", "commission only", "registration fee", "training fee", "course fee")
PAYMENT_TERMS = ("per assignment", "per article", "per word", "paid freelance", "paid project", "payment terms", "rate discussed")


def assess_sri_fit(title: str, description: str):
    text = (title + " " + description).casefold()
    matched = [service for service, terms in SRI_SERVICE_KEYWORDS.items() if any(term in text for term in terms)]
    risk_flags = [flag for flag in LOW_FIT_FLAGS if flag in text]
    score = min(100, len(matched) * 25)
    if "remote" in text or "work from home" in text:
        score = min(100, score + 10)
    payment_disclosed = bool(re.search(r"\bpaid\b", text)) or any(term in text for term in PAYMENT_TERMS)
    if not payment_disclosed:
        risk_flags.append("payment_not_disclosed")
        score = max(0, score - 15)
    if any(flag != "payment_not_disclosed" for flag in risk_flags):
        score = max(0, score - 35)
    return {
        "sri_service_match": matched,
        "fit_score": score,
        "fit_band": "HIGH" if score >= 60 else "MEDIUM" if score >= 25 else "LOW",
        "payment_status": "PAID_TERMS_MENTIONED_RATE_UNCONFIRMED" if payment_disclosed else "NOT_DISCLOSED",
        "risk_flags": risk_flags,
    }


def parse_feed(xml_text: str, feed_url: str):
    root = ET.fromstring(xml_text)
    root_name = root.tag.rsplit("}", 1)[-1].lower()
    entries = []
    if root_name == "rss":
        channel = next((x for x in root if x.tag.rsplit("}", 1)[-1].lower() == "channel"), root)
        entries = [x for x in channel if x.tag.rsplit("}", 1)[-1].lower() == "item"]
    elif root_name == "feed":
        entries = [x for x in root if x.tag.rsplit("}", 1)[-1].lower() == "entry"]
    else:
        raise ValueError("unsupported_feed_format")

    results, seen = [], set()
    for entry in entries:
        atom = entry.tag.rsplit("}", 1)[-1].lower() == "entry"
        title, raw_link, raw_description, published, guid = _entry_fields(entry, atom)
        item_url = safe_https_url(raw_link)
        description = clean_text(raw_description)
        title = clean_text(title)
        channel = classify(title, description)
        if not title or not item_url or not channel:
            continue
        identity = (guid or item_url or title).strip().lower()
        if identity in seen:
            continue
        seen.add(identity)
        official_links = _official_links(raw_description)
        fit = assess_sri_fit(title, description)
        results.append({
            "id": identity,
            **fit,
            "title": title,
            "description": description[:1200],
            "channel": channel,
            "url": item_url,
            "source": feed_url,
            "source_trust": "SECONDARY_DISCOVERY_ONLY",
            "evidence_url": official_links[0] if official_links else item_url,
            "official_reference_found": bool(official_links),
            "evidence_status": "OFFICIAL_REFERENCE_PRESENT_NOT_VERIFIED" if official_links else "OFFICIAL_REFERENCE_NOT_FOUND",
            "status": "REVIEW_REQUIRED",
            "published": published,
            # Unknown fields remain null; discovery metadata is not proof.
            "qualification": {
                "organization": None,
                "original_employer_url": None,
                "contact_or_application_url": None,
                "deadline": None,
                "work_scope": None,
                "eligibility": None,
                "compensation_details": None,
                "fee_requirement": None,
                "independent_verification": "NOT_DONE",
                "required_checks": [
                    "identify_original_organization",
                    "open_original_employer_or_official_notice",
                    "confirm_listing_is_current_and_deadline",
                    "confirm_scope_and_required_deliverables",
                    "confirm_eligibility_and_location",
                    "confirm_compensation_and_payment_schedule",
                    "check_registration_training_and_application_fees",
                    "verify_contact_or_application_channel",
                ],
            },
            "automatic_action": False,
        })
    return results


def fetch_feed(url: str, timeout: int = 20):
    safe_url = safe_https_url(url)
    if not safe_url:
        raise ValueError("feed_url_must_be_https")
    request = urllib.request.Request(safe_url, headers={"User-Agent": USER_AGENT, "Accept": "application/rss+xml, application/atom+xml, application/xml, text/xml"})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        body = response.read(MAX_FEED_BYTES + 1)
    if len(body) > MAX_FEED_BYTES:
        raise ValueError("feed_too_large")
    return body.decode("utf-8-sig", errors="replace")


def build_report(feed_urls, watch_pages=None, fetcher=fetch_feed):
    candidates, source_reports = [], []
    for url in feed_urls:
        try:
            items = parse_feed(fetcher(url), url)
            candidates.extend(items)
            source_reports.append({"source": url, "status": "FETCHED", "items": len(items)})
        except Exception as exc:
            source_reports.append({"source": url, "status": "UNAVAILABLE", "error": type(exc).__name__})
    unique, seen = [], set()
    for item in candidates:
        key = (item["url"], item["title"].casefold())
        if key not in seen:
            seen.add(key)
            unique.append(item)
    return {
        "schema_version": "1.0",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "status": "DISCOVERY_COMPLETE" if any(x["status"] == "FETCHED" for x in source_reports) else "SOURCE_UNAVAILABLE",
        "mode": "READ_ONLY_LEAD_DISCOVERY",
        "source_reports": source_reports,
        "manual_review_sources": watch_pages or [],
        "candidate_count": len(unique),
        "high_fit_candidate_count": sum(1 for item in unique if item["fit_band"] == "HIGH"),
        "medium_fit_candidate_count": sum(1 for item in unique if item["fit_band"] == "MEDIUM"),
        "verified_opportunity_count": 0,
        "income_count": 0,
        "candidates": unique,
        "safety": {
            "all_candidates_require_human_review": True,
            "secondary_sources_are_not_authoritative": True,
            "official_references_are_not_independently_verified": True,
            "applications_messages_bids_payments_and_publication_performed": False,
            "revenue_claimed": False,
        },
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--feed-url", action="append", default=[])
    parser.add_argument("--config", default="income/opportunity-sources.json")
    parser.add_argument("--output", default="artifacts/opportunity-discovery/report.json")
    args = parser.parse_args()
    urls = list(args.feed_url)
    config = json.loads(Path(args.config).read_text(encoding="utf-8"))
    if not urls:
        urls = [safe_https_url(x.get("url", "")) for x in config.get("feeds", []) if x.get("enabled") is True]
        urls = [x for x in urls if x]
    watch_pages = [
        {"name": x.get("name", "Unspecified"), "url": safe_https_url(x.get("url", "")),
         "purpose": x.get("purpose", ""), "trust": x.get("trust", "SECONDARY_DISCOVERY_ONLY"),
         "mode": "LINK_ONLY_NOT_AUTOMATICALLY_FETCHED"}
        for x in config.get("watch_pages", []) if x.get("enabled") is True and safe_https_url(x.get("url", ""))
    ]
    report = build_report(urls, watch_pages=watch_pages)
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: report[k] for k in ("status", "candidate_count", "high_fit_candidate_count", "medium_fit_candidate_count", "verified_opportunity_count", "income_count", "source_reports", "safety")}, ensure_ascii=False))
    return 0 if report["status"] == "DISCOVERY_COMPLETE" else 1


if __name__ == "__main__":
    sys.exit(main())
