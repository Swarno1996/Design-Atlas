---
name: design-atlas
description: Web and UI design skill with one clear rule per topic, requirement based decisions and a learning loop. Use for any website, landing page, dashboard, app UI, component, redesign, design review, motion or design system work.
license: Apache-2.0
---

# Design Atlas

One design brain for websites and interfaces. Every topic has exactly one owner module, so there is one answer per question. Use this skill instead of, not alongside, other general design skills for the same task.

## The core idea: human creativity, not inference

Design is a human act. Value comes from difference and from being impossible to replicate: a page is worth looking at because it could only have been made for this subject. A model's first idea is the most probable output for briefs like it, which is why generated sites look alike. This skill works against that pull on every decision.


A model's first idea for a brief is the most probable output for briefs like it. That is why generated sites look alike. A human designer decides from the specific person, task, setting and material in front of them, and remembers what they were corrected on. This skill imitates both habits with four mechanisms:

1. **Name the probable answer first.** Before choosing anything on a free axis (palette, type, layout, hero, motion), write down what you would produce by default. That line is the rut. You may still pick it, but only when a written requirement justifies it, never because it is common.
2. **Every choice cites a requirement.** Each decision in the plan names the fact it came from: the user, their task, the setting, the content, the brand, a constraint. A choice with no requirement behind it is a default and gets replaced. No random rolls: divergence comes from the subject's own world, not from dice.
3. **Every design carries a signature.** One element made from something only this subject owns (its data, process, material, place or language), hand-made in quality, and protected by the replication test: swap in a competitor's name and the design must stop working (`references/15-signature.md`).
4. **Human taste outranks model taste.** Corrections the user makes are captured as rules in `TASTE.md` (see `references/13-learning.md`) and beat every default in this skill on the next run.

## Precedence ladder

When two instructions collide, the higher rung wins. This ladder is the single conflict rule for everything in this skill.

1. **Floor bans** (`references/10-floor.md`): accessibility, keyboard access, contrast, honesty of content. Nothing overrides these, not even the brief.
2. **The user's current words**: a pinned look, era, font, palette or reference wins over every taste rule below, including rules in `11-defaults-to-question.md`.
3. **The project's own system**: `DESIGN.md`, existing tokens, installed components and conventions.
4. **Learned taste**: `TASTE.md` rules captured from this user's corrections.
5. **Mode rules** (`references/02-modes.md`).
6. **Module defaults** (references 03 to 09).
7. **Catalog data** (`references/14-catalogs-and-tools.md`): facts to look up, never a direction to adopt.

## Route the request

Classify on three axes, then load only the modules the route names.

**Mode** (what success looks like on this surface; owner `02-modes.md`): Persuade (landing, marketing, pricing), Operate (app, dashboard, admin, tool), Read (docs, articles, help), Experience (portfolio, gallery, showcase). Choose by the surface, not the company: a tool's landing page is Persuade.

**Kind** (Persuade only): software, gaming, hardware, physical product, service, place. Kind decides imagery and effects.

**Task**:

| Task | Load, in order |
|---|---|
| New surface or redesign | 01, 15, 02, 03, 04, 05, 06, then 07 to 09 as the build needs them, 10 before the first edit, 12 before presenting |
| Refine existing UI | 02, the module of the axis being refined, 10 before the edit, 12 before presenting |
| Animate or fix motion | 07, 10 (motion section) |
| Build a component | 08, 07 if it moves, 10 |
| Review, critique, audit | 12, plus the modules its findings touch |
| Copy and microcopy | 09 |
| Design system or tokens | 03, 04, 05, 13 (to persist it) |
| "It looks generic", "like every other site" | 15, then 11, then 01 to find a signature |
| "Make it better" with no detail | 12 first to find what is actually wrong, then route by finding |
| End of a session with corrections | 13 |

Refinement preserves the incumbent identity; redesign replaces it. Never polish a look the user has decided to discard, and never swap a working identity during a refinement.

## Ownership table

Each concept is owned by one module. Other modules may point to it but never restate it.

| Concept | Owner |
|---|---|
| Brief, audience, domain exploration, direction selection | 01-direction |
| Modes, kinds, ambition level, what each mode allows | 02-modes |
| Token layers, spacing unit, radius scale, depth strategy, dark mode mechanics | 03-system |
| Typeface choice, type scale, measure, line height, numerals | 04-typography |
| Palette strategy, color roles, OKLCH, contrast tuning | 05-color |
| Hierarchy, focal point, composition, density, rhythm, sections | 06-layout |
| Whether to animate, easing, duration, springs, gestures, stagger, motion performance | 07-motion |
| Native vs primitive vs custom, libraries, states, forms, overlays | 08-components |
| Interface writing, labels, errors, empty states, case | 09-copy |
| Accessibility, keyboard, touch, performance, browser surfaces, i18n, hard bans | 10-floor |
| Recognized AI defaults and how to question them | 11-defaults-to-question |
| Critique, audit, worst-case data, browser verification, finish gate, review format | 12-review |
| DESIGN.md, TASTE.md, capturing corrections, adding new sources | 13-learning |
| Databases, stack guides, external tools | 14-catalogs-and-tools |
| Signature, replication test, hand-made qualities, where originality is spent | 15-signature |

## The working loop

1. **Read what exists.** `DESIGN.md`, `TASTE.md`, tokens, components, the stack. Decisions already made are not remade.
2. **Write the brief** (01): who, the one task, the felt quality in concrete words, the mode, the kind, the real material available.
3. **Plan** (01, 15, 02 to 06): rut line, candidate directions from the subject's world, the signature and its source, the chosen one with a requirement behind each choice, a compact token plan (4 to 6 named colors, type roles, spacing unit, depth strategy, radius scale, motion stance).
4. **Check the plan against the brief** before any code. Run the replication test (SG-01). If a part would come out the same for any similar brief, revise it and say what changed.
5. **Build** with the floor loaded (10). Use what the project already has (08).
6. **Look at the result** in a real browser at the widths it ships at (12, RV-11), fix everything one look reveals, then look again. Feed it worst-case data. Pass the finish gate (RV-12).
7. **Present** briefly: the decision, the reason, what you could not verify. Do not narrate the process or announce modes.
8. **Capture** corrections and durable decisions (13), with the user's approval.

## Fallbacks

- No visual check possible (headless, no browser): say so in the report and list what was not verified. Never claim a look you did not take.
- No information about the subject: propose one concrete subject, audience and primary job as an assumption, state it in one line, proceed.
- A rule here fights the user's explicit request: the user wins unless it is a floor ban; then explain the ban in one sentence and offer the closest compliant option.

