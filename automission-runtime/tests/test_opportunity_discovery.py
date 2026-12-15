import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from opportunity_discovery import assess_sri_fit, build_report, classify, parse_feed, safe_https_url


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
    assert item["channel"] == "freelancing"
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


def test_fit_scoring_prioritizes_paid_service_relevance_and_flags_unpaid():
    from opportunity_discovery import assess_sri_fit

    strong = assess_sri_fit(
        "Remote Hindi English Content Writer",
        "Freelance research summary and website content project, paid per assignment",
    )
    weak = assess_sri_fit("General warehouse assistant", "On-site inventory role")
    risky = assess_sri_fit("Unpaid content writing internship", "Training fee required")

    assert strong["fit_band"] == "HIGH"
    assert strong["fit_score"] >= 60
    assert strong["payment_status"] == "PAID_TERMS_MENTIONED_RATE_UNCONFIRMED"
    assert weak["fit_band"] == "LOW"
    assert weak["payment_status"] == "NOT_DISCLOSED"
    assert "unpaid" in risky["risk_flags"]
    assert risky["fit_score"] < strong["fit_score"]


def test_fit_fields_are_included_in_discovery_leads():
    item = parse_feed(RSS, "https://feeds.example.org/rss")[0]
    assert "fit_score" in item
    assert "sri_service_match" in item
    assert "risk_flags" in item


def test_report_can_list_manual_review_sources_without_fetching_them():
    watch_pages = [{
        "name": "Official procurement portal",
        "url": "https://eprocure.gov.in",
        "trust": "OFFICIAL_GOVERNMENT_SOURCE",
        "mode": "LINK_ONLY_NOT_AUTOMATICALLY_FETCHED",
    }]
    report = build_report(
        ["https://feeds.example.org/rss"],
        watch_pages=watch_pages,
        fetcher=lambda _: RSS,
    )
    assert report["manual_review_sources"] == watch_pages
    assert report["source_reports"][0]["status"] == "FETCHED"
    assert report["verified_opportunity_count"] == 0


def test_generic_job_and_unrelated_contract_are_excluded():
    from opportunity_discovery import classify

    assert classify("General clerk vacancy", "Government recruitment notice") is None
    assert classify("Warehouse contract project", "Inventory handling role") is None
    assert classify("Hindi content writer vacancy", "Writing role") == "employment"
    assert classify("Freelance research project", "Research summary assignment") == "freelancing"


def test_unpaid_is_never_misclassified_as_paid():
    from opportunity_discovery import assess_sri_fit

    result = assess_sri_fit('Unpaid Hindi content writer', 'Unpaid writing internship')
    assert result['payment_status'] == 'NOT_DISCLOSED'
    assert 'unpaid' in result['risk_flags']


def test_language_names_alone_do_not_trigger_translation_skill():
    from opportunity_discovery import assess_sri_fit

    result = assess_sri_fit('Hindi English language annotator', 'Remote language data project')
    assert 'translation' not in result['sri_service_match']


def test_discovered_leads_keep_unverified_facts_null_and_require_checks():
    item = parse_feed(RSS, "https://feeds.example.org/rss")[0]
    qualification = item["qualification"]
    assert qualification["organization"] is None
    assert qualification["original_employer_url"] is None
    assert qualification["deadline"] is None
    assert qualification["compensation_details"] is None
    assert qualification["independent_verification"] == "NOT_DONE"
    assert "confirm_compensation_and_payment_schedule" in qualification["required_checks"]
    assert item["status"] == "REVIEW_REQUIRED"
    assert item["automatic_action"] is False


def test_generic_recruitment_not_misclassified_as_sri_writing():
    assert classify(
        "Sainik Sahakari Bank Recruitment 2026",
        "Junior Officer vacancies with salary and application details",
    ) is None


def test_generic_recruitment_not_misclassified_as_translation_or_research():
    assert classify(
        "India Seeds Recruitment 2026 - 177 Various Vacancies",
        "Official Language department, research, Hindi and English mentioned in notice",
    ) is None


def test_specific_freelance_writer_role_is_retained():
    assert classify(
        "Freelance Content Writer — Hindi and English",
        "Remote paid assignment for writing website articles",
    ) == "freelancing"


def test_salary_and_stipend_alone_are_not_sri_project_payment_signals():
    result = assess_sri_fit(
        "Research Assistant Recruitment",
        "Monthly salary and stipend details for a government apprenticeship",
    )
    assert result["payment_status"] == "NOT_DISCLOSED"


def test_generic_railway_jobs_and_drdo_apprenticeship_are_not_sri_service_leads():
    assert classify(
        "Latest Railway Jobs 2026",
        "Railway technical, non-technical and ministerial vacancies",
    ) is None
    assert classify(
        "DRDO ARDE Graduate & Diploma Apprentice Recruitment 2026",
        "Research and development establishment apprentice training with monthly stipend",
    ) is None


def test_generic_railway_job_feed_with_incidental_writing_terms_is_excluded():
    description = (
        "Latest Indian Railway Jobs Apply Online 2026-27. Railway and RRB vacancy "
        "notifications include technical, non-technical, assistant loco pilot, "
        "medical, group D, ministerial and isolated category posts. "
        "Candidates must submit written forms and follow recruitment instructions."
    )
    assert classify("Latest Railway Jobs 2026", description) is None
