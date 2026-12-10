# 07 Motion

Owner of: whether to animate, purpose, easing, duration, springs, gestures, choreography and motion performance. Primary source, with timing, compliance rules and page-level limits. Tokens are defined in 03, SY-09.

## MO-01 First question: should it animate at all?

| How often the user sees it | Animation |
|---|---|
| Hundreds of times a day, or triggered by keyboard (shortcuts, command palette, list navigation) | none |
| Several times a session (menus, modals, drawers, toasts) | standard, short |
| Rarely (first run, success, onboarding) | may carry delight |

If the only purpose is "it looks nice" and the user sees it often, do not animate.

## MO-02 Name the purpose

Valid purposes: feedback (the press was heard), orientation (where did that come from, where did it go), continuity (this is the same object in a new state), attention (one thing needs to be seen), and on Persuade surfaces, one authored moment of character. If none applies, remove it.

## MO-03 Easing

- Entering or responding: ease out, using `--ease-out`. Ease in delays the first frame, exactly when the user is watching, so never use it for UI responses.
- Moving across the screen: `--ease-in-out`.
- Sheets and drawers: `--ease-drawer`.
- No bounce or elastic curves by reflex.

## MO-04 Duration

| Use | Duration |
|---|---|
| Press feedback | 100 to 160ms |
| Tooltips, small popovers | 125 to 200ms |
| Dropdowns, selects, routine state change | 150 to 250ms |
| Modals, drawers, sheets, view transitions | 200 to 500ms |
| One authored entrance on Persuade or Experience | up to 800ms, `--ease-out-expo` |

UI stays under 300ms outside overlays. Exits are faster and subtler than entrances. Long feedback feels like latency.

## MO-05 Springs

Use springs for anything the user drives or can interrupt (drag, swipe, toggles that may reverse), because they settle from the current velocity instead of restarting. Keep bounce low for UI; reserve playful bounce for rare moments.

## MO-06 Entrances and origins

- Never animate from `scale(0)`; start around `scale(0.95)` with opacity 0.
- Popovers scale from their trigger (`transform-origin` at the trigger); modals stay centered.
- Press feedback: `transform: scale(0.97)` on `:active`, never smaller than 0.95.
- Use CSS transitions rather than keyframes for interruptible UI; `@starting-style` for enter states.
- Skip the tooltip delay on subsequent hovers within a group.
- When an entrance ends, release its transform (`animation: none` or a finishing class) so hover transforms on the same element still apply.

## MO-07 Properties

Animate `transform` and `opacity` by default. `filter` (for example a 2px blur masking a crossfade), `clip-path` and `mask` are allowed for a specific effect on a small or isolated element after checking the frame rate. Never animate width, height, top, left, margin or padding. Never `transition: all`; name each property. For SVG, transform a `<g>` with `transform-box: fill-box`.

## MO-08 Gestures

Drag tracks the pointer one to one, with pointer capture. Dismissal uses velocity as well as distance. Boundaries resist with damping or friction instead of hard stops. Every gesture also has a tap, click or keyboard alternative. During drag, disable text selection.

## MO-09 Choreography

When several elements move together, decide what moves, in what order, how much they overlap, and what stays still. Stagger 30 to 80ms between items, capped so the last item lands quickly. Group motion reads as one gesture, not a pile of separate animations.

## MO-10 Performance

Keep motion off a busy main thread: CSS and WAAPI animations survive load better than per-frame JavaScript. Test on a real low-end device and in slow motion. Animated values shared through CSS variables are inherited by every child; scope them.

## MO-11 Hover

Every interactive element shows a hover state, first as a state change (color, shadow, underline). Movement, when used, goes on an inner layer while the hit target stays still, at 2px or less, and only on elements that are links or buttons. Non-interactive surfaces never react to hover. Gate hover effects behind `@media (hover: hover) and (pointer: fine)` so touch devices do not get sticky hover. When a pointer driven effect is the signature, touch gets a designed alternative (a slow drift on its own, or a composed still), not an empty space. Previews that open on hover wait for the pointer to settle (delay on enter only).

## MO-12 Reduced motion

Under `prefers-reduced-motion: reduce`, remove movement and keep opacity and color changes. Nothing may stay hidden waiting for an animation. Loops stop. Autoplaying motion longer than 5 seconds beside other content needs a pause control in any case.

## MO-13 Page level limits

- Operate and Read: no load sequences, no scroll driven motion.
- Persuade and Experience: the hero enters once on load; then one composed moment per page, two on a long page, each inside its own section and built from the subject (SG-02), not picked from a library because it is impressive.
- A hover layer answers the pointer everywhere it can be clicked: a linked card lifts about 2px, a photograph zooms 1.02 to 1.03 inside its frame, buttons step on hover and press on click, underlines draw. No tilt.
- Never: a fade in on every section or card on scroll, parallax on text, scroll hijacking, random blinking.

## MO-14 Tilt and 3D

No pointer driven tilt on cards. 3D transforms are allowed when the content has a physical metaphor that needs them (a card flipping to its back side).

## MO-15 Review motion as a strict reviewer

Default to flagging; approval is earned. Report findings as a table with Before, After and Why columns (format in 12, RV-07).

## MO-16 Pointer reactive illustrations and figures

For drawings, figures and backgrounds that answer the pointer:

- **Hit areas do not move.** Test the pointer against the rest or target pose, never the pose on screen, or the shape lifts away from the pointer and the hover flickers.
- **Stagger by distance** from the pointer (`delay = |i - a| x 30 to 60ms`), so the motion spreads from the hand instead of running down a list.
- **Clamp the reach.** Every lift, gap and lean has a far end, and the figure stays composed and inside its frame at the far end.
- **One highlight.** One bright mark at rest says where to look; when the pointer chooses, the bright moves to what it chose.
- **Rest is designed.** The still frame is the thumbnail: uneven, composed, never a flat grid, and distinguishable from "nothing loaded yet".
- **Two clocks.** A discrete change (which item) eases out over about 700ms; a continuous input (where the pointer is) follows a spring, because a timed ease would always be chasing it.
- **Loops sleep.** Only ambient motion runs without input, only while visible, and everything lands at once under reduced motion (MO-12). Clamp the time step so a late frame never runs time backwards.
