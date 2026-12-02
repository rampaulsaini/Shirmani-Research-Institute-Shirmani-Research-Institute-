"""Guard the public storefront from full-repository and full-production uploads."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / ".github" / "workflows" / "public-production-automission.yml"


class PublicPagesCadenceTest(unittest.TestCase):
    def test_public_publisher_is_event_driven_not_hourly_factory(self):
        workflow = WORKFLOW.read_text(encoding="utf-8")
        self.assertRegex(workflow, r"(?m)^  push:\n    branches: \[main\]")
        self.assertIn("workflow_dispatch:", workflow)
        self.assertNotIn("schedule:", workflow)
        self.assertNotIn("PRODUCT_TARGET", workflow)
        self.assertNotIn("Generate expanded concrete-product catalog", workflow)
        self.assertNotIn("Build complete public 4K product visual layer", workflow)
        self.assertNotIn("Build complete public product QR layer", workflow)

    def test_upload_is_strict_and_small(self):
        workflow = WORKFLOW.read_text(encoding="utf-8")
        self.assertIn("factory/build_public_pages_artifact.py", workflow)
        self.assertIn("path: _site", workflow)
        self.assertNotIn("path: .", workflow)

    def test_pages_publisher_has_minimal_permissions(self):
        workflow = WORKFLOW.read_text(encoding="utf-8")
        self.assertIn("contents: read", workflow)
        self.assertIn("pages: write", workflow)
        self.assertIn("id-token: write", workflow)
        self.assertNotIn("contents: write", workflow)


if __name__ == "__main__":
    unittest.main()
