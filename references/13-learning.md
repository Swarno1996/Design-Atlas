# 13 Learning: how this skill gets better

Owner of: project memory files, capturing the user's corrections, and learning from new sources. This is the part that replaces probability with the user's own taste over time.

## LN-01 Two files, two jobs

| File | Holds | Written when |
|---|---|---|
| `DESIGN.md` (project root) | decisions for this project: mode per surface, direction, tokens, depth strategy, radius, spacing, motion stance, component measurements | after the direction is committed, and when a component is used twice |
| `TASTE.md` (project root, or the user's global skills folder for cross project taste) | rules learned from the user's corrections, each with its reason | at the end of a session that had corrections |

Templates are in `templates/`. If a source skill's file exists (`.interface-design/system.md`, `design-system/<name>/MASTER.md`, impeccable's `DESIGN.md` and `PRODUCT.md`), read it and treat it as the project's DESIGN.md rather than creating a second one.

## LN-02 Read before deciding

At the start of any task read DESIGN.md and TASTE.md. Decisions recorded there are not remade. A page level override file (`design/pages/<page>.md`) beats the master for that page only.

## LN-03 Collect corrections from five signals

| Signal | Example | What it gives |
|---|---|---|
| Explicit correction | "No, a soft shadow, not a border" | the rule, often with the reason |
| Silent edit | the user changed a 400ms duration to 200ms in your file | your default was wrong; their value is the rule |
| Repeated nudge | "smaller", "still too big", "ok" | where they landed, not the steps |
| Revert or rejection | "undo that", choosing variant B | what not to do; ask for the reason |
| Confirmed non obvious choice | "yes, keep the icon outside the button" | a choice a fresh agent might not repeat |

Skip functional bugs and content specific to one screen.

## LN-04 Turn each into a rule

- Only the user's taste: every rule traces to something they said, edited or confirmed. Never add a rule because it seems like good practice.
- Never invent the reason. If none was given, propose one marked *inferred* and get it confirmed.
- Propose, then stop: show the candidates and write only what the user approves.
- A check beats a sentence: if a violation can be found by matching code (a banned value, a raw hex, a forbidden property), propose a lint rule or token restriction as well.
- Write for an agent that was not there: name the component class, the value, the token, the file.

Format of a TASTE.md rule:

```
- [scope: buttons] Primary buttons are 40px tall, never 36px.
  Why: user said 36 feels cramped next to the 16px inputs. (stated, 2026-11-26)
  Check: grep for h-9 on Button primary.
```

## LN-05 Taste rules outrank this skill

TASTE.md sits at rung 4 of the precedence ladder, above every module default. When a TASTE.md rule contradicts a module rule repeatedly across projects, that is evidence the module is wrong: propose a change to the module.

## LN-06 Learning from a new source

To absorb another design skill, guide or style system without mixing it in:

1. Map it against this skill with the Atlas Mapper skill (github.com/Swarno1996/Atlas-Mapper) to see which topics it touches.
2. For each rule it states, decide one of: **duplicate** (already covered; skip), **new** (add to the owning module with the next rule ID), **different** (decide which rule is right for this skill, keep only that one in the owning module), or **out of scope** (skip).
3. Never create a module for a source. Modules are topics.
4. Keep rule IDs unique and every cross reference pointing at a rule that exists.
5. Add a CHANGELOG line.
