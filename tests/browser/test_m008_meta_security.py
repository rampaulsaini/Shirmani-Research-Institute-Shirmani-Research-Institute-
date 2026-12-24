from playwright.sync_api import sync_playwright

URL = "http://127.0.0.1:8765/products/micro/seo-meta-generator.html"


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(URL, wait_until="networkidle")

        page.locator("#title").fill("SRI Sample Page")
        page.locator("#kw").fill("research, Hindi")
        page.locator("#desc").fill("A useful description")
        page.get_by_role("button", name="Generate").click()
        normal = page.locator("#r").inner_text()
        assert "<title>SRI Sample Page</title>" in normal
        assert 'content="A useful description"' in normal
        assert 'content="research, Hindi"' in normal

        payload = '</title><script>window.__m008_xss=1</script><title>'
        page.locator("#title").fill(payload)
        page.locator("#desc").fill('description" onmouseover="window.__m008_attr=1')
        page.locator("#kw").fill('keywords" onfocus="window.__m008_kw=1')
        page.get_by_role("button", name="Generate").click()
        snippet = page.locator("#r").inner_text()

        # Generated markup must escape source-controlled values.
        assert "&lt;/title&gt;" in snippet
        assert "&lt;script&gt;" in snippet
        assert "&quot; onmouseover=&quot;" in snippet
        assert "&quot; onfocus=&quot;" in snippet

        # Verify that pasting the generated snippet into a document head
        # cannot create executable elements or injected attributes.
        target = browser.new_page()
        target.set_content("<!doctype html><html><head>" + snippet + "</head><body></body></html>")
        assert target.locator("head script").count() == 0
        assert target.locator("head [onmouseover], head [onfocus]").count() == 0
        assert target.evaluate("window.__m008_xss === undefined")
        assert target.evaluate("window.__m008_attr === undefined")
        assert target.evaluate("window.__m008_kw === undefined")
        assert target.locator("head title").count() == 1
        assert target.locator('meta[name="description"]').count() == 1
        assert target.locator('meta[name="keywords"]').count() == 1

        browser.close()

    print("M008 HTML snippet security smoke tests: PASS")


if __name__ == "__main__":
    main()
