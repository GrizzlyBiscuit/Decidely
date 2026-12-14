"""Decidely package checks. Run: python3 -m unittest discover tests"""
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


class PackageTest(unittest.TestCase):
    def test_files_exist(self):
        for rel in [
            "README.md", "SKILL.md", "LICENSE", "starter.html",
            "templates/report.html", "templates/runbook.md",
            "examples/example-request.md", "examples/example-report.html",
            "tests/run_js_tests.mjs",
        ]:
            self.assertTrue((ROOT / rel).is_file(), rel)

    def test_skill_frontmatter(self):
        skill = read("SKILL.md")
        self.assertTrue(skill.startswith("---\nname: decidely\n"))
        self.assertIn("description:", skill.split("---")[1])

    def test_starter_mechanics(self):
        html = read("starter.html")
        for needle in ['id="add"', 'id="generate"', 'id="copy"', 'id="notes"',
                       'id="stack"', "decidely-request.md", "CORE START"]:
            self.assertIn(needle, html)

    def test_report_mechanics(self):
        html = read("templates/report.html")
        for needle in ["const REPORT", "Copy my answers", "localStorage",
                       "decidely-answers.md", "CORE START"]:
            self.assertIn(needle, html)

    def test_example_report_is_filled(self):
        html = read("examples/example-report.html")
        self.assertNotIn("REPLACE ME", html)
        self.assertGreaterEqual(html.count('"name":'), 2)

    def test_example_request_shape(self):
        md = read("examples/example-request.md")
        self.assertIn("Agent runbook — follow exactly", md)
        self.assertIn('"tool": "decidely"', md)

    def test_no_real_name_or_secrets(self):
        # Public package: public identity only, no credential-shaped strings.
        for path in ROOT.rglob("*"):
            if path.name == pathlib.Path(__file__).name:
                continue
            if path.is_file() and path.suffix in {".md", ".html", ".mjs", ".py"}:
                text = path.read_text(encoding="utf-8", errors="ignore")
                self.assertNotIn("Minz" + "ghor", text, str(path))
                self.assertIsNone(
                    re.search(r"(ghp_|github_pat_|sk-[A-Za-z0-9]{20,})", text),
                    str(path),
                )


if __name__ == "__main__":
    unittest.main()
