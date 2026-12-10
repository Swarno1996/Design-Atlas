"""The Design Atlas drawn as a chart: the modules as territories, the working loop as a voyage.

usage: python3 atlas_map.py out.svg [repo root]   (the scale counts the rules in references/)
"""
import math
import os
import re
import sys
import numpy as np
from scipy.spatial import Voronoi
from inkkit import *

W, H = 2400, 1400
out = []
r = Rand("design-atlas-chart")


def catmull(pts, n=18):
    res = []
    P = [pts[0]] + pts + [pts[-1]]
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for j in range(n):
            t = j / n
            t2, t3 = t * t, t * t * t
            x = 0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * t + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2 + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3)
            y = 0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2 + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)
            res.append((x, y))
    res.append(pts[-1])
    return res


out.append(paper(W, H, seed=11))

# rhumb lines from two wind roses, under everything
for (cx, cy) in [(300, 1100), (1650, 330)]:
    for k in range(32):
        a = 2 * math.pi * k / 32
        L = 2600
        col = RED if k % 8 == 0 else INK
        op = 0.22 if k % 8 == 0 else (0.13 if k % 4 == 0 else 0.07)
        out.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-opacity="%s" stroke-width="1.1"/>'
                   % (fmt(cx), fmt(cy), fmt(cx + L * math.cos(a)), fmt(cy + L * math.sin(a)), col, op))

lands = []  # (name, pts, cx, cy)


def land(name, cx, cy, rx, ry, rough=0.2, coast=RED if False else INK, wl=True, fill=LAND, harm=8, weight=2.6):
    pts = blob(cx, cy, rx, ry, name, rough=rough, harm=harm)
    if wl:
        for i, d in enumerate((9, 19, 32, 48)):
            ring = grow(pts, cx, cy, d)
            out.append(stroke(ring, 1.0 - i * 0.12, name + "wl%d" % i, taper=0, pressure=0.5,
                              opacity=0.55 - i * 0.11, closed=True))
    out.append('<path d="%s" fill="%s"/>' % (path_d(pts, True), fill))
    # stipple shading inside the south east coast
    rr = Rand(name + "st")
    for _ in range(int(rx * ry / 170)):
        t = rr.uni(-0.2, 1.9)
        k = rr.uni(0.78, 0.97)
        i = int(((t % (2 * math.pi)) / (2 * math.pi)) * len(pts)) % len(pts)
        x, y = pts[i]
        px, py = cx + (x - cx) * k, cy + (y - cy) * k
        out.append('<circle cx="%s" cy="%s" r="%s" fill="%s" fill-opacity="0.55"/>' % (fmt(px), fmt(py), fmt(rr.uni(0.7, 1.6)), INK))
    out.append(stroke(pts, weight, name + "c", color=coast, taper=0, pressure=0.45, closed=True))
    lands.append((name, pts, cx, cy))
    return pts


def label(x, y, title, sub, size=40, color=INK, sub_size=23):
    out.append(text(x, y, title.upper(), "sc", size, color, "middle", spacing=size * 0.22))
    if sub:
        out.append(text(x, y + sub_size + 12, sub, "italic", sub_size, color, "middle", opacity=0.9))


def mountains(cx, cy, n, spread, seed):
    rr = Rand(seed)
    for i in range(n):
        x = cx + rr.uni(-spread, spread)
        y = cy + rr.uni(-spread * 0.35, spread * 0.35)
        s = rr.uni(16, 30)
        peak = [(x - s, y + s * 0.3), (x - s * 0.15, y - s * 0.55), (x + s * 0.05, y - s * 0.7), (x + s, y + s * 0.3)]
        out.append(stroke(jitter_line(peak, 0.8, seed + str(i), 4), 2.0, seed + str(i), taper=0.3))
        for j in range(4):
            hx = x + s * (0.15 + j * 0.18)
            out.append(stroke([(hx, y - s * 0.45 + j * s * 0.2), (hx + s * 0.12, y + s * 0.25)], 1.0, seed + "h%d%d" % (i, j)))


# ---- territories ----
land("direction", 930, 395, 270, 145, rough=0.2)
mountains(880, 350, 7, 140, "dir-mtn")
label(930, 430, "Direction", "the brief and the subject's world", 44)
out.append(text(930, 300, "01", "italic", 26, INK, "middle", opacity=0.8))

sig = land("signature", 1300, 200, 92, 66, rough=0.25, coast=RED, weight=3.2)
# lighthouse
lx, ly = 1310, 182
out.append(stroke([(lx - 9, ly + 22), (lx - 5, ly - 18)], 2.2, "lh1"))
out.append(stroke([(lx + 9, ly + 22), (lx + 5, ly - 18)], 2.2, "lh2"))
out.append(stroke([(lx - 9, ly + 22), (lx + 9, ly + 22)], 2.2, "lh3", taper=0))
out.append(stroke([(lx - 7, ly - 18), (lx + 7, ly - 18), (lx, ly - 30), (lx - 7, ly - 18)], 2.0, "lh4", color=RED, taper=0))
for k in range(9):
    a = math.radians(-160 + k * 17)
    out.append(stroke([(lx + 14 * math.cos(a), ly - 26 + 14 * math.sin(a)), (lx + 70 * math.cos(a), ly - 26 + 70 * math.sin(a))],
                      1.2, "ray%d" % k, color=RED, opacity=0.8))
out.append(text(1410, 205, "SIGNATURE", "sc", 34, RED, "start", spacing=7))
out.append(text(1410, 238, "keep the light: only this subject", "italic", 21, RED, "start"))
out.append(text(1300, 112, "15", "italic", 24, RED, "middle"))

ref = land("reference", 250, 480, 92, 60, rough=0.26, coast=RED, weight=3.0)
# a flag on the reference point: every voyage starts here
fx, fy = 262, 470
out.append(stroke([(fx, fy + 22), (fx, fy - 30)], 2.2, "flagpole"))
out.append('<path d="M%s,%s l34,9 l-34,9 Z" fill="%s"/>' % (fmt(fx), fmt(fy - 30), RED))
out.append(text(250, 572, "REFERENCE POINT", "sc", 26, RED, "middle", spacing=5))
out.append(text(250, 600, "where every voyage starts", "italic", 20, RED, "middle"))
out.append(text(250, 398, "00", "italic", 22, RED, "middle"))
way = catmull([(330, 470), (520, 430), (720, 360), (830, 300)], 16)
for i, run in enumerate(dashed(way, 13, 9)):
    out.append(stroke(run, 2.2, "way%d" % i, color=RED, taper=0.35))
(x0, y0), (x1, y1) = way[-3], way[-1]
a = math.atan2(y1 - y0, x1 - x0)
out.append(stroke([(x1 - 13 * math.cos(a - 0.5), y1 - 13 * math.sin(a - 0.5)), (x1, y1), (x1 - 13 * math.cos(a + 0.5), y1 - 13 * math.sin(a + 0.5))], 2.4, "wayhead", color=RED, taper=0))

land("modes", 470, 700, 140, 100, rough=0.24)
label(470, 700, "Modes", "persuade, operate, read, show", 36, sub_size=21)
out.append(text(470, 640, "02", "italic", 24, INK, "middle", opacity=0.8))

cont = land("making", 1150, 790, 480, 255, rough=0.16, harm=9)
# provinces by voronoi, clipped to the continent
seeds = [(900, 700), (1080, 640), (1300, 650), (1480, 760), (1330, 900), (1100, 920), (880, 860)]
names = [("System", "03"), ("Type", "04"), ("Colour", "05"), ("Layout", "06"), ("Motion", "07"), ("Components", "08"), ("Copy", "09")]
out.append('<clipPath id="cont"><path d="%s"/></clipPath>' % path_d(cont, True))
vor = Voronoi(np.array(seeds + [(-3000, -3000), (5000, -3000), (5000, 5000), (-3000, 5000)]))
segs = []
for (a, b), rv in zip(vor.ridge_points, vor.ridge_vertices):
    if -1 in rv or a >= 7 or b >= 7:
        continue
    p, q = vor.vertices[rv[0]], vor.vertices[rv[1]]
    segs.append(((float(p[0]), float(p[1])), (float(q[0]), float(q[1]))))
border = []
for i, (p, q) in enumerate(segs):
    ln = jitter_line([p, q], 3, "prov%d" % i, 5)
    for j, run in enumerate(dashed(ln, 9, 7)):
        border.append(stroke(run, 1.6, "pd%d_%d" % (i, j), taper=0.3, opacity=0.8))
out.append('<g clip-path="url(#cont)">%s</g>' % "\n".join(border))
for (x, y), (n, num) in zip(seeds, names):
    out.append(text(x, y, n.upper(), "sc", 27, INK, "middle", spacing=5))
    out.append(text(x, y + 30, num, "italic", 21, INK, "middle", opacity=0.75))
out.append(text(1150, 560, "The Making", "italic", 30, INK, "middle", spacing=3, opacity=0.85))

# the floor: bedrock shelf with cliff hachures
floor = blob(1150, 1135, 560, 46, "floor", rough=0.12, harm=6)
out.append('<path d="%s" fill="#d9c49a"/>' % path_d(floor, True))
rr = Rand("cliff")
for i in range(150):
    x = 610 + i * 7.4 + rr.uni(-1.5, 1.5)
    top = 1135 - 46 * math.sqrt(max(0, 1 - ((x - 1150) / 560) ** 2)) * 0.8
    out.append(stroke([(x, top + 4), (x + rr.uni(-3, 3), top + rr.uni(16, 30))], 1.1, "cl%d" % i))
out.append(stroke(floor, 2.8, "floorc", taper=0, closed=True, pressure=0.4))
label(1150, 1150, "The Floor", "", 32)
out.append(text(1150, 1205, "access, contrast, keyboard, honesty: nothing sails beneath it", "italic", 22, INK, "middle"))
out.append(text(1590, 1125, "10", "italic", 22, INK, "middle", opacity=0.8))

land("review", 1900, 840, 150, 104, rough=0.22)
# pier
out.append(stroke([(1790, 880), (1715, 905)], 3.0, "pier", taper=0))
for k in range(5):
    out.append(stroke([(1785 - k * 16, 883 + k * 5), (1785 - k * 16, 897 + k * 5)], 1.4, "pile%d" % k))
label(1900, 830, "Review", "look in a real browser", 36, sub_size=21)
out.append(text(1900, 765, "12", "italic", 22, INK, "middle", opacity=0.8))

land("learning", 2040, 1110, 122, 82, rough=0.24)
label(2040, 1105, "Learning", "corrections kept as law", 31, sub_size=20)
out.append(text(2040, 1055, "13", "italic", 22, INK, "middle", opacity=0.8))

# trading isles
for i, (x, y, a, b) in enumerate([(2080, 520, 34, 22), (2160, 565, 22, 15), (2010, 590, 18, 13), (2140, 470, 15, 11)]):
    land("isle%d" % i, x, y, a, b, rough=0.3, weight=1.8)
out.append(text(2095, 660, "TRADING ISLES", "sc", 24, INK, "middle", spacing=5))
out.append(text(2095, 690, "facts, never direction", "italic", 20, INK, "middle"))
out.append(text(2095, 440, "14", "italic", 20, INK, "middle", opacity=0.8))

# shoals of the probable
rr = Rand("shoals")
for i in range(70):
    x, y = 1730 + rr.uni(-150, 170), 420 + rr.uni(-55, 70)
    if rr() < 0.55:
        s = rr.uni(4, 7)
        out.append(stroke([(x - s, y), (x + s, y)], 1.3, "sh%d" % i))
        out.append(stroke([(x, y - s), (x, y + s)], 1.3, "sv%d" % i))
    else:
        out.append('<circle cx="%s" cy="%s" r="%s" fill="%s" fill-opacity="0.7"/>' % (fmt(x), fmt(y), fmt(rr.uni(1, 2.4)), INK))
out.append(curved_text([(1580, 335), (1720, 305), (1880, 322)], "Shoals of the Probable", "italic", 30, INK, 3))
out.append(text(1720, 515, "here lie the defaults; pass only with a reason", "italic", 21, INK, "middle"))
out.append(text(1720, 548, "11", "italic", 20, INK, "middle", opacity=0.8))

# sea names
out.append(curved_text([(95, 935), (300, 895), (480, 900), (610, 935)], "THE SEA OF AVERAGES", "sc", 30, INK, 8, opacity=0.75))
out.append(curved_text([(1500, 1270), (1800, 1250), (2150, 1270)], "Sea of the Unverified", "italic", 28, INK, 5, opacity=0.7))

# voyage: the working loop
route = [(1150, 300), (1190, 215), (1400, 160), (1520, 250), (1480, 470), (1250, 520), (700, 560), (600, 760),
         (690, 1030), (1000, 1260), (1500, 1220), (1720, 1000), (1840, 1010), (1960, 990), (2190, 960),
         (2240, 760), (2010, 380), (1600, 120), (1100, 110), (1060, 220)]
path = catmull(route, 16)
runs = dashed(path, 13, 9)
for i, run in enumerate(runs):
    out.append(stroke(run, 2.2, "rt%d" % i, color=RED, taper=0.35))
# chevrons along the route
acc = 0.0
for i in range(1, len(path)):
    (x0, y0), (x1, y1) = path[i - 1], path[i]
    acc += math.hypot(x1 - x0, y1 - y0)
    if acc > 230:
        acc = 0
        a = math.atan2(y1 - y0, x1 - x0)
        p = [(x1 - 12 * math.cos(a - 0.5), y1 - 12 * math.sin(a - 0.5)), (x1, y1), (x1 - 12 * math.cos(a + 0.5), y1 - 12 * math.sin(a + 0.5))]
        out.append(stroke(p, 2.4, "chev%d" % i, color=RED, taper=0))

# a ship
sx, sy = 700, 1040
hull = [(sx - 44, sy), (sx + 44, sy), (sx + 30, sy + 18), (sx - 32, sy + 18), (sx - 44, sy)]
out.append('<path d="%s" fill="%s" fill-opacity="0.85"/>' % (path_d(hull, True), INK))
out.append(stroke([(sx, sy), (sx, sy - 70)], 2.2, "mast"))
sail = [(sx + 3, sy - 64), (sx + 36, sy - 40), (sx + 30, sy - 14), (sx + 3, sy - 8)]
out.append('<path d="%s" fill="%s" stroke="%s" stroke-width="1.6"/>' % (path_d(sail, True), PAPER, INK))
sail2 = [(sx - 3, sy - 56), (sx - 30, sy - 30), (sx - 3, sy - 12)]
out.append('<path d="%s" fill="%s" stroke="%s" stroke-width="1.6"/>' % (path_d(sail2, True), PAPER, INK))
out.append('<path d="M%s,%s l22,6 l-22,6 Z" fill="%s"/>' % (fmt(sx), fmt(sy - 76), RED))
for k in range(3):
    out.append(stroke([(sx - 70 - k * 20, sy + 24 + k * 6), (sx - 50 - k * 20, sy + 22 + k * 6)], 1.2, "wake%d" % k))
out.append(text(sx - 58, sy + 50, "the working loop", "italic", 22, RED, "end"))

# wind rose
cx, cy, R = 300, 1100, 118
for k in range(64):
    a = 2 * math.pi * k / 64
    l1 = R + (10 if k % 8 == 0 else 5)
    out.append(stroke([(cx + R * math.cos(a), cy + R * math.sin(a)), (cx + l1 * math.cos(a), cy + l1 * math.sin(a))], 1.3, "tick%d" % k))
out.append(stroke(blob(cx, cy, R, R, "ring", rough=0.004), 2.0, "ringa", taper=0, closed=True))
out.append(stroke(blob(cx, cy, R - 9, R - 9, "ring2", rough=0.004), 1.0, "ringb", taper=0, closed=True))
for k in range(16):
    a = -math.pi / 2 + 2 * math.pi * k / 16
    L = R * (0.95 if k % 4 == 0 else (0.62 if k % 2 == 0 else 0.4))
    wd = 0.13 if k % 4 == 0 else 0.11
    tip = (cx + L * math.cos(a), cy + L * math.sin(a))
    l = (cx + L * 0.22 * math.cos(a - math.pi / 2 * 0.9) * 0.6, cy + L * 0.22 * math.sin(a - math.pi / 2 * 0.9) * 0.6)
    rgt = (cx + L * 0.22 * math.cos(a + math.pi / 2 * 0.9) * 0.6, cy + L * 0.22 * math.sin(a + math.pi / 2 * 0.9) * 0.6)
    c1 = RED if k % 4 == 0 else INK
    out.append('<path d="%s" fill="%s"/>' % (path_d([(cx, cy), l, tip], True), c1))
    out.append('<path d="%s" fill="%s" stroke="%s" stroke-width="1"/>' % (path_d([(cx, cy), rgt, tip], True), PAPER, c1))
out.append('<circle cx="%s" cy="%s" r="7" fill="%s"/>' % (cx, cy, PAPER))
out.append('<circle cx="%s" cy="%s" r="7" fill="none" stroke="%s" stroke-width="1.5"/>' % (cx, cy, INK))
out.append(text(cx, cy - R - 22, "N", "sc", 34, RED, "middle"))

# scale of rules
x0, y0 = 470, 1275
out.append(text(x0, y0 - 18, "Scale of rules", "italic", 21, INK, "start"))
for k in range(8):
    fill = INK if k % 2 == 0 else PAPER
    out.append('<rect x="%s" y="%s" width="40" height="9" fill="%s" stroke="%s" stroke-width="1.2"/>' % (x0 + k * 40, y0, fill, INK))
ROOT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
NRULES = 0
for f in sorted(os.listdir(os.path.join(ROOT, "references"))):
    if re.match(r"\d\d-.*\.md$", f):
        NRULES += len(re.findall(r"^(?:#+\s+|-\s+\*\*)[A-Z]{2}-\d\d\b", open(os.path.join(ROOT, "references", f)).read(), re.M))
for k, lab in [(0, "0"), (4, str(round(NRULES / 2))), (8, str(NRULES))]:
    out.append(text(x0 + k * 40, y0 + 34, lab, "roman", 20, INK, "middle"))

# cartouche
cx0, cy0, cw, ch = 96, 96, 560, 240
out.append('<path d="%s" fill="%s" fill-opacity="0.92"/>' % (path_d(rect_pts(cx0, cy0, cw, ch), True), PAPER))
out.append(stroke(jitter_line(rect_pts(cx0, cy0, cw, ch), 1, "cart"), 2.6, "cart", taper=0))
out.append(stroke(jitter_line(rect_pts(cx0 + 9, cy0 + 9, cw - 18, ch - 18), 0.7, "cart2"), 1.0, "cart2", taper=0))
out.append(text(cx0 + cw / 2, cy0 + 104, "DESIGN ATLAS", "sc", 62, INK, "middle", spacing=6))
out.append(stroke(jitter_line([(cx0 + 150, cy0 + 130), (cx0 + cw - 150, cy0 + 130)], 1, "cdiv"), 1.6, "cdiv", color=RED))
out.append(text(cx0 + cw / 2, cy0 + 170, "a chart of one design mind, in sixteen territories", "italic", 25, INK, "middle"))
out.append(text(cx0 + cw / 2, cy0 + 210, "every rule has one home; the red line is the way through", "italic", 21, INK, "middle", opacity=0.85))

out.append(frame(W, H, 34, "atlasframe"))
out.append(text(W - 70, H - 64, "drawn for Claude, 2026", "italic", 19, INK, "end", opacity=0.75))

open(sys.argv[1], "w").write(svg(W, H, "\n".join(out)))
