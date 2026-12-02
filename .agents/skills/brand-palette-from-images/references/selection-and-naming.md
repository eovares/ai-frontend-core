# Selecting seeds and naming themes

## Selecting seeds from images

- Use `candidates` from `extract_palette.py` as a starting point, then judge visually.
- Ignore near-neutral clusters (chroma below 0.05) and extreme lightness (< 0.30 or > 0.75).
- Keep options at least 25 degrees apart in hue so they feel like different themes.
- Seed must work as a filled button with white text: contrast >= 4.5:1 on `#FFFFFF`.
- If an image-derived color fails, keep its hue and adjust lightness toward step 600 to 700
  rather than changing hue; say so in the explanation.
- Warm hues (orange, yellow) are hard to use as a brand: yellow becomes olive-brown at button
  lightness and orange sits close to red and amber. Mention this if the images are warm.
- When the user already has themes, treat them as fixed and add options that keep >= 25 degrees
  from them and from status families.

## Naming (English)

- One word, 3 to 8 letters preferred, evocative of the source image or the color (Dusk, Ember,
  Slate, Moss, Harbor, Plum).
- Nature, materials or places beat abstract words; avoid trademarks and generic names (Blue 1).
- Names must be distinct from base family names (blue, magenta, lime) and from role names
  (info, danger).
- Lower-case id (`dusk`), Title-case label (`Dusk`).

## Hue anchors (OKLCH, degrees)

red 27 · orange 50 · amber 75 · yellow 100 · lime 125 · green 150 · teal 195 · cyan 225 ·
blue 251 · indigo 275 · purple 300 · magenta 352.

## Peak chroma defaults (cmax)

blue 0.115 · magenta 0.19 · lime 0.125 · red 0.19 · amber 0.15 · green 0.15 · teal 0.11 ·
purple 0.16. By default cmax is derived from the seed color; pass `hue` and `cmax` in the spec
only to reproduce an existing palette exactly.

## Status hue nudging

`build_theme.py` shifts each status family within a semantic range (red ±8, amber ±12,
green ±20, teal ±25, purple ±25 degrees) to keep >= 30 degrees from every brand hue. If a brand
hue still lands within 25 degrees of a status family, change the seed or accept the gap and keep
icon + text on every status.
