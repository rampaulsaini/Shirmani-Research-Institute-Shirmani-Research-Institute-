import json
import os
import re
import tempfile
import unittest
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
HTML = ROOT / "products" / "concrete" / "SRI-RES-001.html"
BROWSER = os.environ.get("SRI_BROWSER", "chromium")

class ResearchBriefStudioBrowserTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.playwright = sync_playwright().start()
        browser_type = getattr(cls.playwright, BROWSER)
        cls.browser = browser_type.launch()
        cls.context = cls.browser.new_context(accept_downloads=True, viewport={"width": 390, "height": 844})
        cls.page = cls.context.new_page()
        cls.page.goto(HTML.resolve().as_uri())

    @classmethod
    def tearDownClass(cls):
        cls.context.close()
        cls.browser.close()
        cls.playwright.stop()

    def test_newline_sources_checklist_proposal_and_exports(self):
        p = self.page
        p.locator("#client").fill("<img src=x onerror=alert(1)>")
        p.locator("#words").fill("850")
        p.locator("#goal").fill("Prepare an evidence-led decision brief.")
        p.locator("#topic").fill("SMB technology adoption; small-business owners")
        p.locator("#sources").fill("https://example.org/source-one\nhttps://example.net/source-two")
        p.locator("#constraints").fill("Use clear citations.")
        p.locator("#build").click()

        checklist = p.locator("#checklist").inner_text()
        proposal = p.locator("#proposal").inner_text()
        self.assertIn("SOURCES PROVIDED (2)", checklist)
        self.assertIn("1. https://example.org/source-one\n2. https://example.net/source-two", checklist)
        self.assertIn("1. https://example.org/source-one\n2. https://example.net/source-two", proposal)
        self.assertIn("SCOPE CHECKLIST\n1. [ ]", checklist)
        self.assertIn("PROPOSED DELIVERABLES\n1.", proposal)
        self.assertIn("DRAFT ONLY", proposal)
        self.assertEqual(p.locator("#proposal img").count(), 0)
        self.assertIn("<img", proposal)

        with p.expect_download() as download_info:
            p.locator("#download").click()
        txt_download = download_info.value
        self.assertEqual(txt_download.suggested_filename, "shirmani-research-proposal-draft.txt")
        with tempfile.TemporaryDirectory() as td:
            txt_path = Path(td) / txt_download.suggested_filename
            txt_download.save_as(txt_path)
            txt = txt_path.read_text(encoding="utf-8")
            self.assertIn("1. https://example.org/source-one\n2. https://example.net/source-two", txt)
            self.assertIn("DRAFT ONLY", txt)

        with p.expect_download() as download_info:
            p.locator("#json").click()
        json_download = download_info.value
        self.assertEqual(json_download.suggested_filename, "shirmani-research-brief.json")
        with tempfile.TemporaryDirectory() as td:
            json_path = Path(td) / json_download.suggested_filename
            json_download.save_as(json_path)
            data = json.loads(json_path.read_text(encoding="utf-8"))
            self.assertEqual(data["product_id"], "SRI-RES-001")
            self.assertEqual(data["sources"], ["https://example.org/source-one", "https://example.net/source-two"])
            self.assertEqual(data["stage"], "DRAFT_ONLY")
            self.assertEqual(data["word_count"], "850")

    def test_empty_sources_and_clear_form(self):
        p = self.page
        p.locator("#sources").fill("")
        p.locator("#build").click()
        self.assertIn("SOURCES PROVIDED (0)", p.locator("#checklist").inner_text())
        self.assertIn("No sources supplied yet.", p.locator("#checklist").inner_text())
        p.locator("#clear").click()
        self.assertEqual(p.locator("#client").input_value(), "")
        self.assertIn("No proposal generated yet.", p.locator("#proposal").inner_text())

    def test_mobile_viewport_has_no_horizontal_overflow(self):
        p = self.page
        p.set_viewport_size({"width": 320, "height": 720})
        dims = p.evaluate("({scroll: document.documentElement.scrollWidth, client: document.documentElement.clientWidth})")
        self.assertLessEqual(dims["scroll"], dims["client"])
        p.set_viewport_size({"width": 390, "height": 844})

if __name__ == "__main__":
    unittest.main(verbosity=2)
