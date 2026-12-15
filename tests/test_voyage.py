"""Check the public profile's data mapping and fail closed on upstream changes."""
import re
import sys
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from build_voyage import LEVELS, STATS, card, read_languages, read_stats, render_chart
from build_projects import PORTS, project
from voyage_art import ART, FOAM, FRUIT


class VoyageTests(unittest.TestCase):
    def test_project_motion_is_self_contained_and_can_be_disabled(self):
        for name, motion in (("vigil", "cross"), ("lifelens", "find-north"),
                             ("scan-notes", "read"), ("field-notes", "flight")):
            with self.subTest(name=name):
                root = ET.parse(ART / f"{name}.svg").getroot()
                styles = "".join(node.text for node in root.findall(".//{*}style"))
                self.assertIn(f"@keyframes {motion} ", styles)
                self.assertIn(f"animation:{motion} ", styles)
                self.assertIn("@media(prefers-reduced-motion:reduce){*{animation:none!important}}", styles)
                ids = {node.get("id") for node in root.iter() if "id" in node.attrib}
                for node in root.iter():
                    href = node.get("href")
                    if href and not href.startswith("data:image/png;base64,"):
                        self.assertTrue(href.startswith("#") and href[1:] in ids, href)

    def test_each_project_has_a_linked_banner_and_a_text_link(self):
        readme = (ART.parents[1] / "README.md").read_text()
        for index, port in enumerate(PORTS, 1):
            name = port[0]
            with self.subTest(name=name):
                banner = project(index, *port)
                self.assertEqual(banner, (ART / f"{name}.svg").read_text())
                self.assertIn("prefers-reduced-motion:reduce", banner)
                link = re.search(rf"\(\./assets/voyage/{name}\.svg\)\]\((https://github.com/[^)]+)\)", readme)
                self.assertIsNotNone(link)
                self.assertIn(f"]({link.group(1)})**", readme)

    def read(self, reader, rows):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "data.svg"
            body = "".join(f'<text data-testid="{key}">{value}</text>' for key, value in rows)
            path.write_text(f'<svg xmlns="http://www.w3.org/2000/svg">{body}</svg>')
            return reader(path)

    def test_stats_are_keyed_and_keep_zero(self):
        rows = [(key, str(i)) for i, key in enumerate(STATS)]
        stats = self.read(read_stats, reversed(rows))
        self.assertEqual([value for _, value in stats], ["0", "1", "2", "3", "4"])
        for bad in (rows[:-1], rows + [rows[0]], rows[1:] + [("stars", "error")]):
            with self.assertRaises(ValueError):
                self.read(read_stats, bad)

    def test_language_names_and_rounded_percentages(self):
        langs = self.read(read_languages, [("lang-name", "  A &amp; B 12.80%  ")])
        self.assertEqual(langs, [("A & B", "12.80%")])
        root = ET.fromstring(card("LANGUAGES", FRUIT, langs, FOAM))
        self.assertIn("A & B", "".join(root.itertext()))

    def test_invalid_language_card_fails(self):
        for bad in ([], [("lang-name", "Python 101%")], [("lang-name", "Go n/a")],
                    [("lang-name", "Go 50%")] * 2):
            with self.assertRaises(ValueError):
                self.read(read_languages, bad)

    def test_partial_week_preserves_counts_and_positions(self):
        counts = [0, 1, 3, 6, 10]
        days = [(0, i+2, n, f"2026-12-0{i+1}") for i, n in enumerate(counts)]
        chart = render_chart("test", sum(counts), days)
        root = ET.fromstring(chart)
        tiles = root.findall(".//{*}rect[{*}title]")
        self.assertEqual([r.get("fill") for r in tiles], LEVELS)
        self.assertEqual([int(r.get("y")) for r in tiles], [400, 418, 436, 454, 472])
        for tile, (_, _, count, date) in zip(tiles, days):
            self.assertEqual(tile[0].text, f"{date}: {count} contributions")
        self.assertIn("20 contributions across 4 active days", chart)
        self.assertIn("prefers-reduced-motion:reduce", chart)
        self.assertIn("data:image/png;base64,", chart)

    def test_zero_activity_has_no_highlights(self):
        chart = render_chart("test", 0, [(0, 0, 0, "2026-12-06")])
        self.assertIn("0 contributions across 0 active days", chart)


if __name__ == "__main__":
    unittest.main()
