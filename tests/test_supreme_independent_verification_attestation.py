import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "factory"))
import supreme_independent_verification_ledger as ledger


class VerificationAttestationGateTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.schema_path = self.root / "schema.json"
        self.schema_path.write_text(
            (ROOT / "schemas/supreme-independent-verification-record.schema.json").read_text(encoding="utf-8"),
            encoding="utf-8",
        )
        self.schema = ledger.json.loads(self.schema_path.read_text(encoding="utf-8"))
        self.record = {
            "record_id": "TEST-001",
            "source_record_id": "SRC-001",
            "claim_or_result": "A narrowly scoped test claim.",
            "verification_scope": "Check the claim against independent evidence.",
            "evidence_refs": ["https://example.org/evidence"],
            "independent_verifier": "Independent Human Reviewer",
            "verification_method": "Cross-check primary source and reproduce the calculation.",
            "reviewed_at": "2026-12-16T10:00:00Z",
            "verification_state": "VERIFIED",
            "limitations": ["Scope is limited to the cited source."],
            "reviewer_type": "HUMAN",
            "reviewer_attestation_ref": "audit://review/TEST-001",
            "reviewer_attestation_sha256": "a" * 64,
        }

    def tearDown(self):
        self.tmp.cleanup()

    def test_complete_human_attestation_record_passes_structure_gate(self):
        self.assertEqual(ledger.validate_record(self.record, self.schema), [])

    def test_verified_record_without_attestation_is_blocked(self):
        record = dict(self.record)
        record.pop("reviewer_attestation_ref")
        record.pop("reviewer_attestation_sha256")
        record.pop("reviewer_type")
        errors = ledger.validate_record(record, self.schema)
        self.assertTrue(any("reviewer_type" in error for error in errors))
        self.assertTrue(any("attestation_ref" in error for error in errors))

    def test_ai_reviewer_cannot_attest_verified(self):
        record = dict(self.record, independent_verifier="GPT automated review")
        errors = ledger.validate_record(record, self.schema)
        self.assertTrue(any("automated or AI reviewer" in error for error in errors))

    def test_ai_assisted_review_can_remain_review_state(self):
        record = dict(self.record, verification_state="REVIEW",
                      reviewer_type="AI_ASSISTED_REVIEW",
                      independent_verifier="AI-assisted source review")
        record.pop("reviewer_attestation_ref")
        record.pop("reviewer_attestation_sha256")
        self.assertEqual(ledger.validate_record(record, self.schema), [])

    def test_whitespace_only_fields_are_rejected(self):
        record = dict(self.record, claim_or_result="   ")
        self.assertTrue(any("claim_or_result" in error for error in ledger.validate_record(record, self.schema)))

    def test_timezone_is_required(self):
        record = dict(self.record, reviewed_at="2026-12-16T10:00:00")
        self.assertTrue(any("timezone" in error for error in ledger.validate_record(record, self.schema)))

    def test_attestation_digest_must_be_sha256_hex(self):
        record = dict(self.record, reviewer_attestation_sha256="not-a-hash")
        self.assertTrue(any("SHA-256" in error for error in ledger.validate_record(record, self.schema)))

    def test_unknown_fields_are_rejected(self):
        record = dict(self.record, fabricated=True)
        self.assertTrue(any("outside the schema" in error for error in ledger.validate_record(record, self.schema)))


if __name__ == "__main__":
    unittest.main()
