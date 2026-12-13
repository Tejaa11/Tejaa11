"""Render GitHub's contribution calendar as isometric and pixel-city SVGs.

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


def render_night_train(login, total, days, theme):
    """One building per week, one window per reported day; no invented data."""
    dark = theme == "dark"
    sky = "#101a29" if dark else "#f3ede2"
    building = "#263649" if dark else "#b3b8b2"
    unlit = "#172332" if dark else "#929e9e"
    ink = "#dcd6c7" if dark else "#353f49"
    muted = "#8d9eac" if dark else "#586975"
    amber = "#f2bb76" if dark else "#925a1f"
    mint = "#9dc6ad" if dark else "#3e7363"
    active = sum(day[2] > 0 for day in days)
    weeks = {}
    for day in days:
        weeks.setdefault(day[0], []).append(day)
    peak = max(sum(day[2] for day in week) for week in weeks.values())
    body = f'<rect width="960" height="320" fill="{sky}"/>'
    body += '<style>@keyframes ride{from{transform:translateX(-145px)}to{transform:translateX(1000px)}}'
    body += '.train{animation:ride 23s steps(450) infinite;transform:translateX(80px)}'
    body += '@media(prefers-reduced-motion:reduce){.train{animation:none!important;transform:translateX(80px)}}'
    body += '</style>'
    body += text(24, 33, f"{login.upper()} / AFTER HOURS", 15, ink, 'class="mono" letter-spacing="1"')
    body += text(936, 33, f"{total:,} contributions", 15, amber, 'class="mono" text-anchor="end"')
    body += text(24, 57, f"{days[0][3]} → {days[-1][3]}", 11, muted, 'class="mono"')
    # Quiet, deterministic sky details; they encode no contribution data.
    for x, y in ((67, 103), (196, 79), (301, 120), (414, 91), (555, 76), (682, 105), (814, 74)):
        body += f'<path d="M{x} {y}h2v2h-2z" fill="{muted}" opacity=".5"/>'
    body += f'<path d="M886 64h18v4h8v8h4v18h-4v8h-8v4h-18v-4h-8v-8h-4V76h4v-8h8z" fill="{amber}" opacity=".8"/>'
    body += f'<path d="M896 63h20v28h-4v8h-8v4h-12v-6h8v-8h4V75h-8z" fill="{sky}"/>'
    for column, week in weeks.items():
        count = sum(day[2] for day in week)
        height = 43 + (count / peak) ** .5 * 116 if peak else 43
        height = round(height / 4) * 4
        x = 26 + column * 17
        y = 239 - height
        body += f'<g><title>Week of {week[0][3]}: {count} contributions</title>'
        body += f'<path d="M{x} 239V{y+4}h3v-4h7v4h3v{height-4}z" fill="{building}"/>'
        for _, weekday, daily, day_date in week:
            wy = y + 10 + weekday * max(4, (height - 18) // 7)
            fill = amber if daily >= 5 else mint if daily else unlit
            body += f'<rect x="{x+4}" y="{wy}" width="5" height="3" fill="{fill}"><title>{escape(day_date)}: {daily} contributions</title></rect>'
        body += '</g>'
    body += f'<path d="M0 246H960M0 268H960" stroke="{muted}" stroke-width="2" opacity=".6"/>'
    for x in range(0, 960, 12):
        body += f'<rect x="{x}" y="270" width="5" height="4" fill="{building}"/>'
    body += '<g transform="translate(0,248)"><g class="train">'
    for x in (0, 39, 78):
        body += f'<path d="M{x} 3h31v2h5v11h-36z" fill="{amber}"/>'
        for wx in (5, 13, 21):
            body += f'<rect x="{x+wx}" y="6" width="5" height="5" fill="{sky}"/>'
        body += f'<path d="M{x+5} 17h5v3h-5zM{x+25} 17h5v3h-5z" fill="{muted}"/>'
    body += '</g></g>'
    body += text(24, 302, "ONE BUILDING = ONE WEEK · HEIGHT = √WEEKLY ACTIVITY", 10, muted, 'class="mono"')
    body += text(936, 302, f"{active} lit windows / active days", 10, muted, 'class="mono" text-anchor="end"')
    return svg(960, 320, f"{login}'s night train: {total} contributions, {active} active days. Weekly building heights use a square-root scale; lit windows are active days.", body)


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
        train_path = args.output_dir / f"night-train-{theme}.svg"
        train_path.write_text(render_night_train(login, total, days, theme))
        print(f"Rendered {train_path}")


if __name__ == "__main__":
    main()
