#!/usr/bin/env python3
"""Structural lint for the Design Atlas skill. Run from the repo root.

Checks that keep the skill free of overlap and drift:
  1. Every rule ID (DR-01, TY-03, FL-07, DQ-12 ...) is defined exactly once.
  2. Every rule ID or conflict ID referenced anywhere is defined somewhere.
  3. Every conflict in 00-conflicts.md names an owner rule that exists.
  4. Every module named in the SKILL.md ownership table exists.
  5. No invisible or bidirectional control characters in any text file.
  6. No em or en dashes in prose (house style), code blocks excluded.
Exit code 1 on any failure.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REF = os.path.join(ROOT, "references")
PREFIXES = "DR|MD|SY|TY|CO|LY|MO|CM|CP|FL|DQ|RV|LN|CT"
DEF_RX = re.compile(r"^(?:#+\s+|-\s+\*\*)(%s)-(\d\d)\b" % PREFIXES, re.M)
REF_RX = re.compile(r"\b(%s)-(\d\d)\b" % PREFIXES)
CONF_DEF = re.compile(r"^## (C\d\d)\b", re.M)
CONF_REF = re.compile(r"\b(C\d\d)\b")
HIDDEN = re.compile("[\u200b-\u200f\u202a-\u202e\u2060-\u2064\ufeff\u00ad]")
DASH = re.compile("[\u2013\u2014]")

errors = []
texts = {}
for dp, _, files in os.walk(ROOT):
    if "/.git" in dp or "/atlas" in dp:
        continue
    for f in files:
        if f.endswith((".md", ".py", ".html", ".csv")):
            p = os.path.join(dp, f)
            with open(p, encoding="utf-8") as fh:
                texts[os.path.relpath(p, ROOT)] = fh.read()

defs = {}
for path, t in texts.items():
    if not path.startswith("references/"):
        continue
    for m in DEF_RX.finditer(t):
        rid = "%s-%s" % m.groups()
        defs.setdefault(rid, []).append(path)
for rid, where in defs.items():
    if len(where) > 1:
        errors.append("rule %s defined more than once: %s" % (rid, where))

conf = set(CONF_DEF.findall(texts.get("references/00-conflicts.md", "")))
for path, t in texts.items():
    if not path.endswith(".md"):
        continue
    for m in REF_RX.finditer(t):
        rid = "%s-%s" % m.groups()
        if rid not in defs:
            errors.append("%s references undefined rule %s" % (path, rid))
    for c in CONF_REF.findall(t):
        if c not in conf:
            errors.append("%s references undefined conflict %s" % (path, c))

ct = texts.get("references/00-conflicts.md", "")
for block in re.split(r"^## ", ct, flags=re.M)[1:]:
    cid = block.split()[0]
    if not cid.startswith("C"):
        continue
    owner = re.search(r"\*\*Owner:\*\*(.*)", block)
    if not owner or not REF_RX.search(owner.group(1)):
        errors.append("conflict %s has no owner rule" % cid)

skill = texts.get("SKILL.md", "")
mods = {f[:-3] for f in os.listdir(REF) if f.endswith(".md")}
for m in re.findall(r"\|\s*(\d\d-[a-z-]+)\s*\|\s*$", skill, flags=re.M):
    if not any(x == m or x.startswith(m) for x in mods):
        errors.append("ownership table names missing module %s" % m)

for path, t in texts.items():
    if HIDDEN.search(t):
        errors.append("%s contains invisible or bidi control characters" % path)
    if path.endswith(".md"):
        prose = re.sub(r"```.*?```", "", t, flags=re.S)
        for i, line in enumerate(prose.splitlines(), 1):
            if DASH.search(line):
                errors.append("%s: dash in prose: %s" % (path, line.strip()[:80]))

print("rules defined:", len(defs), "conflicts:", len(conf), "files:", len(texts))
if errors:
    print("\n".join("FAIL " + e for e in errors))
    sys.exit(1)
print("PASS")
