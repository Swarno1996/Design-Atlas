<p align="center">
  <img src="assets/atlas-chart.jpg" alt="Design Atlas drawn as an old sea chart: fifteen territories, from Direction and the Signature lighthouse in the north to the Floor in the south, with the working loop marked as a red voyage line" width="100%" />
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-Apache%202.0-2a2018?style=flat" alt="Apache 2.0" /></a>
  &nbsp;
  <a href="CHANGELOG.md"><img src="https://img.shields.io/badge/version-0.3.0-9a2a1c?style=flat" alt="Version 0.3.0" /></a>
  &nbsp;
  <img src="https://img.shields.io/badge/for-Claude-2a2018?style=flat" alt="A skill for Claude" />
</p>

**Design Atlas** is a web and interface design skill for Claude. It covers websites, landing pages, dashboards, app screens, components, motion and design systems, with one rule per topic and 172 rules in all, so Claude never has to choose between competing instructions.

## Why it exists

Ask a model for a website and you get the average of every website it has seen. The fonts are the usual ones, the palette is the usual palette, and the page could belong to anyone. Design Atlas works against that pull.

Design is treated as a human act. A page is worth looking at because it could only have been made for its subject. So before any colour or typeface is chosen, Claude has to find the **signature**: one element made from something only that subject owns, such as its data, its process, its material, its place or its language. Then the design has to pass the **replication test**. Swap in a competitor's name and logo, and if the page still works for them, it goes back to the drawing board.

## The territories

Every topic lives in exactly one module. Other modules may point to it, never restate it.

| | Territory | What it decides |
|---|---|---|
| 01 | Direction | the brief, the subject's world, three candidate directions, the choice |
| 02 | Modes | persuade, operate, read or show; what each surface is allowed |
| 03 | System | tokens, spacing, radius, depth, dark mode |
| 04 | Type | typefaces, scale, measure, numerals |
| 05 | Colour | palette strategy, roles, OKLCH, contrast |
| 06 | Layout | focal point, hierarchy, density, sections, responsive |
| 07 | Motion | whether to animate, easing, springs, moments, reduced motion |
| 08 | Components | native, primitive or custom; states; forms; overlays |
| 09 | Copy | labels, errors, empty states, voice |
| 10 | The Floor | accessibility, keyboard, touch, performance, honesty: nothing overrides it |
| 11 | Defaults | the patterns that make design look generated, and how to question them |
| 12 | Review | real browser checks with Playwright, the finish gate, critique |
| 13 | Learning | `DESIGN.md`, `TASTE.md`, turning your corrections into rules |
| 14 | Catalogs | databases and tools: facts to look up, never a direction |
| 15 | Signature | difference, non-replication, hand-made qualities |

<p align="center">
  <img src="assets/trade-routes.jpg" alt="Plate II, the trade routes: the fifteen modules as seals on a circle, connected by inked routes whose weight shows how often one module refers to another" width="100%" />
</p>

The plate above is counted from the skill's own files: every route is a real cross reference between two modules. The red routes lead to the Signature, which is the module the rest of the skill now answers to.

## The way through

1. **Read what exists.** `DESIGN.md`, `TASTE.md`, tokens, components. Decisions already made are not remade.
2. **Write the brief.** Who, the one task, the felt quality in concrete words, the surface, the real material.
3. **Name the rut.** Write down the design you would make without thinking. It stays only if a requirement earns it.
4. **Find the signature** and run the replication test on the plan.
5. **Build** on the floor, with the project's own components.
6. **Look in a real browser** at 1440, 1024, 768, 390 and 320, in light and dark, with reduced motion and forced colours.
7. **Pass the finish gate**, then present briefly.
8. **Learn.** Your corrections become rules in `TASTE.md` that beat every default next time.

When two instructions collide, the higher one wins: the floor, then your own words, then the project's system, then your learned taste, then the mode, then the defaults, then the catalogs.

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

- "Build a landing page for a ceramics studio in Hannover that runs weekend classes."
- "This site looks like every other AI site. Make it ours."
- "Redesign the settings page; it feels cluttered."
- "Review this dashboard in a real browser and tell me what breaks."
- "Make a design system for this project and save it."

## Contents

```
SKILL.md              how Claude routes a request and works through it
references/01 to 15   one module per territory
templates/            DESIGN.md and TASTE.md
data/charts.csv       chart selection table
assets/               the plates in this README, and the Python that draws them
```

The plates are drawn by code in `assets/source/`, deterministically from the skill's own files, so they change when the skill does. `python3 assets/source/routes.py . routes.svg` redraws Plate II.

## Related

[Atlas Mapper](https://github.com/Swarno1996/Atlas-Mapper) is the skill that mapped the sources behind Design Atlas. Use it to map any set of skills, documents or knowledge files and build one knowledge base from them.

## Credits and license

Built on the work of Anthropic (anthropics/skills), Damola Akinleye (interface-design), Leonxlnx (taste-skill), Paul Bakaus (impeccable), Emil Kowalski (skills), Microsoft (Playwright), Next Level Builder (ui-ux-pro-max-skill) and Vercel (agent-skills). See `THIRD_PARTY_NOTICES.md`.

Apache 2.0. Source licenses are in `licenses/`. The plates are set in IM Fell English, digitised by Igino Marini from the Fell types, under the SIL Open Font License.
