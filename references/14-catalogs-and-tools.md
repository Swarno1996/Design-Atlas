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
- Effect and moment libraries (taste-skill's `assets/effects` and `assets/moments`): vocabulary for executing a signature that 15 has already chosen, never a source of one.
- Detectors: impeccable's `detect` and taste-skill's gate scripts can run as extra linters on a finished page. Treat their findings as input to review (12); where they disagree with this skill, this skill wins.

## CT-06 Brand, logo and marketing assets

Logo generation, corporate identity mockups, banners and social sizes are covered by the nextlevel design and banner-design skills, which call external image APIs. They are out of scope for this skill's web and UI work; use them as separate tools and bring the resulting assets into a page through 01 and 03.

## CT-07 Out of scope

Native Swift code, Expo and React Native animation internals, slide decks and office documents are handled by their own skills. Motion principles from 07 still apply to native work.
