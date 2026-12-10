# 00 Reference point: where every design starts

Owner of: the design conversation before any direction is chosen. What the user brings, what the site is for, what stays, the reference points, how references are studied and translated, how the result is reviewed against them. Everything from 01 onward works inside what this module settles.

A person designs from references: things they have seen, words that carry a feeling, a place, a game, a material. A model has no references of its own unless it is given one, so without a reference point it falls back on the average of everything (DQ-23 to DQ-25). With a reference point, the same model can make something specific and beautiful. The word Atlas was enough for a sea chart; four words and four sites were enough for a living neural marketplace. No reference, no design: ask for one.

## RP-01 The design conversation, in order

| Step | Who | What happens |
|---|---|---|
| 1. Bring | user | An idea, or an existing site or project to work on (link, repo, builder project) |
| 2. Review and state | Claude | Look at all of it, including the pages behind sign-in. State in two or three lines what it is for, for whom, and what it does well and badly. The user confirms or corrects |
| 3. Keep | user, Claude asks | What must stay: layout, palette, type, the first screen, copy. The default for "make it better" is keep and refine, never replace (RP-04) |
| 4. Reference point | user, Claude asks | Three to five words, and sites or works to look at (RP-02) |
| 5. Study | Claude | Open every reference in a real browser and write the translation table (RP-03, RP-05) |
| 6. Prototype | Claude | Build the risky part alone first and look at it (RP-07) |
| 7. Build | Claude | In a draft or branch, never straight to production (RP-08) |
| 8. Review | Claude | Against the references and the purpose, in the browser, honestly (RP-09) |
| 9. Decide and learn | user, Claude records | Accept, reject or adjust; record what was accepted or rejected and why (13, RP-10) |

Skip a step only when the user has already answered it. Steps 3 and 4 are the ones most often skipped and the ones that decide whether the result is good.

## RP-02 What a reference point is

A reference point is something concrete outside the model that the design must answer to. It comes in three kinds; the best briefs have the first two.

| Kind | Example | What it gives |
|---|---|---|
| Words | Alive, nature, neural network, cyberpunk | the feeling and the vocabulary of shapes and motion |
| Works | lusion.co, peachweb.io, a game, a film, a print, a shop sign | techniques that can be seen and copied in spirit: transitions, depth, type, motion |
| The subject's own name or material | the word Atlas; the project's real data; the owner's handwriting | a world that belongs to this subject alone (15) |

Words that describe every template do not count as references: clean, modern, sleek, minimal, premium. Ask for a word that could not describe a competitor.

If the user gives none, ask once, briefly, and offer three to five candidate words drawn from the subject's world (01, DR-02) for the user to pick from or replace. Do not proceed on a reference the model invented for itself; that is the average again, in costume.

## RP-03 Study every reference for real

Open each work in a real browser (12, RV-11). Wait for loaders, scroll the whole page, move the pointer, resize. For galleries (awwwards, onepagelove), open the three or four entries closest to the words. Write down mechanisms, not adjectives:

- How sections are divided (crosses and a label, a panel rising over the scene, fog, a change of ground).
- Where the 3D or illustration sits (framed in a window, behind the text, full bleed) and how it reacts (pointer, scroll, time).
- How type enters and how big it gets; what face carries labels.
- What happens between sections when scrolling (the scene recedes, dissolves, the next panel slides over).

A screenshot of a reference is not studying it; the interesting parts move.

## RP-04 Keep what the user likes

When a design already exists and the user likes parts of it, those parts are fixed requirements, as binding as the floor for this task. Improvement means: same layout, same palette, same type, same copy, the same content, routes and wiring, with the weaknesses fixed and the references worked in. A new concept is offered only when the user asks for one or when nothing is liked; then show it next to the current design and let the user choose. Replacing a liked design because the new idea is clever is the most expensive mistake in this skill.

## RP-05 Translate references into mechanisms

Write a translation table before building. Every word and every work becomes at least one mechanism the user could point to on the page; none becomes a coat of paint over everything.

| Reference | Mechanism on the page | Where | Not taken |
|---|---|---|---|
| Alive | the background breathes, reacts to the pointer, turns and recedes on scroll; sections rise in | whole page | constant motion on text |
| Nature | a neuron grown like a plant: branching roots, spores drifting like fireflies | hero, behind the page | leaves, green |
| Neural network | signals travelling along the branches to one soma | hero | generic node and line graph |
| Cyberpunk | uppercase HUD labels in a condensed face (Rajdhani), cut corners, corner brackets, one glitch on load and hover, faint scanlines | labels, feature cards, two accent words | neon everywhere, unreadable glitching |
| lusion.co | registration crosses and a label to mark section edges | between sections | the preloader |
| peachweb.io | the scene fades into haze; the next section rises as a rounded panel | Spark section, footer | photoreal 3D |

Then anchor the strongest mechanism to what the product does (RP-06).

## RP-06 Anchor the reference to the product's meaning

The best element joins a reference to the product's function, so it explains the site as well as decorating it. On a commissioning marketplace, every signal in the neural garden travels to the soma that sits behind the "Accepted" seal of the example commission: work flows in and gets accepted. Ask: what does this product do, and where in the reference world does that happen? That joint is the signature (15).

## RP-07 Prototype the risky part alone

Canvas, WebGL, generative art and heavy motion are built first as a standalone component in a local harness and looked at in a browser before they reach the project. Check: does it draw at all widths, does it stay inside its frame, does it run for minutes without stopping (clamp time steps, guard indexes), does it rest under reduced motion. Fix there, where it is cheap.

## RP-08 Build through a draft

Build in a draft, branch or preview, never straight to production. When the build runs through an AI app builder (Lovable, v0, Bolt), each message costs credits: send finished component files to be pasted exactly, keep instructions numbered and small, and fix with one targeted change after a diagnosis rather than a broad "improve it". Wait until the preview actually shows the new commit before reviewing it. When the deliverable is a prompt for a builder rather than code, open with the stack line that builder expects (Lovable: React, Vite, TypeScript, Tailwind, shadcn/ui, tokens as HSL variables in `index.css`), spell out every line of copy and every media URL, give values instead of adjectives, and end with the "Do not add" constraints.

## RP-09 Review against the references and the purpose

In the browser, at desktop and phone widths, scrolling the whole page:

- **Understandable:** within three seconds, can a stranger say what the site is for and what to do first?
- **Clean:** nothing clipped (an overflowing seal under a clip path), no hard edges where a background stops, no text made hard to read by a living background, no leftover rules between sections.
- **Alive, and still alive after a minute:** animations keep running (watch the console for errors that freeze a loop), and everything rests under reduced motion.
- **True to the references:** each line of the translation table is visible where it says.
- **Unique or generic:** name the parts another site could copy as they are (often the fonts and the card styles) and the part it could not (the anchored signature). Say both honestly; do not call a page unique because it is dark and has a serif.

Report what was checked and what was not.

## RP-10 Record the outcome

Write the reference points and the translation table into `REFERENCES.md` (template in `templates/`). Write what the user accepted and rejected, with the reason, into `TASTE.md` (13). After a rejection, go back to the user's words and references and look again; do not restyle the same idea. These two files, with `DESIGN.md`, are what lets the next session, another Claude account or another AI continue in the same taste.

## RP-11 Decide how much to change, before changing anything

Audit the existing screen first: list every default and craft fault you find, one line each with where it lives (11, 12). Then read the list honestly and choose one depth:

| Audit says | Depth | What changes |
|---|---|---|
| Many faults across colour, type, icons and copy | Refine fully | every layer, in the pass order of RV-15, keeping what RP-04 protects |
| A designed screen with a few faults | Polish | only the listed faults; direction from the existing brand; bigger ideas go into the report as suggestions |
| No real faults | Leave it | say so, offer two or three small refinements with exact values, apply them only if the user agrees |

Never change a good screen just to make it different.
