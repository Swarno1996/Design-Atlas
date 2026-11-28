# 06 Layout, hierarchy and composition

Owner of: focal point, hierarchy, density, rhythm, proportion, sections and responsive structure.

## LY-01 One focal point per view

Name the one thing the user came to do on this view, then make it win through size, contrast, position or surrounding space. Demote everything else on purpose. When everything competes, nothing leads.

## LY-02 Hierarchy through space and weight before lines

Reach for whitespace and tonal shifts before borders and dividers. Tight groups, generous separation, more space above a heading than below it. Structural devices (rules, numbers, outlines, labels) must encode information, not decorate.

## LY-03 Squint test

Blur your eyes at the result. Hierarchy and grouping should still read; nothing should jump out harshly.

## LY-04 Density is a decision in px

Decide density up front and state the numbers: a tool panel at 12 to 16px padding is workbench tight, the same card at 24px reads like a brochure. Hold the chosen values everywhere on the surface. Dense controls may give way to open content areas, but by intent.

## LY-05 Rhythm varies on purpose

Monotone layouts (same card size, same gap, same density everywhere) are the sound of nobody deciding. Group tightly related things, then put real air between groups. Alternate weight and calm across a page.

## LY-06 Proportions state relationships

A 280px sidebar beside full width content says navigation serves content; a wider one says they are peers. Choose widths and ratios you can explain.

## LY-07 Equal edges and a real grid

Every block sits on the container lines or the grid's columns; left and right content edges match; nothing spills sideways or forces horizontal scroll. Structural hacks (negative margins undoing a parent's padding, escape hatch `calc()`, absolute positioning to dodge the flow) are bugs.

## LY-08 Sections on marketing pages

- The hero owns the first viewport alone, with the main action inside it. One idea per screen: each section is one or two screens tall at 1440 by 900, and no neighbouring heading peeks into its screen.
- A section is one idea, with its heading first. A long page alternates compositions; never the same structure twice in a row.
- No section is half empty or sparse. Rough guide: 60 to 80 words per screen outside product mockups.
- Numbered markers (01, 02, 03) only when the content is a real sequence.
- Cards are a container of last resort; nested cards are always wrong. Identical icon plus heading plus text cards as the page structure is a default to question (DQ-02).

## LY-09 Operate layouts

Navigation present and stable. Responsive behavior is structural: collapse the sidebar, make tables scroll or reflow, change column counts at breakpoints, rather than shrinking type. Overlays escape clipping containers (use `<dialog>`, the popover API, `position: fixed` or a portal).

## LY-10 Charts and metrics

Show a number in the form that tells its meaning: a hero figure, an inline stat, a delta, a trend, a progress bar. A sparkline or ring is allowed only when it encodes a real series or real completion the user acts on; never as decoration beside a lone number. The big number, small label, supporting stats, gradient accent hero is a default to question (DQ-03). Chart type selection: 14, CT-03.

## LY-11 Responsive coverage

Check at least 1440, 1024, 768, 390 and 320 wide. At 390, one column, full width buttons, a full screen menu; splits stack text first. Use flex and grid rather than JavaScript measurement. Full bleed layouts respect safe area insets. Never disable zoom.

## LY-12 Infinite expressions

Every pattern has many expressions. A metric, a nav, a pricing block can each take several forms; pick the one that fits this content rather than the one you used last time.

## LY-13 Moving between sections

Separate sections by composition: a change of ground, scale, alignment, density or a deliberate break in the grid (SG-06). Not by a full width hairline between each, and not by a border under every list row. A list reads through spacing and alignment; a rule appears only where it means something (a total, a signature line, a fold).
