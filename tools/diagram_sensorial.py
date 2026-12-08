#!/usr/bin/env python3
"""Redraws the Sensorial Dive spatial diagram as a crisp vector SVG.

Output: assets/img/sensorial/diagram.svg  (inlined into sensorial-dive.html by build.py)
Run:    python3 tools/diagram_sensorial.py
"""
import math
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H = 2000, 1170
INK = "#2b2420"
LINE = "#3a312c"
SOFT = "#9a8f88"

S = 1.0
OX, OY = 322, 800          # iso origin: back corner of the room's floor
C30, S30 = math.cos(math.radians(30)), math.sin(math.radians(30))


def iso(x, y, z=0):
    return (OX + (x - y) * C30 * S, OY + (x + y) * S30 * S - z * S)


def pts(ps):
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in ps)


def poly(ps, fill, stroke=LINE, sw=1.4, extra=""):
    return f'<polygon points="{pts(ps)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'


def line(a, b, dash=True, color=LINE, sw=1.4):
    d = ' stroke-dasharray="2 5" stroke-linecap="round"' if dash else ""
    return f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{color}" stroke-width="{sw}"{d}/>'


out = []
add = out.append
add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="sdT sdD" class="diagram-svg">')
add('<title id="sdT">Sensorial Dive: spatial concept</title>')
add('<desc id="sdD">Exploded axonometric of the pop-up: a digital screen, a botanical plinth and a curved purple corridor above the room; a floor plan with three Gucci Bloom fragrances on botanical plinths along the curved corridor.</desc>')
add('''<defs>
  <linearGradient id="sdPurple" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#b56fc8"/><stop offset=".55" stop-color="#8d4fc0"/><stop offset="1" stop-color="#5a3fb0"/></linearGradient>
  <linearGradient id="sdPurpleSide" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7a49b6"/><stop offset="1" stop-color="#4a338f"/></linearGradient>
  <linearGradient id="sdFloor" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#f3d9e4"/><stop offset=".45" stop-color="#ede4f1"/><stop offset="1" stop-color="#f4f1f6"/></linearGradient>
  <linearGradient id="sdBottle" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#e9b9ad"/><stop offset=".5" stop-color="#f6d8cf"/><stop offset="1" stop-color="#e3aea1"/></linearGradient>
  <radialGradient id="sdBloom" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#e48aa6" stop-opacity=".9"/><stop offset="1" stop-color="#e48aa6" stop-opacity="0"/></radialGradient>
  <radialGradient id="sdBloom2" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#b9cf9a" stop-opacity=".9"/><stop offset="1" stop-color="#b9cf9a" stop-opacity="0"/></radialGradient>
  <filter id="sdSoft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="1.2"/></filter>
</defs>''')
add(f'<rect width="{W}" height="{H}" fill="#ffffff"/>')

# ---------------------------------------------------------------- axonometric, left
L, D, HT = 260, 150, 90       # room length (x), depth (y), wall height (z)
# room: floor, back walls, front glazing
floor = [iso(0, 0), iso(L, 0), iso(L, D), iso(0, D)]
add(poly(floor, "#f7f6f4"))
add(poly([iso(0, 0, 0), iso(L, 0, 0), iso(L, 0, HT), iso(0, 0, HT)], "#fbfbfa"))          # back wall
add(poly([iso(0, 0, 0), iso(0, D, 0), iso(0, D, HT), iso(0, 0, HT)], "#f1f0ee"))          # left wall
# front (y = D) wall with glazing and door
add(poly([iso(0, D, 0), iso(L, D, 0), iso(L, D, HT), iso(0, D, HT)], "#ffffff"))
for a, b in ((8, 95), (165, 252)):
    add(poly([iso(a, D, 8), iso(b, D, 8), iso(b, D, HT - 10), iso(a, D, HT - 10)], "#e9edf0", sw=1.1))
add(poly([iso(105, D, 0), iso(155, D, 0), iso(155, D, HT - 14), iso(105, D, HT - 14)], "#dfe5ea", sw=1.1))
add(line(iso(130, D, 0), iso(130, D, HT - 14), dash=False, sw=1))
# right (x = L) wall
add(poly([iso(L, 0, 0), iso(L, D, 0), iso(L, D, HT), iso(L, 0, HT)], "#f4f3f1"))
# thick rim on top
rim = 7
add(poly([iso(0, 0, HT), iso(L, 0, HT), iso(L, D, HT), iso(0, D, HT)], "none", sw=2.2))
add(poly([iso(rim, rim, HT), iso(L - rim, rim, HT), iso(L - rim, D - rim, HT), iso(rim, D - rim, HT)], "none", sw=1.1))
# a person and a plant inside
px, py = 150, 40
fx, fy = iso(px, py, 0)
add(f'<g fill="#cfcac6" stroke="{LINE}" stroke-width=".8"><ellipse cx="{fx:.1f}" cy="{fy-58:.1f}" rx="5.5" ry="6.5"/><path d="M{fx-7:.1f},{fy-50:.1f} q7,-4 14,0 l2,28 l-4,0 l-1,22 l-3,0 l-1,-20 l-1,20 l-3,0 l-1,-22 l-4,0 z"/></g>')
gx, gy = iso(40, 30, 0)
add(f'<g stroke="{LINE}" stroke-width=".9" fill="none"><path d="M{gx:.1f},{gy:.1f} q-6,-30 -2,-52 M{gx:.1f},{gy:.1f} q8,-26 4,-46 M{gx:.1f},{gy:.1f} q2,-20 16,-36"/></g>')
add(f'<g fill="#e7b6c8" opacity=".9"><circle cx="{gx-3:.1f}" cy="{gy-54:.1f}" r="6"/><circle cx="{gx+5:.1f}" cy="{gy-48:.1f}" r="5"/><circle cx="{gx+20:.1f}" cy="{gy-38:.1f}" r="5"/></g>')

# exploded elements above the room
# 1. digital screen: an L-shaped screen in green
Z1 = 360
scr = [(10, 0), (10, 95)]   # along y at x=10 (left plane) and along x at y=0 (back plane)
add(poly([iso(10, 95, Z1), iso(10, 0, Z1), iso(10, 0, Z1 + 105), iso(10, 95, Z1 + 105)], "#8f9a5a", sw=1.2))
add(poly([iso(10, 0, Z1), iso(115, 0, Z1), iso(115, 0, Z1 + 105), iso(10, 0, Z1 + 105)], "#a1ab6a", sw=1.2))
# little return at the front
add(poly([iso(10, 95, Z1), iso(38, 95, Z1), iso(38, 95, Z1 + 105), iso(10, 95, Z1 + 105)], "#848f51", sw=1.2))
# projection lines from the screen down to the room
for x, y in ((10, 95), (10, 0), (115, 0)):
    add(line(iso(x, y, Z1), iso(x, y, HT)))

# 3. the deep reveal: a curved purple wall with a visible top
Z3 = 190
TH = 12
def wave(t):
    return 30 * math.sin(t / 24 + .6)
front_top, front_bot, back_top = [], [], []
for t in range(0, 133, 3):
    x = 140 + t * .82
    y = 40 + wave(t)
    front_top.append(iso(x, y + TH, Z3 + 90))
    front_bot.append(iso(x, y + TH, Z3))
    back_top.append(iso(x, y, Z3 + 90))
add(poly(front_top + front_bot[::-1], "url(#sdPurple)", sw=1.2))
add(poly(back_top + front_top[::-1], "#d9c2ec", sw=1.1))
end_t = 132
ex, ey = 140 + end_t * .82, 40 + wave(end_t)
add(poly([iso(ex, ey, Z3 + 90), iso(ex, ey + TH, Z3 + 90), iso(ex, ey + TH, Z3), iso(ex, ey, Z3)], "url(#sdPurpleSide)", sw=1))
add(line(iso(180, 40 + wave(40) + TH, Z3), iso(180, 40 + wave(40) + TH, HT)))

# 2. botanical plinth: hand-drawn stones and dried flowers, floating left
sx, sy = 96, 690
add(f'<g fill="#f2f0ee" stroke="{LINE}" stroke-width="1.1" stroke-linejoin="round">'
    f'<path d="M{sx-28},{sy+10} q-6,-22 14,-30 q22,-6 30,10 q6,18 -12,26 q-22,8 -32,-6 z"/>'
    f'<path d="M{sx-20},{sy+44} q-8,-20 12,-26 q24,-4 26,16 q2,18 -18,20 q-16,2 -20,-10 z"/>'
    f'<path d="M{sx+12},{sy+20} q-2,-16 14,-18 q16,0 16,14 q0,14 -16,16 q-12,0 -14,-12 z"/></g>')
add(f'<g stroke="{LINE}" stroke-width=".9" fill="none"><path d="M{sx-6},{sy-18} q2,-22 -10,-36 M{sx+2},{sy-20} q6,-20 18,-30 M{sx-12},{sy-14} q-12,-14 -16,-30"/></g>')
add(f'<g fill="#e9e5e2" stroke="{LINE}" stroke-width=".8"><circle cx="{sx-16}" cy="{sy-56}" r="6"/><circle cx="{sx+20}" cy="{sy-52}" r="5"/><circle cx="{sx-30}" cy="{sy-46}" r="5"/></g>')
add(line((sx + 46, sy), iso(40, 30, 50)))

# leaders to the left edge (to the numbered notes in the original)
add(line((36, 470), iso(10, 60, Z1 + 52)))
add(line((36, sy), (sx - 46, sy)))
pr = iso(ex, ey + TH, Z3 + 40)
add(line((pr[0] + 12, pr[1]), (636, pr[1])))

# text note 3
def textblock(x, y, parts, size=15.5, lh=21, width=300, fam="'Cormorant Garamond', Garamond, 'Times New Roman', serif"):
    """parts: list of lines, each a list of (text, bold)"""
    s = [f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" fill="{INK}">']
    for i, ln in enumerate(parts):
        s.append(f'<tspan x="{x}" dy="{0 if i == 0 else lh}">')
        for txt, b in ln:
            w = ' font-weight="700"' if b else ''
            s.append(f'<tspan{w}>{txt}</tspan>')
        s.append('</tspan>')
    s.append('</text>')
    return "".join(s)


N = False; B = True
add('<!--NOTE-->')
add(textblock(676, 768, [
    [("3.", B), (" The idea is to bring a potential", N)],
    [("client to our world of Gucci, to ", N), ("create", B)],
    [("interest inside the store", B), (" so that he", N)],
    [("would like ", N), ("to dive in and explore", B), (".", N)],
    [("Water theme will be used since", N)],
    [("perfume is essentially water.", B)],
    [("\u00a0", N)],
    [("When you enter the corridor ", N), ("calm", B)],
    [("blue light", B), (" can be seen at the end of it", N)],
    [("to ", N), ("create interest for clients", B), (". They", N)],
    [("would want to see what’s behind it, so", N)],
    [("they dive in.", N)],
], size=17, lh=21.5))

# ---------------------------------------------------------------- right: bottles + plan
def bottle(x, y, kind):
    s = [f'<g transform="translate({x},{y})">']
    s.append('<rect x="22" y="0" width="20" height="26" rx="2" fill="url(#sdBottle)" stroke="#c99a8e" stroke-width="1"/>')
    s.append('<rect x="0" y="24" width="64" height="88" rx="5" fill="url(#sdBottle)" stroke="#c99a8e" stroke-width="1"/>')
    s.append('<rect x="9" y="38" width="46" height="56" fill="#fbf8f4" stroke="#3a312c" stroke-width="1.6"/>')
    if kind == "plain":
        s.append('<rect x="14" y="44" width="36" height="44" fill="none" stroke="#3a312c" stroke-width=".7"/><text x="32" y="68" font-size="4.6" text-anchor="middle" font-family="Times New Roman, serif" fill="#3a312c" letter-spacing=".6">GUCCI BLOOM</text>')
    else:
        import random
        rnd = random.Random(7 if kind == "a" else 11)
        for _ in range(40):
            cx, cy = 12 + rnd.random() * 40, 41 + rnd.random() * 50
            col = "#3e4a32" if rnd.random() < .6 else "#d7a7b5"
            s.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{1 + rnd.random() * 2.2:.1f}" fill="{col}" opacity=".85"/>')
    s.append('</g>')
    return "".join(s)


PX, PY, PW, PH = 1422, 66, 543, 398
rows = [(118, "a", [("Gucci Bloom", N)], [("Nettare di", B)], [("Fiori", B)]),
        (254, "b", [("Gucci Bloom", N)], [("Acqua di Fiori", B)], None),
        (372, "plain", [("Gucci Bloom", B)], None, None)]
plinths = [(1490, 138), (1490, 256), (1555, 372)]
add('<!--BOTTLES-->')
for (ty, kind, l1, l2, l3), (lx, ly) in zip(rows, plinths):
    add(bottle(992, ty - 56, kind))
    lines = [l for l in (l1, l2, l3) if l]
    add(textblock(1075, ty - (10 if len(lines) == 3 else 2 if len(lines) == 2 else -6), lines, size=17, lh=19))
    add(line((1205, ly), (lx - 30, ly), sw=1.6))

add('<!--PLAN-->')
# plan
add(f'<rect x="{PX}" y="{PY}" width="{PW}" height="{PH}" fill="#ffffff" stroke="#6d6763" stroke-width="2"/>')
add(f'<rect x="{PX+12}" y="{PY+12}" width="{PW-24}" height="{PH-60}" fill="url(#sdFloor)" stroke="#8a8480" stroke-width="1.2"/>')
# flower bed on the left
import random
rnd = random.Random(3)
for _ in range(220):
    cx = PX + 18 + abs(rnd.gauss(0, 1)) * 70
    cy = PY + 18 + rnd.random() * (PH - 70)
    edge = 150 - (cy - PY) * 0.06
    if cx > PX + edge:
        continue
    col = rnd.choice(["#e48aa6", "#f0b3c5", "#d97a98", "#c9d7b4", "#e8c7d3", "#f6dbe4"])
    add(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{2 + rnd.random() * 4.5:.1f}" fill="{col}" opacity=".8"/>')
for _ in range(50):
    cx = PX + 210 + rnd.random() * 90
    cy = PY + PH - 110 + rnd.random() * 50
    add(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{2 + rnd.random() * 3.5:.1f}" fill="{rnd.choice(["#e48aa6", "#f0b3c5", "#e8c7d3"])}" opacity=".7"/>')
# plinths (green stones) on the bed
for (lx, ly) in plinths:
    add(f'<g transform="translate({lx},{ly})"><path d="M-34,-8 q2,-22 30,-24 q30,0 36,18 q4,22 -24,28 q-36,6 -42,-22 z" fill="#8fa06a" stroke="#56633a" stroke-width="1.4"/>'
        f'<path d="M-22,-6 q4,-12 20,-12 q18,0 20,10 q0,12 -18,14 q-20,2 -22,-12 z" fill="#a9b884" opacity=".9"/>'
        f'<rect x="-8" y="-12" width="14" height="18" rx="2" fill="#e8cfc6" stroke="#7a6d66" stroke-width=".8"/></g>')
# curved corridor wall (double line)
cw = (f"M{PX+222},{PY+PH-58} C{PX+300},{PY+250} {PX+420},{PY+300} {PX+400},{PY+170} "
      f"C{PX+392},{PY+110} {PX+300},{PY+100} {PX+240},{PY+90}")
add(f'<path d="{cw}" fill="none" stroke="#8a8480" stroke-width="7" stroke-linecap="round"/>')
add(f'<path d="{cw}" fill="none" stroke="#e8e6ee" stroke-width="3.5" stroke-linecap="round"/>')
ow = (f"M{PX+345},{PY+PH-58} C{PX+400},{PY+300} {PX+520},{PY+360} {PX+515},{PY+170} "
      f"C{PX+512},{PY+40} {PX+420},{PY+14} {PX+300},{PY+14}")
add(f'<path d="{ow}" fill="none" stroke="#8a8480" stroke-width="7" stroke-linecap="round"/>')
add(f'<path d="{ow}" fill="none" stroke="#e8e6ee" stroke-width="3.5" stroke-linecap="round"/>')
add(f'<rect x="{PX+376}" y="{PY+170}" width="6" height="62" rx="2" fill="#9a948f"/>')
# front: two window units and the door gap
add(f'<rect x="{PX+14}" y="{PY+PH-44}" width="190" height="32" fill="#c9c9cb" stroke="#6d6763" stroke-width="1.2"/>')
add(f'<rect x="{PX+340}" y="{PY+PH-44}" width="189" height="32" fill="#c9c9cb" stroke="#6d6763" stroke-width="1.2"/>')
add(f'<path d="M{PX+204},{PY+PH-12} v-46 M{PX+340},{PY+PH-12} v-46" stroke="#6d6763" stroke-width="2"/>')
add(f'<text x="{PX+272}" y="{PY+PH-20}" font-size="11" text-anchor="middle" font-family="Times New Roman, serif" fill="#6d6763">Entrance</text>')

add('<!--CAPTION-->')
# caption
add(textblock(1335, 562, [
    [("Gucci Bloom is a great perfume, it has a flower-like smell. Gucci Bloom is a floral perfume", N)],
    [("dedicated to open up just as its name “Bloom”. It combines great with my idea that when", N)],
    [("you use it, it opens up to you like a treasure when you open up yourself to it.", N)],
], size=17, lh=21.5))

add('<!--END-->')
add('</svg>')
os.makedirs(os.path.join(ROOT, "assets/img/sensorial"), exist_ok=True)
with open(os.path.join(ROOT, "assets/img/sensorial/diagram.svg"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(out))
print("ok")


# ---------------------------------------------------------------- phone version (vertical)
full = "\n".join(out)
head_end = full.index("<!--NOTE-->")
pre, rest = full[:head_end], full[head_end:]
defs = pre[pre.index("<defs>"):pre.index("</defs>") + 7]
ax = pre[pre.index("</defs>") + 7:]
plan = rest[rest.index("<!--PLAN-->"):rest.index("<!--CAPTION-->")]


def uniq(svg, k):
    return svg.replace('id="sd', f'id="{k}sd').replace('url(#sd', f'url(#{k}sd')


nums = "".join(
    f'<g><circle cx="{lx + 40}" cy="{ly - 30}" r="15" fill="#2b2420"/><text x="{lx + 40}" y="{ly - 24.5}" font-size="16" text-anchor="middle" font-family="Arial, sans-serif" fill="#fff">{i + 1}</text></g>'
    for i, (lx, ly) in enumerate(plinths))
svg_ax = uniq(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="20 395 640 660" class="dg-ax" aria-hidden="true">{defs}<rect x="0" y="0" width="{W}" height="{H}" fill="#fff"/>{ax}</svg>', "mA")
svg_plan = uniq(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{PX - 8} {PY - 8} {PW + 16} {PH + 16}" class="dg-plan" aria-hidden="true">{defs}{plan}{nums}</svg>', "mB")


def mb(kind, k):
    return uniq(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-2 -2 68 116" class="dg-bottle" aria-hidden="true">{defs}{bottle(0, 0, kind)}</svg>', k)


note_html = ('<p class="dg-note"><b>3.</b> The idea is to bring a potential client to our world of Gucci, to <b>create interest inside the store</b> '
             'so that he would like <b>to dive in and explore</b>. Water theme will be used since <b>perfume is essentially water.</b></p>'
             '<p class="dg-note">When you enter the corridor <b>calm blue light</b> can be seen at the end of it to <b>create interest for clients</b>. '
             'They would want to see what’s behind it, so they dive in.</p>')
bottles_html = ('<ol class="dg-list">'
                f'<li>{mb("a", "mC")}<span><span class="dg-n">1</span>Gucci Bloom <b>Nettare di Fiori</b></span></li>'
                f'<li>{mb("b", "mD")}<span><span class="dg-n">2</span>Gucci Bloom <b>Acqua di Fiori</b></span></li>'
                f'<li>{mb("plain", "mE")}<span><span class="dg-n">3</span><b>Gucci Bloom</b></span></li></ol>')
cap_html = ('<p class="dg-note">Gucci Bloom is a great perfume, it has a flower-like smell. Gucci Bloom is a floral perfume dedicated to open up '
            'just as its name “Bloom”. It combines great with my idea that when you use it, it opens up to you like a treasure when you open up yourself to it.</p>')
mobile = (f'<div class="dg-m" role="img" aria-label="Sensorial Dive: spatial concept">{svg_ax}{note_html}{svg_plan}{bottles_html}{cap_html}</div>')
with open(os.path.join(ROOT, "assets/img/sensorial/diagram-m.html"), "w", encoding="utf-8") as fh:
    fh.write(mobile)
print("mobile ok")
