"""Publish a time-matched workshop pair and illustrated public GitHub digest."""
import argparse
import json
import shutil
import unicodedata
from datetime import datetime
from pathlib import Path
from xml.etree import ElementTree
from zoneinfo import ZoneInfo

from voyage_art import ART, SHIP, lettering, sprite, svg, text

IST = ZoneInfo("Asia/Kolkata")
INK = "#352029"
RED = "#962d22"
BOLD = 'font-weight="bold"'


def workshop(now):
    hour = now.astimezone(IST).hour
    if 6 <= hour < 17:
        return "day"
    if 17 <= hour < 20:
        return "sunset"
    return "pixel"  # Original rainy night loop.


def local_date(timestamp):
    return datetime.fromisoformat(timestamp.replace("Z", "+00:00")).astimezone(IST)


def clean(value, limit):
    # Normalize whitespace and strip control characters before SVG escaping.
    words = " ".join(value.split())
    words = "".join(c for c in words if not unicodedata.category(c).startswith("C"))
    return words if len(words) <= limit else words[:limit - 1].rstrip() + "…"


def stories(payload, login):
    if payload.get("errors"):
        raise ValueError("GitHub returned errors")
    data = payload["data"]
    owner = login.casefold()
    if data["user"]["login"].casefold() != owner:
        raise ValueError("Unexpected profile owner")

    def eligible(repo):
        return repo["isPrivate"] is False and repo["isArchived"] is False and repo["isFork"] is False

    projects = []
    for repo in data["user"]["repositories"]["nodes"]:
        if eligible(repo) and repo["name"].casefold() != owner and repo["pushedAt"]:
            projects.append((local_date(repo["pushedAt"]), repo["name"]))
    patches = []
    for pr in data["search"]["nodes"]:
        if not pr or not pr["mergedAt"] or not eligible(pr["repository"]):
            continue
        repo = pr["repository"]["nameWithOwner"]
        if (pr["author"] or {}).get("login", "").casefold() != owner or repo.split("/")[0].casefold() == owner:
            continue
        patches.append((local_date(pr["mergedAt"]), repo, pr["number"], pr["title"]))
    return sorted(patches, reverse=True)[:2], sorted(projects, reverse=True)[:2]


def newspaper(now, patches, projects):
    date = now.astimezone(IST).strftime("%d %b %Y").upper()
    body = f"""
    <rect width="960" height="396" fill="#f8dfac"/>
    <path fill="#edc98f" d="M0 0H960V8H0ZM0 388H960V396H0Z"/>
    <path fill="none" stroke="{INK}" stroke-width="2" d="M17 16H943V380H17ZM28 97H932M28 103H932M28 296H932"/>
    <path stroke="#b88a57" stroke-dasharray="5 6" stroke-width="2" d="M33 216H927"/>
    """
    body += sprite(SHIP, 37, 28, 2.4)
    body += lettering("GRAND LINE GAZETTE", 134, 41, 5, INK)
    body += text(914, 49, date, 20, RED, "end", BOLD)
    body += text(914, 75, "INDIA EDITION", 16, INK, "end")
    body += text(41, 133, "MERGED UPSTREAM", 19, RED, extra=BOLD)
    summary = ["Grand Line Gazette", date]
    if not patches:
        body += text(42, 185, "No recent public merges.", 22, INK)
    for i, (when, repo, number, title) in enumerate(patches):
        y = 162 + i * 76
        label = f"{clean(repo, 48)}  #{number}"
        body += text(42, y, label, 19, RED, extra=BOLD)
        body += text(918, y, when.strftime("%d %b %Y"), 18, INK, "end")
        body += text(42, y + 34, clean(title, 58), 24, INK, extra=BOLD)
        summary.append(f"{label}. {clean(title, 120)}")
    body += text(41, 328, "RECENT PUSHES", 19, RED, extra=BOLD)
    if not projects:
        body += text(42, 360, "No recent public projects.", 21, INK)
    for i, (when, name) in enumerate(projects):
        x = 42 + i * 459
        body += text(x, 360, clean(name, 23), 22, INK, extra=BOLD)
        body += text(x+413, 360, when.strftime("%d %b"), 18, RED, "end")
        summary.append(f"{name} on {when.date()}")
    return svg(960, 396, ". ".join(summary), body)


def build(payload, login, now, folder):
    paper = newspaper(now, *stories(payload, login))
    ElementTree.fromstring(paper)
    folder.mkdir(exist_ok=True, parents=True)
    (folder / "gazette.svg").write_text(paper)
    scene = workshop(now)
    for suffix in (".gif", "-still.png"):
        source = ART.parent / "workshop" / f"room-{scene}{suffix}"
        shutil.copyfile(source, folder / f"harbor{suffix}")
    print(f"Built {scene} edition for {now.astimezone(IST)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("login")
    parser.add_argument("--output", type=Path, default=Path("edition"))
    args = parser.parse_args()
    build(json.loads(args.input.read_text()), args.login, datetime.now(IST), args.output)
