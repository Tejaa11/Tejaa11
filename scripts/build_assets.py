"""Build original, dependency-free SVG artwork for the profile."""

from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
PALETTES = {
    "dark": dict(bg="#0b1220", panel="#111e31", line="#24374c", text="#ecf4fc", muted="#9eb3c8", cyan="#66d9ef", green="#b7ed86"),
    "light": dict(bg="#f3f7fa", panel="#ffffff", line="#cad8e3", text="#122c42", muted="#48657c", cyan="#087d91", green="#466e17"),
}


def svg(width, height, title, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="title">'
        f'<title id="title">{escape(title)}</title>'
        '<style>text{font-family:Arial,Helvetica,sans-serif}.mono{font-family:Menlo,Consolas,monospace}'
        '@media(prefers-reduced-motion:reduce){.motion{animation:none!important}}</style>'
        f'{body}</svg>\n'
    )


def text(x, y, value, size, color, extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" {extra}>{escape(value)}</text>'


def hero(theme, mobile=False):
    p = PALETTES[theme]
    width, height = (480, 330) if mobile else (960, 344)
    margin = 28 if mobile else 48
    body = f'<rect x="1" y="1" width="{width-2}" height="{height-2}" rx="18" fill="{p["bg"]}" stroke="{p["line"]}"/>'
    body += f'<path d="M{margin} 57H{width-margin}" stroke="{p["line"]}"/>'
    body += text(margin, 36, "TEJAA11 / DEVELOPER LOG", 13 if mobile else 14, p["muted"], 'class="mono" letter-spacing="1.5"')
    body += f'<circle cx="{width-margin}" cy="31" r="4" fill="{p["green"]}"/>'
    if mobile:
        body += text(margin, 120, "TEJAS", 57, p["text"], 'font-weight="800" letter-spacing="-2"')
        body += text(margin, 180, "DADHICH", 57, p["text"], 'font-weight="800" letter-spacing="-2"')
        body += text(margin, 225, "Building with AI.", 26, p["cyan"], 'font-weight="600"')
        body += text(margin, 255, "Agentic systems. Useful interfaces.", 17, p["muted"])
        body += f'<path d="M{margin} 280H{width-margin}" stroke="{p["line"]}"/>'
        body += text(margin, 307, "CS / AI & ML", 13, p["muted"], 'class="mono"')
        body += text(281, 307, "LEARN → BUILD → SHIP", 12, p["green"], 'class="mono"')
    else:
        body += text(margin, 137, "TEJAS", 72, p["text"], 'font-weight="800" letter-spacing="-2.5"')
        body += text(margin, 212, "DADHICH", 72, p["text"], 'font-weight="800" letter-spacing="-2.5"')
        body += text(margin, 256, "Building with AI.", 27, p["cyan"], 'font-weight="600"')
        body += text(margin, 304, "CS / AI & ML", 14, p["muted"], 'class="mono"')
        body += text(614, 304, "LEARN → BUILD → SHIP", 14, p["green"], 'class="mono"')
        body += f'<rect x="544" y="79" width="368" height="195" rx="12" fill="{p["panel"]}" stroke="{p["line"]}"/>'
        body += text(565, 109, "~/ideas/next", 13, p["muted"], 'class="mono"')
        body += f'<path d="M544 124H912" stroke="{p["line"]}"/>'
        body += text(565, 155, "$ build something useful", 16, p["cyan"], 'class="mono"')
        for x, label in ((582, "idea"), (716, "code"), (855, "ship")):
            body += f'<circle cx="{x}" cy="199" r="8" fill="{p["bg"]}" stroke="{p["cyan"]}" stroke-width="2"/>'
            body += text(x, 236, label, 13, p["muted"], 'class="mono" text-anchor="middle"')
        body += f'<path d="M591 199H706M725 199H845" stroke="{p["line"]}" stroke-width="2"/>'
        body += '<style>@keyframes travel{0%,100%{transform:translateX(0)}50%{transform:translateX(238px)}}.motion{animation:travel 7s ease-in-out infinite}</style>'
        body += f'<circle class="motion" cx="599" cy="199" r="4" fill="{p["green"]}"/>'
    return svg(width, height, "Tejas Dadhich — Building with AI. CS / AI & ML.", body)


PROJECTS = {
    "vigil": ("01", "VIGIL", "MULTI-AGENT SYSTEMS", "#66d9ef", "signal"),
    "lifelens": ("02", "LifeLens", "CONVERSATIONAL AI", "#b7ed86", "chat"),
    "scan-notes": ("03", "Scan Notes", "OCR + RETRIEVAL", "#c5b4f5", "scan"),
    "field-notes": ("04", "Field Notes", "DOCUMENT ASSISTANT", "#f0c992", "document"),
}


def project(data):
    number, name, category, accent, shape = data
    body = '<rect x="1" y="1" width="958" height="138" rx="12" fill="#0e1929" stroke="#24374c"/>'
    body += text(22, 31, f"{number} / {category}", 11, accent, 'class="mono" letter-spacing="1"')
    body += text(22, 84, name, 35, "#ecf4fc", 'font-weight="700" letter-spacing="-1"')
    body += f'<path d="M22 111H254" stroke="#24374c"/>'
    body += '<g transform="translate(500 0)">'
    if shape == "signal":
        body += f'<path d="M298 79H315L324 52L337 99L351 35L365 79H413" fill="none" stroke="{accent}" stroke-width="3" stroke-linejoin="round"/>'
    elif shape == "chat":
        body += f'<path d="M302 40H386V85H348L333 100V85H302Z" fill="none" stroke="{accent}" stroke-width="2"/>'
        body += f'<path d="M318 56H369M318 69H354M365 100H407V60H397" fill="none" stroke="{accent}" stroke-width="2" opacity=".55"/>'
    else:
        body += f'<rect x="321" y="32" width="62" height="76" rx="5" fill="none" stroke="{accent}" stroke-width="2"/>'
        body += f'<path d="M334 51H370M334 63H370M334 75H359M334 87H365" stroke="{accent}" stroke-width="2" opacity=".65"/>'
        if shape == "scan":
            body += f'<path d="M310 41V25H327M377 25H394V41M310 100V116H327M377 116H394V100M306 71H398" fill="none" stroke="{accent}" stroke-width="2"/>'
        else:
            body += f'<circle cx="391" cy="94" r="16" fill="#0e1929" stroke="{accent}" stroke-width="2"/><path d="M384 94L389 99L399 88" fill="none" stroke="{accent}" stroke-width="2"/>'
    body += '</g>'
    return svg(960, 140, f"{name} / {category}", body)


BADGES = {
    "python": ("PY", "Python", "#8ac9fa"),
    "cpp": ("++", "C++", "#8ac9fa"),
    "javascript": ("JS", "JavaScript", "#f0d878"),
    "typescript": ("TS", "TypeScript", "#8ac9fa"),
    "react": ("⚛", "React", "#66d9ef"),
    "tailwind": ("~", "Tailwind CSS", "#66d9ef"),
    "fastapi": (">", "FastAPI", "#83d9bf"),
    "node": ("N", "Node.js", "#b7ed86"),
    "express": ("ex", "Express", "#d2dbe7"),
    "firebase": ("F", "Firebase", "#f0c992"),
    "sqlite": ("db", "SQLite", "#8ac9fa"),
    "ollama": ("O", "Ollama", "#d2dbe7"),
    "git": ("/", "Git", "#f0a691"),
    "vercel": ("▲", "Vercel", "#d2dbe7"),
    "linkedin": ("in", "LinkedIn", "#8ac9fa"),
    "email": ("@", "Email", "#b7ed86"),
    "repos": ("</>", "Repositories", "#66d9ef"),
}


def badge(data):
    symbol, label, accent = data
    width = max(98, 56 + len(label) * 8)
    body = f'<rect x=".5" y=".5" width="{width-1}" height="33" rx="7" fill="#111e31" stroke="#30455c"/>'
    body += f'<path d="M40 8V26" stroke="#30455c"/>'
    body += text(20, 22, symbol, 13, accent, 'class="mono" font-weight="700" text-anchor="middle"')
    body += text(50, 22, label, 13, "#ecf4fc", 'font-weight="600"')
    return svg(width, 34, label, body)


def main():
    ASSETS.mkdir(exist_ok=True)
    for theme in PALETTES:
        for mobile in (False, True):
            name = f'hero-{"mobile-" if mobile else ""}{theme}.svg'
            (ASSETS / name).write_text(hero(theme, mobile))
    for name, data in PROJECTS.items():
        (ASSETS / f"project-{name}.svg").write_text(project(data))
    badges = ASSETS / "badges"
    badges.mkdir(exist_ok=True)
    for name, data in BADGES.items():
        (badges / f"{name}.svg").write_text(badge(data))
    print("Built profile headers, four project illustrations, and local technology/contact badges")


if __name__ == "__main__":
    main()
