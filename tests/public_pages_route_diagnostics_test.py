"""Regression checks for the public Pages overlay route and URL diagnostics."""
from pathlib import Path
import unittest
from urllib.parse import urljoin

ROOT = Path(__file__).resolve().parents[1]
SMOKE = ROOT / "factory" / "public_pages_runtime_smoke.py"
OVERLAY_ROUTE = "generated/public-production-asset-overlay.json"


class PublicPagesRouteDiagnosticsTest(unittest.TestCase):
    def test_overlay_is_part_of_deployed_route_gate(self):
        source = SMOKE.read_text(encoding="utf-8")
        self.assertIn(f'"{OVERLAY_ROUTE}"', source)
        self.assertIn('overlay = read_json("generated/public-production-asset-overlay.json")', source)

    def test_root_hosted_and_project_path_urls_preserve_base_path(self):
        route = OVERLAY_ROUTE
        cases = (
            ("https://owner.github.io/", "https://owner.github.io/generated/public-production-asset-overlay.json"),
            ("https://owner.github.io/project/", "https://owner.github.io/project/generated/public-production-asset-overlay.json"),
        )
        for base, expected in cases:
            with self.subTest(base=base):
                self.assertEqual(urljoin(base, route), expected)

    def test_preupload_fingerprint_is_compared_with_deployed_state(self):
        source = SMOKE.read_text(encoding="utf-8")
        for marker in ("EXPECTED_LIVE_STATE_SHA256", "PUBLIC_STATE_FINGERPRINT", "does not match"):
            with self.subTest(marker=marker):
                self.assertIn(marker, source)

    def test_workflow_records_fingerprint_before_pages_upload(self):
        workflow = (ROOT / ".github" / "workflows" / "public-production-automission.yml").read_text(encoding="utf-8")
        self.assertIn("Record public Pages artifact integrity manifest before upload", workflow)
        self.assertLess(workflow.index("Record public Pages artifact integrity manifest before upload"),
                        workflow.index("Upload generated production site"))

    def test_fingerprint_mismatch_waits_for_cdn_propagation_without_weakening_gate(self):
        source = SMOKE.read_text(encoding="utf-8")
        for marker in (
            "FINGERPRINT_PROPAGATION_ATTEMPTS = 24",
            "FINGERPRINT_PROPAGATION_INTERVAL_SECONDS = 10",
            "PUBLIC_STATE_PROPAGATION_WAIT",
            "PUBLIC_STATE_FINGERPRINT_MATCH",
            "if actual_live_sha256 != expected_live_sha256",
            "did not reach",
        ):
            with self.subTest(marker=marker):
                self.assertIn(marker, source)

    def test_overlay_fingerprint_retries_for_cdn_propagation_without_weakening_gate(self):
        source = SMOKE.read_text(encoding="utf-8")
        for marker in (
            "OVERLAY_FINGERPRINT_PROPAGATION_ATTEMPTS = 24",
            "PUBLIC_OVERLAY_PROPAGATION_WAIT",
            "PUBLIC_OVERLAY_FINGERPRINT_MATCH",
            "if actual_overlay_sha256 != expected_overlay_sha256",
            "deployed overlay did not reach",
        ):
            with self.subTest(marker=marker):
                self.assertIn(marker, source)

    def test_failure_diagnostics_preserve_http_evidence(self):
        source = SMOKE.read_text(encoding="utf-8")
        for marker in ("requested_url=", "final_url=", "content_type=", "body_snippet=", "status="):
            with self.subTest(marker=marker):
                self.assertIn(marker, source)


if __name__ == "__main__":
    unittest.main()
