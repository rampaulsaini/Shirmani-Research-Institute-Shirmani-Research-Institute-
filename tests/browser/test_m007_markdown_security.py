from pathlib import Path
from playwright.sync_api import sync_playwright

URL = "http://127.0.0.1:8765/products/micro/markdown-preview.html"

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        dialogs = []
        page.on("dialog", lambda dialog: (dialogs.append(dialog.message), dialog.dismiss()))
        page.goto(URL, wait_until="networkidle")

        # Normal Markdown rendering must remain functional.
        page.locator("#t").fill("# Security test\n\n**Bold**\n\n- One\n- Two")
        assert page.locator("#r h1").inner_text() == "Security test"
        assert page.locator("#r strong").inner_text() == "Bold"
        assert "• One" in page.locator("#r").inner_text()
        assert "• Two" in page.locator("#r").inner_text()

        # Untrusted HTML must remain text; it must not create active DOM nodes.
        payloads = [
            '<img src=x onerror=alert(1)>',
            '<svg onload=alert(2)>',
            '<script>alert(3)</script>',
            '<iframe src="javascript:alert(4)"></iframe>',
            '&lt;img src=x onerror=alert(5)&gt;',
            '"><svg onload=alert(6)>',
        ]
        for payload in payloads:
            page.locator("#t").fill(payload)
            assert page.locator("#r img, #r svg, #r script, #r iframe").count() == 0, payload
            assert payload in page.locator("#r").inner_text(), f"Payload was not preserved as inert text: {payload}"
            assert not dialogs, f"Unexpected dialog for payload: {payload}"

        # Special characters must be preserved as visible text.
        sample = "A > B & C"
        page.locator("#t").fill(sample)
        assert sample in page.locator("#r").inner_text()

        browser.close()

    print("M007 browser security smoke tests: PASS")

if __name__ == "__main__":
    main()
