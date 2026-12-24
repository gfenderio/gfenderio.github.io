"""Fenderio "F." brand assets. Source of truth for the mark; see DESIGN.md.

Writes the SVGs, plus HTML pages that render.ps1 screenshots into PNGs:
  favicon.svg, assets/brand/*.svg, tools/brand/out/*.html
Run from the repo root:  python tools/brand/build.py; powershell -File tools/brand/render.ps1
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BRAND = ROOT / "assets" / "brand"
HTML = Path(__file__).parent / "out"
BRAND.mkdir(parents=True, exist_ok=True)
HTML.mkdir(exist_ok=True)

INK, PAPER, RED, LIME, NIGHT = "#171717", "#FAFAFA", "#E63B2E", "#B4F000", "#14141F"

# The mark, in a 512 box: F = stem + top arm + middle arm; the period sits on the
# baseline (y=408) where the F's bottom arm would be.
F_PARTS = [(140, 104, 84, 304), (140, 104, 236, 80), (140, 230, 176, 72)]
DOT = (330, 364, 44)

PIX = ["................", "................", "................",
       "...########.....", "...########.....", "...##...........", "...##...........",
       "...######.......", "...######.......", "...##...........", "...##...........",
       "...##.....@@....", "...##.....@@....",
       "................", "................", "................"]


def mark(fg=PAPER, dot=RED):
    r = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fg}"/>' for x, y, w, h in F_PARTS)
    return r + f'<circle cx="{DOT[0]}" cy="{DOT[1]}" r="{DOT[2]}" fill="{dot}"/>'


def tile(bg=INK, fg=PAPER, dot=RED, rx=112):
    return f'<rect width="512" height="512" rx="{rx}" fill="{bg}"/>' + mark(fg, dot)


def pixel(bg=NIGHT, fg=PAPER, dot=LIME):
    out = [f'<rect width="512" height="512" fill="{bg}"/>']
    for r, line in enumerate(PIX):
        for c, ch in enumerate(line):
            if ch != ".":
                out.append(f'<rect x="{c*32}" y="{r*32}" width="32" height="32" fill="{fg if ch == "#" else dot}"/>')
    return "".join(out)


def svg(body, extra=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"{extra}>'
            f'{body}</svg>\n')


(ROOT / "favicon.svg").write_text(svg(tile()), encoding="utf-8")
files = {
    "fenderio-mark.svg": mark(fg=INK),
    "fenderio-mark-light.svg": mark(fg=PAPER),
    "fenderio-icon.svg": tile(),
    "fenderio-icon-light.svg": tile(bg=PAPER, fg=INK),
    "fenderio-games-pixel.svg": pixel(),
}
for n, b in files.items():
    (BRAND / n).write_text(svg(b, ' shape-rendering="crispEdges"' if "pixel" in n else ""), encoding="utf-8")


def page(w, h, body, fonts=False):
    f = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist+Mono:wght@400'
         '&family=Geist:wght@400;600&display=block">') if fonts else ""
    return (f'<!doctype html><html><head><meta charset="utf-8">{f}<style>html,body{{margin:0;width:{w}px;'
            f'height:{h}px;overflow:hidden;background:transparent}}</style></head><body>{body}</body></html>')


icon = svg(tile()).replace("<svg ", '<svg width="100%" height="100%" ')
(HTML / "favicon-32.html").write_text(page(32, 32, icon), encoding="utf-8")
# apple-touch-icon: iOS rounds the corners itself, so the tile is square.
(HTML / "apple-touch-icon.html").write_text(
    page(180, 180, svg(tile(rx=0)).replace("<svg ", '<svg width="180" height="180" ')), encoding="utf-8")

# Open Graph card, 1200x630: the same layout as before, in the new brand.
og_mark = svg(tile()).replace("<svg ", '<svg width="56" height="56" ')
og = f'''
<div style="box-sizing:border-box;width:1200px;height:630px;padding:60px;background:{PAPER};font-family:Geist,sans-serif">
 <div style="position:relative;box-sizing:border-box;height:510px;border:1px solid #ebebeb;border-radius:28px;background:#fff;
   background-image:linear-gradient(#f1f1f1 1px,transparent 1px),linear-gradient(90deg,#f1f1f1 1px,transparent 1px);
   background-size:44px 44px;padding:72px 78px">
  <div style="display:flex;align-items:center;justify-content:space-between;font-family:'Geist Mono',monospace;font-size:20px;letter-spacing:.04em">
   <span style="display:flex;align-items:center;gap:16px;color:#4d4d4d">{og_mark}GILANG FENDERIO · INDONESIA</span>
   <span style="color:#c22a1e">fenderio.com</span>
  </div>
  <div style="margin-top:34px;font-weight:600;font-size:76px;line-height:1.04;letter-spacing:-.035em;color:{INK}">
   Full-stack engineer.<br>I build the systems that get<br>an order out the door<span style="color:{RED}">.</span>
  </div>
  <div style="margin-top:30px;font-size:27px;color:#4d4d4d">Shop and warehouse software at Kyou. Small games after hours.</div>
 </div>
</div>'''
(HTML / "og-image.html").write_text(page(1200, 630, og, fonts=True), encoding="utf-8")
print("ok")
