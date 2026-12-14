"""Build the README's linked port illustrations and decorative heading icons."""
from voyage_art import ART, CREAM, FOAM, FRUIT, GOLD, HAT, SHIP, image, lettering, sprite, svg, text

PORTS = (
    ("vigil", "VIGIL", "WATER 7", GOLD, 603, 108),
    ("lifelens", "LIFELENS", "REVERSE MOUNTAIN", "#ffb277", 685, 86),
    ("scan-notes", "SCAN NOTES", "OHARA", FOAM, 614, 173),
    ("field-notes", "FIELD NOTES", "LITTLE GARDEN", "#ffb1cb", 651, 179),
)


def project(index, name, title, port, accent, x, y):
    body = image(name + ".png", 960, 236)
    body += """
    <defs><linearGradient id="shade">
      <stop stop-color="#020926" stop-opacity=".88"/>
      <stop offset=".41" stop-color="#020926" stop-opacity=".75"/>
      <stop offset=".59" stop-color="#020926" stop-opacity="0"/>
    </linearGradient></defs>
    <rect width="960" height="236" fill="url(#shade)"/>
    <style>
    @keyframes shine {0%,65%,100%{opacity:0}80%{opacity:1}}
    .shine{animation:shine 4s steps(6) infinite}
    @media(prefers-reduced-motion:reduce){.shine{animation:none;opacity:0}}
    </style>"""
    body += (f'<g transform="translate({x} {y})" fill="#fff9c7" class="shine">'
             '<path d="M-16-2h12v-3h2v-12h4v12h2v3h12v4H4v3H2v12h-4V5h-2V2h-12Z"/></g>')
    body += text(40, 70, f"PORT 0{index}  /  {port}", 20, accent, extra='font-weight="bold" letter-spacing="1.4"')
    size = 7 if len(title) < 10 else 6
    body += lettering(title, 41, 103, size, "#522545")
    body += lettering(title, 40, 98, size, CREAM)
    body += (f'<path stroke="{accent}" stroke-width="4" stroke-dasharray="7 7" d="M42 183h132"/>'
             f'<path stroke="{accent}" stroke-width="4" d="M181 176l14 14m0-14-14 14"/>')
    return svg(960, 236, f"{title} · {port}", body)


def main():
    for index, port in enumerate(PORTS, 1):
        (ART / (port[0] + ".svg")).write_text(project(index, *port))
    for name, pattern in (("hat", HAT), ("ship", SHIP), ("fruit", FRUIT)):
        lines = pattern.strip().splitlines()
        (ART / (name + ".svg")).write_text(svg(max(map(len, lines))*3, len(lines)*3, name, sprite(pattern)))


if __name__ == "__main__":
    main()
