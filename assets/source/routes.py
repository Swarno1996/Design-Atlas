"""Plate II: the real cross references between Design Atlas modules, drawn as trade routes."""
import math
import os
import re
import sys
from collections import Counter
from inkkit import *

ROOT = sys.argv[1]
OUT = sys.argv[2]
OWN = {"RP": 0, "DR": 1, "MD": 2, "SY": 3, "TY": 4, "CO": 5, "LY": 6, "MO": 7, "CM": 8, "CP": 9, "FL": 10,
       "DQ": 11, "RV": 12, "LN": 13, "CT": 14, "SG": 15}
NAMES = {0: "Reference", 1: "Direction", 2: "Modes", 3: "System", 4: "Type", 5: "Colour", 6: "Layout", 7: "Motion",
         8: "Components", 9: "Copy", 10: "Floor", 11: "Defaults", 12: "Review", 13: "Learning",
         14: "Catalogs", 15: "Signature"}
rx = re.compile(r"\b(%s)-\d\d\b" % "|".join(OWN))

edges = Counter()
rules = Counter()
for f in sorted(os.listdir(os.path.join(ROOT, "references"))):
    m = re.match(r"(\d\d)-", f)
    if not m:
        continue
    src = int(m.group(1))
    t = open(os.path.join(ROOT, "references", f)).read()
    rules[src] = len(re.findall(r"^(?:#+\s+|-\s+\*\*)(?:%s)-\d\d\b" % "|".join(OWN), t, re.M))
    for p in rx.findall(t):
        dst = OWN[p]
        if dst != src:
            edges[tuple(sorted((src, dst)))] += 1
    for mm in re.findall(r"\((\d\d)\b|\b(\d\d), [A-Z]{2}-\d\d|\bin (\d\d)\b|see (\d\d)\b", t):
        for g in mm:
            if g and 0 <= int(g) <= 15 and int(g) != src:
                edges[tuple(sorted((src, int(g))))] += 1

W, H = 2400, 1500
cx, cy, R = 1380, 760, 560
body = [paper(W, H, seed=23)]
pos = {}
for i in range(0, 16):
    a = -math.pi / 2 + 2 * math.pi * i / 16
    pos[i] = (cx + R * math.cos(a), cy + R * math.sin(a), a)

# graticule
for k, rr in enumerate((R + 120, R - 70, 260, 120)):
    body.append(stroke(blob(cx, cy, rr, rr, "g%d" % k, rough=0.0012), 1.0, "gr%d" % k, taper=0, opacity=0.35, closed=True))
for k in range(30):
    a = 2 * math.pi * k / 30
    body.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-opacity="0.07"/>'
                % (fmt(cx + 120 * math.cos(a)), fmt(cy + 120 * math.sin(a)), fmt(cx + (R + 120) * math.cos(a)), fmt(cy + (R + 120) * math.sin(a)), INK))

mx = max(edges.values())
for (a, b), n in sorted(edges.items(), key=lambda kv: kv[1]):
    x0, y0, _ = pos[a]
    x1, y1, _ = pos[b]
    mxp, myp = (x0 + x1) / 2, (y0 + y1) / 2
    k = 0.55
    qx, qy = mxp + (cx - mxp) * k, myp + (cy - myp) * k
    pts = [((1 - t) ** 2 * x0 + 2 * (1 - t) * t * qx + t * t * x1, (1 - t) ** 2 * y0 + 2 * (1 - t) * t * qy + t * t * y1)
           for t in [j / 60 for j in range(61)]]
    red = 15 in (a, b) or 0 in (a, b)
    w = 0.9 + 6.5 * (n / mx) ** 0.8
    body.append(stroke(jitter_line(pts, 1.2, "e%d%d" % (a, b), 8), w, "e%d%d" % (a, b), color=RED if red else INK,
                       taper=0.12, opacity=0.85 if red else 0.62))

for i in range(0, 16):
    x, y, a = pos[i]
    big = i in (0, 15)
    rr = 36 + rules[i] * 0.9
    col = RED if big else INK
    seal = blob(x, y, rr, rr, "seal%d" % i, rough=0.035, harm=9)
    body.append('<path d="%s" fill="%s"/>' % (path_d(seal, True), PAPER))
    body.append(stroke(seal, 2.6, "s%d" % i, color=col, taper=0, closed=True))
    body.append(stroke(blob(x, y, rr - 7, rr - 7, "seal2%d" % i, rough=0.02), 1.0, "s2%d" % i, color=col, taper=0, closed=True))
    body.append(text(x, y + 12, "%02d" % i, "roman", 34, col, "middle"))
    lx, ly = x + (rr + 26) * math.cos(a), y + (rr + 26) * math.sin(a)
    anchor = "start" if math.cos(a) > 0.25 else ("end" if math.cos(a) < -0.25 else "middle")
    if math.sin(a) < -0.55:
        anchor, lx, ly = "middle", x, y - rr - 62
    elif anchor == "middle":
        ly += 14
    body.append(text(lx, ly + 10, NAMES[i].upper(), "sc", 28, col, anchor, spacing=4))
    body.append(text(lx, ly + 40, "%d rules" % rules[i], "italic", 20, col, anchor, opacity=0.8))

# cartouche
x0, y0, cw, ch = 96, 96, 560, 330
body.append('<path d="%s" fill="%s" fill-opacity="0.92"/>' % (path_d(rect_pts(x0, y0, cw, ch), True), PAPER))
body.append(stroke(jitter_line(rect_pts(x0, y0, cw, ch), 1, "c"), 2.4, "c", taper=0))
body.append(text(x0 + cw / 2, y0 + 62, "PLATE II", "sc", 30, RED, "middle", spacing=8))
body.append(text(x0 + cw / 2, y0 + 122, "The Trade Routes", "roman", 54, INK, "middle"))
lines = ["Each seal is a territory of the Atlas,", "sized by the rules it holds. Each route",
         "is a real cross reference between two,", "inked by how often it is taken.",
         "Red routes lead to Reference and Signature."]
for k, l in enumerate(lines):
    body.append(text(x0 + cw / 2, y0 + 172 + k * 30, l, "italic", 23, RED if k == 4 else INK, "middle"))
total = sum(rules.values())
body.append(text(96, H - 110, "%d rules, %d routes, %d crossings" % (total, len(edges), sum(edges.values())), "italic", 24, INK, "start"))
body.append(text(96, H - 78, "counted from the skill's own files when this plate was drawn", "italic", 19, INK, "start", opacity=0.75))
body.append(frame(W, H, 34, "routesframe"))
open(OUT, "w").write(svg(W, H, "\n".join(body)))
print(total, len(edges), sum(edges.values()))
