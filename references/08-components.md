# 08 Components, states and forms

Owner of: how controls are built, which library to use, required states, forms and overlays.

## CM-01 Native, then primitive, then hand rolled [ID] [V]

1. Native element first: `<button>` for actions, `<a>` for navigation, `<dialog>`, `<details>`, correct input types. Never a `<div onClick>`.
2. A trusted headless primitive for anything stateful and hard (select, combobox, dialog, popover, tooltip, menu, tabs, date picker): Radix, React Aria, Ark, Headless UI, or the platform equivalent. "Custom" means styling a primitive.
3. Hand roll only as a last resort, and then deliver the whole contract: arrow keys, Enter and Escape, focus trap and return, ARIA roles and states, outside click, scroll lock.

## CM-02 Pick the library from a short list [E]

For React projects (from Emil Kowalski's curated list, with the primitive choice resolved in C18):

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

Check `package.json` first. If the project already uses a library for the job, keep it; never add a second library for a job one already does.

## CM-03 Styling order [ID]

Project design system, then extracted component or variant, then semantic token, then a one off utility. The same long class string repeated across call sites is a missing component.

## CM-04 Every state, every time [ID] [IM] [U] [V]

Interactive elements: default, hover, focus visible, active, disabled, and loading where an action is asynchronous. Data views: loading (skeletons shaped like the content, not a centered spinner), empty (teaches the next action), error (says what happened and how to recover), partial and overflow. Missing states are the fastest tell of unfinished UI.

## CM-05 Hit areas [ID] [U] [T]

Targets at least 44 by 44px; extend small visuals with a pseudo element. Never let two hit areas overlap. Keep at least 8px between separate targets.

## CM-06 Forms [V] [U] [IM]

- Visible labels, clickable, tied with `for` or wrapping. Placeholders show an example and are never the only label.
- Correct `type`, `inputmode`, `autocomplete` and meaningful `name`. Disable spellcheck on emails, codes and usernames.
- Never block paste.
- The submit button stays enabled until the request starts, then shows progress.
- Errors appear inline next to their field, are announced, and focus moves to the first error on submit. A success message appears only after a real success.
- Warn before leaving with unsaved changes.
- Checkbox and radio labels share one hit target with their control.

## CM-07 Overlays [IM] [V] [E]

Use a modal only when the task needs interruption or protected focus. Overlays escape clipping ancestors, trap focus, return focus on close, contain overscroll, and close with Escape. Destructive actions get confirmation or an undo window, never immediate loss.

## CM-08 Component APIs [V]

Avoid boolean prop sprawl. Prefer compound components and composition (`<Card><Card.Header/></Card>`) and lift state into a provider when siblings need it.

## CM-09 Static polish [ID] [E]

Concentric radii (SY-06), tabular numbers (TY-07), optical alignment (icons and play triangles nudged until they look centered), a 1px inset outline on images in pure black or white at about 10 percent so edges read without looking dirty, and `-webkit-font-smoothing: antialiased` on the root on macOS.

## CM-10 Icons [IM] [U] [T]

One icon library or one authored set, one stroke width and weight. Never emoji or Unicode glyphs standing in for an icon system. Brand and product logos use their real marks. Icon only buttons have an accessible name; decorative icons are hidden from assistive technology.
