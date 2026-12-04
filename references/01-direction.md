# 01 Direction: from brief to a chosen world

Owner of: the brief, audience, domain exploration, and how a direction is selected. It works inside what 00 settled: the purpose, what stays, and the reference points. Typography, color and layout values are decided later in 04 to 06; this module decides what they must serve.

## DR-01 Write the brief before any visual thought

Answer in a compact block. Vague words ("clean", "modern") do not count.

```
Who:        the actual person, where they are, what they did five minutes ago
Task:       the one verb this surface exists for (Book a room, Find the failing deploy)
Feel:       concrete quality with a physical referent (calm like a reading room,
            dense like a trading floor, warm like a notebook)
Mode/Kind:  from 02-modes
Reference:  the words and works from 00, and the translation table
Keep:       what the user likes in the existing design (RP-04)
Material:   what is real and available: logo, product screens, photographs,
            prices, addresses, copy, data. What is missing and must be stood in.
Constraint: stack, brand rules, deadline, accessibility needs, languages
```

If the request does not name the subject, propose one concrete subject, audience and primary job as a stated assumption and continue. If the brief is too vague to name the person and the task, ask one short question.

## DR-02 Explore the subject's world

Produce all four before proposing a direction:

- **Domain:** at least five concepts, objects, rituals or vocabulary from the subject's world. Territory, not features.
- **Color world:** at least five colors that exist physically in that world (the patina of a brass fitting, the blue of a surgical drape), not adjectives.
- **Signature:** one element that could only belong to this product, with the data, process, material, place or language it comes from (15, SG-02). If you cannot name one, keep exploring.
- **Graphic tradition:** the publications, signage, notation, packaging or interfaces this audience already knows by heart. Their traditions are material too.

## DR-03 Write the rut line

Write one line that states what you would produce for this brief without thinking: "Default: dark hero, gradient accent, three feature cards, Inter." Then name the three most obvious structural choices for this surface type. These are not banned. They are now visible, which means any of them that survives must be justified by a requirement in DR-05.

## DR-04 Generate candidates, not one idea

When a liked design exists, the first candidate is that design refined with the references (RP-04); the others are offered beside it, never instead of it. Otherwise build three directions from different parts of the subject's world and the references. Each states: the world it borrows from, the first viewport, the signature, and the honest risk. A named catalog style (glassmorphism, bento, aurora) is not a candidate unless the user asked for it. One of the three may be the familiar convention played straight, so the user always has the safe option visible; never pass it off as a discovery.

## DR-05 Select by requirement fit, never by roll or frequency

Score each candidate against the brief, not against taste:

| Criterion | Question |
|---|---|
| Task fit | Does the first viewport serve the one task better than the alternatives? |
| Audience fit | Would this person, in their setting, read it correctly at a glance? |
| Truth | Can it be built with the real material, or does it need invented claims or images? |
| Distinctness | With the name removed, could a stranger guess what the product is? |
| Constraint fit | Stack, performance budget, accessibility, brand rules, languages |
| Mode fit | Does its ambition match the mode (02)? |

Pick the candidate that wins on task and truth first; distinctness breaks ties, never the other way round. Record the choice and its reasons in one line each. If the winner equals the rut on some axis, the record says which requirement made that right.

## DR-06 Commit the token plan

Before code, write:

- Color: 4 to 6 named values, names from the subject's world (`--ink`, `--brass`), not `--gray-700`.
- Type: families and roles (05 and 04 decide the details).
- Layout: one sentence plus an ASCII wireframe of the first viewport; alignment stance.
- System: spacing unit, density, depth strategy, radius scale (03).
- Motion stance: none, functional only, or one authored moment (07).
- Principles: two or three lines on what makes this surface itself.

## DR-07 Review the plan against the brief, then build

Run the replication test (SG-01). Ask of every line: would this come out the same for any similar brief? Revise each line where the answer is yes, and state what changed and why. Only then write code. Confirm with the user when the direction is ambiguous or costly to change; otherwise proceed and show it.

## DR-08 Spend boldness in one place

One memorable element; everything around it quiet and disciplined. If the signature competes with three other loud ideas, cut the others.

## DR-09 Show, do not describe

When an inline render or preview is available, show proposed directions as small live specimens (swatches, the type scale in the real face, the signature component). Reasoning stays in the message; the specimen shows only the visual. When the question is hard to settle in words, build two or three genuinely different versions of the one element behind a switch and let the user pick (see 12, RV-08).

## DR-10 Respect what is pinned

A brief that names an era, material, font, palette or reference is followed exactly, even when it matches a known default. Redirecting a clear brief toward your own taste is a failure. Symbols tied to hate movements or militarism are never used as decoration, whatever the subject's world.

## DR-11 Inventory the material: real, pictures, absent

Before the shape, write one line each:

- **Real:** every concrete thing the user or project supplies: name, claims, numbers, places, dates, images, the product itself.
- **Pictures:** what the page will show and where each comes from: the user's photographs, screenshots of the real product, the product built in code, credited library photographs (14, CT-08).
- **Absent:** every proof the page will not have: logos, quotes, metrics nobody gave.

The shape follows the inventory: a page with pictures leads with them; a page about words carries type and facts. Absent stays absent: a missing fact becomes a marked slot, never an invented figure, quote or logo (10, Honesty).

## DR-12 Real brands from their own sources

Never theme a real brand from memory. Take its marks, colours and type from the brand's own site, files or guidelines, and say where each came from. A real logo, a real product name and a real typeface that is not a default stay as they are, even when the user asks to "make it look better".
