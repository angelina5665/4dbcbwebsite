import unittest
from pathlib import Path
from theme_health import theme_problems


class ThemeHealthTests(unittest.TestCase):
    def test_release_and_future_versions(self):
        html = (Path(__file__).resolve().parents[1] / "index.html").read_text(encoding="utf8")
        self.assertEqual(list(theme_problems(html, html)), [])
        future = html.replace("theme.js?v=", "theme.js?v=new").replace("theme.css?v=", "theme.css?v=new")
        self.assertEqual(list(theme_problems(future, future)), [])
        self.assertEqual(len(list(theme_problems(future, html))), 2)

    def test_missing_duplicate_and_inert_references(self):
        script = '<script src="/assets/theme.js?v=2"></script>'
        css = '<link href="/assets/theme.css?v=3" rel="stylesheet">'
        for bad in ["", "<!--" + script + "-->", script * 2, script.replace("/assets", "https://example.org/assets")]:
            with self.subTest(bad=bad):
                self.assertEqual(len(list(theme_problems(css + script, css + bad))), 1)
        self.assertEqual(len(list(theme_problems(script, script))), 1)
