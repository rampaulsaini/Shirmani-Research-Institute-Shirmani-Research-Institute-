import json
import os
from urllib.parse import urlparse
from urllib.request import Request, urlopen

ALLOWED_SCHEMES = {"https"}
_LAST_DISCOVERY_REPORT = {
    "configured_sources": 0, "sources_fetched": 0, "source_errors": 0,
    "records_seen": 0, "records_rejected": 0, "items_returned": 0,
    "errors": [],
}


def fetch_json(url, timeout=20):
    parsed = urlparse(url)
    if parsed.scheme not in ALLOWED_SCHEMES or not parsed.netloc:
        raise ValueError("only HTTPS source URLs are allowed")
    req = Request(url, headers={"User-Agent": "AutomissionRuntime/1.0"})
    with urlopen(req, timeout=timeout) as response:
        return json.loads(response.read().decode("utf-8"))


def configured_sources():
    raw = os.getenv("AUTOMISSION_SOURCE_FEEDS", "")
    if not raw:
        return []
    return [x.strip() for x in raw.split(",") if x.strip()]


def discovery_report():
    """Return sanitized counters; never expose feed URLs, credentials or response bodies."""
    return json.loads(json.dumps(_LAST_DISCOVERY_REPORT))


def discover():
    global _LAST_DISCOVERY_REPORT
    items = []
    sources = configured_sources()
    report = {
        "configured_sources": len(sources), "sources_fetched": 0,
        "source_errors": 0, "records_seen": 0, "records_rejected": 0,
        "items_returned": 0, "errors": [],
    }
    for index, url in enumerate(sources, start=1):
        try:
            data = fetch_json(url)
            report["sources_fetched"] += 1
            if isinstance(data, list):
                records = data
            elif isinstance(data, dict) and isinstance(data.get("items"), list):
                records = data["items"]
            else:
                report["records_rejected"] += 1
                continue

            for record in records:
                report["records_seen"] += 1
                if not isinstance(record, dict) or not {"title", "channel"}.issubset(record):
                    report["records_rejected"] += 1
                    continue
                item = dict(record)
                item["source"] = item.get("source", url)
                item["evidence_url"] = item.get("evidence_url", item.get("url", url))
                items.append(item)
        except Exception as exc:
            report["source_errors"] += 1
            report["errors"].append({
                "source_index": index,
                "error_type": type(exc).__name__,
            })
    report["items_returned"] = len(items)
    _LAST_DISCOVERY_REPORT = report
    return items
