import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[2]
SCHEMA_PATH = ROOT / "schema" / "sri-frt-test-record.schema.json"


def valid_record():
    return {
        "record_type": "SRI_FRT_TEST",
        "record_id": "FRT-TEST-0001",
        "product_id": "M008",
        "product_version": "1.0.0",
        "source_ref": {"kind": "git_commit", "value": "a" * 40},
        "test_id": "M008-SEC-001",
        "test_category": "security",
        "spec_revision": "1.0",
        "test_specification": "Hostile markup remains inert.",
        "expected_result": "No executable markup is produced.",
        "actual_result": "The fixture output was inspected and remained inert.",
        "result": "PASS",
        "score": 95,
        "score_rationale": "Fixture score rationale for schema validation only.",
        "evidence": [{
            "evidence_type": "fixture",
            "description": "Synthetic schema-test evidence reference.",
            "uri": "https://example.test/frt/evidence/1",
            "captured_at": "2026-12-19T12:00:00Z"
        }],
        "defects": [],
        "review": {
            "reviewer": "Fixture Reviewer",
            "independence": "external_independent",
            "review_status": "INDEPENDENTLY_VERIFIED"
        },
        "tested_at": "2026-12-19T12:00:00Z",
        "customer_evidence_status": "NONE",
        "commercial_readiness": "NOT_FOR_SALE"
    }


class FRTSchemaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(cls.schema)
        cls.validator = Draft202012Validator(cls.schema, format_checker=FormatChecker())

    def assert_valid(self, record):
        self.assertEqual(list(self.validator.iter_errors(record)), [])

    def assert_invalid(self, record):
        self.assertTrue(list(self.validator.iter_errors(record)))

    def test_valid_pass_with_dated_referenced_evidence_and_human_review(self):
        self.assert_valid(valid_record())

    def test_pass_rejects_open_critical_defect(self):
        record = valid_record()
        record["defects"] = [{
            "defect_id": "D-1", "severity": "critical",
            "description": "Open critical fixture defect.", "status": "open"
        }]
        self.assert_invalid(record)

    def test_pass_rejects_accepted_high_risk(self):
        record = valid_record()
        record["defects"] = [{
            "defect_id": "D-2", "severity": "high",
            "description": "Accepted high-risk fixture defect.", "status": "accepted_risk"
        }]
        self.assert_invalid(record)

    def test_pass_requires_nonempty_actual_result(self):
        record = valid_record()
        record["actual_result"] = ""
        self.assert_invalid(record)

    def test_pass_requires_dated_evidence_reference(self):
        record = valid_record()
        record["evidence"] = [{
            "evidence_type": "output",
            "description": "Description without a retrievable reference."
        }]
        self.assert_invalid(record)

    def test_independently_verified_rejects_implementer_as_reviewer(self):
        record = valid_record()
        record["review"]["independence"] = "implementer"
        self.assert_invalid(record)

    def test_pass_rejects_automated_only_review(self):
        record = valid_record()
        record["review"]["independence"] = "automated_only"
        self.assert_invalid(record)

    def test_pass_rejects_unreviewed_record(self):
        record = valid_record()
        record["review"]["review_status"] = "NOT_REVIEWED"
        self.assert_invalid(record)

    def test_not_tested_may_not_claim_a_score(self):
        record = valid_record()
        record["result"] = "NOT_TESTED"
        record["score"] = None
        record["evidence"] = []
        record["review"]["independence"] = "unknown"
        record["review"]["review_status"] = "NOT_REVIEWED"
        self.assert_valid(record)


    def test_pass_requires_score_and_rationale(self):
        record = valid_record()
        del record["score"]
        self.assert_invalid(record)

        record = valid_record()
        del record["score_rationale"]
        self.assert_invalid(record)

    def test_invalid_datetime_is_rejected(self):
        record = valid_record()
        record["tested_at"] = "not-a-date"
        self.assert_invalid(record)

    def test_invalid_evidence_uri_is_rejected(self):
        record = valid_record()
        record["evidence"][0]["uri"] = "not a URI"
        self.assert_invalid(record)

    def test_fail_record_can_preserve_failure_evidence(self):
        record = valid_record()
        record["result"] = "FAIL"
        record["score"] = 40
        record["defects"] = [{
            "defect_id": "D-3", "severity": "high",
            "description": "Expected negative fixture.", "status": "open"
        }]
        self.assert_valid(record)


    def test_available_requires_owner_approval_reference(self):
        record = valid_record()
        record["commercial_readiness"] = "AVAILABLE"
        self.assert_invalid(record)

        record["owner_approval_reference"] = "SRI-OWNER-APPROVAL-2026-001"
        self.assert_valid(record)

    def test_payment_reconciled_requires_permissioned_payment_evidence(self):
        record = valid_record()
        record["customer_evidence_status"] = "PAYMENT_RECONCILED"
        self.assert_invalid(record)

        record["customer_evidence_reference"] = {
            "evidence_type": "payment_reconciliation",
            "description": "Redacted reconciliation reference; no payment credentials or personal data.",
            "uri": "https://example.test/frt/redacted-reconciliation/1",
            "captured_at": "2026-12-19T12:00:00Z",
            "permissioned": True
        }
        self.assert_valid(record)

    def test_payment_reconciled_rejects_nonpayment_evidence_type(self):
        record = valid_record()
        record["customer_evidence_status"] = "PAYMENT_RECONCILED"
        record["customer_evidence_reference"] = {
            "evidence_type": "acceptance",
            "description": "Wrong evidence class.",
            "sha256": "b" * 64,
            "captured_at": "2026-12-19T12:00:00Z",
            "permissioned": True
        }
        self.assert_invalid(record)

    def test_customer_evidence_reference_must_be_permissioned(self):
        record = valid_record()
        record["customer_evidence_status"] = "USAGE_CONFIRMED"
        record["customer_evidence_reference"] = {
            "evidence_type": "usage",
            "description": "Usage evidence fixture.",
            "sha256": "c" * 64,
            "captured_at": "2026-12-19T12:00:00Z",
            "permissioned": False
        }
        self.assert_invalid(record)


if __name__ == "__main__":
    unittest.main()
