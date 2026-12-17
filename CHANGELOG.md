# Changelog

## 0.8.1, 17 December 2026

- The examples in module 00, module 15 and the README are now one invented project, a walking tour that follows a city's buried river, so the words, the translation table, the anchor and the signature can be read as one case.

## 0.8.0, 16 December 2026

- New: the design ledger, part of the skill. `scripts/ledger.py` remembers studied sites, builds with the verdict they got part by part, and rules, and answers a brief with what held, what failed and which rules apply. It began as a folder in Design Atlas Templates, where the skill could not reach it.
- `match` shows which faces, pictures, motion and colours go together, with the evidence. `mix` joins parts that held in different designs into combinations nobody has tried and names the bet. `check` reads its limits from the rules themselves, so a new or imported rule is checked without new code.
- Sharing: `share` writes one pack file for your own next account or for others, `import` shows a plan first. Known entries are added once, newer versions update, near duplicates and contradictions wait for one decision, other ledger types are left alone, and hostile entries are refused. Private builds, quoted words and listed names stay behind in a pack for others. Packs are ai-blueprint files, so Atlas Mapper reads them as they are.
- The ledger starts empty. A starter pack holds seventeen public references and fourteen rules. "Fill my design ledger from our past work" goes through past chats, memory and project files with you (LN-10).
- New rules LN-08 to LN-12 in module 13; the ledger is in the working loop, the routing table and the precedence ladder of `SKILL.md`; TY-01 points to it.

## 0.7.0, 10 December 2026

- Security first: LN-06 now starts by checking a new source is safe before it is read as material (scripts read, manifests checked for hooks and servers, text scanned for hidden characters and prompt injection, images checked, every package and CDN version audited against an advisory database, license read). New FL-26: no unchecked third party code in a build (exact versions, audited, official publisher, no fetching install scripts, integrity hashes on CDN scripts, lockfile committed). CT-09, CT-10 and CT-05 point to it.
- Mapped Motionsites-AI/claude-skill (MotionSites web builder) after it passed that check: its one script is a local screenshot tool, its manifests hold no hooks or servers, its text holds no hidden characters or injected instructions, its images are clean, and the library versions its recipes load (three.js 0.150.1, 0.160.0 and 0.170.0, hls.js 1.5.20, GSAP 3.12.5, Draco 1.5.7) have no known advisories. Only its MIT parts were used.
- New rules: LY-16 footage and photographs behind text; FL-25 the floor for background video.
- Extended: height queries for short laptops (LY-08); an early screenshot for a blank first paint (RV-11); writing a prompt for an AI builder (RP-08); releasing entrance transforms (MO-06); a touch alternative for a pointer signature (MO-11); MotionSites' technique recipes as vocabulary (CT-05).
- Routing for video and for adding third party code in `SKILL.md`. Sources map redrawn with eighteen sources and a video concept; all three plates redrawn; the sources plate names its red concepts first.

## 0.6.0, 10 December 2026

- Mapped four more sources with Atlas Mapper and rechecked 21st-dev/magic-mcp, which now ships nine skills; added only what the Atlas lacked: pmndrs/react-three-fiber, rdev/liquid-glass-react, ruucm/shadergradient and collidingScopes/liquid-logo.
- New rules: SG-10 material effects (glass, shader gradients, liquid marks) only when a reference asks, and how to build each; FL-24 the budget for canvas, WebGL and shader scenes; CO-09 colour through a 3D renderer; CT-10 3D, shader and glass libraries.
- Extended: choosing from a catalog by evidence (CM-12); new patterns in the use layer need references (SG-05); after a rejection, go back to the user's words (RP-10); proof kept apart from taste in reviews (RV-06); `21st review` as a detector (CT-05); 21st's own skills defer to this skill's process (CT-09); product and launch videos out of scope (CT-07); cross references from DQ-14 and SG-04 to SG-10.
- Routing for 3D, shader, glass and animated logo work in `SKILL.md`.
- Licenses and notices for the four sources. Sources map redrawn with seventeen sources and three new concepts; all three plates redrawn, and the hero plate now counts its rules from the module files.

## 0.5.1, 6 December 2026

- `sources-map/`: the Atlas Mapper map of the thirteen source repositories (chart, overlap, families), moved here from the Atlas Mapper repo, where it did not belong. Redrawn with a newer Atlas Mapper that no longer counts license files as content.
- README: Plate III, the sources, and a short account of where the rules come from.

## 0.5.0, 4 December 2026

- Mapped five more sources with Atlas Mapper and added only what the Atlas lacked: nutlope/hallmark, heydamir/unslop, lucasmarkes/hairline, 21st-dev/magic-mcp (21st MCP) and meta/astryx.
- New rules: RP-11 decide how much to change; DR-11 material inventory; DR-12 real brands from their own sources; LY-14 build from the visitor's job; LY-15 page invariants; MO-16 pointer reactive figures; CP-11 small copy; FL-20 to FL-23 layout safety; RV-13 fresh reviewer; RV-14 verification budget; RV-15 refinement pass order; CM-12 parts from catalogs and design systems; CT-08 imagery sources; CT-09 component marketplaces and design systems; DQ-28 looping motion.
- Extended: template words do not count as references (RP-02); keeping content and wiring (RP-04); hero visible at 1280 by 800 and picture share (LY-08); navigation density (LY-09); chart hierarchy and stat cards (LY-10); hero copy limits (CP-03); quiet chrome around one or two rich moments (SG-05).
- Licenses and notices for the five sources; CC BY 4.0 attribution for unslop. Plates redrawn with the new counts.

## 0.4.0, 29 November 2026

- New module `00-reference-point.md`: every design starts from a reference point. The design conversation in order (bring, state the purpose, keep, reference point, study, prototype, build, review, record); words and works as references; studying references in a real browser; the translation table; anchoring a reference to what the product does; keeping what the user likes; building through drafts and AI app builders; reviewing against the references.
- Signature sources now start from the user's references and the product's function (SG-02, SG-03).
- Finish gate checks the references, that the page is still alive after a minute, and an honest unique or common verdict (RV-12).
- Learning keeps three files: `DESIGN.md`, `TASTE.md` with accepted and rejected directions, and the new `REFERENCES.md`; taste travels with AI Account Handoff (LN-07).
- Two more defaults to question: replacing a liked design when asked to improve it (DQ-26), and designing with no reference point (DQ-27).
- Plates redrawn with the Reference Point territory.

## 0.3.0, 28 November 2026

- New module `15-signature.md`: design as a human act; the replication test; where a signature comes from (the subject's data, process, material, place, language); generating from truth, not chance; hand-made qualities; where originality is spent and where convention serves.
- Playwright folded in: real browser verification with Playwright CLI (`RV-11`), a finish gate (`RV-12`), component state galleries (`CM-11`).
- taste-skill 2.5 and impeccable rechecked for overlap; new material added only where the Atlas had none: one idea per screen, the hero entrance and composed moments, the hover layer, real brand marks.
- Sections are separated by composition, not hairlines (`LY-13`). Three more defaults to question: dark luxury editorial, the glowing node network, hairlines everywhere (`DQ-23` to `DQ-25`).
- README redrawn as plates: the Atlas as a sea chart, and the real cross references between modules as trade routes.

## 0.2.0, 26 November 2026

- Slimmed to what Claude needs to use the skill: SKILL.md, 14 reference modules, templates, chart data.
- Mapping tools moved to their own skill, Atlas Mapper.

## 0.1.0, 26 November 2026

- First version: 15 modules, one owner per topic, precedence ladder, requirement based direction selection, learning loop with DESIGN.md and TASTE.md.
