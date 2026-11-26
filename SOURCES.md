# Source map

What each source skill does, what Design Atlas took from it, what it left out, and why. Snapshot taken on 26 November 2026; commit hashes below.

| Tag | Repo | Commit | License |
|---|---|---|---|
| [A] | anthropics/skills | e4bb5d9 | Apache 2.0 (per skill) |
| [ID] | Dammyjay93/interface-design | 2f9be32 | MIT |
| [T] | Leonxlnx/taste-skill | d1a2bb4 | MIT |
| [IM] | pbakaus/impeccable | 2fc5e14 | Apache 2.0 |
| [E] | emilkowalski/skills | 64eb3de | MIT |
| [U] | nextlevelbuilder/ui-ux-pro-max-skill | 3442615 | MIT |
| [V] | vercel-labs/agent-skills | 5a37a63 | MIT |

`anthropics/skills` was listed twice in the request; it was read once.

## What each source is, in one line

| Source | Its nature | Its strongest unique contribution |
|---|---|---|
| [A] frontend-design | a short taste brief | the calibration list of what generated design clusters around; plan, review the plan, then build |
| [ID] interface-design | a product UI craft discipline | domain exploration (domain, color world, signature, defaults), hierarchy levers, the four tests |
| [T] taste-skill | a full marketing site kit with scripts, assets and a browser gate | kind of business drives everything; copy rules; one section per screen; strict marketing checklist |
| [IM] impeccable | a design director workflow with 23 commands, detectors and live mode | the four modes; the craft floor; refinement vs redesign; heuristic critique |
| [E] Emil Kowalski | 19 focused skills on motion, interaction and polish | the animation decision framework; easing and timing; gestures; worst case data; learning from corrections |
| [U] ui-ux-pro-max | a searchable database plus sibling skills for tokens, styling, brand, slides, banners | facts: fonts, charts, UX guideline rows, stack tables, three layer tokens |
| [V] Vercel | engineering rule sets | the web interface guidelines checklist; React performance; composition patterns |

## Per source: taken, left, why

### [A] anthropics/skills

- **Taken:** frontend-design in full spirit (grounding in the subject, calibration traits, two pass plan, restraint, writing in design); the slop line from web-artifacts-builder.
- **Left:** theme-factory presets as a direction source (kept only as vocabulary, C13); canvas-design, algorithmic-art, brand-guidelines (static art and Anthropic's own brand, outside web UI); office document skills.
- **Why:** presets choose by catalog, which this skill replaces with requirement based selection.

### [ID] interface-design

- **Taken:** intent first, domain exploration, the component checkpoint (folded into DR-06), hierarchy and density rules, depth strategies, use what exists, the four tests, system.md persistence.
- **Left:** its own copy of motion values (Emil owns motion here), the "Not for marketing pages" scope limit (this skill handles modes instead).
- **Conflicts:** C02, C09, C10, C11, C16, C18.

### [T] taste-skill

- **Taken:** kinds of business, marketing page plans, copy rules, honest stand ins, equal edges, the marketing checklist items, contact rules on drafts, the never list.
- **Left:** the random dealing scripts and history files (C01), the 1,600 file asset library, the Node gate as a required step (still usable as an optional linter, CT-05), the strict one section per screen height rule as a hard rule (kept as guidance in LY-08).
- **Why:** dealing produces variety without fit, and the kit's asset coupling would tie every site to one look.
- **Conflicts:** C01, C02, C04, C07, C08, C14, C15, C17.

### [IM] impeccable

- **Taken:** modes, the craft floor and refuse list, the brief wins, refinement vs redesign, timing table, hover mechanics, OKLCH, typography and color strategy, critique rubric and personas, intensity commands as RV-09.
- **Left:** the CLI, detector hooks, live browser mode, concept seed rolls, multi harness packaging.
- **Why:** the tooling is valuable but heavy and harness specific; the knowledge transfers without it. Its detector can still run as a linter (CT-05).
- **Conflicts:** C01, C02, C05, C06, C07, C09, C10, C11, C14, C16.

### [E] emilkowalski/skills

- **Taken:** the whole motion module (07) is built on emil-design-eng, animate, choreograph, gestures, animation-performance and review-animations; pick-ui-library (CM-02); break-ui (RV-05); learn-taste (13); prototype (RV-08); mobile-native details (FL-10).
- **Left:** write-swift and animate-expo (native, out of scope), ask-sonner details (library docs), animation-vocabulary glossary (a lookup, useful on its own), ask-emil router (replaced by SKILL.md routing).
- **Conflicts:** C05, C06, C07, C08, C17, C18.

### [U] ui-ux-pro-max and siblings

- **Taken:** priority framing of UX rules (merged into 10), three layer tokens (SY-01), chart table (vendored as `data/charts.csv`), the font table as a fact source, the master plus page override pattern (LN-02).
- **Left:** style and palette catalogs as direction sources (C13), pairing list as recommendations (C12), logo, CIP, banner and slide generators (CT-06), the duplicated cli copies of every sibling skill.
- **Why:** a database answers "what exists" well and "what fits this brief" badly; using it for the second is the probability problem the user wants solved.

### [V] vercel-labs/agent-skills

- **Taken:** web interface guidelines nearly in full (merged into 10, 08, 09, 04), composition patterns (CM-08), React performance as a pointer (CT-04).
- **Left:** Title Case rule (C03), deployment skills, docs writing guidelines.

## Overlap evidence

`atlas/overlap.md` is generated by `scripts/build_atlas.py` from the cloned sources. Of 45 tagged concepts, 16 are discussed by all seven repos and another 19 by six. That is why the skill assigns one owner module per concept instead of stacking skills.
