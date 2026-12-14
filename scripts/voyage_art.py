"""Shared pixel lettering, sprites and self-contained SVG for the profile."""
import base64
from html import escape
from pathlib import Path

ART = Path(__file__).resolve().parents[1] / "assets" / "voyage"
INK = "#080f29"
GOLD = "#ffcd72"
CREAM = "#fff2cf"
FOAM = "#78ecde"

# Each column of the 5 by 7 lettering is a bitmask, least significant bit on top.
GLYPHS = {
    "A": "7e1111117e", "B": "7f49494936", "C": "3e41414122", "D": "7f4141221c",
    "E": "7f49494941", "F": "7f09090901", "G": "3e41415172", "H": "7f0808087f",
    "I": "41417f4141", "J": "2040413f01", "K": "7f08142241", "L": "7f40404040",
    "M": "7f020c027f", "N": "7f0408107f", "O": "3e4141413e", "P": "7f09090906",
    "Q": "3e4151215e", "R": "7f09192946", "S": "2649494932", "T": "01017f0101",
    "U": "3f4040403f", "V": "1f2040201f", "W": "7f2018207f", "X": "6314081463",
    "Y": "0304780403", "Z": "6151494543", " ": "0000000000",
}


def lettering(label, x, y, size, color=GOLD):
    cells = []
    for index, letter in enumerate(label):
        for col, mask in enumerate(bytes.fromhex(GLYPHS[letter])):
            for row in range(7):
                if mask & (1 << row):
                    cells.append(f"M{6*index+col} {row}h1v1h-1z")
    return (f'<path transform="translate({x} {y}) scale({size})" fill="{color}" '
            f'shape-rendering="crispEdges" d="{"".join(cells)}"/>')


def text(x, y, label, size=18, color=CREAM, anchor="start", extra=""):
    return (f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" '
            f'fill="{color}" {extra}>{escape(str(label))}</text>')


def image(name, width, height):
    source = base64.b64encode((ART / name).read_bytes()).decode("ascii")
    return (f'<image width="{width}" height="{height}" preserveAspectRatio="none" '
            f'style="image-rendering:pixelated" href="data:image/png;base64,{source}"/>')


def svg(width, height, title, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="title" '
            f'font-family="Menlo,Consolas,monospace"><title id="title">{escape(title)}</title>'
            f'{body}</svg>\n')


# Palette shared by the ship, straw hat and spiral fruit.
PALETTE = dict(k=INK, w=CREAM, y=GOLD, o="#d67832", r="#ed394a", b="#923842",
               a="#52264b", c=FOAM, s="#407acc", p="#a255de", l="#efa2ff", v="#632497",
               g="#86cd49", h="#3e874a", t="#f8b86b")
HAT = """
.......kkkkkk.......
.....kkwwyyyykk.....
....kwyyyyyyyook....
...kwyyyyyyyyoook...
...kyyyyyyyyooook...
...krrrrrrrrrbbbk...
...krrrrrrrbbbbbk...
.kkwyyyyyyyyyyyyokk.
kwyyyyyyyyyyyyyooook
koooooyyyyyyoooooook
.kkbboooooooooobbkk.
...kkkkkkkkkkkkkk...
"""
FRUIT = """
.........ggg...ggg..
........gg.hgggg.hg.
..........h.gg..gg..
...........hg.......
....kkk..kkhgkkk....
..kklplkkllpppvvkk..
.klplppplpvvvppppvk.
klpvpvplpvlplvpllvvk
klpvvvplpvlvvplpvppk
kppppppplpppplpvvvpk
kvvplllppvvvppppppvk
kvplpvpvplllppvvppvk
.kvlpvvplpvpvpvvvkk.
..kvppppplvvppvvk...
...kkvvvppppvvkk....
.....kkkkkkkkk......
"""
SHIP = """
..............kk..............
........kkk.kkryk.............
.......krrrkrbrk..............
........kbbbkkok..............
..........kk.kok.....k........
........kkkkkkkkkkk.kyk.......
...k.....kwwwyyyyk..kok.......
..kyk...kwwwwwwwytk.kokk......
..kok..kwwwwwwwwwytkkowk......
.kkkkkkkwwwoyyyowytkkowwk.....
..kwwkkwwworrbrrowykkowwtk....
.kwwwkkwwoyyyyyyywykkowwwtk...
.kwwtkkwwwwwwwwwwytkkowwwwtk..
kwwwytkkwwwwwwwyyyk.kowwwytk..
kwwytk.kkkkyyykkkk..kokkkkkk..
.kkok........kok....kok....kkk
.kkokkkkk....kok....kok..kkyyk
.kyooyoykkkkkkkkkkkkkkkkkkyok.
.kkrrrrroyyyyyyyyyyyyyyyyrbk..
..kbbooorrrrrrrrrrrrrrrrbbk...
...kboykyoykyoykyoykyoobbk....
....kbbbooooooooooooobbbk.....
..cwckkaaaaaaaaaaaaaaakkcwc...
ccwwcccckkkkkkkkkkkkccwwwcccc.
...cccwwwccccccccccwwwccc.....
"""


def sprite(pattern, x=0, y=0, size=3):
    paths = {}
    for row, line in enumerate(pattern.strip().splitlines()):
        for col, code in enumerate(line):
            if code != ".":
                paths.setdefault(code, []).append(f"M{col} {row}h1v1h-1z")
    art = "".join(f'<path fill="{PALETTE[key]}" d="{"".join(cells)}"/>' for key, cells in paths.items())
    return f'<g transform="translate({x} {y}) scale({size})" shape-rendering="crispEdges">{art}</g>'
