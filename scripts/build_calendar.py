"""Render GitHub's contribution calendar as original isometric SVGs.

Input is the public contributionCalendar JSON returned by GitHub GraphQL.
Rendering uses only the Python standard library and has no network access.
"""

import argparse
import json
import math
from datetime import date
from html import escape
from pathlib import Path

from build_assets import PALETTES, svg, text


def load_calendar(path):
    payload = json.loads(path.read_text())
    if payload.get("errors"):
        raise ValueError("GitHub returned errors while fetching the calendar")
    user = payload["data"]["user"]
    calendar = user["contributionsCollection"]["contributionCalendar"]
    days = []
    for column, week in enumerate(calendar["weeks"]):
        for day in week["contributionDays"]:
            count, weekday = day["contributionCount"], day["weekday"]
            if type(count) is not int or count < 0 or type(weekday) is not int or weekday not in range(7):
                raise ValueError("Invalid contribution count or weekday")
            date.fromisoformat(day["date"])
            days.append((column, weekday, count, day["date"]))
    if not days or len(calendar["weeks"]) > 54:
        raise ValueError("Expected a nonempty calendar of at most 54 weeks")
    dates = [day[3] for day in days]
    if dates != sorted(set(dates)):
        raise ValueError("Contribution dates must be unique and ordered")
    if sum(day[2] for day in days) != calendar["totalContributions"]:
        raise ValueError("Contribution total does not match daily counts")
    return user["login"], calendar["totalContributions"], days


def polygon(points, color, extra=""):
    coords = " ".join(f"{x:.2f},{y:.2f}" for x, y in points)
    return f'<polygon points="{coords}" fill="{color}" {extra}/>'


def render(login, total, days, theme):
    p = PALETTES[theme]
    high = max(day[2] for day in days)
    active = sum(day[2] > 0 for day in days)
    body = f'<rect x="1" y="1" width="958" height="418" rx="16" fill="{p["bg"]}" stroke="{p["line"]}"/>'
    body += text(32, 36, "THE BUILD GRAPH", 13, p["cyan"], 'font-family="Menlo,monospace" letter-spacing="2"')
    body += text(32, 73, "Small commits. Compounding progress.", 25, p["text"], 'font-weight="700"')
    body += text(32, 101, f"{days[0][3]} — {days[-1][3]}", 13, p["muted"], 'class="mono"')
    body += text(728, 54, f"{total:,}", 34, p["green"], 'font-weight="700"')
    body += text(728, 78, "contributions", 13, p["muted"], 'class="mono"')
    body += text(728, 103, f"{active} active days", 13, p["muted"], 'class="mono"')
    for column, weekday, count, day_date in sorted(days, key=lambda day: day[0] * 2.4 + day[1] * 8):
        x = 128 + column * 13.4 - weekday * 10.8
        y = 170 + column * 2.4 + weekday * 8
        ratio = math.log1p(count) / math.log1p(high) if high else 0
        height = 3 + 52 * ratio
        a = (x, y)
        b = (x + 12, y + 2.15)
        c = (x + 2.4, y + 9.2)
        d = (x - 9.6, y + 7.05)
        top = [(px, py - height) for px, py in (a, b, c, d)]
        fill = p["line"] if not count else (p["cyan"] if ratio < .6 else p["green"])
        body += f'<g><title>{escape(day_date)}: {count} contributions</title>'
        body += polygon([top[1], top[2], c, b], fill)
        body += polygon([top[1], top[2], c, b], "#000000", 'opacity=".24"')
        body += polygon([top[2], top[3], d, c], fill)
        body += polygon([top[2], top[3], d, c], "#000000", 'opacity=".42"')
        body += polygon(top, fill, f'stroke="{p["bg"]}" stroke-width=".65"')
        body += '</g>'
    body += f'<path d="M32 365H928" stroke="{p["line"]}"/>'
    body += text(32, 394, f"@{login} / GitHub contribution calendar", 13, p["muted"], 'class="mono"')
    body += text(674, 394, "DAILY CONTRIBUTIONS / LOG SCALE", 12, p["muted"], 'class="mono"')
    return svg(960, 420, f"{login}: {total} GitHub contributions, {active} active days. Isometric daily contribution calendar.", body)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("calendar_json", type=Path)
    parser.add_argument("--output-dir", type=Path, default=Path("dist"))
    args = parser.parse_args()
    login, total, days = load_calendar(args.calendar_json)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    for theme in PALETTES:
        path = args.output_dir / f"contributions-3d-{theme}.svg"
        path.write_text(render(login, total, days, theme))
        print(f"Rendered {path}")


if __name__ == "__main__":
    main()
