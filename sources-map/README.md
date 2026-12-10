# Sources map

The map of the eighteen design repositories behind Design Atlas, drawn by [Atlas Mapper](https://github.com/Swarno1996/Atlas-Mapper) with the 57 concepts in `concepts.json`. Every new source is mapped against these before any rule is added (LN-06).

- `atlas.html`: the chart. Choose a star to read the lines behind it, or a family to see its members.
- `overlap.md`: lines per concept per source.
- `tree.md`: the families the sources fall into, and which sources sit closest to each other.
- `atlas.json`: the graph data.

Sources, as of 10 December 2026: anthropics/skills (frontend-design), Dammyjay93/interface-design, Leonxlnx/taste-skill, pbakaus/impeccable, emilkowalski/skills, nextlevelbuilder/ui-ux-pro-max-skill, vercel-labs/agent-skills (web-design-guidelines), microsoft/playwright (its skills), nutlope/hallmark, heydamir/unslop, lucasmarkes/hairline, 21st-dev/magic-mcp (its nine skills), meta/astryx (its plugin skill), pmndrs/react-three-fiber (the performance, canvas, events and loading docs), rdev/liquid-glass-react (README), ruucm/shadergradient (README and the Vue README) collidingScopes/liquid-logo (README) and Motionsites-AI/claude-skill (SKILL.md and references only; its examples and media are not redistributable and were not mapped). Every source passes the safety check in LN-06 before it is mapped. The sample lines in `atlas.html` and `atlas.json` are short quotes from those repos, under their own licenses; see `THIRD_PARTY_NOTICES.md` and `licenses/`. Material from unslop is by Damir Sokolovsky, CC BY 4.0.

Redraw it with Atlas Mapper:

```bash
python3 scripts/atlas.py map anthropic=<frontend-design> interface-design=<...> ... --concepts sources-map/concepts.json --out sources-map
```
