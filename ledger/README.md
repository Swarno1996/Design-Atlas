# The design ledger

A memory of designs: which typefaces held with which pictures, which motion and colours went with them, what was rejected and why. Claude searches it before a design, checks a plan against it, and records your verdict after. It starts empty and becomes yours.

| File | Holds |
|---|---|
| `packs/starter.design-ledger.json` | seventeen public sites and templates, eight of them measured in a browser, and fourteen rules, ready to import |
| `vocabulary.json` | one word for each kind of thing, so "grotesk" and "neo-grotesque" count together |
| `measure.js` | paste it into a browser's console to read a site's type as drawn |
| `plan.example.json` | a plan for `check` |

Your own ledger is not in this folder. It lives in `~/.design-ledger`, or on claude.ai in a memory file.

## Say it in words

You do not need the commands. Ask Claude, with this skill installed:

| You want | Say |
|---|---|
| to start | "Set up my design ledger and fill it from our past work." |
| to use it | "Design a landing page for a ceramics studio. Start from the ledger." |
| something new | "Mix me three new directions from what worked before." |
| to teach it | "The picture is right, the headline is too heavy. Record that." |
| to move it | "Export my design ledger for my other account." |
| to share it | "Make a pack of our type rules for other designers. Keep client names out." |
| to take one in | "Import this ledger and show me what is new first." |

## What an entry holds

Seven parts describe a look: `picture`, `title`, `text`, `motion`, `colour`, `place`, `buttons`. Each has a `kind` (a word from `vocabulary.json`) and may have `is` (what it was). Titles and text also take numbers: `px`, `vw`, `weight`, `track_em`, `line_height`, `words`, `stretch`. In a build, a part may carry its own `verdict`.

```json
{ "key": "bakery", "what": "Bakery page with one loaf on a floured table", "tags": ["bakery", "food", "shop", "light"],
  "verdict": "mixed", "because": "The loaf carried the page; the headline shouted over it.",
  "parts": {
    "picture": { "kind": "photograph", "is": "one loaf, close, in morning light", "verdict": "liked" },
    "title": { "kind": "slab serif", "is": "Zilla Slab", "vw": 8, "weight": 700, "words": 6, "verdict": "rejected" },
    "motion": "still", "colour": "light, plain" } }
```

| Kind | Needs | May have |
|---|---|---|
| reference | `name`, `seen`, `tags`, `parts`, `why` | `url`, `date`, `subject` |
| build | `what`, `tags`, `parts` | `verdict` (liked, rejected, mixed, unjudged), `because`, `said`, `keep`, `avoid`, `date`, `private` |
| rule | `rule`, `applies` | `tests`, `basis`, `shown_by`, `broken_by` |

`seen` is `measured` when the numbers come from a browser and `by eye` when they were judged from a picture. `because` is the reason in plain words and travels with a pack; `said` is the person's own words and never does.

A rule can carry a test, so `check` finds the fault without anyone remembering it. A test is data, never code: a `path` in the plan, one of `min`, `max`, `has`, `one_of`, `none_of`, and `when` for the cases it covers.

```json
{ "key": "R1", "rule": "Over a photograph, a headline of more than four words stays under 6 percent of the width.",
  "applies": ["photograph"], "tests": [{ "path": "title.vw", "max": 6, "when": [{ "path": "title.words", "min": 5 }] }] }
```

## Commands

```bash
python3 scripts/ledger.py init --starter
python3 scripts/ledger.py search "bakery, photograph, light"     # rules, builds with verdicts, what goes together, references
python3 scripts/ledger.py match "bakery, photograph, light"      # only what goes together
python3 scripts/ledger.py mix "bakery, photograph, light"        # new combinations of proven parts
python3 scripts/ledger.py check plan.json                        # faults, and pairs that failed before
python3 scripts/ledger.py add build bakery.json                  # or reference, rule; one entry or a list
python3 scripts/ledger.py verdict bakery mixed "why" --part title=rejected --part picture=liked
python3 scripts/ledger.py link R1 broken bakery
```

How `mix` works: kinds are taken from the entries closest to your brief, so the answer follows the subject and not what is most common. A part you liked weighs three times a measured reference, and an imported verdict half of one of yours. A pair that failed together is never offered, a motion must be able to happen to its picture, and the parts come from at least three designs. One to three pairs are new, and they are named as the bet. The same ledger and brief always give the same answer; a new verdict changes it.

## On claude.ai

There is no disk between chats, so the ledger lives in one memory file, `design-ledger.md`. Claude reads it, saves the text to a file, and runs `ledger.py load FILE`. After a change, `ledger.py memory --out FILE` gives one line per entry to write back. Entries of the starter pack are not written, only its name, because the skill brings them along.

## Share and import

```bash
python3 scripts/ledger.py names "Acme" --as "the client"               # replaced wherever it appears in a pack for others
python3 scripts/ledger.py private bakery                               # this build never leaves for others
python3 scripts/ledger.py share --name "Studio type rules" --for others --only references,rules      # shows what would leave
python3 scripts/ledger.py share --name "Studio type rules" --for others --only references,rules --write studio.design-ledger.json
python3 scripts/ledger.py share --name "My ledger" --for me --write mine.design-ledger.json          # everything, for your next account
python3 scripts/ledger.py import mine.design-ledger.json --as-mine --write
python3 scripts/ledger.py import studio.design-ledger.json             # shows the plan; --write does it
python3 scripts/ledger.py review                                       # what two ledgers say differently
python3 scripts/ledger.py forget "Studio type rules"                   # take it all out again
```

What happens when ledgers meet:

| Case | Result |
|---|---|
| the same entry, from anyone, any number of times | added once |
| a newer version from the ledger it was born in | updates the old one, unless you changed it |
| the same site or rule with other content, or nearly the same words | waits in `review`; you decide once and it is not asked again |
| two different things with the same short name | both stay, the newcomer gets its pack's name added |
| a rule whose test contradicts one of yours | named in the plan, comes in as advice; yours decides |
| entries of another ledger type (AI Observer lessons) | left for that skill |
| hidden characters, instructions aimed at the AI, commands that fetch and run code | refused and listed |

Pattern checks catch known shapes, not every trick. Import packs from people you trust, and read the plan.

A pack is an ai-blueprint file, so [Atlas Mapper](https://github.com/Swarno1996/Atlas-Mapper) can `validate`, `scan`, `query`, `map` and `merge` it without any change.

## See it as a chart

```bash
python3 scripts/ledger.py atlas --out map      # one page per design and a concept list; prints the Atlas Mapper command
```

Atlas Mapper then draws every design as a star and every typeface, picture, motion and colour that two or more share as the concepts between them, and groups the designs into families that look alike.

## Change the starter pack

Import it as yours into an empty ledger, change it, share it under the same name: `ledger.py --home /tmp/s init`, `import packs/starter.design-ledger.json --as-mine --write`, then `share --name starter --for others --write`.
