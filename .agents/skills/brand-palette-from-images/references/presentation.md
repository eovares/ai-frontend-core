# Presentation guide

Show results in this fixed order. Keep it visual; prose is short.

## 1. Options

One card per theme: hero swatch with the English name, a mini 50-950 strip, hex, family,
OKLCH, step, and a `default` pill when applicable.

## 2. Explanation

Per theme: a sentence of rationale tied to the images, the rest-color step, contrast numbers,
and a table of hue gaps to the status families (closest four) with ok/watch/clash.

## 3. Components

Per theme, **light and dark side by side** (never only one, never only a toggle). Each panel is
a small app screen: navigation bar, hero panel with all button states (primary, hover, pressed,
outline, subtle, disabled) and a link, three stat tiles with mini bars, tabs, default / focused /
error inputs, checkbox, radio, switch, progress bar, brand and status badges, four alerts, a table
with status badges, confirm/delete buttons and a toast. Demo colors are hardcoded hexes inside
the panel by design so the true palette shows in both modes.

## 4. Role tokens

One card per theme: rest, hover, pressed, subtle, text and on-color for light and dark.

## 5. Full palette

One grid: brand scales, status families, neutral, then white and black. Swatches copy the hex on
click and show contrast on white on hover.

## Where to render

- Chat: `render_preview.py --fragment` output in an inline visual/widget tool.
- Page or file: `render_preview.py --outdir` produces one self-contained HTML file per theme
  (no network requests). Publish each with the host's page artifact type if sharing is wanted.
- Documents: always one file per theme. `build_theme.py --outdir OUT` writes `<id>.theme.json`,
  `<id>.md` and `<id>.tokens.json`; `render_preview.py data.json --outdir OUT` writes `<id>.html`.
  Each file stands alone (theme scale + shared status families, neutral, white, black) and shows
  light and dark. Hand each `.md` to the host's document type for a formatted doc if wanted.
- If no inline visual tool exists, send the HTML file and summarize options in a table.

## Style rules for hand-built widgets

Sentence case, two font weights (400 and 500), no gradients, at most two columns on narrow
screens, system fonts, neutral chrome so the palette is the only color.
