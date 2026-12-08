# Contrast and color-vision checks for a brand

## Contrast (authority: the repo)

The project's contrast test checks the required pairs for every mode and brand. A second
implementation that agrees within a small tolerance (for example 0.01) is good practice. A new
brand adds its pairs to the project's pair list; state each ratio in the context file.

Minimums (WCAG 2.2 AA): text 4.5:1; large text 3:1; UI components and focus indicators 3:1.

Pairs that matter for a brand: text on the brand fill (an inverse text role on the brand background),
brand text on each surface, brand icon, and the focus and selected borders on surfaces.

## Color vision (review aid: `scripts/cvd_sweep.mjs`)

For each brand and mode the script compares the brand fill with the same step of the state and
accent families (green, red, amber, teal) under normal vision, protanopia, deuteranopia and
tritanopia, using CIEDE2000 on culori's simulation at severity 1.0.

- Compare each fill with every state and accent family, not only the nearest one. A sweep that checks only one family can pass and miss that a hue change worsened the pairs with another. The script's default set is green, red, amber and teal; change it with `--families`.
- Decide on the real roles, not on the wide net alone. The script prints a second view: the brand fill against the state fills, and brand text against state border, icon and text, as resolved in the built JSON. The wide net can flag a pair that does not matter on the real roles, and the reverse; decide on the real roles and record the evidence.
- Default threshold: delta E of 4.5 (`--threshold` or the profile changes it; the user sets the
  project's value). Flag anything lower and take it to the user. Do not fail the build on it.
- The simulation model comes from the culori library and was not checked against its source. Treat
  the numbers as a review aid, not a certification. State this when reporting.
- Before a brand is activated, rerun the sweep. Keep the table in the project's brand docs.
- Paths, folder names and role keys the script reads are flags or profile keys (see the header of
  `cvd_sweep.mjs` and [profile.md](profile.md)).

## If a pair is weak

Options, in order: change the step (cheap, may break contrast), change the hue of the family
(large; see the hue change rule in `theme-contract.md`), or accept it with a recorded reason. The
user decides.
