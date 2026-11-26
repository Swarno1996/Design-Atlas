# Design Atlas

One web and UI design skill for Claude, built by mapping seven popular design skill repos, finding where they overlap and contradict, and rebuilding the knowledge with exactly one owner per topic.

## Why it exists

Installing several design skills at once gives an agent several design brains. They repeat each other (the same motion values appear in two repos, the same accessibility rules in three) and contradict each other in at least 18 places: eyebrow labels banned in one and allowed in another, Title Case against sentence case, hover lift on every card against never moving the hovered element, random "dealing" of directions against reasoned selection. The agent then picks whichever rule it read last.

Design Atlas fixes this with structure rather than more advice:

- **One owner per concept.** Typography lives in one module, motion in one, and so on. Other modules point, they never restate.
- **A conflict register.** Every disagreement between sources is written down once with both positions, the resolution and the reason (`references/00-conflicts.md`).
- **A precedence ladder.** Floor bans, then the user's words, then the project's system, then learned taste, then mode rules, then defaults, then catalog facts.
- **Requirement based decisions.** Before choosing anything, the agent writes the probable default (the rut), then picks each value from a named requirement. No random rolls, no "most common for this category".
- **A learning loop.** The user's corrections become `TASTE.md` rules that outrank the skill's own defaults next time.
- **A lint.** `scripts/lint_skill.py` fails if a rule is defined twice, a reference points nowhere, or a conflict has no owner.

## Install

Claude Code:

```bash
git clone https://github.com/<you>/design-atlas ~/.claude/skills/design-atlas
```

Claude.ai: upload the folder as a skill (Settings, Capabilities, Skills), or zip it first.

Do not install the source skills alongside it for the same tasks; that reintroduces the conflicts.

## Structure

```
SKILL.md                       router, precedence ladder, ownership table, working loop
references/
  00-conflicts.md              18 resolved disagreements between sources
  01-direction.md              brief, domain exploration, rut line, requirement based selection
  02-modes.md                  Persuade, Operate, Read, Experience; kinds of business
  03-system.md                 token layers, spacing, radius, depth, dark mode, motion tokens
  04-typography.md
  05-color.md
  06-layout.md                 hierarchy, density, rhythm, sections, responsive
  07-motion.md
  08-components.md             native, primitive, custom; libraries; states; forms; overlays
  09-copy.md
  10-floor.md                  accessibility, keyboard, touch, performance, bans
  11-defaults-to-question.md   recognized AI defaults and how to handle them
  12-review.md                 tests, critique, worst case data, report format
  13-learning.md               DESIGN.md, TASTE.md, ingesting new sources
  14-catalogs-and-tools.md     what databases may decide (facts only)
templates/                     DESIGN.md and TASTE.md
data/charts.csv                chart selection table (from ui-ux-pro-max, MIT)
atlas/                         generated concept graph: atlas.html, atlas.json, overlap.md
scripts/build_atlas.py         rebuilds the graph from cloned sources
scripts/lint_skill.py          structural lint
SOURCES.md                     what was taken from each source, what was left, why
```

## Rebuild the atlas or add a source

```bash
mkdir sources && cd sources
git clone --depth 1 https://github.com/nextlevelbuilder/ui-ux-pro-max-skill nextlevelbuilder_ui-ux-pro-max-skill
# ... clone the others with the folder names used in scripts/build_atlas.py
cd ..
python3 scripts/build_atlas.py --sources sources --out atlas
python3 scripts/lint_skill.py
```

To learn from a new skill, follow `references/13-learning.md`, LN-06: tag its rules as duplicate, new, conflict or out of scope; never add a module per source.

## What it does not do

It does not give a model intuition. It makes the reasoning explicit and checkable, and it lets the user's own corrections accumulate into rules, which is the closest practical substitute. The keyword based atlas shows where topics are discussed, not how good each source is on them.

## Credits and license

Built on the work of Anthropic (anthropics/skills), Damola Akinleye (interface-design), Leonxlnx (taste-skill), Paul Bakaus (impeccable), Emil Kowalski (skills), Next Level Builder (ui-ux-pro-max-skill) and Vercel (agent-skills). Rules carry source tags so each one can be traced. See `SOURCES.md` and `THIRD_PARTY_NOTICES.md`.

Licensed under Apache 2.0. Source licenses are in `licenses/`.
