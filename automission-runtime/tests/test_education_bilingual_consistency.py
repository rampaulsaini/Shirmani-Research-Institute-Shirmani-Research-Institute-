from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[2]
PORTFOLIO = ROOT / "docs" / "portfolio"

FILES = {
    "module_hi": "SRI-EDU-DEMO-001-ai-digital-literacy-module-hi.md",
    "module_en": "SRI-EDU-DEMO-001-ai-digital-literacy-module-en.md",
    "workbook_hi": "SRI-EDU-DEMO-001-learner-workbook-hi.md",
    "workbook_en": "SRI-EDU-DEMO-001-learner-workbook-en.md",
    "guide_hi": "SRI-EDU-DEMO-001-facilitator-guide-hi.md",
    "guide_en": "SRI-EDU-DEMO-001-facilitator-guide-en.md",
}


def read_artifact(key):
    path = PORTFOLIO / FILES[key]
    if not path.is_file():
        raise AssertionError(f"Required bilingual education artifact is missing: {path}")
    return path.read_text(encoding="utf-8")


def markdown_table_rows(section):
    return [
        line for line in section.splitlines()
        if line.strip().startswith("|")
        and not re.match(r"^\|\s*:?-{3,}", line.strip())
    ][2:]


class EducationBilingualConsistencyTests(unittest.TestCase):
    def test_all_six_artifacts_exist_and_have_demo_boundary(self):
        for key in FILES:
            with self.subTest(artifact=key):
                text = read_artifact(key).lower()
                self.assertTrue(
                    any(term in text for term in ("demonstration", "प्रदर्शन")),
                    f"{key} must clearly identify itself as demonstration material",
                )

    def test_curricula_have_four_sixty_minute_sessions(self):
        for key, heading_pattern, duration_pattern in (
            ("module_hi", r"^### सत्र [1-4]", r"60 मिनट"),
            ("module_en", r"^### Session [1-4]", r"60 minutes"),
        ):
            text = read_artifact(key)
            with self.subTest(artifact=key):
                self.assertEqual(len(re.findall(heading_pattern, text, re.M)), 4)
                session_headings = re.findall(
                    r"^### .*?(?:\n)(.*?)(?=^### |^## |\Z)",
                    text,
                    re.M | re.S,
                )
                self.assertEqual(len(session_headings), 4)
                self.assertTrue(all(re.search(duration_pattern, block) for block in session_headings))

    def test_curricula_have_five_scored_assessment_items(self):
        for key, heading in (
            ("module_hi", "## 5. मूल्यांकन योजना"),
            ("module_en", "## 5. Assessment plan"),
        ):
            text = read_artifact(key)
            section = text.split(heading, 1)[1].split("\n## ", 1)[0]
            rows = markdown_table_rows(section)
            with self.subTest(artifact=key):
                self.assertEqual(len(rows), 5, f"{key} should contain five scored items")
                self.assertTrue(all(re.search(r"0\s*=.*1\s*=.*2\s*=", row) for row in rows))

    def test_workbooks_have_six_self_assessment_skills(self):
        for key, heading in (
            ("workbook_hi", "## स्वयं-मूल्यांकन"),
            ("workbook_en", "## Self-assessment"),
        ):
            text = read_artifact(key)
            section = text.split(heading, 1)[1].split("\n## ", 1)[0]
            rows = markdown_table_rows(section)
            with self.subTest(artifact=key):
                self.assertEqual(len(rows), 6)

    def test_facilitator_guides_use_module_scored_rubric_not_workbook_reflection(self):
        checks = (
            ("guide_hi", "मॉड्यूल के खंड 5", "आत्म-चिंतन", "अंकित assessment न मानें"),
            ("guide_en", "Section 5 of the module", "learner reflection only", "not the scored assessment"),
        )
        for key, *required_phrases in checks:
            text = read_artifact(key)
            with self.subTest(artifact=key):
                for phrase in required_phrases:
                    self.assertIn(phrase, text)

    def test_all_six_artifacts_cover_privacy_and_safeguarding(self):
        required = {
            "module_hi": ("गोपनीयता", "बाल-सुरक्षा"),
            "module_en": ("privacy", "safeguarding"),
            "workbook_hi": ("निजी", "बाल-सुरक्षा"),
            "workbook_en": ("private", "child-protection"),
            "guide_hi": ("गोपनीयता", "safeguarding"),
            "guide_en": ("privacy", "safeguarding"),
        }
        for key, phrases in required.items():
            text = read_artifact(key).lower()
            with self.subTest(artifact=key):
                for phrase in phrases:
                    self.assertIn(phrase.lower(), text)


if __name__ == "__main__":
    unittest.main()
