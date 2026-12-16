#!/usr/bin/env python3
"""The design ledger: what worked, what failed, which fonts go with which pictures, and what to try next.

It is a memory of designs, not a style. It starts empty and fills with sites that were studied, builds with
the verdict they got, and rules drawn from both. Every design begins with a search and ends with a verdict.

Use
  init [--starter]                 a new, empty ledger (--starter adds the measured references of this skill)
  search "<brief>"                 closest references and builds, what goes together, the rules that apply
  match "<brief>"                  only what goes together: faces, pictures, motion, colour, with the evidence
  mix "<brief>" [--n 3]            new combinations of proven parts, each with the one thing that is a bet
  check plan.json                  does a plan hold against the rules?
Learn
  add reference|build|rule FILE    record one entry or a list (- reads stdin)
  verdict BUILD liked|rejected|mixed "why" [--said "their words"] [--part title=liked ...]
  link RULE shown|broken ENTRY     say which entry shows a rule, or broke it
Share
  names "Acme" [--as "the client"] a name that never leaves in a pack for others
  private BUILD [--off]            a build that never leaves in a pack for others
  share --name N --for others|me   show what would leave; --write FILE makes the pack
  import PACK [--as-mine]          show what would come in; --write does it
  review [N mine|theirs|both]      what two ledgers say differently: decide once
  packs | forget PACK              what was imported | take all of it out again
Keep
  memory [--out FILE]              the ledger as short lines for a memory file (claude.ai has no disk between chats)
  load FILE                        read those lines back
  atlas --out DIR                  one page per design and a concept list, for Atlas Mapper to chart
  stats | show KEY

Store: --home, else $DESIGN_LEDGER_HOME, else ~/.design-ledger (ledger.json)
Standard library only. Python 3.8 or newer.
"""
import argparse
import itertools
import json
import os
import re
import sys
from pathlib import Path
from statistics import median

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ledgerpack as lp  # noqa: E402

TYPE = "design-ledger"
HERE = Path(__file__).resolve().parent.parent / "ledger"
PARTS = ("picture", "title", "text", "motion", "colour", "place", "buttons")
VERDICTS = ("liked", "rejected", "mixed", "unjudged")
FIELDS = {
    "reference": {"need": ["name", "seen", "tags", "parts", "why"],
                  "may": ["key", "url", "date", "subject"]},
    "build": {"need": ["what", "tags", "parts"],
              "may": ["key", "verdict", "because", "said", "keep", "avoid", "date", "private"]},
    "rule": {"need": ["rule", "applies"], "may": ["key", "tests", "basis", "shown_by", "broken_by"]},
}
NODE_KIND = {"reference": "fact", "build": "casebook", "rule": "directive"}
MEMORY_LIMIT = 40000


# ------------------------------------------------------------------ store

def empty(name="my design ledger"):
    return {"format": TYPE, "version": 2, "id": lp.new_ledger_id("dl"), "name": name, "entries": {}, "edges": [],
            "review": [], "settled": [], "packs": {}, "names": {}}


class Store:
    def __init__(self, home):
        self.path = Path(home).expanduser() / "ledger.json"

    def load(self):
        if not self.path.exists():
            sys.exit("no design ledger yet at %s. Run: ledger.py init --starter" % self.path)
        return json.loads(self.path.read_text(encoding="utf-8"))

    def save(self, g):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.path.with_suffix(".tmp")
        tmp.write_text(json.dumps(g, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        os.replace(str(tmp), str(self.path))


def of(g, kind):
    return {k: e for k, e in g["entries"].items() if e["kind"] == kind}


def slug(text, n=40):
    return re.sub(r"[^a-z0-9]+", "-", str(text).lower()).strip("-")[:n].strip("-") or "entry"


def title(e):
    """What identifies an entry: the address of a site, the words of a rule, the sentence that names a build."""
    if e["kind"] == "reference":
        u = re.sub(r"^https?://(www\.)?", "", e.get("url", "")).split("#")[0].split("?")[0].rstrip("/")
        return u or e["name"]
    return e["what"] if e["kind"] == "build" else e["rule"]


def short(e):
    t = e["name"] if e["kind"] == "reference" else title(e)
    return "%s %s: %s" % (e["kind"], e["key"], t if len(t) <= 90 else t[:87] + "...")


def safe_key(want):
    """Rule ids such as T1 stay as they are; everything else becomes small letters, digits and dashes."""
    return want if re.match(r"^[A-Z0-9-]{1,12}$", str(want)) else slug(want)


def free_key(g, want, hint=""):
    want = safe_key(want)
    if want not in g["entries"]:
        return want
    for tail in [slug(hint, 16)] * bool(hint) + [str(i) for i in range(2, 999)]:
        if "%s-%s" % (want, tail) not in g["entries"]:
            return "%s-%s" % (want, tail)


# ------------------------------------------------------------------ one word for one thing

VOCAB = json.loads((HERE / "vocabulary.json").read_text(encoding="utf-8"))
LOOKUP = {}
for _group, _words in VOCAB.items():
    if isinstance(_words, dict) and _group != "motion_fits":
        LOOKUP[_group] = {lp.norm(w): k for k, ws in _words.items() for w in [k] + ws}


def canon(part, kind):
    """The ledger's word for a kind of thing, and whether it knew it."""
    group = "face" if part in ("title", "text") else part
    hit = LOOKUP.get(group, {}).get(lp.norm(kind))
    return (hit, True) if hit else (str(kind).strip().lower(), False)


NUMBERS = ("px", "vw", "weight", "track_em", "line_height", "words", "stretch")
TEXTS = ("kind", "is", "case", "why", "verdict")


def tidy_parts(parts, strange):
    """Known fields only, numbers as numbers, the ledger's own words: a pack from anyone is read the same way."""
    out = {}
    for p, v in (parts or {}).items():
        if p not in PARTS or not v:
            continue
        v = {"kind": v} if isinstance(v, str) else dict(v)
        for f in v:
            if v[f] is not None and (not isinstance(v[f], (int, float)) or isinstance(v[f], bool) if f in NUMBERS else
                                     not isinstance(v[f], str) if f in TEXTS else True):
                raise ValueError("%s.%s is not something a part holds (numbers: %s; texts: %s)" % (p, f, ", ".join(NUMBERS), ", ".join(TEXTS)))
        v = {f: x for f, x in v.items() if x not in (None, "")}
        if not v.get("kind"):
            raise ValueError("%s needs a kind" % p)
        v["kind"], known = canon(p, v["kind"])
        if not known:
            strange.add("%s: %s" % (p, v["kind"]))
        if v.get("verdict") not in VERDICTS:
            v.pop("verdict", None)
        out[p] = v
    return out


def label(part, v):
    """'neutral sans' at weight 300 and at 600 are two different looks, so light faces are counted apart."""
    w = v.get("weight")
    return ("light " if part == "title" and isinstance(w, (int, float)) and w <= 350 else "") + v["kind"]


# ------------------------------------------------------------------ scoring

def brief_words(text):
    return {w.rstrip("s") for w in re.findall(r"[a-z0-9]+", text.lower()) if len(w) > 1 and w not in lp.COMMON}


def closeness(e, want):
    tags = {t.lower().rstrip("s") for t in e.get("tags", [])}
    prose = brief_words(" ".join([str(e.get(k, "")) for k in ("subject", "what", "name")] +
                                 [str(v.get("is", "")) + " " + v["kind"] for v in e["parts"].values()]))
    return 2 * len(tags & want) + len((prose - tags) & want)


def worth(e, part):
    """How much an entry says for (plus) or against (minus) one of its parts. The person's own verdicts weigh most."""
    if e["kind"] == "reference":
        return 1.0 if not str(e.get("seen", "")).startswith("by eye") else 0.7
    v = e["parts"].get(part, {}).get("verdict")
    if v:
        w = {"liked": 3.0, "rejected": -3.0}.get(v, 0.0)
    elif e.get("verdict") == "liked":
        w = 2.0
    elif e.get("verdict") == "rejected":                     # blame the parts that were named; all of them only if none was
        w = 0.0 if any(p.get("verdict") for p in e["parts"].values()) else -1.5
    else:
        w = 0.3                                              # built and kept, nobody has judged it yet
    return w * (0.5 if e.get("from") else 1.0)


def looks(g):
    return [e for e in g["entries"].values() if e["kind"] in ("reference", "build")]


def support(g, want):
    """{part: {label: {score, for, against}}}; entries close to the brief count more, far ones still a little."""
    out = {p: {} for p in PARTS}
    for e in looks(g):
        near = closeness(e, want)
        weight = 0.25 + min(near, 6) / 2.0 if want else 1.0
        for p, v in e["parts"].items():
            w = worth(e, p)
            if w == 0:
                continue
            s = out[p].setdefault(label(p, v), {"score": 0.0, "for": [], "against": []})
            s["score"] += w * weight
            s["for" if w > 0 else "against"].append((near, e["key"]))
    for p in out:
        for s in out[p].values():
            s["for"] = [k for _, k in sorted(s["for"], reverse=True)]
            s["against"] = [k for _, k in sorted(s["against"], reverse=True)]
    return out


def pairs(g):
    """Which two parts were seen together, and how that went: {(part, label, part, label): {score, keys}}."""
    out = {}
    for e in looks(g):
        have = [(p, label(p, e["parts"][p])) for p in PARTS if p in e["parts"]]
        for (a, x), (b, y) in itertools.combinations(have, 2):
            wa, wb = worth(e, a), worth(e, b)
            # a pair is only as good as its weaker half; a part nobody judged says nothing
            w = min(wa, wb)
            s = out.setdefault((a, x, b, y), {"score": 0.0, "keys": []})
            s["score"] += w
            s["keys"].append(e["key"])
    return out


def rules_for(g, want):
    """Own rules first. A rule applies to everything (*) or to a brief that shares one of its words."""
    hit = [e for e in of(g, "rule").values()
           if "*" in e["applies"] or {a.lower().rstrip("s") for a in e["applies"]} & want]
    return sorted(hit, key=lambda e: (bool(e.get("from")), e["key"]))


def edges_of(g, rule, rel):
    return [x["entry"] for x in g["edges"] if x["rule"] == rule and x["rel"] == rel and x["entry"] in g["entries"]]


# ------------------------------------------------------------------ search, match

def part_line(e):
    out = []
    for p in PARTS:
        v = e["parts"].get(p)
        if not v:
            continue
        num = [f for f in ("%gvw" % v["vw"] if v.get("vw") else "", "weight %g" % v["weight"] if v.get("weight") else "",
                           "spacing %gem" % v["track_em"] if v.get("track_em") else "",
                           "lines %g" % v["line_height"] if p == "title" and v.get("line_height") else "",
                           "%g words" % v["words"] if v.get("words") else "") if f]
        is_ = v.get("is", "")
        out.append("%s%s: %s" % (p, {"liked": " (liked)", "rejected": " (REJECTED)"}.get(v.get("verdict"), ""),
                                 ", ".join([v["kind"]] + ([is_] if is_ and lp.norm(is_) != lp.norm(v["kind"]) else []) + num)))
    return ".  ".join(out)


def match_lines(g, want, top=3):
    out = []
    sup = support(g, want)
    for p in PARTS:
        ranked = sorted(sup[p].items(), key=lambda kv: -kv[1]["score"])
        good = [(k, s) for k, s in ranked if s["score"] > 0 and s["for"]][:top]
        bad = [(k, s) for k, s in ranked if s["against"]]
        if not good and not bad:
            continue
        out.append("  %-8s %s" % (p, "; ".join("%s (%s)" % (k, ", ".join(s["for"][:3])) for k, s in good) or "nothing proven yet"))
        for k, s in bad[:2]:
            out.append("  %-8s failed: %s (%s)%s" % ("", k, ", ".join(s["against"][:3]),
                                                     ", but held in " + ", ".join(s["for"][:2]) if s["for"] else ""))
    near = [e for e in sorted(looks(g), key=lambda e: -closeness(e, want)) if closeness(e, want) > 0][:8]
    plain = [e["parts"]["title"] for e in near if e["parts"].get("title", {}).get("vw") and worth(e, "title") > 0
             and not re.search("serif|script|display|hand|machine|pixel|techno|letter", e["parts"]["title"]["kind"])]
    if len(plain) >= 2:
        out.append("  numbers  middle of %d plain titles near this brief: %.1fvw, weight %d, spacing %.3fem, lines %.2f" % (
            len(plain), median(d["vw"] for d in plain), median(d.get("weight", 400) for d in plain),
            median(d.get("track_em", 0) or 0 for d in plain), median(d.get("line_height", 1.05) or 1.05 for d in plain)))
    return out


def search(g, brief, budget=2600):
    want = brief_words(brief)
    blocks = []
    if not looks(g):
        return ("THE LEDGER IS EMPTY. Fill it first: 'ledger.py import' the starter pack, or go through the past work "
                "with the person (see Filling the ledger in ledger/README.md). Say that this design starts without evidence.")
    ranked = lambda kind: [e for e in sorted(of(g, kind).values(), key=lambda e: (-closeness(e, want), bool(e.get("from"))))
                           if closeness(e, want) > 0]
    rules = rules_for(g, want)
    blocks.append("RULES THAT APPLY (yours first)")
    for e in rules:
        shown, broke = edges_of(g, e["key"], "shown_by"), edges_of(g, e["key"], "broken_by")
        blocks.append("  %s %s%s%s" % (e["key"], e["rule"], "  [shown by %s]" % ", ".join(shown[:3]) if shown else "",
                                       "  [broken by %s]" % ", ".join(broke[:3]) if broke else ""))
    blocks.append("BUILDS LIKE THIS, AND THEIR VERDICTS")
    builds = ranked("build")[:4]
    for e in builds:
        blocks.append("  %s%s: %s. %s. %s%s%s" % (
            e["key"], " (from %s)" % e["from"] if e.get("from") else "", e.get("verdict", "unjudged").upper(), e["what"].rstrip("."),
            "Because: %s " % e["because"] if e.get("because") else "", "Keep: %s. " % e["keep"].rstrip(".") if e.get("keep") else "",
            "Avoid: %s." % e["avoid"].rstrip(".") if e.get("avoid") else ""))
        blocks.append("     " + part_line(e))
    if not builds:
        blocks.append("  none yet")
    blocks.append("WHAT GOES TOGETHER")
    blocks += match_lines(g, want)
    blocks.append("REFERENCES, CLOSEST FIRST")
    refs = ranked("reference")[:5]
    for e in refs:
        blocks.append("  %s [%s] %s" % (e["key"], e["seen"], e.get("subject", e["name"])))
        blocks.append("     " + part_line(e) + ".  why: " + e["why"])
    if not refs:
        blocks.append("  none close: study one before building (ledger/measure.js reads a site's type)")
    out, used = [], 0
    for b in blocks:
        used += len(b) // 4 + 1
        if used > budget:
            out.append("(more was left out; raise --budget or narrow the brief)")
            break
        out.append(b)
    out.append("NEXT: ledger.py mix \"%s\" for new combinations; set the real words in two or three faces over the real "
               "picture beside the closest reference; look; then ledger.py check." % brief)
    return "\n".join(out)


# ------------------------------------------------------------------ mix: new from proven

CORE = ("picture", "title", "motion", "colour")
PLAIN_FACE = re.compile("sans|grotesque")


def candidates(g, part, want, n=6):
    """Proven kinds of one part, led by the entries closest to the brief, not by what is most common in the ledger."""
    found = {}
    for e in looks(g):
        if part in e["parts"]:
            found.setdefault(label(part, e["parts"][part]), []).append(e)
    out = []
    for name, es in found.items():
        if sum(worth(e, part) for e in es) <= 0:
            continue
        if part == "colour" and len({"light", "dark"} & want) == 1 and name.split(",")[0] in {"light", "dark"} - want:
            continue
        es = sorted((e for e in es if worth(e, part) > 0), key=lambda e: (-worth(e, part) * (0.15 + closeness(e, want)), e["key"]))
        said = 1.0 if brief_words(name) & want else 0.0      # the brief names this kind of thing itself
        out.append((max(worth(e, part) * (0.15 + closeness(e, want)) for e in es) + 2 * said, name, es))
    out.sort(key=lambda x: (-x[0], x[1]))
    keep = out[:n]
    if part == "title" and keep and len({bool(PLAIN_FACE.search(k)) for _, k, _ in keep}) == 1:
        keep += [x for x in out[n:] if bool(PLAIN_FACE.search(x[1])) != bool(PLAIN_FACE.search(keep[0][1]))][:1]
    return keep


def examples(combo, want):
    """One source per part: the closest to the brief, but not the same design for everything."""
    used, out = {}, {}
    for p, (_, _, es) in sorted(zip(CORE, combo), key=lambda x: len(x[1][2])):
        value = lambda x: worth(x, p) * (0.15 + closeness(x, want))
        e = max(es, key=lambda x: (value(x) / value(es[0]) - 0.6 * used.get(x["key"], 0), -es.index(x)))
        used[e["key"]] = used.get(e["key"], 0) + 1
        out[p] = e
    return out


def mix(g, brief, n=3):
    """Join parts that each held somewhere into looks nobody in the ledger has made yet.

    The brief leads: kinds come from the entries closest to it. Each part has more for it than against it, a pair
    that failed together is never offered, a motion must be able to happen to its picture, and the parts come from
    at least three designs, so the answer is not last month's page in another colour. One to three pairs are new:
    that is the bet, and it is named. No dice: the same ledger and brief give the same answer, and every new
    verdict changes it."""
    want, seen = brief_words(brief), pairs(g)
    fits = VOCAB["motion_fits"]
    near = sorted(((closeness(e, want), e["key"]) for e in looks(g)), reverse=True)[:3]
    if not near or near[0][0] < 2:
        return ("The ledger knows nothing close to this subject, and mixing from far away gives everyone the same page. Study "
                "two or three references for it first (module 00), add them, then mix.")
    choice = {p: candidates(g, p, want) for p in CORE}
    thin = [p for p in CORE if len(choice[p]) < 2]
    if thin:
        return "Not enough to mix yet: the ledger knows fewer than two proven kinds of %s. Add references or judged builds." % ", ".join(thin)
    made = {tuple(label(p, e["parts"][p]) if p in e["parts"] else None for p in CORE) for e in looks(g)}
    top = {p: choice[p][0][0] or 1.0 for p in CORE}
    ideas = []
    for combo in itertools.product(*(choice[p] for p in CORE)):
        names = tuple(c[1] for c in combo)
        if names in made or (names[2] in fits and names[0] not in fits[names[2]]):
            continue
        score, new, proven, dead = 0.0, [], [], False
        for (s, _, _), p in zip(combo, CORE):
            score += s / top[p]
        for (i, a), (j, b) in itertools.combinations(enumerate(CORE), 2):
            hit = seen.get((a, names[i], b, names[j]))
            if hit and hit["score"] < 0:
                dead = True
                break
            if hit and hit["score"] > 0:
                score += 0.2
                proven.append((a, b, hit["keys"]))
            else:
                new.append((a, b))
        if dead or not 1 <= len(new) <= 3:
            continue
        src = examples(combo, want)
        if len({e["key"] for e in src.values()}) < 3:
            continue
        ideas.append((score, names, new, proven, src))
    ideas.sort(key=lambda x: (-x[0], x[1]))
    picked = []
    for idea in ideas:                                      # answers that differ in picture or motion, not one answer three times
        if all(idea[1][0] != q[1][0] or idea[1][2] != q[1][2] for q in picked) and \
                all(sum(a != b for a, b in zip(idea[1], q[1])) >= 2 for q in picked):
            picked.append(idea)
        if len(picked) == n:
            break
    if not picked:
        return "Every combination of the proven parts near this brief has been made or has failed. Study a new reference."
    out = ["NEW COMBINATIONS for: %s" % brief,
           "Each part held somewhere; the combination is new here. Starting points to test, not decisions: the person's",
           "reference point and the signature still come first (modules 00 and 15)."]
    if near[0][0] < 4:
        out.append("LITTLE IS KNOWN ABOUT THIS SUBJECT (closest: %s). A reference or two for it would make this better." % ", ".join(k for v, k in near if v))
    for i, (score, names, new, proven, src) in enumerate(picked, 1):
        out.append("\n%d. %s, %s title, %s; %s" % (i, names[0], names[1], names[2], names[3]))
        for p, k in zip(CORE, names):
            v = src[p]["parts"][p]
            size = ", %gvw, weight %g" % (v["vw"], v.get("weight", 400)) if v.get("vw") else ""
            out.append("   %-8s as in %s: %s%s" % (p, src[p]["key"], v.get("is") or k, size))
        for word, rows in (("proven", ["%s with %s (%s)" % (a, b, ", ".join(keys[:2])) for a, b, keys in proven]),
                           ("the bet", ["%s with %s" % x for x in new])):
            out.append("   %-8s %s" % (word, "; ".join(rows) or "no two of these were seen together"))
        faults = [t for ok, t in run_rules(g, dict({p: dict(src[p]["parts"][p]) for p in CORE}, tags=sorted(want))) if ok is False and "not stated" not in t]
        if faults:
            out.append("   watch    " + " | ".join(faults[:3]))
    out.append("\nTake the kinds of thing, not the things: the subject gives its own picture. Ask of each motion whether it could")
    out.append("happen to that picture in the real world. Build the bet alone first and look. Then record the verdict part by part.")
    return "\n".join(out)


# ------------------------------------------------------------------ check: rules that carry their own test

def value(plan, path):
    v = plan
    for step in path.split("."):
        v = v.get(step) if isinstance(v, dict) else None
    return v


def holds(test, plan):
    """True, False, or None when the plan does not say. A test is data, so a shared rule can never run code."""
    v = value(plan, test["path"])
    if "has" in test:
        return bool(v) == bool(test["has"])
    if v is None:
        return None
    if "min" in test or "max" in test:
        if not isinstance(v, (int, float)) or isinstance(v, bool):
            return None
        return test.get("min", float("-inf")) <= v <= test.get("max", float("inf"))
    text = " ".join(map(str, v)).lower() if isinstance(v, list) else str(v).lower()
    if "one_of" in test:
        return any(str(w).lower() in text for w in test["one_of"])
    if "none_of" in test:
        return not any(str(w).lower() in text for w in test["none_of"])
    return None


def bad_test(t):
    if not isinstance(t, dict) or not isinstance(t.get("path"), str):
        return "a test needs a path"
    extra = set(t) - {"path", "min", "max", "has", "one_of", "none_of", "when", "each"}
    if extra:
        return "a test does not take " + ", ".join(sorted(extra))
    if not set(t) & {"min", "max", "has", "one_of", "none_of"}:
        return "a test needs min, max, has, one_of or none_of"
    if any(k in t and (isinstance(t[k], bool) or not isinstance(t[k], (int, float))) for k in ("min", "max")):
        return "min and max are numbers"
    if any(k in t and not isinstance(t[k], list) for k in ("one_of", "none_of", "when")):
        return "one_of, none_of and when are lists"
    if "each" in t and not isinstance(t["each"], str):
        return "each is the name of a list in the plan"
    return next((bad_test(w) for w in t.get("when", []) if bad_test(w)), None)


def run_rules(g, plan):
    """(ok, text) per test. Where one of the person's own rules speaks about the same thing, an imported rule only advises."""
    want = {str(t).lower().rstrip("s") for t in plan.get("tags", [])}
    rules = rules_for(g, want)
    own = {t["path"] for r in rules if not r.get("from") for t in r.get("tests", [])}
    out = []
    for r in rules:
        for t in r.get("tests", []):
            items = [(plan, "")]
            if t.get("each"):
                items = [(i, "%s: " % (i.get("what") or t["each"])) for i in plan.get(t["each"], []) if isinstance(i, dict)]
            for item, name in items:
                if not all(holds(w, plan) for w in t.get("when", [])):
                    continue
                ok = holds(t, item)
                v = value(item, t["path"])
                limit = ", ".join("%s %s" % (k.replace("_", " "), t[k]) for k in ("min", "max", "one_of", "none_of") if k in t)
                said = "%s%s is %s%s" % (name, t["path"], v if v not in (None, "", []) else "not stated", " (%s)" % limit if limit else "")
                if ok is False and r.get("from") and t["path"] in own:
                    out.append(("advice", "%s %s; your own rule decides" % (r["key"], said)))
                else:
                    out.append((ok, "%s %s" % (r["key"], said)))
    return out


def check(g, plan):
    strange = set()
    plan = dict(plan, **tidy_parts({p: plan[p] for p in PARTS if plan.get(p)}, strange))
    res = run_rules(g, plan)
    bad, open_ = 0, 0
    for ok, text in res:
        word = {True: "ok", False: "FAULT", None: "open", "advice": "advice"}[ok]
        bad += ok is False
        open_ += ok is None
        print("  %-7s%s" % (word, text))
        if ok is False:
            print("         " + g["entries"][text.split(" ")[0]]["rule"])
    seen = pairs(g)
    have = [(p, label(p, plan[p])) for p in PARTS if isinstance(plan.get(p), dict)]
    for (a, x), (b, y) in itertools.combinations(have, 2):
        s = seen.get((a, x, b, y))
        if s and s["score"] < 0:
            bad += 1
            print("  FAULT  %s (%s) with %s (%s) failed before: %s" % (a, x, b, y, ", ".join(s["keys"][:3])))
    if not res:
        print("  no rule with a test applies to these tags")
    print("HOLDS%s. It still has to be looked at." % (", %d open" % open_ if open_ else "") if not bad
          else "%d fault%s: fix before building" % (bad, "" if bad == 1 else "s"))
    return 1 if bad else 0


# ------------------------------------------------------------------ learning

def make_entry(g, kind, row, strange):
    """Check one row and turn it into an entry. Raises ValueError with what is wrong."""
    spec = FIELDS[kind]
    row = {k: v for k, v in row.items() if v not in (None, "")}
    missing = [f for f in spec["need"] if f not in row]
    if missing:
        raise ValueError("%s needs %s" % (kind, ", ".join(missing)))
    extra = set(row) - set(spec["need"]) - set(spec["may"])
    if extra:
        raise ValueError("%s does not take %s" % (kind, ", ".join(sorted(extra))))
    for f, v in row.items():
        if f in ("tags", "applies", "shown_by", "broken_by"):
            if not isinstance(v, list) or not all(isinstance(x, str) for x in v):
                raise ValueError("%s must be a list of words" % f)
        elif f == "tests":
            if not isinstance(v, list):
                raise ValueError("tests must be a list")
        elif f == "private":
            if not isinstance(v, bool):
                raise ValueError("private is true or false")
        elif f != "parts" and not isinstance(v, str):
            raise ValueError("%s must be text" % f)
    e = {"kind": kind}
    e.update({k: v for k, v in row.items() if k not in ("key", "shown_by", "broken_by")})
    if kind != "rule":
        if not isinstance(row["parts"], dict):
            raise ValueError("parts must be an object")
        unknown = set(row["parts"]) - set(PARTS)
        if unknown:
            raise ValueError("unknown part %s (use %s)" % (", ".join(sorted(unknown)), ", ".join(PARTS)))
        e["parts"] = tidy_parts(row["parts"], strange)
        e["tags"] = sorted({str(t).lower() for t in row["tags"]})
    if kind == "build":
        e.setdefault("verdict", "unjudged")
        if e["verdict"] not in VERDICTS:
            raise ValueError("verdict must be one of %s" % ", ".join(VERDICTS))
    if kind == "rule":
        for t in row.get("tests", []):
            if bad_test(t):
                raise ValueError(bad_test(t))
    return e


def add(g, kind, rows, replace=False):
    strange, log = set(), []
    for row in rows:
        e = make_entry(g, kind, row, strange)
        key = safe_key(row.get("key") or row.get("name") or row.get("what") or row["rule"])
        old = g["entries"].get(key)
        if old and (old.get("from") or old["kind"] != kind) and not replace:
            raise ValueError("%s is taken by %s; choose another key" % (key, "an entry from " + old["from"] if old.get("from") else "a " + old["kind"]))
        e.update(key=key, author=(old or {}).get("author") or g["id"], local=(old or {}).get("local") or key, updated=lp.now())
        if old and old.get("from"):
            e.update({"from": old["from"], "edited": True})
        mine = [x for x in g["entries"].values() if x["kind"] == kind and x["key"] != key]
        twin = next((x for x in mine if lp.norm(title(x)) == lp.norm(title(e))), None)
        if twin:
            raise ValueError("this is already in the ledger as %s" % twin["key"])
        near = max(mine, key=lambda x: lp.alike(title(x), title(e)), default=None) if kind != "reference" else None
        if near and lp.alike(title(near), title(e)) >= lp.SIMILAR:
            log.append("  close to %s: %s" % (near["key"], title(near)[:90]))
        g["entries"][key] = e
        for rel in ("shown_by", "broken_by"):
            for other in row.get(rel, []):
                link(g, key, rel, other)
        log.append("%s %s recorded" % (kind, key))
    if strange:
        log.append("new words, not in ledger/vocabulary.json: %s. If one means a word that is there, use that one, or it is counted apart." % "; ".join(sorted(strange)))
    return log


def link(g, rule, rel, entry):
    for k, kinds in ((rule, ("rule",)), (entry, ("reference", "build"))):
        if k not in g["entries"] or g["entries"][k]["kind"] not in kinds:
            raise ValueError("no %s called %s" % (" or ".join(kinds), k))
    x = {"rule": rule, "rel": rel, "entry": entry}
    if not any(all(o[f] == x[f] for f in x) for o in g["edges"]):
        g["edges"].append(x)


def verdict(g, key, word, why, said=None, parts=()):
    e = g["entries"].get(key)
    if not e or e["kind"] != "build":
        raise ValueError("no build called %s. Yours: %s" % (key, ", ".join(of(g, "build")) or "none yet"))
    if word not in VERDICTS:
        raise ValueError("the verdict is one of %s" % ", ".join(VERDICTS))
    for p in parts:
        name, _, v = p.partition("=")
        if name not in e["parts"] or v not in VERDICTS:
            raise ValueError("--part takes one of this build's parts and a verdict, such as title=rejected (parts: %s)" % ", ".join(e["parts"]))
        e["parts"][name]["verdict"] = v
    e.update(verdict=word, because=why, updated=lp.now())
    if said:
        e["said"] = said
    if e.get("from"):
        e["edited"] = True
    open_ = [p for p in e["parts"] if not e["parts"][p].get("verdict")]
    return ["%s: %s" % (key, word)] + (["  not judged by part: %s. For a mixed verdict these teach nothing; ask which part." % ", ".join(open_)]
                                      if word == "mixed" and open_ else [])


# ------------------------------------------------------------------ share and import

META = ("kind", "key", "author", "local", "updated", "from", "edited")


def as_node(e):
    data = {k: v for k, v in e.items() if k not in META}
    if e["kind"] == "rule":
        body = "%s Applies to: %s." % (e["rule"], ", ".join(e["applies"]))
    else:
        body = "%s. Tags: %s. %s. %s" % (e.get("what") or "%s, %s" % (e["name"], e.get("subject", "")), ", ".join(e["tags"]), part_line(e),
                                         ("Verdict: %s. %s" % (e["verdict"], e.get("because", ""))) if e["kind"] == "build" else "Why: " + e["why"])
    return {"kind": NODE_KIND[e["kind"]], "title": title(e), "body": body.strip(), "data": dict(data, type=e["kind"], key=e["key"]),
            "domain": e["kind"] + ("/" + e["author"] if e["kind"] == "build" else ""),
            "confidence": "observed" if e["kind"] == "reference" else "stated",
            "sensitivity": "public" if e["kind"] == "reference" else "internal",
            "updated": e["updated"], "author": e["author"], "local": e["local"]}


def share(g, name, audience, only=None, tags=None, with_imported=False, licence="", note=""):
    """Returns (pack, text to show, problems). Nothing is written here."""
    chosen, left, theirs = [], [], {}
    for e in g["entries"].values():
        if only and e["kind"] not in only:
            continue
        if tags and e["kind"] != "rule" and not set(tags) & set(e.get("tags", [])):
            continue
        if audience == "others" and e.get("private"):
            left.append("%s (private)" % e["key"])
        elif audience == "others" and e.get("from") and not with_imported:
            theirs[e["from"]] = theirs.get(e["from"], 0) + 1
        else:
            chosen.append(json.loads(json.dumps(e)))
    keys = {e["key"]: i for i, e in enumerate(chosen)}
    if audience == "others":
        names = g.get("names", {})
        for i, e in enumerate(chosen):
            e.pop("said", None)                              # their words stay with you; the reason travels
            e = lp.scrub(e, names)
            for f in ("key", "local"):
                if e[f] != chosen[i][f]:
                    e[f] = slug(e[f])
            chosen[i] = e
        note, name = lp.scrub(note, names), lp.scrub(name, names)
    nodes = []
    for e in chosen:
        n = as_node(e)
        if audience == "me":
            n["data"].update({k: e[k] for k in ("from", "edited") if e.get(k)})
        nodes.append(n)
    ids = [lp.node_id(n["kind"], TYPE + "/" + n["domain"], n["title"]) for n in nodes]
    edges = [{"from": ids[keys[x["rule"]]], "to": ids[keys[x["entry"]]], "rel": "depends_on" if x["rel"] == "shown_by" else "contradicts"}
             for x in g["edges"] if x["rule"] in keys and x["entry"] in keys]
    carry = {"name": g["name"], "names": g.get("names", {}), "settled": g["settled"], "packs": g["packs"]}
    pack = lp.write_pack(TYPE, name, audience, g["id"], nodes, edges, licence, note, carry=carry)
    show = ["WOULD LEAVE in \"%s\" for %s: %d entries" % (name, audience, len(nodes))]
    if audience == "me":
        show.append("This holds everything, private builds and names included. It is for the person's own next account, not for posting.")
    for e in chosen:
        show.append("  " + short(e))
        if e["kind"] == "build":
            show += ["      %s: %s" % (f, e[f]) for f in ("because", "keep", "avoid") if e.get(f)]
    left += ["%d entries that came from %s" % (n, p) for p, n in theirs.items()]
    if left:
        show.append("STAYS HERE: " + ", ".join(left))
    problems = []
    if audience == "others":
        faces = [str(v.get("is", "")) for e in chosen if e["kind"] != "rule" for v in e["parts"].values()]
        known = [w for f in faces for w in [f] + f.split(", ")] + [e.get("name", "") for e in chosen]
        builds = [t for e in chosen if e["kind"] != "reference" for _, t in lp.strings({k: e.get(k, "") for k in ("what", "because", "keep", "avoid", "rule")})]
        words = lp.proper_names(builds, known)
        if words:
            show.append("LOOK AT THESE WORDS, they may be names: %s. Keep one out with: ledger.py names \"...\"" % ", ".join(words[:30]))
        problems = sorted({"%s in %s (%s)" % x for n in pack["nodes"] for x in lp.secrets_in({k: n[k] for k in ("title", "body", "data")})})
    return pack, "\n".join(show), problems


def row_of(e):
    """What plan() compares."""
    same = {k: v for k, v in e.items() if k not in META + ("date", "said", "private")}
    n = as_node(e)
    like = {"reference": lambda: e["name"] + " " + title(e), "build": lambda: e["what"], "rule": lambda: e["rule"]}[e["kind"]]()
    return {"id": lp.node_id(n["kind"], TYPE + "/" + n["domain"], n["title"]), "author": e["author"], "local": e["local"],
            "updated": e["updated"], "same": same, "like": like, "group": e["kind"], "edited": e.get("edited"), "entry": e}


def read_entries(pk, g, as_mine):
    strange, rows, ids = set(), [], {}
    for n in pk["nodes"]:
        d = dict(n["data"])
        kind, key = d.pop("type", None), str(d.pop("key", "") or "")
        came, edited = d.pop("from", None), d.pop("edited", None)
        try:
            if kind not in FIELDS or NODE_KIND[kind] != n.get("kind"):
                raise ValueError("not a reference, build or rule")
            e = make_entry(g, kind, d, strange)
            if lp.norm(title(e)) != lp.norm(n["title"]):
                raise ValueError("its content does not match its title")
        except (ValueError, TypeError, AttributeError, KeyError) as exc:
            pk["refused"].append((str(n.get("title", "?"))[:70], [str(exc)]))
            continue
        e.update(key=safe_key(key or title(e)), author=str(n.get("author") or pk["ledger_id"])[:40],
                 local=str(n.get("local") or key)[:60], updated=str(n.get("updated") or "")[:25])
        if not as_mine:
            e["from"] = pk["name"]
            e.pop("said", None)
        elif came:
            e["from"] = str(came)[:60]
            if edited:
                e["edited"] = True
        row = row_of(e)
        if row["id"] in ids:
            continue
        ids[row["id"]] = row
        rows.append(row)
    return rows, strange


def take_in(g, row, key=None):
    e = row["entry"]
    e["key"] = key or free_key(g, e["key"], e.get("from", ""))
    g["entries"][e["key"]] = e
    return e["key"]


def unique_pack_name(g, pk):
    name, i = pk["name"], 2
    while name in g["packs"] and g["packs"][name]["ledger_id"] != pk["ledger_id"]:
        name, i = "%s %d" % (pk["name"], i), i + 1
    return name


def import_pack(g, path, as_mine=False, write=False):
    pk = lp.read_pack(path, TYPE)
    as_mine = as_mine or (pk["for"] == "me" and pk["ledger_id"] == g["id"])
    pk["name"] = unique_pack_name(g, pk)
    rows, strange = read_entries(pk, g, as_mine)
    p = lp.plan([row_of(e) for e in g["entries"].values()], rows, g["settled"])
    text = lp.describe(pk, p, lambda r: short(r["entry"]))
    for r, _ in p["add"] + p["update"]:                      # two sets of rules that cannot both hold
        for t in r["entry"].get("tests", []):
            for mine in of(g, "rule").values():
                for o in mine.get("tests", []):
                    if not mine.get("from") and o["path"] == t["path"] and mine["key"] != r["entry"]["key"] and \
                            (o.get("min", -1e9) > t.get("max", 1e9) or t.get("min", -1e9) > o.get("max", 1e9)):
                        text += "\n  ! %s says otherwise than your rule %s about %s. Yours decides; theirs is shown as advice." % (
                            r["entry"]["key"], mine["key"], t["path"])
    if strange:
        text += "\n  words your ledger does not know yet, counted apart: " + "; ".join(sorted(strange))
    if pk["for"] == "me" and not as_mine:
        text += "\n  This pack was made by its owner for their own next account. If that is you, add --as-mine."
    if not write:
        return text + "\n(nothing changed yet: show this to the person, then run again with --write)"
    if as_mine and not g["entries"] and pk["ledger_id"]:
        g["id"] = pk["ledger_id"]
        g["name"] = str(pk["carry"].get("name") or g["name"])[:60]
    where = {}
    for r, _ in p["add"]:
        where[r["id"]] = take_in(g, r)
    for r, cur in p["update"]:
        keep = cur["entry"]["key"]
        if not cur["entry"].get("from"):
            r["entry"].pop("from", None)
            for f in ("said", "private"):
                if f in cur["entry"]:
                    r["entry"].setdefault(f, cur["entry"][f])
        where[r["id"]] = take_in(g, r, keep)
    for r, cur in p["same"]:
        if cur:
            where[r["id"]] = cur["entry"]["key"]
    waiting = {(x["incoming"]["key"], x["against"]) for x in g["review"]}
    for r, cur, why in p["review"]:
        against = where.get(cur["id"]) or cur["entry"]["key"]
        if (r["entry"]["key"], against) not in waiting:
            g["review"].append({"incoming": r["entry"], "against": against, "why": why, "id": r["id"],
                                "print": lp.fingerprint(r["same"])[:16]})
    for e in pk["edges"]:
        a, b = where.get(e["from"]), where.get(e["to"])
        if a and b and g["entries"][a]["kind"] == "rule" and g["entries"][b]["kind"] != "rule" and e["rel"] in ("depends_on", "contradicts"):
            x = {"rule": a, "rel": "shown_by" if e["rel"] == "depends_on" else "broken_by", "entry": b}
            if not any(all(o[f] == x[f] for f in x) for o in g["edges"]):
                ends = {g["entries"][a].get("from"), g["entries"][b].get("from")}
                came = pk["name"] if not as_mine else ends.pop() if len(ends) == 1 else None
                g["edges"].append(dict(x, **{"from": came}) if came else x)
    if as_mine:
        c = pk["carry"]
        for f in ("names", "packs"):
            if isinstance(c.get(f), dict):
                g[f] = dict(c[f], **g[f])
        g["settled"] += [s for s in c.get("settled", []) if s not in g["settled"]]
    else:
        g["packs"][pk["name"]] = {"ledger_id": pk["ledger_id"], "at": lp.now()[:10], "licence": pk["licence"]}
    if p["review"]:
        text += "\nDecide the open ones with: ledger.py review"
    return text + "\nwritten"


def review(g, n=None, choice=None):
    if n is None:
        if not g["review"]:
            return "nothing to decide"
        out = []
        for i, x in enumerate(g["review"], 1):
            inc, cur = x["incoming"], g["entries"].get(x["against"])
            out.append("%d. %s" % (i, x["why"]))
            for who, e in (("yours ", cur), ("theirs", inc)):
                if e:
                    out.append("   %s (%s) %s%s" % (who, e.get("from", "own"), short(e), "\n           " + (part_line(e) if e["kind"] != "rule" else "tests %s" % json.dumps(e.get("tests", [])))))
            if inc["kind"] == "reference" and cur and str(inc.get("seen", "")).startswith("measured") and not str(cur.get("seen", "")).startswith("measured"):
                out.append("   theirs was measured in a browser, yours was not")
        return "\n".join(out + ["Decide: ledger.py review N mine|theirs|both"])
    if not 1 <= n <= len(g["review"]) or choice not in ("mine", "theirs", "both"):
        raise ValueError("review N mine|theirs|both, with N from the list")
    x = g["review"].pop(n - 1)
    g["settled"].append([x["id"], x["print"]])
    inc, cur = x["incoming"], g["entries"].get(x["against"])
    if choice == "theirs" and cur:
        inc = dict(inc, key=cur["key"], edited=True)
        g["entries"][cur["key"]] = inc
    elif choice != "mine":
        inc["key"] = free_key(g, inc["key"], inc.get("from", ""))
        g["entries"][inc["key"]] = inc
    return "settled: %s. It will not be asked again." % choice


def forget(g, name):
    if name not in g["packs"]:
        raise ValueError("no pack called %s. Imported: %s" % (name, ", ".join(g["packs"]) or "none"))
    gone = [k for k, e in g["entries"].items() if e.get("from") == name and not e.get("edited")]
    kept = [k for k, e in g["entries"].items() if e.get("from") == name and e.get("edited")]
    for k in gone:
        del g["entries"][k]
    g["edges"] = [x for x in g["edges"] if x.get("from") != name and x["rule"] in g["entries"] and x["entry"] in g["entries"]]
    g["review"] = [x for x in g["review"] if x["incoming"].get("from") != name and x["against"] in g["entries"]]
    del g["packs"][name]
    return "%d entries from %s taken out%s" % (len(gone), name, "; kept because you changed them: " + ", ".join(kept) if kept else "")


# ------------------------------------------------------------------ memory file

def bundled():
    out = {}
    for f in sorted((HERE / "packs").glob("*.json")):
        out[lp.read_pack(f, TYPE)["name"]] = f
    return out


def to_memory(g, prefix):
    """One line per entry. Entries of a pack that ships with this skill are not written, only the pack's name."""
    here = bundled()
    line = lambda kind, obj: prefix + json.dumps({kind: obj}, ensure_ascii=False, separators=(",", ":"))
    out = [line("ledger", {"id": g["id"], "name": g["name"], "names": g["names"], "packs": g["packs"], "settled": g["settled"]})]
    skip = {k for k, e in g["entries"].items() if e.get("from") in here and not e.get("edited")}
    for k, e in g["entries"].items():
        if k not in skip:
            usual = {"author": g["id"], "local": k}          # left out when it is what anyone would assume
            out.append(line(e["kind"], {f: v for f, v in e.items() if f != "kind" and usual.get(f) != v}))
    links = {}
    for x in g["edges"]:
        if x.get("from") not in here:
            links.setdefault((x["rule"], x.get("from", "")), {}).setdefault(x["rel"], []).append(x["entry"])
    out += [line("links", dict({"rule": k[0]}, **dict(v, **({"from": k[1]} if k[1] else {})))) for k, v in links.items()]
    out += [line("open", x) for x in g["review"]]
    return "\n".join(out) + "\n"


def from_memory(text):
    g, rows = empty(), []
    for raw in text.splitlines():
        m = re.match(r"^\s*(?:-\s*)?(?:\[\w+\]\s*)?(\{.*\})\s*$", raw)
        if m:
            try:
                rows.append(json.loads(m.group(1)))
            except ValueError:
                raise ValueError("a line is damaged and was not read: %s..." % raw[:80])
    if not rows:
        raise ValueError("no ledger lines in this file")
    for r in rows:
        if "ledger" in r:
            g.update({k: r["ledger"][k] for k in ("id", "name", "names", "packs", "settled") if k in r["ledger"]})
    here = bundled()
    for name in [n for n in g["packs"] if n in here]:
        import_pack(g, here[name], write=True)
    for r in rows:
        kind = next(iter(r))
        if kind in FIELDS:
            e = dict({"author": g["id"], "local": r[kind]["key"]}, **r[kind])
            g["entries"][e["key"]] = dict(e, kind=kind)
    for r in rows:
        x = r.get("links", {})
        for rel in ("shown_by", "broken_by"):
            for entry in x.get(rel, []):
                if x["rule"] in g["entries"] and entry in g["entries"]:
                    g["edges"].append(dict({"rule": x["rule"], "rel": rel, "entry": entry}, **({"from": x["from"]} if x.get("from") else {})))
        if "open" in r:
            g["review"].append(r["open"])
    return g


# ------------------------------------------------------------------ Atlas Mapper

def to_atlas(g, out):
    """One page per design and a concept per typeface, picture, motion, colour and subject, so the chart joins them."""
    out = Path(out)
    (out / "designs").mkdir(parents=True, exist_ok=True)
    for old in (out / "designs").glob("*.md"):
        old.unlink()
    concepts, names, count = {}, [], {}
    for e in looks(g):
        facts = ["tag %s." % t for t in e["tags"]] + ["%s is %s." % (p, label(p, v)) for p, v in e["parts"].items()]
        for f in facts:
            count[f] = count.get(f, 0) + 1
        mark = e.get("verdict", "studied")
        body = ["# %s" % (e.get("name") or e["what"]), ""] + ["- The design, %s" % f for f in facts] + \
               ["- Verdict is %s: %s" % (mark, e.get("because") or e.get("why") or "no reason noted")]
        (out / "designs" / (e["key"] + ".md")).write_text("\n".join(body) + "\n", encoding="utf-8")
        names.append("%s=%s" % (e["key"], out / "designs" / (e["key"] + ".md")))
    for f, n in sorted(count.items()):
        if n > 1:                                            # what only one design has joins nothing
            concepts[f[:-1].replace("tag ", "").replace(" is ", ": ")] = ["re:The design, %s" % re.escape(f)]
    (out / "concepts.json").write_text(json.dumps({"concepts": concepts}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return "%d designs, %d things two or more of them share\npython3 atlas.py map %s --concepts %s --min-count 1 --out %s" % (
        len(names), len(concepts), " ".join(names), out / "concepts.json", out / "atlas")


def stats(g):
    own = [e for e in g["entries"].values() if not e.get("from")]
    n = lambda es, k: sum(1 for e in es if e["kind"] == k)
    judged = [e for e in of(g, "build").values() if e.get("verdict") != "unjudged"]
    return "\n".join([
        "%s (%s)" % (g["name"], g["id"]),
        "  yours     %d references, %d builds, %d rules" % tuple(n(own, k) for k in ("reference", "build", "rule")),
        "  in all    %d references, %d builds, %d rules" % tuple(len(of(g, k)) for k in ("reference", "build", "rule")),
        "  verdicts  " + (", ".join("%d %s" % (sum(1 for e in judged if e["verdict"] == v), v) for v in VERDICTS[:3]) if judged else "none yet"),
        "  packs     " + (", ".join(g["packs"]) or "none"),
        "  to decide %d" % len(g["review"])])


# ------------------------------------------------------------------ command line

def main(argv=None):
    for s in (sys.stdout, sys.stderr):
        if hasattr(s, "reconfigure"):
            s.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--home", default=os.environ.get("DESIGN_LEDGER_HOME", "~/.design-ledger"))
    sub = ap.add_subparsers(dest="cmd", required=True)

    def cmd(name, *args):
        s = sub.add_parser(name)
        for a in args:
            names, kw = (a, {}) if isinstance(a, str) else a
            s.add_argument(*([names] if isinstance(names, str) else names), **kw)
    flag = {"action": "store_true"}
    cmd("init", ("--starter", flag), ("--name", {"default": "my design ledger"}), ("--force", flag))
    cmd("search", "brief", ("--budget", {"type": int, "default": 2600}))
    cmd("match", "brief")
    cmd("mix", "brief", ("--n", {"type": int, "default": 3}))
    cmd("check", "plan")
    cmd("add", ("kind", {"choices": list(FIELDS)}), "file", ("--replace", flag))
    cmd("verdict", "key", ("word", {"choices": VERDICTS[:3]}), "why", ("--said", {}), ("--part", {"action": "append", "default": []}))
    cmd("link", "rule", ("rel", {"choices": ["shown", "broken"]}), "entry")
    cmd("names", ("name", {"nargs": "?"}), ("--as", {"dest": "label", "default": "the client"}), ("--remove", flag))
    cmd("private", "key", ("--off", flag))
    cmd("share", ("--name", {"required": True}), ("--for", {"dest": "audience", "choices": ["others", "me"], "required": True}),
        ("--only", {"help": "references,builds,rules"}), ("--tag", {"action": "append"}), ("--with-imported", flag),
        ("--licence", {"default": ""}), ("--note", {"default": ""}), ("--write", {"metavar": "FILE"}))
    cmd("import", "pack", ("--as-mine", flag), ("--write", flag))
    cmd("review", ("n", {"nargs": "?", "type": int}), ("choice", {"nargs": "?", "choices": ["mine", "theirs", "both"]}))
    cmd("packs")
    cmd("forget", "pack")
    cmd("memory", ("--out", {}), ("--prefix", {"default": "- "}))
    cmd("load", "file", ("--force", flag))
    cmd("atlas", ("--out", {"default": "design-atlas-map"}))
    cmd("stats")
    cmd("show", "key")
    a = ap.parse_args(argv)
    store = Store(a.home)
    try:
        return run(a, store)
    except (ValueError, OSError) as exc:
        print("not done: %s" % exc, file=sys.stderr)
        return 1


def run(a, store):
    if a.cmd in ("init", "load") and store.path.exists() and not a.force:
        raise ValueError("a ledger exists at %s (--force replaces it)" % store.path)
    if a.cmd == "init":
        g = empty(a.name)
        if a.starter:
            for f in bundled().values():
                import_pack(g, f, write=True)
        store.save(g)
        print("design ledger created at %s\n%s" % (store.path, stats(g)))
        return 0
    if a.cmd == "load":
        g = from_memory(Path(a.file).read_text(encoding="utf-8"))
        store.save(g)
        print(stats(g))
        return 0
    g = store.load()
    out, save = "", False
    if a.cmd == "search":
        out = search(g, a.brief, a.budget)
    elif a.cmd == "match":
        out = "\n".join(match_lines(g, brief_words(a.brief), 5)) or "nothing in the ledger yet"
    elif a.cmd == "mix":
        out = mix(g, a.brief, a.n)
    elif a.cmd == "check":
        return check(g, json.loads(Path(a.plan).read_text(encoding="utf-8")))
    elif a.cmd == "add":
        rows = json.loads(sys.stdin.read() if a.file == "-" else Path(a.file).read_text(encoding="utf-8"))
        out, save = "\n".join(add(g, a.kind, rows if isinstance(rows, list) else [rows], a.replace)), True
    elif a.cmd == "verdict":
        out, save = "\n".join(verdict(g, a.key, a.word, a.why, a.said, a.part)), True
    elif a.cmd == "link":
        link(g, a.rule, a.rel + "_by" if a.rel == "shown" else "broken_by", a.entry)
        out, save = "linked", True
    elif a.cmd == "names":
        if a.name and a.remove:
            g["names"].pop(a.name, None)
        elif a.name:
            g["names"][a.name] = a.label
        out, save = "\n".join("%s -> %s" % kv for kv in g["names"].items()) or "no names yet", bool(a.name)
    elif a.cmd == "private":
        if a.key not in of(g, "build"):
            raise ValueError("no build called %s" % a.key)
        g["entries"][a.key].pop("private", None)
        if not a.off:
            g["entries"][a.key]["private"] = True
        out, save = "%s %s" % (a.key, "may leave" if a.off else "never leaves in a pack for others"), True
    elif a.cmd == "share":
        only = {k.strip().rstrip("s") for k in a.only.split(",")} if a.only else None
        if only and only - set(FIELDS):
            raise ValueError("--only takes references, builds, rules")
        pack, out, problems = share(g, a.name, a.audience, only, a.tag, a.with_imported, a.licence, a.note)
        if problems:
            print(out)
            raise ValueError("this must not leave: " + "; ".join(problems))
        if a.write:
            Path(a.write).write_text(json.dumps(pack, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
            out += "\nwritten to " + a.write
        else:
            out += "\n(nothing written yet: let the person read this, then run again with --write FILE)"
    elif a.cmd == "import":
        out, save = import_pack(g, a.pack, a.as_mine, a.write), a.write
    elif a.cmd == "review":
        out, save = review(g, a.n, a.choice), a.n is not None
    elif a.cmd == "packs":
        out = "\n".join("%s  imported %s  %d entries%s" % (k, v["at"], sum(1 for e in g["entries"].values() if e.get("from") == k),
                                                          "  " + v["licence"] if v.get("licence") else "") for k, v in g["packs"].items()) or "no packs imported"
    elif a.cmd == "forget":
        out, save = forget(g, a.pack), True
    elif a.cmd == "memory":
        out = to_memory(g, a.prefix)
        if a.out:
            Path(a.out).write_text(out, encoding="utf-8")
        size = len(out.encode("utf-8"))
        out = "%d lines, %d bytes%s%s" % (out.count("\n"), size, " written to " + a.out if a.out else "",
                                         ". Close to what one memory file holds: keep old references in a pack file instead" if size > MEMORY_LIMIT else "") if a.out else out.rstrip("\n")
    elif a.cmd == "atlas":
        out = to_atlas(g, a.out)
    elif a.cmd == "stats":
        out = stats(g)
    elif a.cmd == "show":
        if a.key not in g["entries"]:
            raise ValueError("no entry called %s" % a.key)
        out = json.dumps(g["entries"][a.key], indent=1, ensure_ascii=False)
    if save:
        store.save(g)
    print(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
