# 05 Color

Owner of: palette strategy, dosage, theme choice and contrast tuning. Token structure is in 03.

## CO-01 Color comes from somewhere

Walk into the physical version of the subject: materials, light, objects. The palette should feel like it came from that world, not applied to it. Choose hue from product meaning and the chosen direction, never from category habit (blue for finance, green for health) unless a requirement makes the convention useful.

## CO-02 Light or dark from the use scene

Decide the default theme by who uses it, where, and under what light. Category never decides on its own. Offer the other theme when the product is used across settings.

## CO-03 Dosage

- Name the strategy before choosing values: restrained, committed or immersive.
- Restrained (the Operate floor): a dominant neutral, a secondary tone, about 10 percent accent. Accent is for primary action, current selection and state, never decoration.
- Committed or immersive (Persuade, Experience): the strongest color owns a deliberate region or role instead of scattering as small accents.
- One accent used with intent beats several used without thought. Gray builds structure; color communicates.

## CO-04 Work in OKLCH for new palettes

Use OKLCH for new web palettes so lightness and chroma can be adjusted predictably; keep the project's existing color space otherwise. Build ramps by stepping lightness at constant hue, reducing chroma at the extremes.

## CO-05 Neutrals

Tint neutrals toward the brand hue only when it creates real cohesion; neutral gray is valid. Pure black is fine; a near-black tinted only to look designed is a default to question (DQ-05).

## CO-06 Contrast

Body text and placeholders at least 4.5:1, large text and meaningful icons at least 3:1, focus indicators at least 3:1 against both neighbors. On colored surfaces derive secondary text from the surface or foreground hue, not generic gray. Interactive states raise contrast: hover, active and focus are more prominent than rest.

## CO-07 Meaning never by color alone

Status, errors and chart categories also differ in icon, label, shape, pattern or lightness. Keep semantic meanings consistent across the product, and respect domain conventions (red is not always loss in every market).

## CO-08 Data palettes

Categorical palettes differ in lightness and hue so they survive color blindness and grayscale. Sequential palettes step lightness; diverging palettes meet at a neutral midpoint. Limit categories to what a legend can hold; group the rest.

## CO-09 Colour through a 3D renderer

A WebGL renderer converts colour spaces and applies filmic tone mapping by default (react-three-fiber uses ACES), so a brand colour on a lit mesh will not match its token. Where a surface must show the palette exactly (a logo, a flat panel, a gradient built from tokens), switch tone mapping off for it (`flat` on the canvas, or `toneMapped={false}` on the material) and compare the rendered pixel with the token in a screenshot. Lit, shaded objects may drift; the flat brand moments may not.
