"""Fenderio Games itch.io kit: banner, page background tile, game headers, divider.

Everything is drawn as whole pixels on a grid, in the Arcade palette (DESIGN.md),
so it matches the studio splash. Writes SVGs to tools/brand/out/itch/; render.ps1
turns them into the PNGs that get uploaded to itch.io.

    python tools/brand/itch.py
"""
import base64
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).with_name("out") / "itch"   # SVGs; render.ps1 writes the PNGs to assets/brand/itch/
OUT.mkdir(parents=True, exist_ok=True)

NIGHT, DUSK, DIM, LINE = "#14141F", "#34375A", "#4C5079", "#2C2E45"
GOLD, GOLD_L, GOLD_D = "#F9C74F", "#FFF3B0", "#E8833A"
CREAM, WHITE, MUTE = "#F2EFE8", "#FFFFFF", "#8C8EAE"
BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]

# The splash's big letters (studio/logo.js): 6 wide, 8 tall.
BIG = {
    "F": ["######", "######", "##....", "#####.", "#####.", "##....", "##....", "##...."],
    "E": ["######", "######", "##....", "#####.", "#####.", "##....", "######", "######"],
    "N": ["##..##", "###.##", "###.##", "######", "##.###", "##.###", "##..##", "##..##"],
    "D": ["#####.", "######", "##..##", "##..##", "##..##", "##..##", "######", "#####."],
    "R": ["#####.", "######", "##..##", "######", "#####.", "##.##.", "##..##", "##..##"],
    "I": ["######", "######", "..##..", "..##..", "..##..", "..##..", "######", "######"],
    "O": [".####.", "######", "##..##", "##..##", "##..##", "##..##", "######", ".####."],
}

# 5x7 type for everything else.
F57 = {
    "A": [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "B": ["####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."],
    "C": [".####", "#....", "#....", "#....", "#....", "#....", ".####"],
    "D": ["####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "F": ["#####", "#....", "#....", "####.", "#....", "#....", "#...."],
    "G": [".####", "#....", "#....", "#.###", "#...#", "#...#", ".###."],
    "H": ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "I": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "#####"],
    "J": ["..###", "...#.", "...#.", "...#.", "#..#.", "#..#.", ".##.."],
    "K": ["#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"],
    "L": ["#....", "#....", "#....", "#....", "#....", "#....", "#####"],
    "M": ["#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"],
    "N": ["#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"],
    "O": [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "P": ["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."],
    "Q": [".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"],
    "R": ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
    "S": [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "U": ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "V": ["#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."],
    "W": ["#...#", "#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"],
    "X": ["#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "#...#"],
    "Y": ["#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."],
    "Z": ["#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"],
    "0": [".###.", "#...#", "#..##", "#.#.#", "##..#", "#...#", ".###."],
    "1": ["..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."],
    "2": [".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"],
    "3": ["####.", "....#", "....#", ".###.", "....#", "....#", "####."],
    "6": [".###.", "#....", "#....", "####.", "#...#", "#...#", ".###."],
    "!": ["..#..", "..#..", "..#..", "..#..", "..#..", ".....", "..#.."],
    "#": [".#.#.", ".#.#.", "#####", ".#.#.", "#####", ".#.#.", ".#.#."],
    "-": [".....", ".....", ".....", ".###.", ".....", ".....", "....."],
    ".": [".....", ".....", ".....", ".....", ".....", ".....", "..#.."],
    "·": [".....", ".....", ".....", "..#..", ".....", ".....", "....."],
    " ": [".....", ".....", ".....", ".....", ".....", ".....", "....."],
}

# 16x16 pixel F mark (tools/brand/build.py PIX); "o" is the period.
PIX = ["................", "................", "................",
       "...########.....", "...########.....", "...##...........", "...##...........",
       "...######.......", "...######.......", "...##...........", "...##...........",
       "...##.....@@....", "...##.....@@....",
       "................", "................", "................"]


class Canvas:
    """A grid of square pixels, each `s` screen pixels wide."""

    def __init__(self, w, h, s):
        self.w, self.h, self.s = w, h, s
        self.cells = {}

    def put(self, x, y, c):
        if 0 <= x < self.w // self.s and 0 <= y < self.h // self.s:
            self.cells[(x, y)] = c

    def get(self, x, y):
        return self.cells.get((x, y))

    def svg(self, under=""):
        s = self.s
        rects = "".join(f'<rect x="{x*s}" y="{y*s}" width="{s}" height="{s}" fill="{c}"/>'
                        for (x, y), c in self.cells.items())
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
                f'viewBox="0 0 {self.w} {self.h}" shape-rendering="crispEdges">{under}{rects}</svg>\n')


def fill(cv, c):
    for y in range(cv.h // cv.s):
        for x in range(cv.w // cv.s):
            cv.put(x, y, c)


def stars(cv, n, seed, colors=(DIM, DIM, DIM, MUTE, WHITE)):
    rnd = random.Random(seed)
    for _ in range(n):
        cv.put(rnd.randrange(cv.w // cv.s), rnd.randrange(cv.h // cv.s), rnd.choice(colors))


def vignette(cv, depth, col=NIGHT, sides="lrtb"):
    """Bayer dither from the edges inward, like the splash's closing dither."""
    W, H = cv.w // cv.s, cv.h // cv.s
    for y in range(H):
        for x in range(W):
            d = min([x if "l" in sides else 99, W - 1 - x if "r" in sides else 99,
                     y if "t" in sides else 99, H - 1 - y if "b" in sides else 99])
            if d < depth and BAYER[y % 4][x % 4] >= (d / depth) * 16:
                cv.put(x, y, col)


def glyph_cells(glyphs, text, gap=1):
    out, x = [], 0
    for ch in text:
        g = glyphs[ch]
        for r, row in enumerate(g):
            for c, v in enumerate(row):
                if v == "#":
                    out.append((x + c, r))
        x += len(g[0]) + gap
    return out, x - gap, len(next(iter(glyphs.values())))


def text(cv, glyphs, s, x0, y0, color, shadow=NIGHT):
    """Flat pixel text with a one-cell drop shadow."""
    cells, w, h = glyph_cells(glyphs, s)
    if shadow:
        for x, y in cells:
            cv.put(x0 + x + 1, y0 + y + 1, shadow)
    for x, y in cells:
        cv.put(x0 + x, y0 + y, color)
    return w, h


def logo_text(cv, s, x0, y0, k=1):
    """The splash treatment: night outline and shadow, gold face, light top, dark shade."""
    cells, w, h = glyph_cells(BIG, s)
    on = {(x0 + x * k + i, y0 + y * k + j) for x, y in cells for i in range(k) for j in range(k)}
    for x, y in on:
        for dx in (-1, 0, 1, 2):
            for dy in (-1, 0, 1, 2):
                cv.put(x + dx, y + dy, NIGHT)
    for x, y in on:
        c = GOLD
        if (x, y - 1) not in on:
            c = GOLD_L
        elif (x + 1, y) not in on or (x, y + 1) not in on:
            c = GOLD_D
        cv.put(x, y, c)
    return w * k, h * k


def mark(cv, x0, y0, k=1):
    for r, row in enumerate(PIX):
        for c, ch in enumerate(row):
            if ch != ".":
                for i in range(k):
                    for j in range(k):
                        cv.put(x0 + c * k + i, y0 + r * k + j, CREAM if ch == "#" else GOLD)


def write(name, body):
    (OUT / name).write_text(body, encoding="utf-8")


# Banner, 960x200 (itch.io profile banner width).
cv = Canvas(960, 200, 4)
fill(cv, DUSK)
stars(cv, 70, 7)
vignette(cv, 14)
# In 4 px cells: the mark at 3x shows 27 wide and 30 tall (rows 3-12 of PIX), then an
# 8-cell gap, FENDERIO at 2x (110 wide, 16 tall) and GAMES (7 tall) right-aligned under it.
W = 27 + 8 + 110
x0, top = (240 - W) // 2, 10
mark(cv, x0 - 9, top - 9, k=3)
lw, lh = logo_text(cv, "FENDERIO", x0 + 35, top + 1, k=2)
gw = glyph_cells(F57, "GAMES", gap=2)[1]
cells = glyph_cells(F57, "GAMES", gap=2)[0]
for x, y in cells:
    cv.put(x0 + 35 + lw - gw + x, top + 1 + lh + 6 + y, CREAM)
write("banner.svg", cv.svg())

# Page background tile, 192x192: night with a few quiet stars.
cv = Canvas(192, 192, 4)
fill(cv, NIGHT)
stars(cv, 9, 3, (LINE, LINE, LINE, DIM))
cv.put(37, 11, GOLD)
write("background.svg", cv.svg())

# Divider, 960x32: dotted rule that ends in the gold period.
cv = Canvas(960, 32, 4)
for x in range(0, 226, 3):
    cv.put(x, 4, LINE)
for dx in range(2):
    for dy in range(2):
        cv.put(232 + dx, 3 + dy, GOLD)
write("divider.svg", cv.svg())


def header(slug, title, line1, line2, cover, align="xMidYMid"):
    """960x200 game header: title and tagline on night, cover art dithered in from the right."""
    raw = (ROOT / "assets" / cover).read_bytes()
    mime = "image/png" if cover.endswith(".png") else "image/jpeg"
    img = (f'<image href="data:{mime};base64,{base64.b64encode(raw).decode()}" x="480" y="0" '
           f'width="480" height="200" preserveAspectRatio="{align} slice" '
           f'style="image-rendering:pixelated"/>')
    cv = Canvas(960, 200, 4)
    for y in range(50):
        for x in range(120):
            cv.put(x, y, NIGHT)
        for x in range(120, 150):   # dither the cover in from the left edge
            if BAYER[y % 4][x % 4] >= (x - 120) / 30 * 16:
                cv.put(x, y, NIGHT)
    vignette(cv, 6, sides="trb")
    k = 2
    tc, tw, th = glyph_cells(F57, title)
    for x, y in tc:                  # title at 2 cells per glyph pixel when it fits
        for i in range(k):
            for j in range(k):
                cv.put(6 + x * k + i + 1, 9 + y * k + j + 1, "#000000")
    for x, y in tc:
        for i in range(k):
            for j in range(k):
                cv.put(6 + x * k + i, 9 + y * k + j, GOLD)
    y = 9 + th * k + 6
    cv.put(6, y + 3, GOLD); cv.put(7, y + 3, GOLD); cv.put(6, y + 4, GOLD); cv.put(7, y + 4, GOLD)
    text(cv, F57, line1, 10, y, CREAM, shadow=None)
    text(cv, F57, line2, 10, y + 10, MUTE, shadow=None)
    write(f"header-{slug}.svg", cv.svg(under=img))


header("pixelheim", "PIXELHEIM", "VIKING ROGUELITE", "COMMUNITY FAVORITE", "pixelheim-cover.jpg", "xMidYMax")
header("putus", "PUTUS!", "KITE FIGHT ARCADE", "WAVEDASH WINNER", "putus-cover.png", "xMidYMax")
header("nusapura", "NUSAPURA", "DRIVE · BAJAJ SIM", "EPIC AI MEGAJAM", "nusapura-cover.jpg")
# Avatar, 512x512: the 16x16 pixel mark with the gold period.
cv = Canvas(512, 512, 32)
fill(cv, NIGHT)
mark(cv, 0, 0)
write("avatar.svg", cv.svg())
print("ok")
