"""Check data correctness at the boundary of the contribution renderer."""

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from build_calendar import load_calendar, render, render_night_train


def fixture(count=0, weekday=1, total=None):
    return {"data": {"user": {"login": "builder", "contributionsCollection": {
        "contributionCalendar": {"totalContributions": count if total is None else total,
            "weeks": [{"contributionDays": [{"contributionCount": count,
                "date": "2026-12-07", "weekday": weekday}]}]}
    }}}}


class CalendarTests(unittest.TestCase):
    def read(self, payload):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "calendar.json"
            path.write_text(json.dumps(payload))
            return load_calendar(path)

    def test_empty_activity_renders_without_dividing_by_zero(self):
        login, total, days = self.read(fixture())
        for theme in ("dark", "light"):
            result = render(login, total, days, theme)
            self.assertIn("0 GitHub contributions, 0 active days", result)
            self.assertIn("2026-12-07: 0 contributions", result)

    def test_real_daily_counts_appear_in_accessible_labels(self):
        login, total, days = self.read(fixture(count=17))
        self.assertIn("2026-12-07: 17 contributions", render(login, total, days, "dark"))

    def test_graphql_error_is_not_rendered_as_a_blank_calendar(self):
        with self.assertRaises(ValueError):
            self.read({"errors": [{"message": "request failed"}]})

    def test_inconsistent_total_is_rejected(self):
        with self.assertRaises(ValueError):
            self.read(fixture(count=3, total=4))

    def test_invalid_counts_and_weekdays_are_rejected(self):
        for count, weekday in ((-1, 1), (True, 1), (0, 7), (0, True)):
            with self.subTest(count=count, weekday=weekday), self.assertRaises(ValueError):
                self.read(fixture(count=count, weekday=weekday))

    def test_duplicate_days_are_rejected(self):
        data = fixture()
        week = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"][0]
        week["contributionDays"] *= 2
        with self.assertRaises(ValueError):
            self.read(data)

    def test_night_train_uses_reported_counts_and_active_days(self):
        login, total, days = self.read(fixture(count=17))
        for theme in ("dark", "light"):
            result = render_night_train(login, total, days, theme)
            self.assertIn("2026-12-07: 17 contributions", result)
            self.assertIn("17 contributions, 1 active days", result)
            self.assertIn("prefers-reduced-motion:reduce", result)

    def test_night_train_with_no_activity_still_renders(self):
        login, total, days = self.read(fixture())
        result = render_night_train(login, total, days, "dark")
        self.assertIn("0 contributions, 0 active days", result)
        self.assertNotIn('fill="#f2bb76"><title>2026-12-07', result)


if __name__ == "__main__":
    unittest.main()
