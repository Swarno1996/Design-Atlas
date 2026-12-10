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

- The hero owns the first viewport alone, with the main action inside it. Its headline, one sentence and primary action are all visible at 1280 by 800 without scrolling; height queries (around `max-height: 850px` and `720px`) keep a one screen hero whole on short laptops. One idea per screen: each section is one or two screens tall at 1440 by 900, and no neighbouring heading peeks into its screen.
- A section is one idea, with its heading first. A long page alternates compositions; never the same structure twice in a row.
- No section is half empty or sparse. Rough guide: 60 to 80 words per screen outside product mockups.
- Numbered markers (01, 02, 03) only when the content is a real sequence.
- Pictures take at most a third of the page below the hero, and never two photograph led sections in a row; type, product and the theme's own surfaces carry the rest.
- Cards are a container of last resort; nested cards are always wrong. Identical icon plus heading plus text cards as the page structure is a default to question (DQ-02).

## LY-09 Operate layouts

Navigation present and stable, and the densest part of the app: rows of 32 to 36px with 2 to 4px between them, icons in one column, labels on one line, and a section label closer to its own items than to the group above it. Responsive behavior is structural: collapse the sidebar, make tables scroll or reflow, change column counts at breakpoints, rather than shrinking type. Overlays escape clipping containers (use `<dialog>`, the popover API, `position: fixed` or a portal).

## LY-10 Charts and metrics

Show a number in the form that tells its meaning: a hero figure, an inline stat, a delta, a trend, a progress bar. A sparkline or ring is allowed only when it encodes a real series or real completion the user acts on; never as decoration beside a lone number. The big number, small label, supporting stats, gradient accent hero is a default to question (DQ-03). Charts have a hierarchy like text: one main chart is clearly the largest thing on the screen, anything else is smaller and different in kind (a ranked list with thin bars, a short table). One accent per chart for the thing that matters; everything else in neutral steps. A stat card is a label, a figure and a change that names what it compares to; a real object may sit beside a figure only when it is the very thing the figure counts. Cards of equal width side by side with the same kind of content read as a template: give the grid a rhythm. Chart type selection: 14, CT-03.

## LY-11 Responsive coverage

Check at least 1440, 1024, 768, 390 and 320 wide. At 390, one column, full width buttons, a full screen menu; splits stack text first. Use flex and grid rather than JavaScript measurement. Full bleed layouts respect safe area insets. Never disable zoom.

## LY-12 Infinite expressions

Every pattern has many expressions. A metric, a nav, a pricing block can each take several forms; pick the one that fits this content rather than the one you used last time.

## LY-13 Moving between sections

Separate sections by composition: a change of ground, scale, alignment, density or a deliberate break in the grid (SG-06). Not by a full width hairline between each, and not by a border under every list row. A list reads through spacing and alignment; a rule appears only where it means something (a total, a signature line, a fold).

## LY-14 Build the page from the visitor's job

Name what a visitor comes to do (subscribe, book, visit, attend, buy, try, sign up, hire, join, listen) and build the page from that category's own anatomy: where real sites in the category put the action, which sections they are built around (the menu, the timetable, the lineup, the archive, the shelves) and how they end. Look at a few real sites of the category when unsure (00, RP-03). The default run of feature cards, three steps and an email band is how software pages look and almost nothing else; it is not a structure for a restaurant, a festival or a shop.

## LY-15 Page invariants

One primary button style, one container width, one column gap below the hero, one radius per nesting level, and never more centred heading groups than left aligned ones. A second value for any of these needs a reason written in `DESIGN.md`.

## LY-16 Footage and photographs behind text

When a picture or a clip sits behind the words, compose the two together:

- **Choose for the layout.** One subject, one continuous shot with nothing entering or leaving, a calm empty zone where the copy will sit for the whole loop, edges that fall off to one flat colour, and no text, logos or watermark inside the footage.
- **The page takes the footage's edge colour,** so it needs no overlay and no seam.
- **Text and subject never collide.** Move the picture first (`object-position`, oversize to 110 to 120 percent, an offset) before shrinking or moving the text.
- **Protect text without a wash.** In order: put the copy over the calm area, fade the footage into the page colour with a long eased gradient (two stops band), a light blur band or a soft text shadow behind small text. A flat 50 percent black layer over the whole clip is a default to question. Contrast is checked at the busiest frame (FL-01).
- **On phones,** re-aim the crop for portrait, or move the clip below the copy in a square frame.

Pictures still follow the share in LY-08; the technical floor is FL-25.
