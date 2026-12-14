"""Render the public contribution calendar and the pinned stats action's output."""
import argparse
import re
from pathlib import Path
from xml.etree import ElementTree

from build_calendar import load_calendar
from voyage_art import CREAM, FOAM, FRUIT, GOLD, HAT, INK, SHIP, image, lettering, sprite, svg, text

STATS = {
    "stars": "Stars earned", "commits": "Commits · last year", "prs": "Pull requests",
    "issues": "Issues", "contribs": "Repos contributed to",
}
LEVELS = ["#1c3158", "#156792", "#1ea9b3", "#74e4cc", "#ffce6d"]


def read_stats(path):
    nodes = ElementTree.parse(path).findall(".//{*}text[@data-testid]")
    values = {}
    for node in nodes:
        key = node.get("data-testid")
        if key not in STATS:
            continue
        value = "".join(node.itertext()).strip()
        if key in values or not re.fullmatch(r"[0-9]+(?:,[0-9]{3})*(?:\.[0-9]+)?[kKmM]?", value):
            raise ValueError(f"Invalid stat for {key}")
        values[key] = value
    if values.keys() != STATS.keys():
        raise ValueError("Missing fields from GitHub stats")
    return [(label, values[key]) for key, label in STATS.items()]


def read_languages(path):
    nodes = ElementTree.parse(path).findall(".//{*}text[@data-testid='lang-name']")
    items = []
    for node in nodes:
        label, value = "".join(node.itertext()).rsplit(None, 1)
        label = label.strip()
        if not label or not re.fullmatch(r"\d+(?:\.\d+)?%", value) or float(value[:-1]) > 100:
            raise ValueError("Invalid language data")
        items.append((label, value))
    if not 1 <= len(items) <= 6 or len(set(k for k, _ in items)) != len(items):
        raise ValueError("Expected one to six unique language entries")
    return items


def card(heading, icon, rows, color):
    body = (f'<rect width="460" height="304" fill="{INK}"/>'
            '<path d="M8 20h8v-8h428v8h8v264h-8v8H16v-8H8Z" fill="#101e42" stroke="#425780" stroke-width="3"/>'
            '<path d="M24 82H436" stroke="#425780" stroke-width="2"/>')
    body += sprite(icon, 25, 23 if icon == FRUIT else 29, 3)
    body += lettering(heading, 102, 36, 3, color)
    gap = 192 // len(rows)
    for i, (name, value) in enumerate(rows):
        y = 89 + gap * i + gap // 2 + 7
        body += f'<rect x="30" y="{y-10}" width="7" height="7" fill="{color}"/>'
        # Keep even unusually long names clear of the right-aligned value.
        fit = 'textLength="255" lengthAdjust="spacingAndGlyphs"' if len(name) > 21 else ""
        body += text(50, y, name, 19, extra=fit)
        body += text(428, y, value, 20, color, "end", 'font-weight="bold"')
    title = heading + ". " + ", ".join(f"{k}: {v}" for k, v in rows)
    return svg(460, 304, title, body)


def ocean():
    return (image("horizon.png", 960, 320) + """
    <style>
    @keyframes sail {from{transform:translateX(-132px)}to{transform:translateX(978px)}}
    @keyframes bob {50%{transform:translateY(-6px)}}
    @keyframes twinkle {50%{opacity:.15}}
    .sail {animation:sail 32s steps(555) -16s infinite}
    .bob {animation:bob 2.4s steps(3) infinite}
    .stars {animation:twinkle 3s steps(6) infinite}
    @media(prefers-reduced-motion:reduce){.sail,.bob,.stars{animation:none!important}}
    </style>
    <g fill="#ffecaa" class="stars">
      <path d="M240 6h3v8h8v3h-8v8h-3v-8h-8v-3h8zM665 20h3v7h7v3h-7v7h-3v-7h-7v-3h7z"/>
      <path d="M887 72h30V69h2V57h5v12h2v3h26v4h-26v4h-2v10h-5V80h-2v-4h-30Z"/>
    </g>
    <g transform="translate(0 165)"><g class="sail" transform="translate(420 0)"><g class="bob">""" +
            sprite(SHIP, size=4) + """</g></g></g>
    <defs><linearGradient id="depth" x2="0%" y2="100%">
    <stop stop-color="#080f29" stop-opacity="0"/><stop offset="1" stop-color="#080f29"/>
    </linearGradient></defs>
    <rect y="260" width="960" height="60" fill="url(#depth)"/>""")


def render_chart(login, total, days):
    active = sum(count > 0 for _, _, count, _ in days)
    title = f"{login} on the Grand Line. {total:,} contributions across {active} active days."
    body = f'<rect width="960" height="562" fill="{INK}"/>' + ocean()
    body += lettering("GRAND LINE", 48, 307, 4)
    body += text(912, 329, f"{total:,} contributions  /  {active} active days", 21, FOAM, "end")
    # Fixed thresholds keep colors comparable over time. Partial weeks stay partial.
    start = (960 - (days[-1][0] + 1) * 16) // 2
    for col, row, count, day in days:
        level = sum(count >= n for n in (1, 3, 6, 10))
        body += (f'<rect x="{start+16*col}" y="{364+row*18}" width="13" height="15" '
                 f'fill="{LEVELS[level]}"><title>{day}: {count} contributions</title></rect>')
    body += text(48, 530, f"{days[0][3]}  –  {days[-1][3]}", 18, CREAM)
    for index, value in enumerate(("0", "1–2", "3–5", "6–9", "10+")):
        x = 525 + index * 82
        body += f'<rect x="{x}" y="516" width="14" height="14" fill="{LEVELS[index]}"/>'
        body += text(x+21, 530, value, 17)
    return svg(960, 562, title, body)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("calendar_json", type=Path)
    parser.add_argument("--output-dir", type=Path, default=Path("dist"))
    args = parser.parse_args()
    folder = args.output_dir
    stats = read_stats(folder / "github-stats.svg")
    languages = read_languages(folder / "top-languages-dark.svg")
    calendar = load_calendar(args.calendar_json)
    (folder / "grand-line.svg").write_text(render_chart(*calendar))
    (folder / "crew-log.svg").write_text(card("CREW LOG", HAT, stats, GOLD))
    (folder / "languages.svg").write_text(card("LANGUAGES", FRUIT, languages, FOAM))


if __name__ == "__main__":
    main()
