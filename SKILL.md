---
name: design-atlas
description: Web and UI design skill that starts every design from a reference point and from a design ledger of what worked before (which fonts, pictures, motion and colours held together, and what failed), with one clear rule per topic. Use for any website, landing page, dashboard, app UI, component, redesign, design review, motion or design system work, and to fill, search, share, export or import a design ledger.
license: Apache-2.0
---

# Design Atlas

One design brain for websites and interfaces. Every topic has exactly one owner module, so there is one answer per question. Use this skill instead of, not alongside, other general design skills for the same task.

## The core idea: human creativity, not inference

Design is a human act. Value comes from difference and from being impossible to replicate: a page is worth looking at because it could only have been made for this subject. A model's first idea is the most probable output for briefs like it, which is why generated sites look alike. A human designer works from references they carry (things seen, words, places, games, materials), from the specific person and task in front of them, and from what they were corrected on. This skill gives Claude those three things with six mechanisms:

1. **Start from a reference point.** No design begins without one: words that carry the feeling and works to study, given by the user, or the subject's own name and material. Claude reviews what exists, states what it is for, asks what to keep, studies each reference in a real browser and translates it into mechanisms on the page (`references/00-reference-point.md`). Without a reference, ask for one.
2. **Name the probable answer first.** Before choosing anything on a free axis (palette, type, layout, hero, motion), write down what you would produce by default. That line is the rut. You may still pick it, but only when a written requirement justifies it, never because it is common.
3. **Every choice cites a requirement or a reference.** Each decision names the fact it came from: the user, their task, the setting, the content, a reference, a constraint. A choice with neither behind it is a default and gets replaced. No random rolls.
4. **Every design carries a signature.** One element that joins a reference to what the product does, hand-made in quality, and protected by the replication test: swap in a competitor's name and the design must stop working (`references/15-signature.md`).
5. **Human taste outranks model taste.** What the user keeps, accepts, rejects and corrects is recorded in `TASTE.md` and `REFERENCES.md` (`references/13-learning.md`) and beats every default in this skill on the next run, in this account or any other.

6. **Nothing starts from scratch.** The design ledger holds every studied site and every build with its verdict. Search it before designing, check the plan against it, record the verdict after (`references/13-learning.md`, LN-08 to LN-12).

## Precedence ladder

When two instructions collide, the higher rung wins. This ladder is the single conflict rule for everything in this skill.

1. **Floor bans** (`references/10-floor.md`): accessibility, keyboard access, contrast, honesty of content. Nothing overrides these, not even the brief.
2. **The user's current words**: a pinned look, era, font, palette or reference wins over every taste rule below, including rules in `11-defaults-to-question.md`.
3. **The project's own system**: `DESIGN.md`, existing tokens, installed components and conventions.
4. **Learned taste**: `TASTE.md` rules captured from this user's corrections, and their own rules and verdicts in the design ledger. Imported ledger entries only advise.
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
| New surface or redesign | 13 (LN-08: search the ledger), 00, 01, 15, 02, 03, 04, 05, 06, then 07 to 09 as the build needs them, 10 before the first edit, 12 and RP-09 before presenting |
| "Make it look better", "more alive", "more beautiful" on an existing site | 00 (keep what is liked, get the reference point), then the modules the translation table touches, 12 and RP-09 |
| Refine existing UI | 00 (audit, then RP-11 to decide how much to change), 02, the passes in RV-15 order, 10 before the edit, 12 before presenting |
| Animate or fix motion | 07, 10 (motion section) |
| Build a component | 08, 07 if it moves, 10 |
| Review, critique, audit | 12, plus the modules its findings touch |
| Copy and microcopy | 09 |
| Design system or tokens | 03, 04, 05, 13 (to persist it) |
| Background or hero video | 02 (MD-03: the kind decides the imagery), 06 (LY-16), 10 (FL-25) |
| Adding a package, CDN script, plugin, MCP server or new source | 10 (FL-26), 13 (LN-06) before anything else |
| 3D scene, shader gradient, glass or an animated logo | 00 (a reference must ask for it), 15 (SG-10), RP-07 to build it alone, 05 (CO-09), 10 (FL-24), 14 (CT-10) |
| "It looks generic", "like every other site" | 00 to get a reference point, then 15, then 11 |
| "Make it better" with no detail | 12 first to find what is actually wrong, then route by finding |
| End of a session with corrections, or a verdict on a design | 13 (LN-04, LN-11) |
| "Fill the design ledger", "learn from our past designs" | 13 (LN-10) |
| "What goes with this?", "mix something new" | 13 (LN-08, LN-09), then 00 |
| Export, share, import or merge a ledger | 13 (LN-12) |

Refinement preserves the incumbent identity; redesign replaces it. Never polish a look the user has decided to discard, and never swap a working identity during a refinement.

## Ownership table

Each concept is owned by one module. Other modules may point to it but never restate it.

| Concept | Owner |
|---|---|
| The design conversation, what to keep, reference points, studying and translating references, reviewing against them | 00-reference-point |
| Brief, audience, domain exploration, direction selection | 01-direction |
| Modes, kinds, ambition level, what each mode allows | 02-modes |
| Token layers, spacing unit, radius scale, depth strategy, dark mode mechanics | 03-system |
| Typeface choice, type scale, measure, line height, numerals | 04-typography |
| Palette strategy, color roles, OKLCH, contrast tuning, colour through 3D renderers | 05-color |
| Hierarchy, focal point, composition, density, rhythm, sections, the visitor's job and the category's anatomy, page invariants, footage and photographs behind text | 06-layout |
| Whether to animate, easing, duration, springs, gestures, stagger, pointer reactive figures, motion performance | 07-motion |
| Native vs primitive vs custom, libraries, states, forms, overlays | 08-components |
| Interface writing, labels, errors, empty states, case | 09-copy |
| Accessibility, keyboard, touch, performance, browser surfaces, layout safety, canvas and WebGL scenes, background video, third party code, i18n, hard bans | 10-floor |
| Recognized AI defaults and how to question them | 11-defaults-to-question |
| Critique, audit, worst-case data, browser verification, finish gate, fresh reviewer, verification budget, refinement pass order, review format | 12-review |
| DESIGN.md, TASTE.md, the design ledger (search, mix, verdicts, sharing), capturing corrections, adding new sources | 13-learning |
| Databases, stack guides, imagery sources, component marketplaces, design systems, 3D, shader and glass libraries, external tools | 14-catalogs-and-tools |
| Signature, replication test, hand-made qualities, where originality is spent, material effects (glass, shader gradients, liquid marks) | 15-signature |

## The working loop

1. **Read what exists.** `DESIGN.md`, `TASTE.md`, `REFERENCES.md`, tokens, components, the stack, and the live site including pages behind sign-in. Decisions already made are not remade. Open the design ledger (LN-08).
2. **State the purpose** (00, RP-01): two or three lines on what it is for and for whom; the user confirms. Ask what must stay (RP-04).
3. **Get the reference point** (RP-02): words and works from the user. Study each in a real browser and write the translation table (RP-03, RP-05).
4. **Search the ledger, then write the brief and plan** (LN-08, LN-09, 01, 15, 02 to 06): what held and what failed for a brief like this, the rut line, the signature anchored to what the product does (RP-06), a requirement or reference behind each choice, a compact token plan (4 to 6 named colors, type roles, spacing unit, depth strategy, radius scale, motion stance).
5. **Check the plan** before any code. Run `ledger.py check` and the replication test (SG-01). If a part would come out the same for any similar brief, revise it and say what changed.
6. **Prototype the risky part alone** (RP-07), then **build** in a draft with the floor loaded (10, RP-08). Use what the project already has (08).
7. **Look at the result** in a real browser at the widths it ships at, scrolling every section, then look again a minute later (12, RV-11, RP-09). Feed it worst-case data. Pass the finish gate (RV-12).
8. **Present** briefly: the decision, the reason, which parts are unique and which are common, what you could not verify.
9. **Record** what was accepted, rejected and corrected, with the user's approval (13, RP-10), and the verdict in the ledger, part by part, the same day (LN-11).

## Fallbacks

- No visual check possible (headless, no browser): say so in the report and list what was not verified. Never claim a look you did not take.
- No shell: the ledger is still the memory file. Read its lines and follow them by hand; write new lines in the same form.
- No information about the subject: propose one concrete subject, audience and primary job as an assumption, state it in one line, proceed.
- No reference point and nobody to ask (scheduled or unattended run): use the subject's own name and material as the reference (RP-02), say so at the top of the work, and keep any existing design that is not explicitly being replaced.
- A rule here fights the user's explicit request: the user wins unless it is a floor ban; then explain the ban in one sentence and offer the closest compliant option.

