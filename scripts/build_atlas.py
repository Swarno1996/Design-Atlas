#!/usr/bin/env python3
"""Build the Design Atlas concept graph from cloned source skill repos.

Usage:
    python3 scripts/build_atlas.py --sources <dir with cloned repos> --out atlas/

What it does:
    1. Reads every markdown file of every design-relevant skill listed in SKILLS.
    2. Splits each file into rule-sized lines (bullets, table rows, sentences).
    3. Tags each line with the concepts in CONCEPTS (keyword regexes).
    4. Writes atlas.json (nodes and weighted edges), overlap.md (concept x skill
       matrix plus the most overlapped concepts) and atlas.html (a self contained
       interactive graph, no network needed).

To learn a new skill: add it to SKILLS (or pass --extra name=path) and rerun.
New concepts go into CONCEPTS. Nothing else needs to change.
No third party dependencies.
"""
import argparse
import json
import os
import re
from collections import defaultdict

# skill id -> (source repo folder, path inside repo, short role)
SKILLS = {
    "anthropic/frontend-design": ("anthropics_skills", "skills/frontend-design", "taste and anti-template direction"),
    "anthropic/web-artifacts-builder": ("anthropics_skills", "skills/web-artifacts-builder", "React artifact toolchain"),
    "anthropic/theme-factory": ("anthropics_skills", "skills/theme-factory", "preset themes"),
    "anthropic/canvas-design": ("anthropics_skills", "skills/canvas-design", "static visual art"),
    "anthropic/brand-guidelines": ("anthropics_skills", "skills/brand-guidelines", "Anthropic brand"),
    "anthropic/webapp-testing": ("anthropics_skills", "skills/webapp-testing", "Playwright testing"),
    "dammyjay93/interface-design": ("Dammyjay93_interface-design", ".claude/skills/interface-design", "product UI craft"),
    "leonxlnx/taste-skill": ("Leonxlnx_taste-skill", "skills/taste-skill", "marketing site kit with gate"),
    "pbakaus/impeccable": ("pbakaus_impeccable", ".claude/skills/impeccable", "design director workflow"),
    "nextlevel/ui-ux-pro-max": ("nextlevelbuilder_ui-ux-pro-max-skill", ".claude/skills/ui-ux-pro-max", "searchable design database"),
    "nextlevel/design-system": ("nextlevelbuilder_ui-ux-pro-max-skill", ".claude/skills/design-system", "token architecture"),
    "nextlevel/ui-styling": ("nextlevelbuilder_ui-ux-pro-max-skill", ".claude/skills/ui-styling", "shadcn and Tailwind"),
    "nextlevel/design": ("nextlevelbuilder_ui-ux-pro-max-skill", ".claude/skills/design", "logo, CIP, banners, icons"),
    "nextlevel/brand": ("nextlevelbuilder_ui-ux-pro-max-skill", ".claude/skills/brand", "brand voice and identity"),
    "nextlevel/slides": ("nextlevelbuilder_ui-ux-pro-max-skill", ".claude/skills/slides", "HTML slides"),
    "nextlevel/banner-design": ("nextlevelbuilder_ui-ux-pro-max-skill", ".claude/skills/banner-design", "banners"),
    "vercel/web-design-guidelines": ("vercel-labs_agent-skills", "skills/web-design-guidelines", "UI compliance rules"),
    "vercel/react-best-practices": ("vercel-labs_agent-skills", "skills/react-best-practices", "React performance"),
    "vercel/composition-patterns": ("vercel-labs_agent-skills", "skills/composition-patterns", "component APIs"),
    "vercel/react-view-transitions": ("vercel-labs_agent-skills", "skills/react-view-transitions", "view transitions"),
    "vercel/writing-guidelines": ("vercel-labs_agent-skills", "skills/writing-guidelines", "docs prose"),
}
EMIL = ["emil-design-eng", "animate", "choreograph", "gestures", "animation-performance",
        "animation-vocabulary", "apple-design", "review-animations", "improve-animations",
        "find-animation-opportunities", "remove-animations", "break-ui", "mobile-native",
        "learn-taste", "prototype", "pick-ui-library", "ask-sonner", "ask-emil", "animate-expo"]
for _s in EMIL:
    SKILLS["emil/" + _s] = ("emilkowalski_skills", "skills/" + _s, "motion and interaction craft")

CONCEPTS = {
    "brief-and-intent": r"\bbrief\b|\bintent\b|who is this human|audience|primary job",
    "domain-exploration": r"domain|color world|signature|cultural|subject matter|vernacular",
    "surface-mode": r"\bpersuade\b|\boperate\b|\bexperience mode|\bmode\b|landing page|dashboard|marketing",
    "anti-default-slop": r"slop|generic|template|default|cliche|ai[- ]generated|ai[- ]made|\btells?\b",
    "randomized-dealing": r"\bdeal\b|dealt|concept-seed|\broll\b|history\.json|random",
    "type-scale": r"type scale|scale ratio|font-size|\bratio\b|modular scale|line-height|leading|measure|\bch\b",
    "typeface-choice": r"typeface|font pairing|font famil|serif|sans|\bInter\b|google fonts|display face",
    "color-strategy": r"palette|accent|60/30/10|colou?r strategy|saturat|hue",
    "color-tokens-oklch": r"oklch|semantic token|primitive|--color|on-primary|token architecture",
    "dark-mode": r"dark mode|dark theme|color-scheme|prefers-color-scheme",
    "spacing-density": r"spacing|density|padding|base unit|4px|8px|whitespace|breath",
    "layout-composition": r"layout|grid|composition|asymmetr|bento|column|section per screen|wrap",
    "hierarchy-focal": r"hierarchy|focal|squint|emphasis|weight beats size",
    "depth-shadow-border": r"shadow|border|elevation|depth|layering|ring",
    "radius": r"radius|rounded|concentric",
    "design-system-file": r"design\.md|system\.md|master\.md|product\.md|taste\.md|design-system/",
    "components-primitives": r"radix|headless|shadcn|primitive|component|cva|variant",
    "states": r"hover|focus|disabled|loading|empty state|error state|skeleton|states",
    "forms": r"\bform\b|forms|input|label|validation|autocomplete|placeholder",
    "motion-decision": r"should (it|this) animate|purpose|frequency|keyboard-initiated|animate at all",
    "easing-duration": r"ease-out|ease-in|cubic-bezier|duration|\d{2,3}\s?ms",
    "springs-gestures": r"spring|gesture|drag|swipe|momentum|fling|sheet|velocity",
    "choreography-stagger": r"stagger|choreograph|sequence|orchestrat|entrance",
    "reduced-motion": r"reduced-motion|reduce motion|prefers-reduced",
    "animation-performance": r"composit|transform and opacity|jank|frame budget|will-change|main thread|gpu",
    "scroll-effects": r"scroll|parallax|pinned|scroll-linked",
    "webgl-shaders": r"webgl|shader|three\.?js|3d",
    "accessibility": r"contrast|wcag|aria|screen reader|accessib|alt text|a11y",
    "keyboard-focus": r"keyboard|focus-visible|focus ring|tab order|skip link|tabindex",
    "touch-mobile": r"touch|tap|44px|44×44|mobile|safe-area|100vh|pointer: coarse",
    "responsive": r"responsive|breakpoint|viewport|390|1440|clamp\(",
    "images-photos": r"photo|image|picture|stock|render",
    "icons": r"icon",
    "ux-copy": r"copy|microcopy|label text|button label|sentence case|title case|voice|tone",
    "critique-review": r"critique|review|audit|heuristic|nielsen|persona|score",
    "visual-verification": r"screenshot|render|playwright|headless|shot|look at",
    "worst-case-data": r"worst[- ]case|long names|edge case|break it|stress",
    "variants-prototyping": r"variant|prototype|alternatives|options|picker",
    "learning-loop": r"correction|learn|rule with|remember|save these patterns|future sessions",
    "data-viz": r"chart|graph|legend|axis|sparkline|data viz",
    "brand-identity": r"brand|logo|identity|cip|wordmark",
    "slides-banners": r"slide|banner|deck|presentation",
    "react-performance": r"rerender|re-render|bundle|waterfall|suspense|memo|server component",
    "i18n-rtl": r"i18n|locale|rtl|intl\.|translate",
    "library-choice": r"library|dependency|sonner|vaul|cmdk|framer|motion\.dev|gsap",
}
CONCEPT_RX = {k: re.compile(v, re.I) for k, v in CONCEPTS.items()}


def iter_units(text):
    """Yield rule-sized lines from a markdown document."""
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("```") or set(line) <= set("|-: "):
            continue
        if len(line) > 400:
            for part in re.split(r"(?<=[.!?])\s+", line):
                if len(part) > 20:
                    yield part
        elif len(line) > 15:
            yield line


def scan(sources, extra):
    skills = dict(SKILLS)
    for e in extra:
        name, path = e.split("=", 1)
        skills[name] = ("", path, "added via --extra")
    edges = defaultdict(lambda: {"count": 0, "samples": []})
    words = {}
    for sid, (repo, sub, role) in skills.items():
        root = os.path.join(sources, repo, sub) if repo else sub
        if not os.path.isdir(root):
            print("missing", sid, root)
            continue
        n = 0
        for dp, _, files in os.walk(root):
            for f in files:
                if not f.endswith(".md"):
                    continue
                with open(os.path.join(dp, f), encoding="utf-8", errors="ignore") as fh:
                    txt = fh.read()
                n += len(txt.split())
                for unit in iter_units(txt):
                    for c, rx in CONCEPT_RX.items():
                        if rx.search(unit):
                            e = edges[(sid, c)]
                            e["count"] += 1
                            if len(e["samples"]) < 3:
                                e["samples"].append(unit[:220])
        words[sid] = (n, role)
    return skills, edges, words


def write(out, skills, edges, words):
    os.makedirs(out, exist_ok=True)
    nodes = [{"id": s, "type": "skill", "repo": s.split("/")[0], "words": w, "role": r}
             for s, (w, r) in words.items()]
    nodes += [{"id": c, "type": "concept"} for c in CONCEPTS]
    links = [{"source": s, "target": c, "count": e["count"], "samples": e["samples"]}
             for (s, c), e in edges.items() if e["count"] >= 2]
    with open(os.path.join(out, "atlas.json"), "w") as fh:
        json.dump({"nodes": nodes, "links": links}, fh, indent=1)

    # overlap: a concept is "owned" by a repo if it has >= 3 tagged lines there
    repo_strength = defaultdict(lambda: defaultdict(int))
    for (s, c), e in edges.items():
        repo_strength[c][s.split("/")[0]] += e["count"]
    repos = sorted({s.split("/")[0] for s in words})
    lines = ["# Concept overlap matrix", "",
             "Tagged rule lines per concept per source repo (keyword tagging, so read it as a map of where each topic is discussed, not as a quality score). A concept covered by 3 or more repos is an overlap zone the unified skill must resolve to one owner module.", "",
             "| concept | " + " | ".join(repos) + " | repos covering |", "|" + "---|" * (len(repos) + 2)]
    ranked = []
    for c in CONCEPTS:
        row = [repo_strength[c].get(r, 0) for r in repos]
        cover = sum(1 for v in row if v >= 3)
        ranked.append((cover, sum(row), c, row))
    for cover, total, c, row in sorted(ranked, reverse=True):
        lines.append(f"| {c} | " + " | ".join(str(v) if v else "." for v in row) + f" | {cover} |")
    with open(os.path.join(out, "overlap.md"), "w") as fh:
        fh.write("\n".join(lines) + "\n")

    with open(os.path.join(os.path.dirname(__file__), "atlas_template.html")) as fh:
        html = fh.read()
    with open(os.path.join(out, "atlas.html"), "w") as fh:
        data = json.dumps({"nodes": nodes, "links": links}).replace("</", "<\\/").replace("<!--", "<\\!--")
        fh.write(html.replace("/*ATLAS_DATA*/null", data))
    print("skills:", len(words), "concepts:", len(CONCEPTS), "links:", len(links))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--sources", required=True)
    ap.add_argument("--out", default="atlas")
    ap.add_argument("--extra", action="append", default=[], help="name=path to an extra skill folder")
    a = ap.parse_args()
    write(a.out, *scan(a.sources, a.extra))
