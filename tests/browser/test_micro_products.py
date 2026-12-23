import unittest
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
DRAWING_BOARD = ROOT / "products" / "micro" / "drawing-board.html"
SEO_GENERATOR = ROOT / "products" / "micro" / "seo-meta-generator.html"


class BrowserProductTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.playwright = sync_playwright().start()
        cls.browser = cls.playwright.chromium.launch(headless=True)

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.playwright.stop()

    def new_page(self, viewport=None):
        return self.browser.new_page(viewport=viewport or {"width": 1000, "height": 800})

    def test_m008_hostile_markup_stays_inert_when_rendered_and_reparsed(self):
        page = self.new_page()
        try:
            page.goto(SEO_GENERATOR.as_uri())
            title = '</title><script>window.__frt_xss=1</script>'
            description = '"><img src=x onerror="window.__frt_xss=2">'
            keywords = 'x" onmouseover="window.__frt_xss=3'
            page.locator("#title").fill(title)
            page.locator("#desc").fill(description)
            page.locator("#kw").fill(keywords)
            page.locator("#generate").click()

            snippet = page.locator("#result").evaluate("(node) => node.textContent")
            self.assertIn("&lt;/title&gt;&lt;script&gt;", snippet)
            self.assertIn("&quot;&gt;&lt;img", snippet)
            self.assertIsNone(page.evaluate("window.__frt_xss"))

            parsed = page.evaluate("""(html) => {
              const doc = new DOMParser().parseFromString(
                '<!doctype html><html><head>' + html + '</head><body></body></html>',
                'text/html'
              );
              return {
                scripts: doc.querySelectorAll('script').length,
                images: doc.querySelectorAll('img').length,
                title: doc.querySelector('title')?.textContent ?? null,
                description: doc.querySelector('meta[name="description"]')?.getAttribute('content') ?? null,
                keywords: doc.querySelector('meta[name="keywords"]')?.getAttribute('content') ?? null
              };
            }""", snippet)
            self.assertEqual(parsed["scripts"], 0)
            self.assertEqual(parsed["images"], 0)
            self.assertEqual(parsed["title"], title)
            self.assertEqual(parsed["description"], description)
            self.assertEqual(parsed["keywords"], keywords)
        finally:
            page.close()

    def test_m008_empty_whitespace_and_unicode_inputs(self):
        page = self.new_page()
        try:
            page.goto(SEO_GENERATOR.as_uri())
            page.locator("#title").fill("  ")
            page.locator("#desc").fill("")
            page.locator("#kw").fill("यथार्थ सत्य 🌱")
            page.locator("#generate").click()
            snippet = page.locator("#result").evaluate("(node) => node.textContent")
            self.assertIn("<title>  </title>", snippet)
            self.assertIn('<meta name="description" content="">', snippet)
            self.assertIn("यथार्थ सत्य 🌱", snippet)
        finally:
            page.close()

    def test_m006_mouse_stroke_draws_on_canvas(self):
        page = self.new_page()
        try:
            page.goto(DRAWING_BOARD.as_uri())
            canvas = page.locator("#drawingCanvas")
            rect = canvas.bounding_box()
            page.mouse.move(rect["x"] + 50, rect["y"] + 50)
            page.mouse.down()
            page.mouse.move(rect["x"] + 150, rect["y"] + 100, steps=5)
            page.mouse.up()
            ink = canvas.evaluate("""(canvas) => {
              const ctx = canvas.getContext('2d');
              const x = Math.round(100 * canvas.width / canvas.clientWidth);
              const y = Math.round(75 * canvas.height / canvas.clientHeight);
              return ctx.getImageData(x, y, 1, 1).data[3] > 0;
            }""")
            self.assertTrue(ink, "Expected a visible stroke near the drawn path")
        finally:
            page.close()

    def test_m006_release_outside_canvas_allows_a_new_stroke(self):
        page = self.new_page()
        try:
            page.goto(DRAWING_BOARD.as_uri())
            canvas = page.locator("#drawingCanvas")
            rect = canvas.bounding_box()
            page.mouse.move(rect["x"] + 40, rect["y"] + 40)
            page.mouse.down()
            page.mouse.move(rect["x"] + rect["width"] + 40, rect["y"] + rect["height"] + 30, steps=5)
            page.mouse.up()

            rect = canvas.bounding_box()
            page.mouse.move(rect["x"] + 200, rect["y"] + 150)
            page.mouse.down()
            page.mouse.move(rect["x"] + 260, rect["y"] + 190, steps=3)
            page.mouse.up()
            ink = canvas.evaluate("""(canvas) => {
              const ctx = canvas.getContext('2d');
              const x = Math.round(230 * canvas.width / canvas.clientWidth);
              const y = Math.round(170 * canvas.height / canvas.clientHeight);
              return ctx.getImageData(x, y, 1, 1).data[3] > 0;
            }""")
            self.assertTrue(ink, "A new stroke should work after release outside the canvas")
        finally:
            page.close()

    def test_m006_pointer_cancel_recovers_for_next_stroke(self):
        page = self.new_page()
        try:
            page.goto(DRAWING_BOARD.as_uri())
            canvas = page.locator("#drawingCanvas")
            rect = canvas.bounding_box()
            page.mouse.move(rect["x"] + 60, rect["y"] + 60)
            page.mouse.down()
            page.evaluate("""() => {
              const canvas = document.getElementById('drawingCanvas');
              canvas.dispatchEvent(new PointerEvent('pointercancel', {
                bubbles: true, pointerId: 1, pointerType: 'mouse'
              }));
            }""")
            page.mouse.up()

            rect = canvas.bounding_box()
            page.mouse.move(rect["x"] + 300, rect["y"] + 220)
            page.mouse.down()
            page.mouse.move(rect["x"] + 350, rect["y"] + 250, steps=3)
            page.mouse.up()
            ink = canvas.evaluate("""(canvas) => {
              const ctx = canvas.getContext('2d');
              const x = Math.round(325 * canvas.width / canvas.clientWidth);
              const y = Math.round(235 * canvas.height / canvas.clientHeight);
              return ctx.getImageData(x, y, 1, 1).data[3] > 0;
            }""")
            self.assertTrue(ink, "A new stroke should work after pointer cancellation")
        finally:
            page.close()

    def test_m006_coordinate_mapping_survives_viewport_resize(self):
        page = self.new_page(viewport={"width": 1000, "height": 800})
        try:
            page.goto(DRAWING_BOARD.as_uri())
            page.set_viewport_size({"width": 420, "height": 800})
            canvas = page.locator("#drawingCanvas")
            rect = canvas.bounding_box()
            page.mouse.move(rect["x"] + rect["width"] * 0.25, rect["y"] + rect["height"] * 0.25)
            page.mouse.down()
            page.mouse.move(rect["x"] + rect["width"] * 0.55, rect["y"] + rect["height"] * 0.55, steps=4)
            page.mouse.up()
            ink = canvas.evaluate("""(canvas) => {
              const ctx = canvas.getContext('2d');
              const x = Math.round(canvas.width * 0.40);
              const y = Math.round(canvas.height * 0.40);
              return ctx.getImageData(x, y, 1, 1).data[3] > 0;
            }""")
            self.assertTrue(ink, "Canvas coordinate mapping should remain aligned after viewport resize")
        finally:
            page.close()


if __name__ == "__main__":
    unittest.main()
