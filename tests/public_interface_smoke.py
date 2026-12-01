#!/usr/bin/env python3
"""Fast integrity checks for the public showroom's customer-facing routes.

Run from the repository root: python3 tests/public_interface_smoke.py
This is not a browser rendering, accessibility, deployment, or security audit.
"""
from __future__ import annotations

from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import json
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from factory.public_text_sanitizer import sanitize_public_source_text
from factory.publish_index import build_index as build_public_pages_index
from factory.publisher import build_index as build_publication_index
PAGES = (
    ROOT / "showroom-public.html",
    ROOT / "public-showroom.html",
    ROOT / "heart-view-preview.html",
    ROOT / "index.html",
    ROOT / "public-interface-v3.html",
    ROOT / "showroom-supreme-public-view.html",
    ROOT / "income-command-center.html",
    ROOT / "supreme-showroom.html",
    ROOT / "supreme-clean-showroom.html",
    ROOT / "showroom-public-interface.html",
    ROOT / "supreme-public-production-showroom.html",
    ROOT / "showroom/public-product-showroom.html",
    ROOT / "supreme-marking-hub.html",
    ROOT / "writing-research-enquiry.html",
    ROOT / "first-paid-pilot-offer.html",
    ROOT / "outreach-income-workbench.html",
)
REQUIRED_TEXT = {
    "heart-view-preview.html": (
        "Heart-View Preview",
        "Voice-to-Presentation Studio",
        "Lip-sync",
        "Live question-and-answer",
    ),
    "outreach-income-workbench.html": (
        "Outreach & Income Workbench",
        "Payment evidence ledger",
        "User-confirmed receipts",
        "I personally confirmed the payment arrived",
        "Quote accepted",
        "Payment confirmed",
        "Evidence-complete receipts",
        "quotedFee",
        "paidAmount",
        "paidDate",
        "receiptRef",
        "Won / paid",
    ),
}
class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: list[str] = []
        self.links: list[str] = []
        self.text_parts: list[str] = []
        self.label_for: list[str] = []
        self.input_ids: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attrs_dict = dict(attrs)
        if attrs_dict.get("id"):
            self.ids.append(attrs_dict["id"])
        if tag == "a" and attrs_dict.get("href"):
            self.links.append(attrs_dict["href"])
        if tag == "label" and attrs_dict.get("for"):
            self.label_for.append(attrs_dict["for"])
        if tag in {"input", "select", "textarea"} and attrs_dict.get("id"):
            self.input_ids.append(attrs_dict["id"])

    def handle_data(self, data: str) -> None:
        self.text_parts.append(data)


def parse_html(path: Path, errors: list[str], cache: dict[Path, PageParser]) -> PageParser | None:
    if path in cache:
        return cache[path]
    if not path.is_file():
        errors.append(f"Missing required page: {path.relative_to(ROOT)}")
        return None
    parser = PageParser()
    try:
        parser.feed(path.read_text(encoding="utf-8"))
        parser.close()
    except (OSError, UnicodeError) as exc:
        errors.append(f"Could not read {path.relative_to(ROOT)}: {exc}")
        return None
    cache[path] = parser
    duplicates = sorted(key for key, count in Counter(parser.ids).items() if count > 1)
    if duplicates:
        errors.append(f"{path.relative_to(ROOT)} has duplicate id(s): {', '.join(duplicates)}")
    return parser


def main() -> int:
    errors: list[str] = []
    parsed: dict[Path, PageParser] = {}

    for page in PAGES:
        parser = parse_html(page, errors, parsed)
        if parser is None:
            continue
        visible_text = " ".join(parser.text_parts)
        for phrase in REQUIRED_TEXT.get(page.name, ()):
            if phrase.casefold() not in visible_text.casefold():
                errors.append(f"{page.relative_to(ROOT)} is missing required navigation/content text: {phrase}")

    # Legacy public commercial/showroom routes are retired; only the evidence-gated
    # products.html page is the canonical buyer entry. Internal tools are tested
    # separately and are not treated as saleable public offers.
    direct_customer_pages = (
        ROOT / "public-interface-v3.html",
        ROOT / "showroom-supreme-public-view.html",
        ROOT / "showroom/first-client-pilot-desk.html",
        ROOT / "showroom/first-client-deliverable-studio.html",
        ROOT / "income-action-center.html",
        ROOT / "showroom/global-product-sales-desk.html",
        ROOT / "services-writing-research.html",
        ROOT / "services/writing-research-enquiry.html",
        ROOT / "writing-research-sales.html",
        ROOT / "writing-research-portfolio.html",
        ROOT / "showroom/public-order-scope-builder.html",
        ROOT / "showroom/revenue-first-service-desk.html",
        ROOT / "income-client-outreach-desk.html",
        ROOT / "supreme-clean-showroom.html",
        ROOT / "public-showroom.html",
        ROOT / "supreme-showroom.html",
        ROOT / "showroom-public-interface.html",
        ROOT / "showroom-public.html",
        ROOT / "supreme-public-production-showroom.html",
        ROOT / "showroom/public-product-showroom.html",
        ROOT / "supreme-marking-hub.html",
    )
    for page in direct_customer_pages:
        parse_html(page, errors, parsed)

    # Product catalogue is fail-closed until every commercial evidence gate passes.
    catalogue_source = (ROOT / "products.html").read_text(encoding="utf-8")
    for required in (
        "0 approved autonomous offers",
        "अभी कोई उत्पाद स्वचालित बिक्री के लिए प्रमाणित नहीं है",
        "ग्राहक enquiry और भुगतान मार्ग बंद हैं",
    ):
        if required.casefold() not in catalogue_source.casefold():
            errors.append(f"products.html is missing fail-closed catalogue marker: {required}")
    for unapproved_price in ("₹499 proposed", "₹999 proposed", "₹1,499 proposed", "₹1,999 proposed", "₹2,999 proposed"):
        if unapproved_price.casefold() in catalogue_source.casefold():
            errors.append(f"products.html exposes an unapproved draft price: {unapproved_price}")
    if "writing-research-enquiry.html" in catalogue_source:
        errors.append("products.html must keep enquiry closed until privacy/deletion readiness passes")

    retired_public_routes = {
        "first-paid-pilot-offer.html": "यह पुराना सेवा-पृष्ठ अब सक्रिय नहीं है",
        "writing-research-enquiry.html": "यह पुराना सेवा-पृष्ठ अब सक्रिय नहीं है",
        "product-order.html": "ऑर्डर और भुगतान अस्थायी रूप से बंद हैं",
        "showroom.html": "पुराना public showroom निष्क्रिय है",
        "funding-appeal.html": "पुराना public funding route निष्क्रिय है",
        "public-production-live.html": "पुराना public telemetry/payment route निष्क्रिय है",
        "supreme-public-production-portal.html": "पुराना public production portal निष्क्रिय है",
        "omniverse-digital-archive.html": "पुराना public archive/support route निष्क्रिय है",
        "services/writing-research-enquiry.html": "पुराना service enquiry route निष्क्रिय है",
        "services-writing-research.html": "पुराना Writing & Research service page निष्क्रिय है",
        "writing-research-sales.html": "पुराना Writing & Research sales page निष्क्रिय है",
        "writing-research-portfolio.html": "पुराना public Writing & Research portfolio निष्क्रिय है",
        "showroom/public-order-scope-builder.html": "पुराना public order/scope builder निष्क्रिय है",
        "showroom/first-client-pilot-desk.html": "पुराना First Client Pilot Desk निष्क्रिय है",
        "showroom/revenue-first-service-desk.html": "पुराना Revenue-First Service Desk निष्क्रिय है",
        "showroom/global-product-sales-desk.html": "पुराना Global Product Sales Desk निष्क्रिय है",
        "supreme-clean-showroom.html": "पुराना Heart-View showroom निष्क्रिय है",
        "public-showroom.html": "पुराना public showroom निष्क्रिय है",
        "supreme-showroom.html": "पुराना Supreme Showroom निष्क्रिय है",
        "showroom-supreme-public-view.html": "पुराना Supreme Public View निष्क्रिय है",
        "showroom-public-interface.html": "पुराना public showroom interface निष्क्रिय है",
        "public-interface-v3.html": "पुराना public interface v3 निष्क्रिय है",
        "showroom-public.html": "पुराना public showroom निष्क्रिय है",
        "supreme-public-production-showroom.html": "पुराना Public Production Showroom निष्क्रिय है",
        "showroom/public-product-showroom.html": "पुराना Public Product Showroom निष्क्रिय है",
        "supreme-marking-hub.html": "पुराना Supreme Marking Hub निष्क्रिय है",
    }
    forbidden_public_controls = (
        "<form", "upi://pay", "paypal.me/", "wa.me/", "mailto:",
        "9622254967@ptyes", "sainirampaul60@gmail.com",
        "₹999", "₹1,999", "₹2,999", "PRICE_APPROVED",
    )
    for relative, marker in retired_public_routes.items():
        retired_path = ROOT / relative
        if not retired_path.is_file():
            errors.append(f"Missing retired public route: {relative}")
            continue
        source = retired_path.read_text(encoding="utf-8").casefold()
        if "noindex,nofollow" not in source:
            errors.append(f"{relative} must be noindex,nofollow")
        if marker.casefold() not in source:
            errors.append(f"{relative} must display its retirement notice")
        for forbidden in forbidden_public_controls:
            if forbidden.casefold() in source:
                errors.append(f"{relative} still exposes retired commercial control: {forbidden}")

    # PWA install/offline entry must follow the canonical product buyer route,
    # not the retired legacy Heart-View showroom.
    manifest_source = (ROOT / "manifest.webmanifest").read_text(encoding="utf-8")
    service_worker_source = (ROOT / "sw.js").read_text(encoding="utf-8")
    if '"start_url": "./index.html"' not in manifest_source or '"id": "./index.html"' not in manifest_source:
        errors.append("manifest.webmanifest must launch the canonical buyer entry")
    if "./supreme-clean-showroom.html" in manifest_source or "./supreme-clean-showroom.html" in service_worker_source:
        errors.append("PWA manifest/service worker must not launch or fall back to a retired showroom")
    for required in ('"./index.html"', '"./products.html"', 'caches.match("./index.html")'):
        if required not in service_worker_source:
            errors.append(f"sw.js is missing canonical offline shell requirement: {required}")

    # Generated source-derived drafts must not leak payment/contact identifiers
    # or appear in public publication indexes.
    unsafe_sample = (
        "UPI 9622254967@ptyes PayPal paypal.me/sainirampaul60 "
        "email sainirampaul60@gmail.com phone 8082935186 "
        "upi://pay?pa=9622254967@ptyes&am=999"
    )
    safe_sample = sanitize_public_source_text(unsafe_sample)
    for unsafe in ("9622254967@ptyes", "sainirampaul60@gmail.com", "paypal.me/", "upi://pay", "8082935186"):
        if unsafe.casefold() in safe_sample.casefold():
            errors.append(f"Generated source sanitizer leaked a payment/contact identifier: {unsafe}")

    with tempfile.TemporaryDirectory() as temp_root:
        temp = Path(temp_root)
        generated = temp / "generated"
        generated.mkdir()
        (generated / "book-001.md").write_text("draft with payment id", encoding="utf-8")
        (generated / "research-paper-draft-001.md").write_text("draft", encoding="utf-8")
        public_index = build_public_pages_index(temp)
        publication_index = build_publication_index(temp)
        if public_index.get("entries") != []:
            errors.append("Public pages index must not list generated book/research drafts")
        if publication_index.get("items") != []:
            errors.append("Publication index must not list unapproved generated drafts")
        if publication_index.get("quarantined_draft_count") != 2:
            errors.append("Publication index must report the quarantined draft count")

    for source_path in (
        ROOT / "factory/build_factory.py",
        ROOT / "factory/batch_worker.py",
        ROOT / "factory/publish_index.py",
        ROOT / "factory/publisher.py",
    ):
        try:
            compile(source_path.read_text(encoding="utf-8"), str(source_path), "exec")
        except SyntaxError as exc:
            errors.append(f"{source_path.relative_to(ROOT)} has invalid Python syntax: {exc}")

    build_factory_source = (ROOT / "factory/build_factory.py").read_text(encoding="utf-8")
    batch_worker_source = (ROOT / "factory/batch_worker.py").read_text(encoding="utf-8")
    if "s=sanitize_public_source_text(s)" not in build_factory_source:
        errors.append("build_factory.py must redact identifiers before creating source units")
    for required in ("sanitize_public_source_text(original_text)", 'sanitize_public_source_text(row["text"])'):
        if required not in batch_worker_source:
            errors.append(f"batch_worker.py is missing source sanitization control: {required}")

    current_pages_index = json.loads((ROOT / "generated/pages-index.json").read_text(encoding="utf-8"))
    current_publication_index = json.loads((ROOT / "generated/publication-index.json").read_text(encoding="utf-8"))
    if current_pages_index.get("entries") != []:
        errors.append("generated/pages-index.json must not expose draft artifact paths")
    if current_publication_index.get("items") != []:
        errors.append("generated/publication-index.json must not expose unapproved draft paths")

    jekyll_config = (ROOT / "_config.yml").read_text(encoding="utf-8")
    robots_source = (ROOT / "robots.txt").read_text(encoding="utf-8")
    for required in (
        "generated/book-*.md",
        "generated/research-paper-draft-*.md",
        "generated/source-units.jsonl",
        "generated/verse-corpus.jsonl",
        "generated/1000-digital-products.json",
        "generated/concrete-production-overlay.json",
    ):
        if required not in jekyll_config:
            errors.append(f"_config.yml must exclude internal generated artifact: {required}")
    for required in ("/generated/book-", "/generated/research-paper-draft-", "/generated/source-units.jsonl", "/generated/1000-digital-products.json", "/generated/concrete-production-overlay.json"):
        if required not in robots_source:
            errors.append(f"robots.txt must disallow crawling of internal artifact: {required}")

    # Institutional outreach is an internal, manually operated draft tool;
    # it must continue to disclose that messages are not sent automatically.
    outreach = ROOT / "institutional-outreach-kit.html"
    outreach_parser = parse_html(outreach, errors, parsed)
    if outreach_parser:
        outreach_source = outreach.read_text(encoding="utf-8")
        for required in (
            'id="openEmail"',
            "$('openEmail').addEventListener",
            "window.location.href='mailto:'+recipient",
            "सत्यापित सार्वजनिक ईमेल पता",
            "mailto:",
        ):
            if required.casefold() not in outreach_source.casefold():
                errors.append(f"institutional-outreach-kit.html is missing safe email handoff requirement: {required}")

    # Check every local target and every fragment on HTML pages, not only the
    # two pages that are the main focus of this smoke suite.
    checked_links = 0
    for page, parser in list(parsed.items()):
        for href in parser.links:
            target = urlsplit(href)
            if target.scheme or target.netloc or not target.path:
                continue
            checked_links += 1
            local_path = (page.parent / unquote(target.path)).resolve()
            if not local_path.is_relative_to(ROOT):
                errors.append(f"{page.relative_to(ROOT)} has a link escaping repository root: {href}")
                continue
            if not local_path.exists():
                errors.append(f"{page.relative_to(ROOT)} links to missing local target: {href}")
                continue
            if target.fragment and local_path.suffix.lower() in {".html", ".htm"}:
                target_parser = parse_html(local_path, errors, parsed)
                if target_parser and unquote(target.fragment) not in set(target_parser.ids):
                    errors.append(f"{page.relative_to(ROOT)} links to missing anchor: {href}")

    # Basic label association check on the primary public pages. This catches
    # regressions that can make forms harder to use with assistive technology.
    for page in PAGES:
        parser = parsed.get(page)
        if not parser:
            continue
        orphan_controls = sorted(set(parser.input_ids) - set(parser.label_for))
        # Some controls can have accessible names via aria-label; account for them
        # without trying to approximate the complete accessibility tree.
        source = page.read_text(encoding="utf-8")
        for control_id in orphan_controls:
            if f'id="{control_id}"' in source:
                import re
                pattern = rf'<(?:input|select|textarea)\b(?=[^>]*\bid="{re.escape(control_id)}")[^>]*aria-label='
                if re.search(pattern, source, flags=re.IGNORECASE):
                    continue
                errors.append(f"{page.relative_to(ROOT)} has a form control without a matching label/aria-label: {control_id}")

    if errors:
        print("PUBLIC INTERFACE SMOKE CHECK: FAILED")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"PUBLIC INTERFACE SMOKE CHECK: PASS ({len(parsed)} HTML pages parsed; {checked_links} local links checked)")
    print("Checked duplicate IDs, required customer routes, local targets/fragments, and basic form labels.")
    print("Note: this is not a browser, full accessibility, deployment, or provider-integration test.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
