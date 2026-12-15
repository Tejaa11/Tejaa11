"""Build the README's linked port illustrations and decorative heading icons."""
from port_motion import compass, marsh, railway, scan
from voyage_art import ART, CREAM, FOAM, FRUIT, GOLD, HAT, SHIP, lettering, sprite, svg, text

PORTS = (
    ("vigil", "VIGIL", "WATER 7", GOLD, railway),
    ("lifelens", "LIFELENS", "REVERSE MOUNTAIN", "#ffb277", compass),
    ("scan-notes", "SCAN NOTES", "OHARA", FOAM, scan),
    ("field-notes", "FIELD NOTES", "LITTLE GARDEN", "#ffb1cb", marsh),
)


def project(index, name, title, port, accent, scene):
    body = scene()
    body += """
    <defs><linearGradient id="shade">
      <stop stop-color="#020926" stop-opacity=".96"/>
      <stop offset=".29" stop-color="#020926" stop-opacity=".93"/>
      <stop offset=".41" stop-color="#020926" stop-opacity=".75"/>
      <stop offset=".59" stop-color="#020926" stop-opacity="0"/>
    </linearGradient></defs>
    <rect width="960" height="236" fill="url(#shade)"/>
    <style>
    @media(prefers-reduced-motion:reduce){*{animation:none!important}}
    </style>"""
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
