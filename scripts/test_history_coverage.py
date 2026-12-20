import csv
from pathlib import Path
import unittest
import history_coverage


class CoverageTest(unittest.TestCase):
    def test_public_summary_matches_year_files(self):
        data = history_coverage.report()
        self.assertEqual(data, (history_coverage.ROOT / "annual-coverage.csv").read_text())
        rows = list(csv.DictReader(data.splitlines()))
        page = (Path(__file__).resolve().parents[1] / "prize-history/index.html").read_text(encoding="utf8")
        for provider, expected, missing in [("magnum", 6817, 0), ("toto", 5672, 3130),
                                            ("damacai", 3646, 0), ("cashsweep", 2, 0),
                                            ("sabah88", 2, 0), ("sandakan", 2, 0)]:
            selected = [r for r in rows if r["provider"] == provider]
            self.assertEqual(sum(int(r["dates_recorded"]) for r in selected), expected)
            self.assertEqual(sum(int(r["dates_without_consolations"]) for r in selected), missing)
            if expected > 2:
                self.assertIn(f"{expected:,}", page)
        self.assertIn("3,130", page)
        self.assertIn('/assets/history/annual-coverage.csv', page)
