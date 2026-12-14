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


def build():
    px, ground = 9, 330
    scenes = [(DEV, 225), (BUG, 500), (ROBOT, 770)]
    body = []
    for rows, cx in scenes:
        w = len(rows[0]) * px
        body += rects(rows, cx - w // 2, ground - len(rows) * px, px, PAL)
    body += rects(SHIELD, 843, ground - len(SHIELD) * px, px, PAL)

    mid = '''
  <rect x="0" y="0" width="1000" height="5" fill="url(#accent)" opacity="0.85"/>
  <rect x="0" y="425" width="1000" height="5" fill="url(#accent)" opacity="0.85"/>
  <rect class="scan" x="0" y="0" width="1000" height="2.5"/>

  <text class="kicker" x="500" y="44" text-anchor="middle">// AGENTE DE IA · APPSEC · ANÁLISE DE VULNERABILIDADES</text>
  <text class="title gA" x="500" y="112" text-anchor="middle">GuardAI</text>
  <text class="title gB" x="500" y="112" text-anchor="middle">GuardAI</text>
  <text class="title" x="500" y="112" text-anchor="middle" fill="url(#titleGrad)">GuardAI</text>
  <text class="sub" x="500" y="146" text-anchor="middle">Encontra, entende e corrige falhas de segurança no seu código</text>

  <g class="pulse" stroke="#56d4dd" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round">
    <line x1="330" y1="300" x2="364" y2="300"/><polyline points="356,291 370,300 356,309"/>
    <line x1="600" y1="300" x2="634" y2="300"/><polyline points="626,291 640,300 626,309"/>
  </g>
'''
    tail = [
        '  <text class="lbl" x="225" y="362" text-anchor="middle" fill="#93b6bd">codigo novo</text>',
        '  <text class="lbl" x="500" y="362" text-anchor="middle" fill="#ff5f9e">surge a falha</text>',
        '  <text class="lbl" x="785" y="362" text-anchor="middle" fill="#56d4dd">GuardAI cuida</text>',
        '  <rect x="150" y="372" width="700" height="42" rx="10" fill="#080d14" fill-opacity="0.94" stroke="#1d3440" stroke-width="2"/>',
        '  <text class="mono prompt" x="172" y="399">user@guard:~$ <tspan class="cmd">revisa a segurança de login.py</tspan></text>',
        '  <rect class="cursor" x="608" y="386" width="9" height="16"/>',
        "</svg>",
    ]
    conteudo = HEADER + "\n" + rain_group() + mid + "\n".join(body + tail) + "\n"
    BANNER.write_text(conteudo, encoding="utf-8")
    print("banner ->", BANNER)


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


HEADER = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 430" width="1000" height="430" role="img" aria-label="GuardAI - agente de IA para AppSec e analise de vulnerabilidades">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#050911"/>
      <stop offset="55%" stop-color="#08131f"/>
      <stop offset="100%" stop-color="#04070d"/>
    </linearGradient>
    <radialGradient id="glow" cx="50%" cy="38%" r="62%">
      <stop offset="0%" stop-color="#0f3a4d" stop-opacity="0.55"/>
      <stop offset="100%" stop-color="#08131f" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="titleGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#eefcff"/>
      <stop offset="60%" stop-color="#b6e6ea"/>
      <stop offset="100%" stop-color="#7fb7bd"/>
    </linearGradient>
    <linearGradient id="accent" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#56d4dd"/>
      <stop offset="100%" stop-color="#39d353"/>
    </linearGradient>
    <pattern id="grid" width="44" height="44" patternUnits="userSpaceOnUse">
      <path d="M44 0H0V44" fill="none" stroke="#122a34" stroke-width="1"/>
    </pattern>
    <style>
      .rain { font-family: Consolas,"Courier New",monospace; font-size: 15px; fill: #56d4dd; }
      .col  { opacity: .16; animation: fall linear infinite; }
      @keyframes fall { from { transform: translateY(-420px); } to { transform: translateY(420px); } }
      .mono   { font-family: Consolas,"Courier New",monospace; }
      .kicker { font-family: Consolas,"Courier New",monospace; font-size: 15px; letter-spacing: 3px; fill: #56d4dd; }
      .title  { font-family: "Segoe UI",Roboto,Helvetica,Arial,sans-serif; font-weight: 800; font-size: 64px; letter-spacing: 3px; }
      .sub    { font-family: "Segoe UI",Roboto,Helvetica,Arial,sans-serif; font-size: 16px; fill: #93b6bd; }
      .lbl    { font-family: Consolas,"Courier New",monospace; font-size: 14px; letter-spacing: 2px; }
      .gA { fill: #56d4dd; opacity: .75; animation: gA 5s steps(1) infinite; }
      .gB { fill: #ff5f9e; opacity: .75; animation: gB 5s steps(1) infinite; }
      @keyframes gA { 0%,90%,100% { transform: translate(0,0); } 92% { transform: translate(-4px,1px); } 95% { transform: translate(3px,-1px); } }
      @keyframes gB { 0%,90%,100% { transform: translate(0,0); } 92% { transform: translate(4px,-1px); } 95% { transform: translate(-3px,1px); } }
      .pulse { animation: pulse 2.4s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }
      @keyframes pulse { 0%,100% { opacity: .6; } 50% { opacity: 1; } }
      .scan { fill: #56d4dd; opacity: .15; animation: scan 6s linear infinite; }
      @keyframes scan { from { transform: translateY(0); } to { transform: translateY(430px); } }
      .cursor { fill: #7ee787; animation: blink 1s steps(1) infinite; }
      @keyframes blink { 0%,49% { opacity: 1; } 50%,100% { opacity: 0; } }
      .prompt { fill: #7ee787; } .cmd { fill: #e6edf3; }
    </style>
  </defs>
  <rect width="1000" height="430" fill="url(#bg)"/>
  <rect width="1000" height="430" fill="url(#glow)"/>
  <rect width="1000" height="430" fill="url(#grid)" opacity="0.5"/>
'''


def rain_group():
    cols = [70, 190, 310, 430, 550, 670, 790, 910]
    bits = ["1", "0", "1", "1", "0", "1", "0", "1", "0", "0", "1"]
    out = ['  <g class="rain">']
    for i, x in enumerate(cols):
        dur = 8 + (i % 4) * 1.3
        delay = -(i * 0.9)
        s = (f'    <text class="col" x="{x}" y="-20" '
             f'style="animation-duration:{dur}s;animation-delay:{delay}s">' + bits[0])
        for b in bits[1:]:
            s += f'<tspan x="{x}" dy="18">{b}</tspan>'
        out.append(s + "</text>")
    out.append("  </g>")
    return "\n".join(out)


if __name__ == "__main__":
    preview()
    build()

