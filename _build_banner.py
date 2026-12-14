"""Gera o banner.svg (pixel art) do GuardAI + um PNG de conferencia dos sprites."""
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(r"c:\Users\Delmo\Downloads\ESTUDOS DEV\GuardAI")
BANNER = ROOT / "images" / "banner.svg"
PREVIEW = ROOT / "_preview.png"

PAL = {
    "H": "#2b2f3a", "S": "#f2c79b", "E": "#141821", "J": "#3b82f6",
    "P": "#232833", "B": "#0f1319", "L": "#a5f3fc", "K": "#64748b",
    "R": "#ef4444", "D": "#5b1414", "W": "#f8fafc", "C": "#56d4dd",
    "M": "#3a4657", "G": "#39d353",
}

DEV = [
    "....HHHH....",
    "...HHHHHH...",
    "...HSSSSH...",
    "...HSESEH...",
    "...HSSSSH...",
    "....SSSS....",
    "..JJJJJJJJ..",
    ".JJJJJJJJJJ.",
    ".JJLLLLLLJJ.",
    ".JJLLLLLLJJ.",
    ".KKKKKKKKKK.",
    "..JJJJJJJJ..",
    "...PP..PP...",
    "...PP..PP...",
    "...PP..PP...",
    "...BB..BB...",
]

BUG = [
    "..D........D..",
    "..D........D..",
    "...D......D...",
    "...RRRRRRRR...",
    "..RRRRRRRRRR..",
    "..RWWRRRRWWR..",
    "..RWWRRRRWWR..",
    "..RRRRRRRRRR..",
    "...RRRRRRRR...",
    "..D.RRRRRR.D..",
    "..D........D..",
]

ROBOT = [
    "...MMMMMMMM...",
    "..MMMMMMMMMM..",
    "..MCCCCCCCCM..",
    "..MCCCCCCCCM..",
    "..MMMMMMMMMM..",
    "...MMMMMMMM...",
    "..MMMMMMMMMM..",
    ".MMMMMMMMMMMM.",
    ".MMMCCCCCCMMM.",
    ".MMMCCCCCCMMM.",
    ".MMMMMMMMMMMM.",
    ".MM.MMMMMM.MM.",
    "..MM......MM..",
    "..MM......MM..",
    "..MM......MM..",
    ".MMM......MMM.",
]

SHIELD = [
    ".CCCCCCCC.",
    "CCCCCCCCCC",
    "CCCCCCCCCC",
    "CCCWCCWCCC",
    "CCCWCCWCCC",
    "CCCCWWCCCC",
    "CCCCCCCCCC",
    "CCCCCCCCCC",
    ".CCCCCCCC.",
    "..CCCCCC..",
    "...CCCC...",
    "....CC....",
]


def rects(rows, ox, oy, px, pal):
    out = []
    for y, row in enumerate(rows):
        x = 0
        while x < len(row):
            ch = row[x]
            if ch == ".":
                x += 1
                continue
            x2 = x
            while x2 < len(row) and row[x2] == ch:
                x2 += 1
            out.append(
                f'<rect x="{ox + x*px}" y="{oy + y*px}" '
                f'width="{(x2-x)*px}" height="{px}" fill="{pal[ch]}"/>'
            )
            x = x2
    return out


def preview():
    px = 14
    pad = 20
    sprites = [DEV, BUG, ROBOT, SHIELD]
    w = pad
    for s in sprites:
        w += len(s[0]) * px + pad
    h = max(len(s) for s in sprites) * px + 2 * pad
    img = Image.new("RGB", (w, h), (8, 13, 22))
    d = ImageDraw.Draw(img)
    ox = pad
    for s in sprites:
        for y, row in enumerate(s):
            for x, ch in enumerate(row):
                if ch in PAL:
                    d.rectangle(
                        [ox + x * px, pad + y * px, ox + x * px + px - 1, pad + y * px + px - 1],
                        fill=PAL[ch],
                    )
        ox += len(s[0]) * px + pad
    img.save(PREVIEW)
    print("preview ->", PREVIEW)


if __name__ == "__main__":
    preview()
