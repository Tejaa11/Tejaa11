"""Validate the complete asset set before any images are published."""

from pathlib import Path
from xml.etree import ElementTree

GENERATED = (
    "grand-line.svg",
    "crew-log.svg",
    "languages.svg",
    "github-contribution-grid-snake.svg",
    "github-contribution-grid-snake-dark.svg",
    "github-stats.svg",
    "github-stats-light.svg",
    "top-languages-dark.svg",
    "top-languages-light.svg",
    "contributions-3d-dark.svg",
    "contributions-3d-light.svg",
    "night-train-dark.svg",
    "night-train-light.svg",
)


def validate(path):
    root = ElementTree.parse(path).getroot()
    if root.tag != "{http://www.w3.org/2000/svg}svg":
        raise ValueError(f"{path} is not an SVG image")
    if "Something went wrong" in " ".join(root.itertext()):
        raise ValueError(f"{path} contains a stats renderer error")
    print(f"Validated {path} ({path.stat().st_size} bytes)")


def main():
    for name in GENERATED:
        validate(Path("dist") / name)
    for path in Path("assets").rglob("*.svg"):
        validate(path)


if __name__ == "__main__":
    main()
