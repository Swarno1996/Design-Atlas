# 04 Typography

Owner of: typeface choice, type scale, measure, line height, tracking, numerals and line breaking.

## TY-01 Choose faces from the brief, not from habit

- Type carries the personality of the page; choosing the usual family means not designing.
- One family is often enough, especially for Operate. With two, give each a role it alone performs and make them clearly distinct.
- Start from the subject's world (01, DR-02): its signage, its print, its era. Then confirm availability, license, weights, axes and scripts in the catalog (14, CT-02).
- The most common families (Inter, Roboto, Poppins, Open Sans, Montserrat, system UI as a display voice) are allowed only when a requirement names them: an existing brand, a dense multilingual data UI, a platform convention. Write the requirement down.
- Before choosing, see which faces held and which failed with a picture like this one: search the design ledger (13, LN-08). A face chosen for its story, not by looking at it over the real picture, is the fault to expect.
- Never let the closest installed font stand in for the chosen one. Self host the real face.

## TY-02 Three levers, never size alone

Hierarchy comes from size, weight and color together. One size can hold three tiers through weight and tone (value 600 primary, label 500 secondary, meta 400 muted). If you squint and cannot tell headline from body from label, the hierarchy is too weak.

## TY-03 Scale ratio by mode

| Mode | Ratio | Behavior |
|---|---|---|
| Operate | 1.125 to 1.2 | fixed rem steps, no fluid sizes |
| Read | 1.2 to 1.25 | fixed body, modest heading range |
| Persuade, Experience | 1.25 to 1.333 or more | display sizes may be fluid with `clamp()` |

Round steps to whole pixels and to the spacing grid. Example at 14px base, 1.25: 11, 14, 16, 18, 22, 28, 44. Display type tops out around 6rem.

## TY-04 Body size and measure

- Web body floor 16px (1rem) unless a dense Operate role or platform convention justifies smaller; never below 12px for any readable text.
- Prose measure 45 to 75 characters, aiming at 65; serif text may run slightly longer. Tables and data may run wider.
- Body line height around 1.5; tune it to the face and the measure: wider lines need more leading, serif body slightly more than sans.

## TY-05 Tracking

Tighten tracking as size grows (headings slightly negative), never past -0.04em. Small text may open slightly. Default tracking on a large heading reads as a document, not a design.

## TY-06 Light on dark

Compensate on three axes: a little more line height, a little more tracking, and one weight step heavier if the face thins out.

## TY-07 Numerals and features

Any number that changes or sits in a column uses `font-variant-numeric: tabular-nums`. Use real ellipsis, curly quotes and non-breaking spaces between numbers and units (`10&nbsp;MB`). Use the face's real small caps, fractions or code features only when the content benefits.

## TY-08 Line breaking

`text-wrap: balance` on headings, `text-wrap: pretty` on body and captions. Run the real copy at every breakpoint and fix every overflow and orphan.

## TY-09 Labels

Labels are sentence case at a small size with medium weight. Tracked capitals and small caps for labels are a default to question (11, DQ-07), allowed when the project system or the brief uses them.

## TY-10 Type as image

When type is the hero or a visual element, design the treatment itself (scale, weight contrast, cropping, set width) instead of using type as a neutral carrier. Accenting a single word in a different color or italic is a default to question (DQ-08).

## TY-11 Loading

Load only the weights used. Preload the critical face with `font-display: swap` and a metric compatible fallback so text never blocks or jumps.
