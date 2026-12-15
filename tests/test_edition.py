"""Check the time boundaries, paired images and public-only news feed."""
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from xml.etree import ElementTree

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from build_edition import IST, build, newspaper, stories, workshop
from voyage_art import ART

LOGIN = "builder"
PUBLIC = dict(isPrivate=False, isFork=False, isArchived=False)
WHEN = "2026-12-15T19:00:00Z"


def sample():
    project = dict(PUBLIC, name="archive", pushedAt=WHEN)
    patch = dict(title="a < b & c", mergedAt=WHEN, author={"login": LOGIN},
                 repository=dict(PUBLIC, nameWithOwner="crew/log"), number=5)
    return {"data": {"user": {"login": LOGIN, "repositories": {"nodes": [project]}},
                     "search": {"nodes": [patch]}}}


class EditionTests(unittest.TestCase):
    def test_boundaries_in_india(self):
        for hour, minute, expected in ((5, 59, "pixel"), (6, 0, "day"), (16, 59, "day"),
                                       (17, 0, "sunset"), (19, 59, "sunset"), (20, 0, "pixel")):
            now = datetime(2026, 12, 15, hour, minute, tzinfo=IST)
            self.assertEqual(workshop(now.astimezone(timezone.utc)), expected)

    def test_paired_outputs(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            for hour, scene in ((8, "day"), (18, "sunset"), (0, "pixel")):
                build(sample(), LOGIN, datetime(2026, 12, 16, hour, tzinfo=IST), folder)
                for ext in (".gif", "-still.png"):
                    data = (folder / ("harbor" + ext)).read_bytes()
                    original = ART.parent / "workshop" / ("room-" + scene + ext)
                    self.assertEqual(data, original.read_bytes())
                words = "".join(ElementTree.parse(folder / "gazette.svg").getroot().itertext())
                self.assertIn("a < b & c", words)
                self.assertIn("16 Dec 2026", words)

    def test_visibility_and_authorship(self):
        for flag in PUBLIC:
            result = sample()
            result["data"]["user"]["repositories"]["nodes"][0][flag] = True
            result["data"]["search"]["nodes"][0]["repository"][flag] = True
            self.assertEqual(stories(result, LOGIN), ([], []))
        for change in (dict(author=None), dict(author={"login": "someone"}), dict(mergedAt=None),
                       dict(repository=dict(PUBLIC, nameWithOwner="builder/other"))):
            result = sample()
            result["data"]["user"]["repositories"]["nodes"][0]["name"] = LOGIN.upper()
            result["data"]["search"]["nodes"][0].update(change)
            self.assertEqual(stories(result, LOGIN), ([], []))

    def test_order_and_limit(self):
        result = sample()
        rows = result["data"]["search"]["nodes"]
        rows.extend(dict(rows[0], number=i, mergedAt=f"2026-12-{i}T03:20:00Z") for i in (18, 23, 19))
        patches, _ = stories(result, LOGIN)
        self.assertEqual([row[2] for row in patches], [23, 19])

    def test_error_is_distinct_from_an_empty_issue(self):
        with self.assertRaises(ValueError):
            stories({"errors": [{"message": "API unavailable"}]}, LOGIN)
        with self.assertRaises(ValueError):
            stories(sample(), "wrong-account")
        self.assertIn("No recent public merges", newspaper(datetime.now(IST), [], []))
