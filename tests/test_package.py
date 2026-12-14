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
                       "decidely-request.md", "CORE START"]:
            self.assertIn(needle, html)

    def test_no_stack_homework_agent_finds_incumbent(self):
        # Regression: the user never describes their stack. The agent must
        # inspect existing possible matches itself and diff against them.
        starter = read("starter.html")
        self.assertNotIn('id="stack"', starter)
        self.assertNotIn("What you already run", starter)
        self.assertIn("No stack homework", starter)
        for rel in ["starter.html", "SKILL.md", "README.md",
                    "templates/runbook.md", "examples/example-request.md"]:
            text = read(rel)
            self.assertIn("incumbent", text.lower(), rel)
            self.assertNotIn("diff-stack", text, rel)
            self.assertNotIn('"stack":', text, rel)
        skill = read("SKILL.md")
        self.assertIn("Find the incumbent yourself", skill)
        self.assertIn("no incumbent found", skill)
        self.assertIn("Your current match", read("templates/report.html"))
        self.assertIn('"incumbent":', read("examples/example-report.html"))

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

    def test_no_stack_specific_examples(self):
        # Keep the public package usable with any computer and agent:
        # examples and placeholders must stay fictional and platform-neutral.
        banned = [
            "Her" + "mes", "Mor" + "ty", "Fl" + "int", "A" + "770",
            "mem" + "0", "Quest" + " 2", "slot" + " 1", "slot" + " 4",
            "gitr" + "3kt", "Hind" + "sight", "zw" + "ord",
            "llama" + ".cpp", "Cloudflare" + " Pages", "Open" + "Claw",
            "Claude" + " Code",
        ]
        for path in ROOT.rglob("*"):
            if path.name == pathlib.Path(__file__).name:
                continue
            if path.is_file() and path.suffix in {".md", ".html", ".mjs", ".py"}:
                text = path.read_text(encoding="utf-8", errors="ignore")
                for term in banned:
                    self.assertNotIn(term, text, f"{term} in {path}")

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


    def test_html_hardening(self):
        for rel in ["starter.html", "templates/report.html",
                    "examples/example-report.html"]:
            html = read(rel)
            self.assertIn("Content-Security-Policy", html, rel)
            self.assertIn("default-src 'none'", html, rel)
            # No external resources: self-contained means self-contained.
            self.assertIsNone(re.search(r'<(script|link|img)[^>]+(src|href)=["\']https?://', html), rel)
            self.assertNotIn("eval(", html, rel)

    def test_example_deck_code_matches_template(self):
        # Example may differ only in its REPORT object, never in mechanics.
        def strip_report(html):
            return re.sub(r"const REPORT = \{.*?\n\};", "REPORT", html, flags=re.S)
        self.assertEqual(strip_report(read("templates/report.html")),
                         strip_report(read("examples/example-report.html")))

    def test_copy_fallback_chain(self):
        # Regression: Copy was a dead button on mobile file:// / content://
        # where navigator.clipboard does not exist. Every surface must carry
        # clipboard -> textarea+execCommand -> selected text + download.
        for rel in ["starter.html", "templates/report.html",
                    "examples/example-report.html"]:
            html = read(rel)
            for needle in ["async function copyText", "execCommand('copy')",
                           "isSecureContext", 'id="copy-fallback"',
                           "downloadText("]:
                self.assertIn(needle, html, f"{needle} in {rel}")
        for rel in ["starter.html", "templates/runbook.md",
                    "examples/example-request.md", "SKILL.md"]:
            self.assertIn("execCommand", read(rel), rel)

    def test_generated_files_gitignored(self):
        gi = read(".gitignore")
        self.assertIn("decidely-request.md", gi)
        self.assertIn("decidely-answers.md", gi)


if __name__ == "__main__":
    unittest.main()
