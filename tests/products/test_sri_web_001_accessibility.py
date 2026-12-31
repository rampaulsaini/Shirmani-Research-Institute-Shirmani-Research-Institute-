import os
import tempfile
import unittest
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
HTML = ROOT / "products" / "concrete" / "SRI-WEB-001-local-business-website-builder.html"
BROWSER = os.environ.get("SRI_BROWSER", "chromium")


class LocalBusinessWebsiteBuilderAccessibilityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.playwright = sync_playwright().start()
        cls.browser = getattr(cls.playwright, BROWSER).launch()
        cls.context = cls.browser.new_context(
            accept_downloads=True, viewport={"width": 390, "height": 844}
        )
        cls.page = cls.context.new_page()
        cls.page.goto(HTML.resolve().as_uri())

    @classmethod
    def tearDownClass(cls):
        cls.context.close()
        cls.browser.close()
        cls.playwright.stop()

    def test_document_language_viewport_and_form_labels(self):
        p = self.page
        self.assertEqual(p.locator("html").get_attribute("lang"), "hi")
        self.assertTrue(p.locator('meta[name="viewport"]').count())
        for control in p.locator("input, textarea, select").all():
            control_id = control.get_attribute("id")
            self.assertTrue(control_id, "Every form control should have an id")
            self.assertEqual(
                p.locator(f'label[for="{control_id}"]').count(), 1,
                f"Missing explicit label for #{control_id}"
            )
        for button in p.locator("button").all():
            self.assertTrue(button.inner_text().strip(), "Button needs an accessible name")

    def test_keyboard_tab_focus_remains_visible(self):
        p = self.page
        p.locator("body").click(position={"x": 2, "y": 2})
        p.keyboard.press("Tab")
        focused = p.evaluate("""() => {
          const e = document.activeElement;
          const s = getComputedStyle(e);
          return {tag:e.tagName, outlineStyle:s.outlineStyle,
                  outlineWidth:s.outlineWidth, boxShadow:s.boxShadow};
        }""")
        self.assertNotEqual(focused["tag"], "BODY")
        visible_outline = focused["outlineStyle"] != "none" and focused["outlineWidth"] != "0px"
        visible_shadow = focused["boxShadow"] != "none"
        self.assertTrue(visible_outline or visible_shadow, f"No visible focus indicator: {focused}")

    def test_preview_escapes_untrusted_markup_and_status_is_live(self):
        p = self.page
        p.locator("#biz").fill('<img src=x onerror="alert(1)">')
        self.assertEqual(p.locator("#preview img").count(), 0)
        self.assertIn("<img", p.locator("#preview").inner_text())
        self.assertEqual(p.locator("#status").get_attribute("aria-live"), "polite")

    def test_generated_html_download_and_mobile_reflow(self):
        p = self.page
        p.locator("#biz").fill("SRI Demo")
        p.locator("#tagline").fill("Useful local service")
        p.locator("#about").fill("About this business")
        p.locator("#services").fill("Writing\nResearch")
        p.locator("#wa").fill("919876543210")
        with p.expect_download() as download_info:
            p.locator("#download").click()
        download = download_info.value
        self.assertEqual(download.suggested_filename, "business-website.html")
        with tempfile.TemporaryDirectory() as td:
            output = Path(td) / download.suggested_filename
            download.save_as(output)
            html = output.read_text(encoding="utf-8")
        check = self.context.new_page()
        try:
            check.set_content(html)
            self.assertEqual(check.locator("html").get_attribute("lang"), "hi")
            self.assertEqual(check.locator("h1").inner_text(), "SRI Demo")
            self.assertEqual(check.locator(".service").count(), 2)
            self.assertIn("wa.me/919876543210", check.locator("a.cta").get_attribute("href"))
            for width in (320, 360, 390):
                check.set_viewport_size({"width": width, "height": 800})
                dims = check.evaluate(
                    "({scroll:document.documentElement.scrollWidth,client:document.documentElement.clientWidth})"
                )
                self.assertLessEqual(dims["scroll"], dims["client"], f"Horizontal overflow at {width}px")
        finally:
            check.close()


if __name__ == "__main__":
    unittest.main(verbosity=2)
