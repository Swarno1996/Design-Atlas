<p align="center">
  <img src="assets/atlas-chart.jpg" alt="Design Atlas drawn as an old sea chart: sixteen territories, from the Reference Point where every voyage starts, through Direction and the Signature lighthouse, to the Floor in the south, with the working loop marked as a red voyage line" width="100%" />
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-Apache%202.0-2a2018?style=flat" alt="Apache 2.0" /></a>
  &nbsp;
  <a href="CHANGELOG.md"><img src="https://img.shields.io/badge/version-0.8.1-9a2a1c?style=flat" alt="Version 0.8.1" /></a>
  &nbsp;
  <img src="https://img.shields.io/badge/for-Claude-2a2018?style=flat" alt="A skill for Claude" />
</p>

**Design Atlas** is a web and interface design skill for Claude. It covers websites, landing pages, dashboards, app screens, components, motion, video, 3D and shader effects, and design systems, with one rule per topic and 215 rules in all, so Claude never has to choose between competing instructions. Every design starts from a reference point, and from a **design ledger** that remembers what worked before.

## Why it exists

Ask a model for a website and you get the average of every website it has seen. The fonts are the usual ones, the palette is the usual palette, and the page could belong to anyone. Design Atlas works against that pull.

A person designs from references: things they have seen, words that carry a feeling, a place, a game. A model has none of its own, so Design Atlas makes the **reference point** the first step. You bring an idea or a site and a few words and works to look at. Claude studies each reference in a real browser and turns it into mechanisms you can point to on the page.

Then Claude finds the **signature**: the place where a reference meets what the product actually does. Finally the design has to pass the **replication test**. Swap in a competitor's name and logo, and if the page still works for them, it goes back to the drawing board.

## How to work with it

1. **Bring** an idea, or the site or project you want to improve.
2. **Claude reviews it** and states in two or three lines what it is for and for whom. Correct it if it is wrong.
3. **Say what to keep.** If you like the current layout, colours or first screen, say so; improving means keeping them.
4. **Give the reference point:** three to five words (for example *underground, echo, river at night*) and a few sites or works to look at (for example lusion.co, peachweb.io).
5. **Claude studies the references**, writes a table of what each one becomes on the page, prototypes the risky part, builds in a draft and reviews the result against your references.
6. **Accept or reject.** Both are recorded with your reason in `TASTE.md`, `REFERENCES.md` and your design ledger, so the next session, or another Claude account, continues in your taste.

## The design ledger

Rules tell Claude how to design. The ledger tells it what happened when it did: which typefaces held with which pictures, which motion and colour went with them, what was rejected and why. Claude searches it before a design, checks the plan against it, and records your verdict after, part by part. "The picture is right, the headline shouts" teaches it two things.

| Say | What happens |
|---|---|
| "Set up my design ledger and fill it from our past work." | Claude goes through your past chats, memory and project files, shows you a list of designs with the verdicts you gave, and adds what you confirm. |
| "Design a page for a ceramics studio. Start from the ledger." | The closest references and builds, what held, what failed and the rules that apply come first. |
| "Mix me three new directions." | Parts that held in different designs are joined into combinations nobody has tried. Each names its bet: the pair that is new. |
| "Export my ledger for my other account." | One file. Import it there and Claude starts from what it already knew. |
| "Make a pack of our type rules for others." | Only what you approve leaves. Private builds, client names and your own quoted words stay. |
| "Import this ledger." | You see a plan first. Known entries are added once, contradictions wait for you, and a whole pack can be taken out again. |

The ledger starts empty, with an optional starter pack: seventeen public sites and templates, eight of them measured in a browser, and fourteen rules. Nobody else's taste is in it. A studio can publish a pack of its own knowledge, and anyone with this skill can import it.

It works with [Atlas Mapper](https://github.com/Swarno1996/Atlas-Mapper): every pack is a file Atlas Mapper can check, query and merge, and `ledger.py atlas` turns a ledger into a chart that joins designs through the typefaces, pictures and motion they share. Lessons from [AI Observer](https://github.com/Swarno1996/AI-Observer) travel in the same format without mixing with design knowledge. Everything else is in [`ledger/README.md`](ledger/README.md).

## The territories

Every topic lives in exactly one module. Other modules may point to it, never restate it.

| | Territory | What it decides |
|---|---|---|
| 00 | Reference point | what the site is for, what stays, the words and works to answer to, how they become the design |
| 01 | Direction | the brief, the subject's world, three candidate directions, the choice |
| 02 | Modes | persuade, operate, read or show; what each surface is allowed |
| 03 | System | tokens, spacing, radius, depth, dark mode |
| 04 | Type | typefaces, scale, measure, numerals |
| 05 | Colour | palette strategy, roles, OKLCH, contrast, colour through a 3D renderer |
| 06 | Layout | focal point, hierarchy, density, sections, footage behind text, responsive |
| 07 | Motion | whether to animate, easing, springs, moments, reduced motion |
| 08 | Components | native, primitive or custom; states; forms; overlays |
| 09 | Copy | labels, errors, empty states, voice |
| 10 | The Floor | accessibility, keyboard, touch, performance, canvas, WebGL and video budgets, third party code checks, honesty: nothing overrides it |
| 11 | Defaults | the patterns that make design look generated, and how to question them |
| 12 | Review | real browser checks with Playwright, the finish gate, critique |
| 13 | Learning | `DESIGN.md`, `TASTE.md`, the design ledger, turning your corrections into rules, checking and adding new sources |
| 14 | Catalogs | databases and tools: facts to look up, never a direction |
| 15 | Signature | difference, non-replication, hand-made qualities, glass and gradients only when a reference earns them |

<p align="center">
  <img src="assets/trade-routes.jpg" alt="Plate II, the trade routes: the sixteen modules as seals on a circle, connected by inked routes whose weight shows how often one module refers to another" width="100%" />
</p>

The plate above is counted from the skill's own files: every route is a real cross reference between two modules. The red routes lead to the Signature, which is the module the rest of the skill now answers to.

## The way through

1. **Read what exists.** `DESIGN.md`, `TASTE.md`, `REFERENCES.md`, tokens, components, the live site. Decisions already made are not remade.
2. **State the purpose and what stays.**
3. **Get the reference point** and study it in a real browser. Search the ledger for what held with something like it.
4. **Name the rut.** Write down the design you would make without thinking. It stays only if a requirement earns it.
5. **Find the signature** where a reference meets the product's function, and run the replication test on the plan.
6. **Prototype the risky part alone**, then build in a draft on the floor, with the project's own components.
7. **Look in a real browser** at 1440, 1024, 768, 390 and 320, in light and dark, with reduced motion and forced colours, and again after a minute.
8. **Pass the finish gate**, then present honestly: what is unique, what is common, what was not checked.
9. **Learn.** What you accept, reject and correct goes into the ledger and becomes rules that beat every default next time.

When two instructions collide, the higher one wins: the floor, then your own words, then the project's system, then your learned taste, then the mode, then the defaults, then the catalogs.

## Where the rules come from

<p align="center">
  <img src="assets/sources-chart.jpg" alt="Plate III, the sources: the eighteen design repositories behind Design Atlas as great stars on the rim of a celestial chart, grouped into five families under watercolour washes (design craft, 3D and WebGL, glass, browser testing, moving gradients), with fifty seven concepts as small stars and the two shared by nearly all in red" width="100%" />
</p>

Eighteen design repositories, mapped by [Atlas Mapper](https://github.com/Swarno1996/Atlas-Mapper): 20,097 lines tagged with 57 concepts. Thirteen of them cover the same craft and overlap the most. The other five each bring something the craft sources do not: 3D and WebGL (react-three-fiber, liquid-logo), glass (liquid-glass-react), moving gradients (shadergradient) and a real browser (Playwright). Seventeen of the eighteen speak of avoiding default design, and seventeen of depth, shadow and border; in the Atlas each of those topics has one owner module. The live chart is in [`sources-map/`](sources-map/).

### What each newer source added

Every source was mapped against the Atlas with Atlas Mapper first; only rules the Atlas did not already hold were added, each to the module that owns its topic.

| Source | Added |
|---|---|
| Hallmark | building the page from the visitor's job and the category's anatomy (LY-14); the material inventory, real, pictures and absent (DR-11); real brands from their own sources (DR-12); page invariants (LY-15); layout safety floor (FL-20 to FL-23); hero copy limits; a fresh reviewer and a verification budget (RV-13, RV-14) |
| unslop | deciding how much to change before changing (RP-11); the refinement pass order (RV-15); chart and stat card hierarchy; small copy rules (CP-11); looping motion as a default to question (DQ-28); richness in one or two moments |
| hairline | rules for pointer reactive figures (MO-16); its figures as an imagery source |
| 21st MCP | component marketplace use and adapting catalog parts (CM-12, CT-09); choosing from a catalog by evidence (CM-12); new patterns in the use layer need references (SG-05); proof kept apart from taste in reviews (RV-06); `21st review` as a detector (CT-05) |
| Astryx | working inside an agent ready design system: templates first, no raw elements or hard coded values at delivery (CM-12, CT-09) |
| Playwright | real browser verification and the finish gate (RV-11, RV-12) |
| react-three-fiber | the budget for canvas and 3D scenes: on demand rendering, pixel ratio, draw calls, staged loading, frame time (FL-24); colour through a 3D renderer (CO-09) |
| liquid-glass-react | glass that refracts instead of blurring, its fallback and its legibility (SG-10) |
| shadergradient | shader gradients built from the palette and saved as one string (SG-10); decorative canvas, still fallback, pause and off screen unmount (FL-24) |
| liquid-logo | a liquid mark made from the real logo, exported as video or a still where WebGL cannot run (SG-10) |
| MotionSites web builder | footage and photographs behind text (LY-16); the floor for background video: autoplay, poster, no white flash, off screen pause, encoding, loop seams, scrubbing (FL-25); height queries for short laptops (LY-08); an early screenshot for the first paint (RV-11); writing a prompt for an AI builder (RP-08); releasing entrance transforms (MO-06); a touch alternative for a pointer signature (MO-11); its technique recipes as vocabulary (CT-05) |

## Install

**Claude Code**

```bash
git clone https://github.com/Swarno1996/Design-Atlas ~/.claude/skills/design-atlas
```

For the browser checks, add Playwright CLI once: `npm install -g @playwright/cli@latest`.

**Claude.ai and the Claude apps**

Download this repo as a ZIP (Code, Download ZIP) and upload it under Settings, Capabilities, Skills.

## Use

Ask for design work in your own words:

- "Build a landing page for a ceramics studio in Porto that runs weekend classes."
- "This site looks like every other AI site. Make it ours."
- "Redesign the settings page; it feels cluttered."
- "Review this dashboard in a real browser and tell me what breaks."
- "Make a design system for this project and save it."
- "Set up my design ledger and fill it from our past work."

## Contents

```
SKILL.md              how Claude routes a request and works through it
references/00 to 15   one module per territory
templates/            DESIGN.md, TASTE.md and REFERENCES.md
ledger/               the starter pack, the vocabulary and how the ledger works
scripts/ledger.py     search, mix, check, record, share and import (Python standard library)
tests/                python3 -m unittest discover -s tests
data/charts.csv       chart selection table
sources-map/          the Atlas Mapper map of the eighteen sources
assets/               the plates in this README, and the Python that draws them
```

The plates are drawn by code in `assets/source/`, deterministically from the skill's own files, so they change when the skill does. `python3 assets/source/routes.py . routes.svg` redraws Plate II; `python3 assets/source/sources_chart.py sources-map/atlas.json sources.svg assets/source/plate-sources.json` redraws Plate III.

## Related

[Design Atlas Templates](https://github.com/Swarno1996/Design-Atlas-Templates) holds finished pages made with this skill, and their entries as a ledger pack you can import.

[AI Account Handoff](https://github.com/Swarno1996/AI-Account-Handoff) carries your `DESIGN.md`, `TASTE.md` and `REFERENCES.md` to another Claude account or another AI, so your taste travels with you.

[Atlas Mapper](https://github.com/Swarno1996/Atlas-Mapper) is the skill that mapped the sources behind Design Atlas. Use it to map any set of skills, documents or knowledge files and build one knowledge base from them.

## Credits and license

Built on the work of Anthropic (anthropics/skills), Damola Akinleye (interface-design), Leonxlnx (taste-skill), Paul Bakaus (impeccable), Emil Kowalski (skills), Microsoft (Playwright), Next Level Builder (ui-ux-pro-max-skill), Vercel (agent-skills), Together AI and contributors (Hallmark), Damir Sokolovsky (unslop, CC BY 4.0, adapted), Lucas Marques (hairline), 21st.dev (21st MCP), Meta (Astryx), Poimandres (react-three-fiber), Max Rovensky (liquid-glass-react), ruucm and stone-skipper (shadergradient), Alan Ang (liquid-logo) and MotionSites (web builder skill, MIT parts only). See `THIRD_PARTY_NOTICES.md`.

Apache 2.0. Source licenses are in `licenses/`. The plates are set in IM Fell English, digitised by Igino Marini from the Fell types, under the SIL Open Font License.
