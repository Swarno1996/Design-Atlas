# 03 System: tokens, spacing, radius, depth, dark mode

Owner of: how values are structured and named. Which colors and faces fill the structure is decided in 05 and 04.

## SY-01 Three token layers [U] [IM] [ID]

```
primitive   raw values            --brass-500: oklch(0.72 0.11 75)
semantic    purpose               --accent: var(--brass-500)
component   one component's need  --button-bg: var(--accent)
```

Components read only semantic or component tokens. Theme changes remap semantic tokens, never component code. Every color in the codebase traces to a primitive; a raw hex or a raw Tailwind palette class inside a component is a missing token.

## SY-02 Names describe the world and the purpose [ID]

Semantic names describe purpose (`--surface`, `--ink`, `--ink-muted`, `--rule`, `--accent`, `--danger`). Primitive names may evoke the product's world. Someone reading only the token file should be able to guess what the product is.

## SY-03 Required semantic roles [ID] [IM]

- Surfaces: canvas, raised, overlay, inset (inputs).
- Text: primary, secondary, tertiary, disabled. Two levels is too flat.
- Lines: standard, subtle, emphasis, focus ring.
- Action: accent, accent hover, accent pressed, on accent.
- State: success, warning, danger, info, each with a surface tint and an on color.
- Controls: their own background, border and focus tokens, so inputs can be tuned without touching surfaces.
- Selection and caret: theme them (see FL-12).

## SY-04 Spacing unit and scale [ID] [U]

Pick a base of 4px or 8px and use multiples only. Name four contexts: micro (icon gaps), component (inside controls and cards), group (between related items), section (between areas). Padding is symmetrical unless content demands otherwise. Random one-off values are the clearest sign of no system. Density (how many px each context gets) is a layout decision owned by LY-04.

## SY-05 Depth: choose one strategy and commit [ID] [IM, resolves C16]

| Strategy | Feels | Fits |
|---|---|---|
| Borders only | technical, dense | developer tools, data tools |
| Subtle shadows | approachable | consumer apps |
| Layered shadows | premium, dimensional | showcases, premium products |
| Surface tint shifts | quiet, flat | reading surfaces, calm tools |

Rules inside any strategy:
- Elevation steps are small: a few percent of lightness per level. Stacked, the hierarchy appears; alone, one step is barely visible.
- Borders use low opacity color that blends with the surface (dark mode around 6 to 12 percent white). Solid gray hex borders look harsh.
- A lifted element in light mode can stack a neutral 1px ring with one or two soft offset shadows, for example `0 0 0 1px rgb(0 0 0 / .06), 0 1px 2px -1px rgb(0 0 0 / .06), 0 2px 4px rgb(0 0 0 / .04)`. In dark mode depth shadows do not read: use the ring alone or a lighter surface.
- A colored zero-offset glow is decoration, not depth.
- Hard offset block shadows (`4px 4px 0`) only in a world that chose neobrutalism.

## SY-06 Radius is a scale [ID] [T]

Small for inputs and buttons, medium for cards, large for sheets and modals. Nested radii are concentric: outer radius equals inner radius plus the padding between them. Large radius on small elements and mixed sharp and soft corners without reason are both errors. Sharper scales suit finance and developer tools; rounder scales suit consumer apps; record the choice.

## SY-07 Surface placement [ID] [IM, resolves C09]

- Dropdowns and popovers sit one level above their parent surface.
- Inputs are inset: slightly darker than their surroundings in light mode, so they read as places to type.
- Sidebars share the canvas surface with a subtle border by default. Use a tonal second layer only when the sidebar is a dense tool zone. One choice per project, recorded in DESIGN.md.
- One hue across surfaces; shift lightness, not hue.

## SY-08 Dark mode mechanics [ID] [IM] [V]

- Design dark surfaces deliberately; never invert the light theme.
- Elevation rises in lightness as it rises in height.
- Desaturate semantic colors slightly; lean on borders and rings rather than shadows.
- Light text on dark grounds needs slightly more line height, a touch more tracking and sometimes one weight step more (TY-06).
- Set `color-scheme` on the root and `<meta name="theme-color">` to the page ground. Give native selects an explicit background and color.
- Which theme is the default is decided by use scene (CO-02), not here.

## SY-09 Motion tokens [E] [IM, resolves C06]

```css
--ease-out:        cubic-bezier(0.23, 1, 0.32, 1);   /* UI responses */
--ease-in-out:     cubic-bezier(0.77, 0, 0.175, 1);  /* movement across the screen */
--ease-drawer:     cubic-bezier(0.32, 0.72, 0, 1);   /* sheets and drawers */
--ease-out-expo:   cubic-bezier(0.16, 1, 0.3, 1);    /* the one authored entrance only */
--dur-press: 140ms; --dur-small: 180ms; --dur-medium: 240ms; --dur-overlay: 320ms;
```

When to use each is owned by 07-motion.

## SY-10 Use the system that exists [ID] [IM]

If the project has tokens, a component library or a DESIGN.md, use them. Match the project's styling convention (Tailwind, CSS modules, CSS in JS) instead of introducing another. Extract a component or token on the second real reuse, not the first.
