# Conflict register

Every place where the source skills give incompatible instructions, with the single resolution this skill uses. Each resolution lives in exactly one module rule, named in the last line. To change a resolution, change it here and in that rule, nowhere else.

Format: positions, resolution, reason, owner.

---

## C01 How a direction is chosen

- [T] Deals hero, palette, pairing, nav and footer from scripts with a history file so pages differ. "Deal, never choose by taste."
- [IM] Rolls a concept seed among candidate directions so runs do not converge.
- [A] [ID] Plan, name the defaults, review the plan against the brief, revise what is generic.

**Resolution:** reasoned selection. Generate candidates from the subject's world, write the rut line, score candidates against named requirements, pick, and record why. No random rolls.
**Reason:** randomness does fight convergence, but it produces variety without fit. The user's goal is choices that follow from requirements. Reasoned selection keeps the anti-convergence benefit (the rut is named and must be justified) while every choice stays explainable.
**Owner:** 01-direction, DR-05.

## C02 Eyebrow and kicker labels above headings

- [IM] Banned outright; no brief earns it back.
- [A] Listed as a generated-page tell (tracked all caps label above content).
- [T] Allowed one or two per page.
- [ID] Its own worked metric example uses a tracked uppercase 11px label.

**Resolution:** not a ban (the brief can ask for it), but treated as a default to question. On Persuade and Read surfaces, a heading that names its subject needs no eyebrow. In Operate surfaces, small field and metric labels are content, not eyebrows; set them in sentence case, not tracked capitals, unless the project system already uses capitals.
**Reason:** the floor is for things that harm users. An eyebrow harms nothing; it is a habit. Habits belong in the defaults list, not the ban list.
**Owner:** 11-defaults-to-question, DQ-07; 04-typography, TY-09.

## C03 Heading and button case

- [V] Title Case for headings and buttons (Chicago).
- [A] [T] Sentence case everywhere.

**Resolution:** sentence case by default; Title Case only when the project or brand already uses it.
**Reason:** sentence case reads as plain speech, survives translation better, and avoids judgment calls on which words to capitalize. Project consistency beats both.
**Owner:** 09-copy, CP-06.

## C04 Hover motion on cards

- [T] Linked cards lift 2px on hover; photos zoom 1.02 to 1.03; the motion layer must not be stripped.
- [A] Hover transitions on every card read as AI generated.
- [IM] The hovered element stays still; a child carries the motion, because an element that moves itself slides out from under the pointer and flickers.

**Resolution:** hover feedback is required on every interactive element, but it is a state change first (color, shadow, underline). Movement, when used, goes on an inner layer, never the hit target, at 2px or less, and only on cards that are links. Non-interactive cards never react to hover. Touch devices get no hover motion.
**Reason:** combines the feedback requirement [T] [V] with the mechanical bug [IM] and the tell [A].
**Owner:** 07-motion, MO-11.

## C05 Which properties may animate

- [E] [V] [ID] Only transform and opacity.
- [IM] Reach past them: blur, backdrop-filter, clip-path, mask and shadow, when smooth.
- [E] itself uses blur to mask crossfades and clip-path for reveals.

**Resolution:** transform and opacity by default. filter, clip-path and mask are allowed for a specific effect when the element is small or isolated and the frame budget is checked. Never animate layout properties (width, height, top, margin, padding). Never `transition: all`.
**Owner:** 07-motion, MO-07.

## C06 Standard ease-out curve

- [E] [ID] `cubic-bezier(0.23, 1, 0.32, 1)`.
- [IM] `cubic-bezier(0.16, 1, 0.3, 1)`.

**Resolution:** one token, `--ease-out: cubic-bezier(0.23, 1, 0.32, 1)` for UI responses; `--ease-out-expo: cubic-bezier(0.16, 1, 0.3, 1)` reserved for a single authored entrance on Persuade or Experience surfaces. Two named tokens, two jobs, never mixed per component.
**Owner:** 03-system, SY-09; 07-motion, MO-05.

## C07 Maximum duration

- [E] UI under 300ms; modals and drawers up to 500ms.
- [IM] 500 to 800ms for a deliberately authored focal entrance.
- [T] Every hero enters once on load.

**Resolution:** Operate and Read: 300ms cap, overlays up to 500ms, no page-load sequences. Persuade and Experience: the same caps for UI, plus at most one authored entrance per page up to 800ms.
**Owner:** 07-motion, MO-04.

## C08 Page-load and scroll motion

- [T] Hero enters on load; one or two dealt moments per page; never fade cards in on scroll.
- [U] Motion dial includes standard scroll and stagger motion with GSAP presets.
- [A] One orchestrated moment beats scattered effects; per-section fade-ups read as AI.
- [E] Marketing may keep one hero entrance; repeated scroll reveals on every section fail.

**Resolution:** at most one load moment and at most one scroll-driven moment per page, and only on Persuade or Experience. No reveal-on-scroll applied to every section or card. Content is never hidden waiting for an animation, and under reduced motion everything is visible at rest.
**Owner:** 07-motion, MO-13.

## C09 Sidebar surface

- [ID] Same background as the canvas, separated by a subtle border.
- [IM] A second neutral layer, slightly cooler or warmer than the content.

**Resolution:** same surface plus a border by default; a tonal second layer only when the sidebar holds dense controls that need to read as a separate tool zone. Pick one per project and record it in DESIGN.md.
**Owner:** 03-system, SY-07.

## C10 Sparklines and progress rings

- [ID] A progress ring tells a story where a stacked label only fills space.
- [IM] Sparklines and rings standing in for content are a default to refuse.

**Resolution:** a chart element is allowed when it encodes data the user acts on (a real trend, a real completion). It is refused when it decorates a number that has no series behind it.
**Owner:** 06-layout, LY-10.

## C11 Type scale ratio for product UI

- [ID] About 1.2 dense, 1.25 most product UI, 1.333 expressive.
- [IM] 1.125 to 1.2 for product UI; fixed rem, not fluid.

**Resolution:** Operate: 1.125 to 1.2, fixed rem steps. Read: 1.2 to 1.25. Persuade and Experience: 1.25 to 1.333 or larger for display, fluid display sizes allowed.
**Owner:** 04-typography, TY-03.

## C12 Font recommendations

- [U] Pairing catalog leads with Playfair Display plus Inter, Poppins plus Open Sans, Inter plus Inter.
- [A] [ID] [IM] Reaching for the usual family is defaulting; [A web-artifacts] names Inter as a slop signal.

**Resolution:** the catalog is a lookup for availability, licensing, axes and scripts, never a source of the pairing itself. Typeface choice comes from the brief's world (01, 04). Inter and the other most-used families are allowed when a requirement names them (existing brand, dense multilingual data UI), never as the unexamined pick.
**Owner:** 04-typography, TY-01; 14-catalogs, CT-02.

## C13 Style catalogs and preset themes

- [U] 80 named styles (glassmorphism, aurora, bento, claymorphism) matched by product type; 194 product palettes.
- [A theme-factory] Ten preset themes chosen from a showcase.
- [IM] Glass and blur as decoration are refused; [A] the SaaS card kit and gradient washes are tells.

**Resolution:** a named style or preset is a vocabulary for talking with the user, not a starting point. If the user names one, follow it (rung 2). Otherwise do not pick a direction from a catalog by product type; that is the probability path this skill replaces.
**Owner:** 14-catalogs, CT-01; 01-direction, DR-04.

## C14 Light or dark

- [T] Dark pages and dark heroes for tech only.
- [IM] Pick light or dark from the use scene: who, where, under what light, never by category.

**Resolution:** use scene decides. A developer tool used at night may be dark; a fintech app used in daylight by accountants may be light. Category alone never decides.
**Owner:** 05-color, CO-02.

## C15 Arrows on buttons and links

- [A] A '→' appended to link and button text is template chrome.
- [T] An "arrow" button style is one of the dealt options.

**Resolution:** an arrow is allowed when it signals direction of travel (next step, external link, carousel), not as decoration on every call to action.
**Owner:** 11-defaults-to-question, DQ-11.

## C16 Shadows, borders and the ring shadow

- [ID] Shadows over borders for lifted elements, a three-layer light-mode shadow starting with a 1px zero-offset ring; borders for dividers and inputs; in dark mode lean on borders. Also: choose one depth strategy.
- [IM] Shadows carry offset and blur; a zero-offset colored halo is decoration.

**Resolution:** one depth strategy per project (03). A neutral 1px ring inside a layered shadow is an edge, not a halo, and is allowed. A colored zero-offset glow is decoration and is not.
**Owner:** 03-system, SY-05.

## C17 Tilt and 3D

- [T] No tilt, ever.
- [E] 3D transforms for depth (flip cards, perspective).

**Resolution:** no pointer-driven tilt on cards. 3D transforms are allowed for a physical metaphor the content needs (flipping a card to its back side).
**Owner:** 07-motion, MO-14.

## C18 Which headless primitive library

- [E] base-ui for unstyled accessible components.
- [ID] Radix, React Aria, Ark, Headless UI and equivalents.

**Resolution:** the project's installed library wins. For a new React project the default is base-ui; Radix or React Aria are equal choices when the team knows them. Never mix two primitive libraries for the same component types.
**Owner:** 08-components, CM-02.

---

## Agreements that were merged, not resolved

These were stated by three or more sources in compatible terms and now live once: visible focus states; contrast 4.5:1 body, 3:1 large; 44px touch targets; tabular numerals for changing numbers; `text-wrap: balance` on headings; never animate from `scale(0)`; popovers scale from their trigger, modals from center; press feedback around `scale(0.97)`; no animation on keyboard-initiated, high-frequency actions; honor `prefers-reduced-motion`; every interactive element has default, hover, focus, active, disabled, and data views have loading, empty, error; native element first, headless primitive second, hand-rolled last; one accent used with intent; numbered markers only for real sequences.
