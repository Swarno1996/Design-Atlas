# 08 Components, states and forms

Owner of: how controls are built, which library to use, required states, forms and overlays.

## CM-01 Native, then primitive, then hand rolled

1. Native element first: `<button>` for actions, `<a>` for navigation, `<dialog>`, `<details>`, correct input types. Never a `<div onClick>`.
2. A trusted headless primitive for anything stateful and hard (select, combobox, dialog, popover, tooltip, menu, tabs, date picker): Radix, React Aria, Ark, Headless UI, or the platform equivalent. "Custom" means styling a primitive.
3. Hand roll only as a last resort, and then deliver the whole contract: arrow keys, Enter and Escape, focus trap and return, ARIA roles and states, outside click, scroll lock.

## CM-02 Pick the library from a short list

For React projects:

| Need | Default pick |
|---|---|
| Unstyled accessible primitives | whatever the project has; for a new project base-ui, or Radix or React Aria when the team already knows them |
| Toasts | Sonner |
| Drawer or bottom sheet | Vaul |
| Command menu | cmdk |
| OTP input | input-otp |
| Animated numbers | NumberFlow |
| Springs, layout and exit animation | Motion (motion.dev); plain CSS for simple hovers and fades |
| Charts | recharts; Liveline for streaming data |
| Drag and drop | dnd kit |
| Long lists and large tables | Virtuoso, or `content-visibility: auto` for simple cases |
| Variant styling with Tailwind | cva with clsx |
| Theme switching without flash | next-themes |

Component marketplaces (21st.dev) and agent ready design systems (Astryx) are sources of parts, listed in 14 (CT-09); a part from them follows CM-12.

Check `package.json` first. If the project already uses a library for the job, keep it; never add a second library for a job one already does.

## CM-03 Styling order

Project design system, then extracted component or variant, then semantic token, then a one off utility. The same long class string repeated across call sites is a missing component.

## CM-04 Every state, every time

Interactive elements: default, hover, focus visible, active, disabled, and loading where an action is asynchronous. Data views: loading (skeletons shaped like the content, not a centered spinner), empty (teaches the next action), error (says what happened and how to recover), partial and overflow. Missing states are the fastest tell of unfinished UI.

## CM-05 Hit areas

Targets at least 44 by 44px; extend small visuals with a pseudo element. Never let two hit areas overlap. Keep at least 8px between separate targets.

## CM-06 Forms

- Visible labels, clickable, tied with `for` or wrapping. Placeholders show an example and are never the only label.
- Correct `type`, `inputmode`, `autocomplete` and meaningful `name`. Disable spellcheck on emails, codes and usernames.
- Never block paste.
- The submit button stays enabled until the request starts, then shows progress.
- Errors appear inline next to their field, are announced, and focus moves to the first error on submit. A success message appears only after a real success.
- Warn before leaving with unsaved changes.
- Checkbox and radio labels share one hit target with their control.

## CM-07 Overlays

Use a modal only when the task needs interruption or protected focus. Overlays escape clipping ancestors, trap focus, return focus on close, contain overscroll, and close with Escape. Destructive actions get confirmation or an undo window, never immediate loss.

## CM-08 Component APIs

Avoid boolean prop sprawl. Prefer compound components and composition (`<Card><Card.Header/></Card>`) and lift state into a provider when siblings need it.

## CM-09 Static polish

Concentric radii (SY-06), tabular numbers (TY-07), optical alignment (icons and play triangles nudged until they look centered), a 1px inset outline on images in pure black or white at about 10 percent so edges read without looking dirty, and `-webkit-font-smoothing: antialiased` on the root on macOS.

## CM-10 Icons

One icon library or one authored set, one stroke width and weight. Never emoji or Unicode glyphs standing in for an icon system. Brand and product logos use their real marks in their own colours, never a drawn look alike. Icon only buttons have an accessible name; decorative icons are hidden from assistive technology.

## CM-11 States in a gallery

For a component with several states, build a small story gallery: one story per state (default, hover, focus, loading, empty, error, disabled, long content), rendered on one page from the app's own dev server, and test it with Playwright's `mount(storyId, props)` fixture. Reviewers see every state at once and regressions show up as a diff, not a surprise.

## CM-12 Parts from catalogs and design systems

Choose from a catalog by evidence. One focused search per screen, section or component, naming the kind of product and leaving out style words; at least three searches for a page. Open the previews, never choose from a name, and compare at least three. Take structure and behaviour, never the catalog's visual style: the feeling comes from the reference point (RP-05), the values from the tokens. The exception is a design system the project already uses (Astryx below); its style is the project's. Fetch code only for the part you will use, and tell the user which references shaped it.

A component taken from a marketplace, a registry or a generator is adapted before it ships: the project's tokens instead of its colours and radii, all states (CM-04), the project's icon set (CM-10), real copy. Logos come from the brand's real marks (a logo search tool, the brand's own files), never redrawn. With a design system such as Astryx, start each page from one of its templates, read a component's props before using it, and before delivering, reread every file and replace any raw `div` or `span`, imported stylesheet, hard coded hex or px value with the system's component or token. Deliver the build, not a description of it.
