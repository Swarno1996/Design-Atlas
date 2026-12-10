# 12 Review, critique and verification

Owner of: looking at the result, the design tests, heuristic critique, worst case data, variants and the report format.

## RV-01 Look before you present

Render the result at the widths it ships at (at least 1440, 1024, 768, 390, plus 320 for overflow) and look at the screenshots. Batch the checks: fix everything one look shows before looking again. Never claim a look you did not take; if no browser is available, say what was not verified.

## RV-02 The four design tests

- **Swap test:** swap your typeface for the usual one and your layout for a standard template. Where nothing would change, you defaulted.
- **Squint test:** blur your eyes. Hierarchy reads, nothing jumps out harshly (LY-03).
- **Signature test:** point to five specific places where the signature appears. "The overall feel" does not count. Then the replication test (SG-01).
- **Token test:** read the CSS variables aloud. Do they belong to this product or to any project?

## RV-03 The name test

Remove the product name. Could a stranger tell what it is and who it is for? Then hold the page beside the rut line from DR-03: if they match on a free axis without a written requirement, fix it.

## RV-04 Heuristic critique

For a UX critique, score against Nielsen's ten heuristics (status visibility, match with the real world, user control, consistency, error prevention, recognition over recall, flexibility, minimalist design, error recovery, help). Assess cognitive load: count the choices on screen, what the user must remember between steps, and jargon. Walk the surface as five personas: an impatient power user, a confused first timer, a keyboard and screen reader user, a deliberate stress tester, a distracted one handed mobile user. Rank findings P0 (blocks the task), P1 (hurts most users), P2 (polish).

## RV-05 Worst case data

Before calling UI done, render it with: very long names, unbreakable emails and URLs, one letter names, missing optional fields, zero items, one item, thousands of items, huge and negative numbers, long labels on buttons and tabs, non Latin scripts, right to left text, emoji. Put the worst case behind a toggle during development and report everything that broke.

## RV-06 Technical audit

Check against 10-floor: accessibility, keyboard, contrast, responsive, performance, states. For a code review, report findings in terse `file:line` form grouped by rule. Keep proof and taste apart: proven defects first (each with how it was proven), then drift from the design system, then responsive risks, then suggestions labelled as opinion. Check against the code and the running page, not names. If nothing is proven, say so and say what was inspected.

## RV-07 Report format for design and motion reviews

Use a table, never alternating Before and After lines:

| Before | After | Why |
|---|---|---|
| `transition: all 300ms` | `transition: transform 200ms var(--ease-out)` | name properties; all animates layout too |

Default to flagging; approval is earned. Lead with the findings that change the user's experience most.

## RV-08 Variants when words cannot settle it

Build two or three genuinely different versions of the one element in question (not color swaps), render them behind a switch, let the user pick, then promote the chosen one into the real code and delete the rest.

## RV-09 Adjusting intensity

When the user says a design is bland, make it bolder by committing harder to the chosen world (scale, contrast, color dosage), not by adding effects. When it is loud, quiet it by removing elements and lowering dosage, not by graying everything. When it is cluttered, distill: cut to the essential task.

## RV-10 Review the next day

When possible, revisit work after a break or with fresh context. Details that seemed fine in the flow often look wrong later.

## RV-11 Verify in a real browser with Playwright

Use Playwright CLI (`npm install -g @playwright/cli@latest`; inside a project with Playwright, `npx playwright cli`). It drives a real browser and returns compact snapshots with element refs.

```bash
playwright-cli open http://localhost:5173/
playwright-cli resize 1440 900 && playwright-cli screenshot --filename=shots/1440.png
playwright-cli resize 390 844  && playwright-cli screenshot --filename=shots/390.png
playwright-cli set-reduced-motion reduce   # everything rests, nothing stays hidden
playwright-cli set-color-scheme dark       # and light
playwright-cli set-forced-colors active    # controls stay visible
playwright-cli set-contrast more
playwright-cli console warning             # no errors or warnings left
playwright-cli snapshot                    # names, roles and heading order as a screen reader sees them
playwright-cli press Tab                   # walk the focus order
```

Screenshots at 1440, 1024, 768, 390 and 320 are read against the checklist in RV-12, not glanced at. Add one desktop screenshot about 0.35 seconds after load: it catches a white or blank first paint that the settled shots hide. To ask the user for feedback on the live page, `playwright-cli show --annotate` lets them draw on it and returns their marks and notes. For flows worth keeping, `playwright-cli recording-start` and `recording-stop` turn the session into a Playwright test.

## RV-12 The finish gate

Do not present until every line holds, each checked in the browser:

- **References:** every line of the translation table is visible where it says (RP-05); what the user asked to keep is still there (RP-04).
- **Signature:** the replication test passes on the built page (SG-01); the signature appears where `DESIGN.md` says.
- **First screen:** says what this is and for whom with one hard fact, the main action inside it, the hero alone.
- **Sections:** one idea per screen, heading first, separated by composition (LY-13), equal edges, nothing sideways at 320.
- **Visuals:** every visual draws at every width with a still fallback; real photographs and real icons, no captions under pictures.
- **Motion:** hero entrance once, the moments allowed by MO-13, a hover answer on everything clickable, all of it resting under reduced motion.
- **Still alive:** after a minute on the page, animations still run and the console is clean; no hard edge where a background stops; nothing clipped.
- **Honest verdict:** which parts are unique to this subject and which are common (often fonts and cards), said plainly (RP-09).
- **Floor:** contrast, focus, names, tap sizes, console clean (10).

A check you could not run is reported as not verified, never as passed.

## RV-13 A reviewer who did not build it

For a page that ships, the final review is done by a fresh reviewer: a separate agent or a new context that sees only the brief, the references and the rendered page, never the build conversation. It answers with one first word: recapture (the screenshots are wrong), rebuild (the direction fails), fix (listed faults) or ship. Act on the word, then score the fixes yourself.

## RV-14 Verification budget

Looking costs time and, on AI builders, money. Per round: one batched inspection (every width and state in one pass), one batch of fixes, at most one confirming look. Render a screen at most three times in a quick run. A finding you could not confirm is reported as unverified, never as passed (RV-12).

## RV-15 Refinement pass order

When refining an existing screen (RP-11), work like a designer's redline, one layer across the whole screen before the next: spacing, colour, icons, copy, type, layout, details, visuals, motion. Spacing comes first because everything reads differently once the rhythm is right; copy before type and layout because the length of a headline decides its size; visuals and motion last because they must fit a screen that already works without them.
