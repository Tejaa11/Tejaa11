"""Compose the workshop artwork, motion layers, and a real CLI example.

The generated room PNG is preserved unchanged. SVG supplies visible rain,
steam, screen activity, and a passing train; reduced-motion readers get the PNG.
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
    for i in range(180):
        x, y = rng.randrange(64, 790, 4), rng.randrange(-180, 520, 4)
        duration = rng.uniform(.7, 1.3)
        delay = -rng.uniform(0, 2)
        layers.append(
            f'<path class="rain" d="M{x} {y}l-7 {rng.choice((24, 36, 48))}" '
            f'style="animation-duration:{duration:.2f}s;animation-delay:{delay:.2f}s"/>'
        )
    steam = []
    for x, y in ((1740, 438), (260, 551)):
        for i in range(3):
            steam.append(
                f'<path class="steam" d="M{x+i*6} {y}q-15-16 0-32t0-34" '
                f'style="animation-delay:{-i*1.4}s"/>'
            )
    typing = []
    for i, width in enumerate((78, 112, 54)):
        typing.append(
            f'<path class="typing" d="M1040 {378+i*10}h{width}" '
            f'style="animation-delay:{-i*1.3}s"/>'
        )
    windows = ''.join(
        f'<rect x="{x}" y="-4" width="5" height="6" fill="#ffcb81"/>'
        for x in range(-74, -10, 9)
    )
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="1984" height="800" '
        'viewBox="0 0 1984 800" role="img" aria-labelledby="title desc">'
        '<title id="title">Choppa’s workshop</title>'
        '<desc id="desc">An anime-inspired pixel-art coding room. Rain falls '
        'outside, a train passes the window, steam rises from coffee, code appears '
        'on the monitor, and a small Chopper sits by the keyboard.</desc>'
        '<style>@keyframes rain{to{transform:translate(-24px,180px)}}'
        '@keyframes steam{0%{opacity:0;transform:translate(0,8px)}25%{opacity:.65}'
        '100%{opacity:0;transform:translate(12px,-52px)}}'
        '@keyframes glow{0%,100%{opacity:.04}50%{opacity:.2}}'
        '@keyframes scan{from{transform:translateY(-12px)}to{transform:translateY(115px)}}'
        '@keyframes type{0%,12%{stroke-dashoffset:120}65%,90%{stroke-dashoffset:0}'
        '100%{stroke-dashoffset:120}}'
        '@keyframes blink{0%,49%{opacity:.9}50%,100%{opacity:0}}'
        '.rain{stroke:#c2dff2;stroke-width:3;opacity:.5;animation:rain 1s linear infinite}'
        '.steam{fill:none;stroke:#f8e7ce;stroke-width:6;stroke-linecap:round;'
        'animation:steam 4.2s ease-out infinite}'
        '.glow{fill:#bbf49a;animation:glow 3.2s ease-in-out infinite}'
        '.scan{fill:#d6ffb2;opacity:.13;animation:scan 3.2s linear infinite}'
        '.typing{fill:none;stroke:#d1f9a8;stroke-width:3;stroke-dasharray:120;'
        'animation:type 5.2s steps(18) infinite}'
        '.cursor{animation:blink 1.2s steps(1) infinite}'
        '@media(prefers-reduced-motion:reduce){.motion{display:none!important;animation:none!important}}'
        '</style><defs><clipPath id="window"><path d="M80 55L140 63V514L58 524Z '
        'M161 85L431 100V509L166 520Z M459 95L757 119V503L459 513Z '
        'M460 9L754 47V93L460 68Z"/></clipPath>'
        '<clipPath id="crt"><path d="M1024 313L1170 314L1174 370L1149 412L1025 412Z"/></clipPath>'
        '<clipPath id="monitor"><path d="M1420 310L1638 289L1636 430L1415 431Z"/></clipPath></defs>'
        f'<image width="1984" height="800" href="data:image/png;base64,{source}"/>'
        '<g clip-path="url(#window)"><g class="motion">' + ''.join(layers) + '</g>'
        '<g class="motion"><animateMotion dur="9s" begin="-3s" repeatCount="indefinite" '
        'rotate="auto" path="M790 362C688 391 560 436 496 466S436 511 401 547"/>'
        '<path d="M-82-8H-8L0-3V7H-82Z" fill="#293d50" stroke="#91a4af" stroke-width="2"/>'
        + windows + '<rect x="-4" y="-3" width="4" height="6" fill="#fff1b3"/>'
        '</g></g><g class="motion">' + ''.join(steam) + '</g>'
        '<g class="motion" clip-path="url(#crt)"><rect class="glow" x="1020" y="307" '
        'width="160" height="110"/>' + ''.join(typing) +
        '<rect class="cursor" x="1125" y="396" width="10" height="5" fill="#d1f9a8"/></g>'
        '<g class="motion" clip-path="url(#monitor)"><rect class="glow" x="1410" y="287" '
        'width="234" height="150"/><rect class="scan" x="1410" y="299" width="234" height="7"/></g>'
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
