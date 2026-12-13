"""Compose the workshop artwork, motion layers, and a real CLI example.

The generated room PNG is preserved unchanged. SVG supplies rain, steam, and
a cursor as separate drawing layers; reduced-motion readers get the PNG.
"""

import base64
from html import escape
from pathlib import Path
import random
import textwrap

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "workshop"


def room():
    source = base64.b64encode((OUT / "room.png").read_bytes()).decode("ascii")
    layers = []
    rng = random.Random(11)
    for i in range(65):
        x, y = rng.randrange(75, 745, 4), rng.randrange(20, 480, 4)
        duration = rng.uniform(.8, 1.7)
        delay = -rng.uniform(0, 2)
        layers.append(
            f'<path class="rain" d="M{x} {y}v{rng.choice((8, 12, 16))}" '
            f'style="animation-duration:{duration:.2f}s;animation-delay:{delay:.2f}s"/>'
        )
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="1984" height="800" '
        'viewBox="0 0 1984 800" role="img" aria-labelledby="title desc">'
        '<title id="title">Choppa’s workshop</title>'
        '<desc id="desc">An anime-inspired pixel-art coding room. Rain falls '
        'outside, a train crosses the city, and a small Chopper sits by the keyboard.</desc>'
        '<style>@keyframes rain{to{transform:translate(-4px,44px)}}'
        '@keyframes steam{0%{opacity:0;transform:translateY(6px)}35%{opacity:.35}'
        '100%{opacity:0;transform:translateY(-18px)}}'
        '@keyframes blink{0%,49%{opacity:.7}50%,100%{opacity:0}}'
        '.rain{stroke:#b1cce2;stroke-width:2;opacity:.18;animation:rain 1s linear infinite}'
        '.steam{fill:none;stroke:#f2e0c6;stroke-width:2;animation:steam 4s ease-out infinite}'
        '.cursor{animation:blink 1.6s steps(1) infinite}'
        '@media(prefers-reduced-motion:reduce){.rain,.steam,.cursor{animation:none;display:none}}'
        '</style><defs><clipPath id="window"><path d="M68 0H782V506L68 541Z"/></clipPath></defs>'
        f'<image width="1984" height="800" href="data:image/png;base64,{source}"/>'
        '<g clip-path="url(#window)">' + ''.join(layers) + '</g>'
        '<path class="steam" d="M1734 441q-6-8 0-15t0-16"/>'
        '<rect class="cursor" x="1079" y="386" width="10" height="3" fill="#b9dc79"/>'
        '</svg>\n'
    )


def cli_demo():
    output = (OUT / "field-notes-output.txt").read_text().splitlines()
    lines = [
        ("$ python assistant.py -q \\", "#f1bc78"),
        ('  "How many little egrets were observed at Heron Bend?"', "#e1dccf"),
        ("", "#e1dccf"),
    ]
    for line in output:
        color = "#a5d5b4" if line.startswith("[1]") else "#e1dccf"
        lines.extend((part, color) for part in textwrap.wrap(line, width=82) or [""])
    height = 61 + len(lines) * 27
    body = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="{height}" '
        f'viewBox="0 0 960 {height}" role="img" aria-labelledby="title desc">',
        '<title id="title">Field Notes: actual sample output</title>',
        '<desc id="desc">' + escape('\n'.join(line for line, _ in lines)) + '</desc>',
        f'<rect width="960" height="{height}" fill="#121820"/>',
        '<text x="24" y="26" font-family="monospace" font-size="12" fill="#929a9e">'
        'FIELD NOTES / SAMPLE WORKBOOK / KEYWORD RETRIEVAL</text>',
    ]
    for i, (line, color) in enumerate(lines):
        body.append(f'<text x="24" y="{64+i*27}" font-family="monospace" '
                    f'font-size="17" fill="{color}" xml:space="preserve">{escape(line)}</text>')
    body.append('</svg>\n')
    return ''.join(body)


def main():
    (OUT / "room-animated.svg").write_text(room())
    (OUT / "field-notes-demo.svg").write_text(cli_demo())
    print("Built the animated workshop and the captured Field Notes example")


if __name__ == "__main__":
    main()
