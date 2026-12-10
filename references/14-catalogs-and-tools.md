# 14 Catalogs and tools

Owner of: when to look things up in a database or tool, and what such a lookup may decide. Catalogs are rung 7 of the precedence ladder: they supply facts, never the direction.

## CT-01 Style and palette catalogs inform vocabulary only

ui-ux-pro-max ships 80 named styles, 194 product palettes and reasoning rules mapping product types to styles. theme-factory ships ten preset themes. Use them to:

- name a style the user mentions and understand what it implies;
- show the user options when they explicitly ask to browse presets;
- check a direction you already chose against known pitfalls ("Do not use for", accessibility and performance columns).

Do not pick a direction because a catalog maps the product type to it. That is the probability path.

## CT-02 Font catalog for facts

Use the Google Fonts table (about 1,900 families with categories, axes, subsets and license data) to confirm that a chosen face exists, has the weights and scripts needed, has variable axes, and may be self hosted. Do not take the curated pairing list as a recommendation.

## CT-03 Chart selection

`data/charts.csv` in this repo (from ui-ux-pro-max, MIT) maps data type to best and secondary chart type, when not to use it, data volume thresholds, color guidance and accessibility fallbacks. Use it when choosing a chart; it is a factual lookup with no taste conflict.

## CT-04 Stack specific guidance

For framework details (React, Next.js, Vue, Svelte, Astro, SwiftUI, Flutter and more), the ui-ux-pro-max stack tables and Vercel's React best practices (eliminate waterfalls, bundle size, server performance, re-render control) are the reference. Install them separately and query them for implementation questions; they do not change design decisions.

Optional install of the database with its search script:

```bash
git clone https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
python3 ui-ux-pro-max-skill/.claude/skills/ui-ux-pro-max/scripts/search.py "real-time dashboard" --domain chart
```

## CT-05 Toolchains

- Single file React artifacts with shadcn: Anthropic's web-artifacts-builder scripts (init, bundle).
- Browser checks: Playwright CLI, commands in 12 (RV-11). Playwright component testing with a story gallery for states (08, CM-11). Playwright test agents (planner, generator, healer) when the project keeps an end to end suite.
- Effect and moment libraries (taste-skill's `assets/effects` and `assets/moments`, MotionSites' technique recipes for video, scroll, type motion, depth and surfaces): vocabulary for executing a signature that 15 has already chosen, never a source of one. Check any library they load against FL-26 before using it.
- Detectors: impeccable's `detect`, taste-skill's gate scripts, Hallmark's `sloplint --render` and 21st's `21st review` can run as extra linters on a finished page. Treat their findings as input to review (12); where they disagree with this skill, this skill wins.

## CT-06 Brand, logo and marketing assets

Logo generation, corporate identity mockups, banners and social sizes are covered by the nextlevel design and banner-design skills, which call external image APIs. They are out of scope for this skill's web and UI work; use them as separate tools and bring the resulting assets into a page through 01 and 03.

## CT-08 Imagery sources

- Photographs: the user's own first; screenshots of the real product (Hallmark's `capture.mjs` or Playwright, RV-11); then credited, openly licensed library photographs, such as the 755 in Hallmark's photo library, picked per subject and credited on the page. Never a stock site URL hot linked, never a photograph of a real person found on the web.
- Pointer reactive line figures for empty states and explainers: `@lucasmarkes/hairline` (33 isometric figures, no dependencies, React optional), built under MO-16.
- A redesign told as a short video: unslop's story video (the screen morphing pass by pass with redlines), when the user wants something to share.
- Saving a live site as a static copy to redesign when only a URL exists: unslop's `snapshot.mjs`.

All of these are vocabulary for executing a direction already chosen (00, 15), never a direction.

## CT-09 Component marketplaces and design systems

- 21st.dev (the 21st MCP, formerly Magic MCP, and the `21st` command): search over ten thousand React and Tailwind components, themes and templates, install one, search brand logos as SVG, or generate new UI when the account has AI enabled. Generation costs credits; search, install and `21st review` work without it. Its own skills (reference, explore, build, review) cover steps this skill already owns (00, 01, 12): use 21st for its catalog and its checks, and follow this skill for the process. Adapt every part (CM-12), and check what it installs against FL-26.
- Astryx (Meta, React 19 and StyleX, beta): a design system built to be driven by agents through its `astryx` command (`build`, `template`, `component`, `docs`). Use it when the project uses it or the user asks for it; in another stack keep the project's own system (SY-10).

## CT-10 3D, shader and glass libraries

Use them only for an effect a reference has earned (SG-10), within the budget in FL-24, and only after the check in FL-26.

- react-three-fiber (pmndrs): React renderer for three.js. With drei for controls, level of detail and a performance monitor. For a React project where a 3D scene is the signature.
- shadergradient: moving 3D gradients for React and Vue, with Figma and Framer plugins. Design the gradient in its customiser and keep the URL string it writes.
- liquid-glass-react: refraction glass for React. Safari and Firefox show only the blur.
- liquid-logo: a browser tool that turns a logo into a liquid metal animation and exports PNG or MP4. Files stay on the device.

## CT-07 Out of scope

Native Swift code, Expo and React Native animation internals, slide decks, office documents, and product, launch or social videos (21st has a video skill) are handled by their own skills. Motion principles from 07 still apply to native work.
