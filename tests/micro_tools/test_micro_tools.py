import json
import os
import re
from pathlib import Path
import pytest
from playwright.sync_api import Page, expect

BASE_URL = os.getenv("SRI_BASE_URL", "http://127.0.0.1:8765")
ROOT = f"{BASE_URL}/products/micro"
REPO_ROOT = Path(__file__).resolve().parents[2]
MANIFEST = REPO_ROOT / "products" / "micro-product-manifest.json"

TOOLS = [
    ("word-counter.html", "Word & Character Counter"),
    ("percentage-calculator.html", "Percentage Calculator"),
    ("unit-converter.html", "Length Unit Converter"),
    ("json-formatter.html", "JSON Formatter & Validator"),
    ("color-palette-generator.html", "Color Palette Generator"),
    ("drawing-board.html", "Simple Digital Drawing Board"),
    ("markdown-preview.html", "Markdown Preview"),
    ("seo-meta-generator.html", "SEO Meta Draft Generator"),
]


@pytest.fixture
def open_tool(page: Page):
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))

    def _open(filename: str):
        response = page.goto(f"{ROOT}/{filename}", wait_until="load")
        assert response is not None and response.status == 200
        return errors

    return _open


@pytest.mark.parametrize(("filename", "heading"), TOOLS)
def test_each_manifest_tool_loads_without_uncaught_javascript_error(
    page: Page, open_tool, filename: str, heading: str
):
    errors = open_tool(filename)
    expect(page.locator("h1").first).to_contain_text(heading)
    assert errors == [], f"{filename} raised browser errors: {errors}"


def test_word_counter_counts_words_and_characters(page: Page, open_tool):
    open_tool("word-counter.html")
    page.locator("#t").fill("Hello world")
    expect(page.locator("#w")).to_have_text("2")
    expect(page.locator("#c")).to_have_text("11")
    page.locator("#t").fill("")
    expect(page.locator("#w")).to_have_text("0")
    expect(page.locator("#c")).to_have_text("0")


def test_percentage_calculator_known_case(page: Page, open_tool):
    open_tool("percentage-calculator.html")
    page.locator("#a").fill("200")
    page.locator("#b").fill("15")
    page.get_by_role("button", name="Calculate").click()
    expect(page.locator("#r")).to_have_text("30")


def test_unit_converter_known_length_case(page: Page, open_tool):
    open_tool("unit-converter.html")
    page.locator("#n").fill("1")
    page.locator("#u").select_option("m")
    page.get_by_role("button", name="Convert").click()
    result = page.locator("#r").inner_text()
    assert re.search(r"100\s*cm", result), result
    assert re.search(r"3\.2808[0-9]*\s*ft", result), result


def test_json_formatter_valid_and_invalid_inputs(page: Page, open_tool):
    open_tool("json-formatter.html")
    page.locator("#t").fill('{"name":"SRI","active":true}')
    page.get_by_role("button", name="Format & Validate").click()
    expect(page.locator("#r")).to_contain_text('"active": true')
    page.locator("#t").fill('{"name":')
    page.get_by_role("button", name="Format & Validate").click()
    expect(page.locator("#r")).to_contain_text("Invalid JSON")


def test_color_palette_generates_five_hex_colors(page: Page, open_tool):
    open_tool("color-palette-generator.html")
    page.get_by_role("button", name="Generate 5-color palette").click()
    cards = page.locator("#g > .card")
    expect(cards).to_have_count(5)
    for index in range(5):
        value = (cards.nth(index).inner_text()).strip()
        assert re.fullmatch(r"#[0-9a-fA-F]{6}", value), value


def test_drawing_board_accepts_pointer_stroke(page: Page, open_tool):
    open_tool("drawing-board.html")
    canvas = page.locator("canvas")
    bounds = canvas.bounding_box()
    assert bounds is not None
    page.mouse.move(bounds["x"] + 40, bounds["y"] + 40)
    page.mouse.down()
    page.mouse.move(bounds["x"] + 120, bounds["y"] + 100, steps=5)
    page.mouse.up()
    painted_pixels = page.evaluate("""() => {
      const c = document.querySelector('canvas');
      const d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data;
      let count = 0;
      for (let i = 0; i < d.length; i += 4) {
        if (d[i] !== 0 || d[i+1] !== 0 || d[i+2] !== 0 || d[i+3] !== 0) count++;
      }
      return count;
    }""")
    assert painted_pixels > 0
    page.get_by_role("button", name="Clear").click()
    after_clear = page.evaluate("""() => {
      const c = document.querySelector('canvas');
      const d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data;
      let count = 0;
      for (let i = 0; i < d.length; i += 4) {
        if (d[i] !== 0 || d[i+1] !== 0 || d[i+2] !== 0 || d[i+3] !== 0) count++;
      }
      return count;
    }""")
    assert after_clear == 0


def test_markdown_preview_renders_basic_markup_and_escapes_raw_html(
    page: Page, open_tool
):
    open_tool("markdown-preview.html")
    page.locator("#t").fill("# Hello\n\n**bold**\n\n<script>alert(1)</script>")
    preview = page.locator("#r")
    expect(preview.locator("h1")).to_have_text("Hello")
    expect(preview.locator("strong")).to_have_text("bold")
    assert preview.locator("script").count() == 0
    assert "alert(1)" in preview.inner_text()


@pytest.mark.xfail(
    strict=True,
    reason="Known defect: generated SEO markup does not fully escape &, < and > in attribute values.",
)
def test_seo_generator_escapes_html_sensitive_input(page: Page, open_tool):
    open_tool("seo-meta-generator.html")
    page.locator("#title").fill('SRI <script>alert("x")</script>')
    page.locator("#kw").fill("research & tools")
    page.locator("#desc").fill('A "quoted" <description> & more')
    page.get_by_role("button", name="Generate").click()
    output = page.locator("#r").inner_text()
    assert "<script>" not in output
    assert "<description>" not in output
    assert "research &amp; tools" in output
    assert "&lt;description&gt;" in output


def test_browser_tool_list_matches_authoritative_manifest():
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    listed = {
        (item["path"].removeprefix("products/micro/"), item["name"])
        for item in manifest["products"]
        if item.get("type") == "browser-tool"
    }
    assert set(TOOLS) == listed
    for relative_path, _name in TOOLS:
        assert (REPO_ROOT / "products" / "micro" / relative_path).is_file()
