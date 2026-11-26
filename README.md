# Design Atlas

A web and UI design skill for Claude. It helps Claude design and build websites, landing pages, dashboards, app screens and components that look made for their subject instead of generated from a template.

It combines the best practice of several respected design skills into one, with exactly one rule per topic, so Claude never has to choose between competing instructions.

## What it does

- **Starts from the brief.** Claude writes down who the page is for, the one task it serves and how it should feel, before any visual choice.
- **Decides from requirements, not habit.** Claude names the obvious default first, then picks each color, typeface and layout from a stated requirement.
- **Adapts to the surface.** Marketing pages, product UI, docs and portfolios each get the right level of ambition, motion and density.
- **Builds to a quality floor.** Accessibility, keyboard access, contrast, touch targets, states, performance.
- **Checks its own work.** Screenshots at real widths, worst case data, design tests, a clear review format.
- **Learns your taste.** Your corrections become rules in `TASTE.md` that beat the skill's defaults next time.

## Install

**Claude Code**

```bash
git clone https://github.com/Swarno1996/Design-Atlas ~/.claude/skills/design-atlas
```

**Claude.ai and the Claude apps**

Download this repo as a ZIP (Code, Download ZIP), then upload it under Settings, Capabilities, Skills.

## Use

Just ask for design work. For example:

- "Build a landing page for a ceramics studio in Hannover that runs weekend classes."
- "Redesign the settings page of this app; it feels cluttered."
- "Review this dashboard for hierarchy and accessibility."
- "Add motion to the dropdowns and the drawer."
- "Make a design system for this project and save it."

For projects you return to, Claude keeps decisions in `DESIGN.md` and your corrections in `TASTE.md` in the project root. Templates are in `templates/`.

## Contents

```
SKILL.md                       how Claude routes a request and works through it
references/
  01-direction.md              brief, subject exploration, choosing a direction
  02-modes.md                  marketing, product UI, reading, showcase surfaces
  03-system.md                 tokens, spacing, radius, depth, dark mode
  04-typography.md
  05-color.md
  06-layout.md                 hierarchy, density, sections, responsive
  07-motion.md
  08-components.md             controls, libraries, states, forms, overlays
  09-copy.md                   interface writing
  10-floor.md                  accessibility, keyboard, touch, performance
  11-defaults-to-question.md   patterns that make design look generated
  12-review.md                 checks, critique, worst case data
  13-learning.md               DESIGN.md, TASTE.md, learning from corrections
  14-catalogs-and-tools.md     databases and tools worth using
templates/                     DESIGN.md and TASTE.md
data/charts.csv                chart selection table
```

## Related

[Atlas Mapper](https://github.com/Swarno1996/Atlas-Mapper) is the skill that was used to map the sources behind Design Atlas. Use it to map any set of skills, documents or knowledge files and build one knowledge base from them.

## Credits and license

Built on the work of Anthropic (anthropics/skills), Damola Akinleye (interface-design), Leonxlnx (taste-skill), Paul Bakaus (impeccable), Emil Kowalski (skills), Next Level Builder (ui-ux-pro-max-skill) and Vercel (agent-skills). See `THIRD_PARTY_NOTICES.md`.

Apache 2.0. Source licenses are in `licenses/`.
