import sys, os
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

FONT, OUT = sys.argv[1], sys.argv[2]
f = instantiateVariableFont(TTFont(FONT), {"wght": 900, "wdth": 62})
gs, cmap, hmtx = f.getGlyphSet(), f.getBestCmap(), f["hmtx"]
CAP = f["OS/2"].sCapHeight
INK, RUB, OLV = "#1b1c14", "#e7e6dc", "#6b6e43"

def run(text, track=-0.02):
    """glyph paths, y flipped, baseline at 0; returns (d, width)"""
    pen = SVGPathPen(gs); x = 0
    for ch in text:
        g = cmap[ord(ch)]
        gs[g].draw(TransformPen(pen, (1, 0, 0, -1, x, 0)))
        x += hmtx[g][0] + track * 1000
    return pen.getCommands(), x - track * 1000

def stem():
    bp = BoundsPen(gs); gs[cmap[ord("I")]].draw(bp)
    return bp.bounds[2] - bp.bounds[0]
S = stem()

def valve(cx, cy, r, color, bg, outline=0):
    # the boot's air valve: ring + pin, nothing else
    w = S * 0.36; pin = w * 0.55
    ring = lambda c, sw: f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r - w/2:.1f}" fill="none" stroke="{c}" stroke-width="{sw:.1f}"/>'
    dot = lambda c, rr: f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{rr:.1f}" fill="{c}"/>'
    if outline:
        return ring(color, w + 2*outline) + ring(bg, w) + dot(color, pin + outline) + dot(bg, pin)
    return ring(color, w) + dot(color, pin)

def wordmark(color, bg, outline=False):
    d, w = run("MINUS51")
    r = CAP * 0.2; gap = S * 0.3
    cx = w + gap + r; cy = -CAP + r
    W = cx + r; pad = CAP * 0.0
    fill = f'fill="{color}"'; o = 0
    if outline:  # site hero style: rubber fill, ink contour
        o = S * 0.09
        fill = f'fill="{bg}" stroke="{color}" stroke-width="{2*o:.1f}" stroke-linejoin="round" paint-order="stroke"'
    body = f'<path d="{d}" {fill}/>' + valve(cx, cy, r, color, bg, o)
    return W, CAP, body

def svg(vb, body, bg=None, label="MINUS51"):
    x, y, w, h = vb
    rect = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x:.0f} {y:.0f} {w:.0f} {h:.0f}" role="img" aria-label="{label}">'
            f'<title>{label}</title>{rect}{body}</svg>\n')

os.makedirs(OUT, exist_ok=True)
for name, col, bg in [("minus51-ink", INK, None), ("minus51-rubber", RUB, None)]:
    W, H, body = wordmark(col, RUB)
    open(f"{OUT}/{name}.svg", "w").write(svg((0, -H, W, H), body))
W, H, body = wordmark(INK, RUB, outline=True)
m = S * 0.1
open(f"{OUT}/minus51-contur.svg", "w").write(svg((-m, -H - m, W + 2*m, H + 2*m), body))

# square mark: 51 + valve, for avatar / favicon
d, w = run("51", track=-0.01)
r = CAP * 0.24; cx = w + S*0.3 + r; cy = -CAP + r
inner = cx + r
for name, col, bg in [("semn-oliv", RUB, OLV), ("semn-ink", RUB, INK), ("semn-rubber", INK, RUB)]:
    side = max(inner, CAP) * 1.42
    ox = -(side - inner) / 2; oy = -CAP - (side - CAP) / 2
    body = f'<path d="{d}" fill="{col}"/>' + valve(cx, cy, r, col, bg)
    open(f"{OUT}/{name}.svg", "w").write(svg((ox, oy, side, side), body, bg))
print("ok", S, CAP)
