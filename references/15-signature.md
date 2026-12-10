# 15 Signature: difference, non-replication and the hand

Owner of: what makes a design belong to one subject and no other, the replication test, where signatures come from, hand-made qualities, and where originality is spent. Exploration of the subject's world happens in 01 (DR-02); this module decides what of it becomes the signature and how that signature is protected.

Design is a human act. A model's first answer is the average of the designs it has seen, so it looks like everything else. Value comes from difference: a thing is worth looking at because it could not have been made for anyone else. Every rule below serves that one idea.

## SG-01 The replication test (a gate, run twice)

Run it on the plan (before DR-07) and on the built page (before presenting, 12).

1. Take the first viewport and the two most distinctive sections.
2. Mentally swap in the name, logo and copy of the nearest competitor.
3. If the design still works for them, it has no signature. Go back to SG-02.

Then ask the stricter version: could someone with the same tools and the same prompt rebuild this in an afternoon? If yes, the signature is a style, not a signature. A style can be copied; a signature is made from something only this subject owns.

## SG-02 Where a signature comes from

A signature is where a reference point (00) meets what the product does (RP-06). Start from the references the user gave, then look in the subject's world for the place where they connect. Write both sources next to the signature in the plan.

| Source | What to look for | Example |
|---|---|---|
| The user's reference points | the words and works from RP-02, translated into mechanisms (RP-05) | "underground, echo, river at night" became a line of dark water under the whole page |
| The product's function | what the product actually does, step by step | the line ends at the tour's meeting point, where the walk is booked |
| Its name | the world the name already opens | the word Atlas opened sea charts, territories, a voyage |
| Its data | records, counts, live activity only this business has | a mark drawn from each listing's own numbers |
| Its material, place and people | surfaces, tools, the street, the handwriting | a menu set from the owner's chalkboard lettering |
| Its language | the trade's vocabulary turned into structure | a law firm's page structured as clauses and schedules |

Never a source on its own: a catalog style, an effect library, a trending site, or the model's memory of what "premium" looks like. Those are vocabulary for executing a signature (CT-01).

## SG-03 Truth, not chance; refinement, not replacement

A signature drawn from the subject's real data or real function is non-replicable by construction, because nobody else has the input. Use it inside the design the user already likes; never as a reason to throw that design away (RP-04).

Randomness is not originality. Dealing (choosing among equally good options with a seed and a history so projects never repeat) is allowed only to break a tie between options that already satisfy every requirement. It never replaces a signature.

## SG-04 The hand

People recognise human making by controlled irregularity. Give every identity surface at least one quality a template does not have:

- **Line with pressure:** strokes that vary in weight and end with a lift, not uniform vector hairlines.
- **Optical, not arithmetic:** spacing, alignment and sizes adjusted by eye where the grid would look wrong (an overshooting round letter, a hung quote mark, a nudged icon).
- **Imperfect registration:** two layers slightly off, ink that sits on paper, grain where material would have grain. Used once, with intent, never as a filter over everything.
- **Made marks:** a drawing, lettering, a stamp, a scan, a photograph taken by a person for this subject. One per page is enough.
- **Asymmetry with an anchor:** compositions that lean, held by a strong grid line, rather than centred blocks.

Machine signs to avoid unless the subject is literally about them: glowing particle networks, perfect gradient orbs, uniform hairline grids, symmetrical centred stacks, glass blur, and evenly spaced dots. When a reference point asks for glass or a moving gradient, SG-10 says how to earn it.

## SG-05 Spend originality where it is felt, keep convention where it is used

| Layer | Stance |
|---|---|
| Identity: hero, marks, wordmark, type moments, illustrations, transitions, empty states, loading, 404 | Original. This is where the signature lives. |
| Use: navigation, forms, buttons, tables, states, error messages, focus | Conventional. Originality here costs the user time (08, 10). |

A page that is original everywhere is tiring; a page that is original nowhere is invisible. Within the identity layer, put the richness into one or two moments of content (a rendered object, a chart drawn with care, a scene from the subject's world) and keep the chrome around them quiet, so the moment reads at once.

In the use layer, do not invent. A pattern the project does not have yet (a coloured block, a badge style, a new navigation) needs real references that already do it, and three that agree; a pattern only one has is an opinion. The identity layer is where nothing needs a precedent.

## SG-06 Separation by composition, not by rules

Sections and list items are separated by a change of ground, scale, alignment, density or space. A full width hairline between every section, or a rule under every row, is a template habit (DQ-25). When a rule appears it is a designed object: a specific length, weight and position that carries meaning (a ledger's total line, a document's signature line).

## SG-07 Type with a reason

The face comes from the subject's graphic tradition (DR-02) and earns its place in one sentence. The current model favourites (Inter, Geist, DM Sans, Space Grotesk, Satoshi, Fraunces, Instrument Serif, Playfair Display, Cormorant) are defaults to question (DQ-10, DQ-23). Add one touch that is the subject's own: a lettered wordmark, a custom ligature, figures from the trade, a numeral style.

## SG-08 Protect it

Write the signature as the first section of `DESIGN.md`: what it is, the data or material it comes from, where it appears, and the one rule that keeps it from being diluted. Every later edit is checked against that rule (13).

## SG-09 The designer question

Before committing, ask: what would a designer who loves this trade do here that a model would not? Look for the specific, the local, the slightly odd. If the answer is "nothing", the direction is not finished.

## SG-10 Material effects, only when a reference asks

Glass, moving shader gradients and liquid metal marks are machine signs by default (SG-04, DQ-14). They are earned only when a reference point names the material, or when the platform the product lives on already speaks it (an app that sits beside Apple's Liquid Glass controls). Then build the real thing, once, on the surface the reference points to:

- **Glass refracts.** Real glass bends what is behind it: a displacement map with a slight colour split, over a light backdrop blur. Blur alone is frosting, the decorative version. Put it where something with detail sits behind it, on one or two surfaces (a navigation bar, a control dock), never on every card. Over a light ground add a dark tint and a deeper shadow so text stays readable, and check contrast against the busiest part of what shows through (FL-01). Safari and Firefox show only the blur, so the frosted fallback must look intended on its own.
- **A shader gradient comes from the palette.** Take its colours from the colour tokens, keep the speed slow, turn grain on so the surface is not a perfect orb (SG-04), and let it be the page's one effect (MD-03). Save its settings as one string (shadergradient writes them as a URL) in `DESIGN.md`, so the same gradient can be rebuilt.
- **A liquid mark starts from the real logo.** Animate the brand's own file (DR-12), clean and high in contrast, and keep the still mark for small sizes, the favicon and reduced motion. Where live WebGL is too heavy or cannot run (social images, email, a video header), export the animation as video or a still and ship that.

Build each one alone first (RP-07) and give it the budget in FL-24.
