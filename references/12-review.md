# 12 Review, critique and verification

Owner of: looking at the result, the design tests, heuristic critique, worst case data, variants and the report format.

## RV-01 Look before you present [A] [IM] [T] [ID]

Render the result at the widths it ships at (at least 1440, 1024, 768, 390, plus 320 for overflow) and look at the screenshots. Batch the checks: fix everything one look shows before looking again. Never claim a look you did not take; if no browser is available, say what was not verified.

## RV-02 The four design tests [ID]

- **Swap test:** swap your typeface for the usual one and your layout for a standard template. Where nothing would change, you defaulted.
- **Squint test:** blur your eyes. Hierarchy reads, nothing jumps out harshly (LY-03).
- **Signature test:** point to five specific places where the signature appears. "The overall feel" does not count.
- **Token test:** read the CSS variables aloud. Do they belong to this product or to any project?

## RV-03 The name test [ID] [DA]

Remove the product name. Could a stranger tell what it is and who it is for? Then hold the page beside the rut line from DR-03: if they match on a free axis without a written requirement, fix it.

## RV-04 Heuristic critique [IM]

For a UX critique, score against Nielsen's ten heuristics (status visibility, match with the real world, user control, consistency, error prevention, recognition over recall, flexibility, minimalist design, error recovery, help). Assess cognitive load: count the choices on screen, what the user must remember between steps, and jargon. Walk the surface as five personas: an impatient power user, a confused first timer, a keyboard and screen reader user, a deliberate stress tester, a distracted one handed mobile user. Rank findings P0 (blocks the task), P1 (hurts most users), P2 (polish).

## RV-05 Worst case data [E]

Before calling UI done, render it with: very long names, unbreakable emails and URLs, one letter names, missing optional fields, zero items, one item, thousands of items, huge and negative numbers, long labels on buttons and tabs, non Latin scripts, right to left text, emoji. Put the worst case behind a toggle during development and report everything that broke.

## RV-06 Technical audit [IM] [V] [U]

Check against 10-floor: accessibility, keyboard, contrast, responsive, performance, states. For a code review, report findings in terse `file:line` form grouped by rule.

## RV-07 Report format for design and motion reviews [E]

Use a table, never alternating Before and After lines:

| Before | After | Why |
|---|---|---|
| `transition: all 300ms` | `transition: transform 200ms var(--ease-out)` | name properties; all animates layout too |

Default to flagging; approval is earned. Lead with the findings that change the user's experience most.

## RV-08 Variants when words cannot settle it [E] [IM]

Build two or three genuinely different versions of the one element in question (not color swaps), render them behind a switch, let the user pick, then promote the chosen one into the real code and delete the rest.

## RV-09 Adjusting intensity [IM]

When the user says a design is bland, make it bolder by committing harder to the chosen world (scale, contrast, color dosage), not by adding effects. When it is loud, quiet it by removing elements and lowering dosage, not by graying everything. When it is cluttered, distill: cut to the essential task.

## RV-10 Review the next day [E]

When possible, revisit work after a break or with fresh context. Details that seemed fine in the flow often look wrong later.
