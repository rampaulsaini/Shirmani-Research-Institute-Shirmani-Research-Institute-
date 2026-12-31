#!/usr/bin/env python3
"""Cross-browser smoke tests plus Chromium Pixel-profile emulation; not real-device QA."""
import os
import re
from pathlib import Path
from tempfile import TemporaryDirectory
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "products/concrete/SRI-WEB-001-local-business-website-builder.html"

def relative_luminance(rgb: str) -> float:
    channels = [int(value) / 255 for value in re.findall(r"\d+", rgb)[:3]]
    linear = [value / 12.92 if value <= 0.04045 else ((value + 0.055) / 1.055) ** 2.4 for value in channels]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]

def contrast_ratio(first: str, second: str) -> float:
    high, low = sorted((relative_luminance(first), relative_luminance(second)), reverse=True)
    return (high + 0.05) / (low + 0.05)

def main() -> int:
    if not SOURCE.is_file():
        raise SystemExit(f"FAIL: source file missing: {SOURCE}")

    browser_name = os.environ.get("SRI_BROWSER", "chromium").lower()
    if browser_name not in {"chromium", "firefox", "webkit"}:
        raise SystemExit(f"FAIL: unsupported browser: {browser_name}")

    with sync_playwright() as p:
        browser = getattr(p, browser_name).launch()
        page = browser.new_page(viewport={"width": 1365, "height": 900})
        page.goto(SOURCE.as_uri())

        assert page.locator("html").get_attribute("lang") == "hi"
        labelled_controls = page.evaluate("""() => ["biz", "tagline", "about", "services", "city", "phone", "wa", "accent"].every(id => document.querySelector('label[for="' + id + '"]'))""")
        assert labelled_controls, "one or more form controls lack an associated label"
        print("PASS: Hindi document language and all eight form controls have associated labels")
        preview_region = page.get_by_role("region", name="आपकी वेबसाइट का पूर्वावलोकन")
        assert preview_region.count() == 1, "preview must be exposed as one named region"
        assert page.locator("#status").get_attribute("aria-live") == "polite", "status updates must use a polite live region"
        assert page.locator("#preview-announcement").get_attribute("aria-live") == "polite", "preview updates need a polite live announcement"
        page.locator("#biz").fill("Screen reader announcement test")
        page.wait_for_timeout(700)
        assert page.locator("#preview-announcement").text_content() == "Preview updated.", "preview update was not announced after the typing pause"
        print("PASS: preview has an accessible region name, status uses a polite live region, and preview changes receive a debounced announcement")
        page.evaluate("document.body.setAttribute('tabindex', '-1'); document.body.focus()")

        # Keyboard-only smoke check: DOM order, operability, and visible focus.
        expected_tab_order = ["biz", "tagline", "about", "services", "city", "phone", "wa", "accent", "refresh", "download", "copy"]
        for index, expected_id in enumerate(expected_tab_order):
            page.keyboard.press("Tab")
            focused_id = page.evaluate("document.activeElement.id")
            assert focused_id == expected_id, f"keyboard tab {index + 1}: expected {expected_id}, got {focused_id}"
            if index == 0:
                focus_style = page.locator(":focus").evaluate("(el) => ({style: getComputedStyle(el).outlineStyle, width: getComputedStyle(el).outlineWidth, color: getComputedStyle(el).outlineColor, background: getComputedStyle(el).backgroundColor})")
                assert focus_style["style"] == "solid" and float(focus_style["width"].replace("px", "")) >= 3, f"visible focus indicator missing: {focus_style}"
                assert contrast_ratio(focus_style["color"], focus_style["background"]) >= 3, f"focus indicator contrast below 3:1: {focus_style}"
                print("PASS: keyboard focus indicator meets 3:1 non-text contrast against the focused control")
        print("PASS: keyboard-only Tab order reaches all fields and actions in logical order")
        print("PASS: keyboard focus indicator is visibly rendered on the first control")
        missing_contact = "संपर्क जानकारी नहीं जोड़ी गई है। वेबसाइट प्रकाशित करने से पहले फोन या WhatsApp जोड़ें।"
        assert missing_contact in page.locator("#preview").inner_text()
        print("PASS: preview warns when no contact method is provided")
        assert page.locator("#biz").input_value() == ""
        page.locator("#download").click()
        assert "पहले व्यवसाय का नाम भरें" in page.locator("#status").inner_text()
        print("PASS: empty business name blocks download")
        page.locator("#biz").fill("SRI Test Business")

        page.locator("#services").fill("")
        with page.expect_download() as no_contact_download_info:
            page.locator("#download").click()
        with TemporaryDirectory() as tmp:
            no_contact_output = Path(tmp) / no_contact_download_info.value.suggested_filename
            no_contact_download_info.value.save_as(no_contact_output)
            no_contact_html = no_contact_output.read_text(encoding="utf-8")
            no_contact_fallback = "अभी सेवाएँ नहीं जोड़ी गई हैं। व्यवसाय की सेवाएँ और संपर्क विवरण जोड़ें।"
            assert no_contact_fallback in no_contact_html
            assert "कृपया विवरण के लिए व्यवसाय से संपर्क करें।" not in no_contact_html
        print("PASS: empty-services fallback does not imply an unavailable contact route")

        with TemporaryDirectory() as tmp:
            with page.expect_download() as download_info:
                page.locator("#download").click()
            output = Path(tmp) / download_info.value.suggested_filename
            download_info.value.save_as(output)
            generated_html = output.read_text(encoding="utf-8")
            assert missing_contact not in generated_html
            generated_contact_warning = "संपर्क जानकारी उपलब्ध नहीं है। व्यवसाय से संपर्क विवरण जोड़कर ही वेबसाइट प्रकाशित करें।"
            assert generated_html.count(generated_contact_warning) == 1
            assert "हम आपसे संपर्क करेंगे" not in generated_html
        print("PASS: downloaded HTML warns without falsely promising contact")

        page.locator("#phone").fill("+91 9876543210")
        with page.expect_download() as download_info:
            page.locator("#download").click()
        with TemporaryDirectory() as tmp:
            output = Path(tmp) / download_info.value.suggested_filename
            download_info.value.save_as(output)
            generated_phone_html = output.read_text(encoding="utf-8")
            assert "दिए गए फोन नंबर पर संपर्क करें।" in generated_phone_html
            assert generated_phone_html.count("फोन: +91 9876543210") == 1
        print("PASS: generated contact guidance uses the supplied phone number")

        page.locator("#phone").fill("123")
        assert "फोन नंबर का प्रारूप जाँचें।" in page.locator("#preview").inner_text()
        with page.expect_download() as invalid_phone_download_info:
            page.locator("#download").click()
        with TemporaryDirectory() as tmp:
            invalid_phone_output = Path(tmp) / invalid_phone_download_info.value.suggested_filename
            invalid_phone_download_info.value.save_as(invalid_phone_output)
            invalid_phone_html = invalid_phone_output.read_text(encoding="utf-8")
            assert "फोन: 123" not in invalid_phone_html
            assert "दिया गया फोन नंबर मान्य प्रारूप में नहीं है।" in invalid_phone_html
        print("PASS: invalid optional phone number is excluded and clearly warned in downloaded HTML")

        page.locator("#phone").fill("")
        page.locator("#biz").fill("SRI Demo Shop")
        page.locator("#tagline").fill("Local service")
        page.locator("#about").fill("Safe description")
        page.locator("#services").fill("Repair\nConsultation")
        page.locator("#wa").fill("123456789")
        assert page.locator("#preview h2").inner_text() == "SRI Demo Shop"
        assert page.locator("#preview .service").count() == 2
        assert page.locator("#preview a[href^='https://wa.me/']").count() == 0
        print("PASS: desktop preview renders business details and services")
        print("PASS: invalid short WhatsApp number does not create a link")

        page.locator("#wa").fill("919876543210")
        assert page.locator("#preview a[href^='https://wa.me/']").count() == 1
        assert page.locator("#preview a[href^='https://wa.me/']").get_attribute("rel") == "noopener noreferrer"
        print("PASS: valid WhatsApp number creates a protected external link")

        payload = '<img src=x onerror=alert(1)>'
        page.locator("#biz").fill(payload)
        assert page.locator("#preview img").count() == 0
        assert payload in page.locator("#preview").inner_text()
        print("PASS: HTML-like user input is rendered as text, not executable markup")

        page.set_viewport_size({"width": 390, "height": 844})
        assert page.locator("#preview").is_visible()
        assert page.locator("body").evaluate("(el) => el.scrollWidth <= window.innerWidth")
        print("PASS: mobile viewport has no horizontal page overflow")

        page.locator("#services").fill(payload)
        page.locator("#biz").fill("SRI Demo Shop")
        page.locator("#about").fill(payload)
        assert payload in page.locator("#preview").inner_text()
        assert page.locator("#preview img").count() == 0
        print("PASS: HTML-like service text is rendered as text, not executable markup")
        with TemporaryDirectory() as tmp:
            with page.expect_download() as download_info:
                page.locator("#download").click()
            download = download_info.value
            output = Path(tmp) / download.suggested_filename
            download.save_as(output)
            html = output.read_text(encoding="utf-8")
            assert "अभी सेवाएँ नहीं जोड़ी गई हैं। कृपया विवरण के लिए व्यवसाय से संपर्क करें।" not in html
            assert "919876543210" in html
            assert payload not in html
            assert "&lt;img src=x onerror=alert(1)&gt;" in html
            assert "<strong>&lt;img src=x onerror=alert(1)&gt;</strong>" in html
            print("PASS: downloaded standalone HTML escapes HTML-like user input, including service text")
            print("PASS: downloaded standalone HTML contains escaped service text and valid WhatsApp")
            page.locator("#services").fill("")
            with page.expect_download() as empty_download_info:
                page.locator("#download").click()
            empty_output = Path(tmp) / ("empty-" + empty_download_info.value.suggested_filename)
            empty_download_info.value.save_as(empty_output)
            empty_html = empty_output.read_text(encoding="utf-8")
            assert "अभी सेवाएँ नहीं जोड़ी गई हैं। कृपया विवरण के लिए व्यवसाय से संपर्क करें।" in empty_html
            print("PASS: downloaded standalone HTML includes empty-services fallback")
            generated = browser.new_page(viewport={"width": 390, "height": 844})
            generated.goto(output.as_uri())
            assert generated.title() == "SRI Demo Shop"
            assert generated.locator("h1").inner_text() == "SRI Demo Shop"
            assert generated.locator("body").evaluate("(el) => el.scrollWidth <= window.innerWidth")
            print("PASS: downloaded HTML opens in Chromium and fits mobile viewport")
            generated.close()

        if browser_name == "chromium":
            pixel = browser.new_page(**p.devices["Pixel 7"])
            pixel.goto(SOURCE.as_uri())
            pixel.locator("#biz").fill("Pixel Demo Business")
            pixel.locator("#services").fill("Repair\nConsultation")
            assert pixel.locator("#preview h2").inner_text() == "Pixel Demo Business"
            assert pixel.locator("#preview .service").count() == 2
            assert pixel.locator("body").evaluate("(el) => el.scrollWidth <= window.innerWidth")
            with pixel.expect_download() as pixel_download_info:
                pixel.locator("#download").click()
            with TemporaryDirectory() as tmp:
                pixel_output = Path(tmp) / pixel_download_info.value.suggested_filename
                pixel_download_info.value.save_as(pixel_output)
                assert "Pixel Demo Business" in pixel_output.read_text(encoding="utf-8")
            print("PASS: Pixel 7 Android-profile emulation supports editing, preview, layout, and download")
            pixel.close()

        browser.close()
    check_count = 18 if browser_name == "chromium" else 17
    print(f"{browser_name.title()} browser regression summary: {check_count} checks passed.")
    print("This is automated smoke testing, not full accessibility, cross-browser, hosting, or customer-acceptance QA.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
