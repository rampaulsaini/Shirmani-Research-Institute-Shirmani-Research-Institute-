import subprocess
import sys
import time
import urllib.request
from pathlib import Path

import pytest
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
BASE = "http://127.0.0.1:8765"


@pytest.fixture(scope="session")
def browser_page():
    server = subprocess.Popen(
        [sys.executable, "-m", "http.server", "8765", "--bind", "127.0.0.1"],
        cwd=ROOT,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        for _ in range(40):
            try:
                urllib.request.urlopen(BASE, timeout=1)
                break
            except Exception:
                time.sleep(0.25)
        else:
            raise RuntimeError("Local test server did not start")
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            yield page
            browser.close()
    finally:
        server.terminate()
        server.wait(timeout=5)


def open_tool(page, path):
    page.goto(f"{BASE}/{path}")
    return page


def test_utm_builder_accepts_http_and_encodes_values(browser_page):
    page = open_tool(browser_page, "products/micro/utm-builder.html")
    page.locator("#U").fill("https://example.com/path")
    page.locator("#S").fill("newsletter weekly")
    page.locator("#M").fill("email")
    page.locator("#C").fill("winter")
    page.get_by_role("button", name="Run Tool").click()
    assert page.locator("#O").inner_text() == (
        "https://example.com/path?utm_source=newsletter+weekly"
        "&utm_medium=email&utm_campaign=winter"
    )


@pytest.mark.parametrize("url", [
    "javascript:alert(1)",
    "data:text/html,hello",
    "ftp://example.com/file",
    "https://user:pass@example.com/",
])
def test_utm_builder_rejects_unsafe_protocols_and_credentials(browser_page, url):
    page = open_tool(browser_page, "products/micro/utm-builder.html")
    page.locator("#U").fill(url)
    page.get_by_role("button", name="Run Tool").click()
    assert "HTTP or HTTPS" in page.locator("#O").inner_text()


def test_regex_tester_runs_simple_pattern_and_reports_invalid_pattern(browser_page):
    page = open_tool(browser_page, "products/micro/regex-tester.html")
    page.locator("#P").fill(r"^hello$")
    page.locator("#T").fill("hello")
    page.get_by_role("button", name="Run Tool").click()
    page.get_by_text("MATCH", exact=True).wait_for(timeout=2000)
    page.locator("#P").fill("[")
    page.get_by_role("button", name="Run Tool").click()
    page.get_by_text("Regex error:", exact=False).wait_for(timeout=2000)


def test_regex_tester_terminates_worker_after_timeout(browser_page):
    page = browser_page
    page.add_init_script("""
        window.__workerTerminated = false;
        window.Worker = class {
            constructor() {}
            postMessage() {}
            terminate() { window.__workerTerminated = true; }
        };
    """)
    open_tool(page, "products/micro/regex-tester.html")
    page.locator("#P").fill("a+")
    page.locator("#T").fill("aaaa")
    page.get_by_role("button", name="Run Tool").click()
    page.get_by_text("Timed out:", exact=False).wait_for(timeout=3000)
    assert page.evaluate("window.__workerTerminated") is True


def test_regex_tester_enforces_input_limits(browser_page):
    page = open_tool(browser_page, "products/micro/regex-tester.html")
    page.locator("#P").fill("a" * 501)
    page.locator("#T").fill("a")
    page.get_by_role("button", name="Run Tool").click()
    assert "Limit exceeded" in page.locator("#O").inner_text()


def test_json_shape_checker_checks_own_keys_only(browser_page):
    page = open_tool(browser_page, "products/micro/json-schema-checker.html")
    page.locator("#J").fill("{}")
    page.locator("#K").fill("constructor,toString")
    page.get_by_role("button", name="Check Shape").click()
    assert "Missing keys: constructor, toString" in page.locator("#O").inner_text()


@pytest.mark.parametrize("value,kind", [
    ("null", "null"),
    ('"hello"', "string"),
    ("42", "number"),
    ("[]", "array"),
])
def test_json_shape_checker_handles_valid_non_object_roots(browser_page, value, kind):
    page = open_tool(browser_page, "products/micro/json-schema-checker.html")
    page.locator("#J").fill(value)
    page.locator("#K").fill("name")
    page.get_by_role("button", name="Check Shape").click()
    result = page.locator("#O").inner_text()
    assert "Valid JSON" in result
    assert f"received {kind}" in result


def test_json_shape_checker_reports_missing_and_present_keys(browser_page):
    page = open_tool(browser_page, "products/micro/json-schema-checker.html")
    page.locator("#J").fill('{"name":"A","price":10}')
    page.locator("#K").fill("name,price,sku")
    page.get_by_role("button", name="Check Shape").click()
    assert "Missing keys: sku" in page.locator("#O").inner_text()


def test_reading_time_calculator_empty_text_is_zero(browser_page):
    page = open_tool(browser_page, "products/micro/reading-time-calculator.html")
    page.locator("#T").fill("   ")
    page.get_by_role("button", name="Run Tool").click()
    assert page.locator("#O").inner_text() == "0 words · 0 min (estimate)"


@pytest.mark.parametrize("speed", ["0", "-50"])
def test_reading_time_calculator_rejects_nonpositive_speed(browser_page, speed):
    page = open_tool(browser_page, "products/micro/reading-time-calculator.html")
    page.locator("#T").fill("one two three")
    page.locator("#W").fill(speed)
    page.get_by_role("button", name="Run Tool").click()
    assert "greater than 0" in page.locator("#O").inner_text()


def test_reading_time_calculator_uses_positive_speed(browser_page):
    page = open_tool(browser_page, "products/micro/reading-time-calculator.html")
    page.locator("#T").fill("one two three four five")
    page.locator("#W").fill("2")
    page.get_by_role("button", name="Run Tool").click()
    assert page.locator("#O").inner_text() == "5 words · 3 min (estimate)"
