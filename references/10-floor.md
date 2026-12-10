# 10 The floor

Owner of: accessibility, keyboard, touch, performance, browser surfaces, i18n and the hard bans. Load this immediately before any UI edit. Build to it without announcing it. Rules marked **BAN** are rung 1 of the precedence ladder: no brief overrides them. Everything else is the quality floor, overridable only by an explicit user instruction with a stated reason.

## Accessibility

- **FL-01 BAN** Text contrast at least 4.5:1, large text 3:1, focus indicator 3:1 (CO-06 owns tuning).
- **FL-02 BAN** Every control has an accessible name: icon only buttons get `aria-label`, inputs get labels, images get `alt` (`alt=""` when decorative), decorative icons get `aria-hidden="true"`.
- **FL-03 BAN** Semantic HTML before ARIA. Actions are `<button>`, navigation is `<a>`. Headings go down one level at a time. A skip link reaches main content.
- **FL-04** Async updates (toasts, validation results) are announced with `aria-live="polite"`.
- **FL-05** Meaning is never carried by color alone (CO-07).
- **FL-06** Meaningful media has captions or transcripts; media controls work by keyboard.

## Keyboard and focus

- **FL-07 BAN** Every interactive element is reachable and operable by keyboard, with a visible focus state. Never remove an outline without a replacement. Use `:focus-visible`; group with `:focus-within`.
- **FL-08** No `tabindex` above 0. Sticky headers and overlays never cover the focused element; anchors get `scroll-margin-top`.

## Touch and mobile

- **FL-09** Targets at least 44px (CM-05). `touch-action: manipulation`; set `-webkit-tap-highlight-color` deliberately.
- **FL-10** Inputs at 16px or larger so iOS does not zoom; never disable zoom. Use `dvh`/`svh` instead of `100vh` for full height. Respect `env(safe-area-inset-*)`. `overscroll-behavior: contain` in sheets and modals. Hover styles only under `(hover: hover)`.

## Motion safety

- **FL-11 BAN** `prefers-reduced-motion` is honored and content never stays hidden waiting for motion (MO-12). Motion longer than 5 seconds can be paused.

## Browser surfaces

- **FL-12** Theme the parts nobody draws: text selection, caret color, scrollbars where appropriate, focus rings, link underline offset and thickness, numerals in tables. `color-scheme` set; `theme-color` meta matches the ground (SY-08).

## Performance

- **FL-13** Images have explicit width and height, modern formats (AVIF or WebP), lazy loading below the fold, `fetchpriority="high"` on the hero image. Layout shift under 0.1. Lists over about 50 items are virtualized. No layout reads during render; batch DOM reads and writes. Preconnect to asset hosts; preload the critical font. Prefer `<video autoplay muted loop playsinline>` over GIF. At most four live WebGL contexts on a page.

## Honesty

- **FL-14 BAN** No fabricated testimonials, customers, figures, certifications or press. No stock photograph presented as the client's own product, people or place. No page that imitates a real organization's login or payment flow. (CP-08 owns the writing side.)

## Content resilience

- **FL-15** Text containers survive long content (`min-width: 0` on flex children, truncation or wrapping, `overflow-wrap: anywhere` for unbreakable strings). Empty strings and arrays render a designed empty state, not broken UI. Test with worst case data (12, RV-05).

## Navigation and state

- **FL-16** The URL reflects meaningful state (filters, tabs, pagination). Links are real links so modifier clicks and middle clicks work. Destructive actions confirm or offer undo (CM-07).

## Locale

- **FL-17** Dates, times, numbers and currency through `Intl`. Language from `navigator.languages` or headers, not IP. Brand names and code wrapped with `translate="no"`. Right to left layouts use logical properties and mirror directional icons.

## Head

- **FL-18** `lang` on the root, a real title and description, share tags, a favicon, `theme-color`.

## Hydration (React and SSR)

- **FL-19** Controlled inputs have `onChange` or use `defaultValue`. Dates rendered on server and client are guarded against mismatch. `suppressHydrationWarning` only where truly needed.

## Layout safety

- **FL-20** `overflow-x: clip` on both `html` and `body`, never `hidden`; no `100vw` widths (they include the scrollbar and cause sideways scroll).
- **FL-21** Grid tracks that hold images use `minmax(0, 1fr)`; display headings carry `overflow-wrap: break-word; min-width: 0` so a long word never pushes the page wide.
- **FL-22** The container is capped and centred: on a 1920px screen the gutters grow while the measure and the grids keep their size.
- **FL-23** Content is visible with scripting off and before any reveal runs: an entrance animates from a visible state, or is applied only after script has run.

## Canvas, WebGL and shader scenes

- **FL-24** A canvas or 3D scene is a guest on the page, budgeted like an image:
  - Render on demand when the scene can come to rest (react-three-fiber `frameloop="demand"`, a new frame only when something changes); ambient scenes follow "loops sleep" (MO-16).
  - Cap the pixel ratio at 2 (`dpr={[1, 2]}`), and lower it or drop heavy effects while the device struggles or the scene moves (a performance monitor, movement regression).
  - Keep draw calls to a few hundred: reuse geometries and materials, instance repeated objects, show less detail far from the camera.
  - Load a light version first and the full one after. To hide a scene, toggle its visibility; mounting it again recompiles everything.
  - Move things by frame time (`delta`), never by a fixed step per frame, so the speed is the same on a 60Hz and a 120Hz screen.
  - A decorative canvas is `aria-hidden`, ignores the pointer unless it is the interface, and unmounts off screen to free the GPU.
  - The server renders a still fallback (the palette colour or an image of the scene) in the same box, so the layout holds before WebGL starts and where it never does (FL-23). Keep the rest of the page server rendered.
  - Under reduced motion it freezes, and an ambient scene that runs longer than 5 seconds has a pause control (FL-11).

## Background video

- **FL-25** Video behind or inside a section (composition in LY-16):
  - `muted autoplay loop playsinline` together, and `video.muted = true` set in script as well, or iOS will not autoplay it. A `poster` from its first frame.
  - The first CSS rule sets the page colour on `html` and `body`, and the section behind the video has the footage's edge colour, so nothing flashes white before the first frame. The video fades in on `loadeddata`, never animated with CSS transitions after that.
  - Pause it when it leaves the screen (IntersectionObserver). Under reduced motion it shows the poster and stays still; a clip that runs longer than 5 seconds has a pause control (FL-11).
  - Encode for the web: H.264 MP4, about 1920 wide at 24fps, no audio track, fast start, a smaller version for phones. Streamed (HLS) video is capped to the player's size so a phone never pulls 4K.
  - A clip with a visible jump at its loop point is hidden with a fade, a crossfade or a forward and back loop, or replaced.
  - Video scrubbed by scroll or pointer: one seek at a time (set the next only after `seeked`), short keyframe intervals so seeks land, desktop with a fine pointer only, autoplay or a still on touch. It counts as one of the page's moments (MO-13).
  - Check every media URL loads before relying on it; never invent one.

## Third party code

- **FL-26 BAN** No unchecked third party code. Every package, CDN script, font loader, plugin, MCP server or skill added to a project is checked first: pinned to an exact version, audited against an advisory database (npm audit, OSV, GitHub advisories) with no known high or critical advisory open, taken from the official publisher (watch for look-alike names), and free of install scripts that fetch or run more code. CDN scripts carry an `integrity` hash with `crossorigin`, or are served from the project. Never pipe a downloaded script into a shell. Commit the lockfile.
