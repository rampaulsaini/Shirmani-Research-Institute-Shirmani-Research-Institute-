"""Regression tests for the strict, minimal public Pages artifact."""
import json
from pathlib import Path
import tempfile
import unittest
from urllib.parse import urljoin

ROOT = Path(__file__).resolve().parents[1]
BUILDER = ROOT / "factory" / "build_public_pages_artifact.py"
WORKFLOW = ROOT / ".github" / "workflows" / "public-production-automission.yml"
ROUTE_GUARD = ROOT / ".github" / "workflows" / "github-pages.yml"
ALLOWLIST = (
    "index.html",
    "products.html",
    "first-paid-pilot-offer.html",
    "generated/product-catalog-public.json",
)


class PublicPagesRouteDiagnosticsTest(unittest.TestCase):
    def test_manifest_is_fixed_four_file_allowlist(self):
        manifest = json.loads((ROOT / "factory" / "public_pages_manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(tuple(manifest["allowed_files"]), ALLOWLIST)

    def test_builder_copies_only_allowlisted_buyer_files(self):
        from factory.build_public_pages_artifact import build_public_pages_artifact

        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "factory").mkdir()
            (root / "generated").mkdir()
            (root / ".github" / "workflows").mkdir(parents=True)
            (root / "factory" / "public_pages_manifest.json").write_text(json.dumps({
                "schema_version": 1, "allowed_files": list(ALLOWLIST)
            }), encoding="utf-8")
            offer = {
                "id": "SRI-SVC-001",
                "commercial_status": "PILOT_ENQUIRY_ONLY",
                "public_visibility": "PUBLIC_PILOT_ENQUIRY",
                "asset_evidence": "PUBLIC_OFFER_PAGE_IN_MAIN_SOURCE",
                "offer_page": "first-paid-pilot-offer.html",
                "dispatch": "NO_AUTOMATIC_DISPATCH",
                "income_status": "UNVERIFIED",
                "price_inr": 999,
                "price_note": "proposed; written agreement required",
                "sales_verified": False,
                "payment_verified": False,
            }
            (root / "generated" / "product-catalog-public.json").write_text(json.dumps({
                "offer_count": 1, "offers": [offer]
            }), encoding="utf-8")
            pages = {
                "index.html": '<a href="products.html">Products</a><a href="first-paid-pilot-offer.html">Pilot</a>',
                "products.html": '<a href="index.html">Home</a><a href="first-paid-pilot-offer.html">Pilot</a>',
                "first-paid-pilot-offer.html": '<a href="index.html">Home</a><a href="products.html">Products</a>',
            }
            for name, content in pages.items():
                (root / name).write_text(content, encoding="utf-8")
            (root / ".github" / "workflows" / "internal.yml").write_text("must not publish", encoding="utf-8")
            (root / "generated" / "internal-queue.json").write_text("{}", encoding="utf-8")

            built = build_public_pages_artifact(root)
            self.assertEqual(tuple(sorted(built)), tuple(sorted(ALLOWLIST)))
            actual = sorted(str(p.relative_to(root / "_site")) for p in (root / "_site").rglob("*") if p.is_file())
            self.assertEqual(actual, sorted(ALLOWLIST))
            self.assertFalse((root / "_site" / ".github").exists())
            self.assertFalse((root / "_site" / "generated" / "internal-queue.json").exists())

    def test_builder_rejects_remote_stylesheets(self):
        from factory.build_public_pages_artifact import LocalLinkParser

        parser = LocalLinkParser()
        with self.assertRaises(SystemExit):
            parser.feed('<link rel="stylesheet" href="https://untrusted.example/style.css">')

    def test_builder_rejects_sales_or_payment_claims(self):
        from factory.build_public_pages_artifact import _validate_pilot_feed

        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "feed.json"
            path.write_text(json.dumps({"offer_count": 1, "offers": [{
                "id": "SRI-SVC-001",
                "commercial_status": "PILOT_ENQUIRY_ONLY",
                "public_visibility": "PUBLIC_PILOT_ENQUIRY",
                "asset_evidence": "PUBLIC_OFFER_PAGE_IN_MAIN_SOURCE",
                "offer_page": "first-paid-pilot-offer.html",
                "dispatch": "NO_AUTOMATIC_DISPATCH",
                "income_status": "UNVERIFIED",
                "price_inr": 999,
                "price_note": "proposed",
                "sales_verified": True,
                "payment_verified": False,
            }]}), encoding="utf-8")
            with self.assertRaises(SystemExit):
                _validate_pilot_feed(path)

    def test_workflow_uploads_staging_directory_not_repository_root(self):
        workflow = WORKFLOW.read_text(encoding="utf-8")
        self.assertIn("Build strict four-file public Pages artifact", workflow)
        self.assertIn("path: _site", workflow)
        self.assertNotIn("path: .", workflow)
        self.assertLess(workflow.index("Build strict four-file public Pages artifact"),
                        workflow.index("Upload strict public site only"))
        self.assertNotIn("schedule:", workflow)
        self.assertNotIn("PRODUCT_TARGET", workflow)

    def test_project_path_urls_preserve_base_path(self):
        route = "generated/product-catalog-public.json"
        cases = (
            ("https://owner.github.io/", "https://owner.github.io/generated/product-catalog-public.json"),
            ("https://owner.github.io/project/", "https://owner.github.io/project/generated/product-catalog-public.json"),
        )
        for base, expected in cases:
            with self.subTest(base=base):
                self.assertEqual(urljoin(base, route), expected)

    def test_only_canonical_workflow_deploys_pages(self):
        canonical = WORKFLOW.read_text(encoding="utf-8")
        legacy = ROUTE_GUARD.read_text(encoding="utf-8")
        self.assertIn("actions/deploy-pages@", canonical)
        self.assertNotIn("actions/deploy-pages@", legacy)
        self.assertNotIn("pages: write", legacy)
        self.assertNotIn("id-token: write", legacy)


if __name__ == "__main__":
    unittest.main()
