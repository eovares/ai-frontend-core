---
name: brand-palette-from-images
description: >
  Turns reference images (photos, moodboards, screenshots) into one or several brand or theme
  color options for a design system. Extracts dominant hues, proposes English-named themes with a
  selected seed color, generates gamut-safe 50-950 scales, checks WCAG contrast and hue collisions
  against status families (danger, warning, success, info, discovery), then shows each option
  visually: name and color, explanation, rich component examples with light AND dark always shown
  side by side, role tokens, and the full palette in a single view. Project-agnostic. Can also
  produce documents (Markdown, DTCG token JSON, HTML preview).
  Use when asked to define, explore, compare or name a brand color, theme or palette from images,
  or to preview a brand theme with components. Do not use for editing existing token files
  (use design-tokens-workflow), validating token JSON (use design-tokens), or syncing with Figma
  (use sync-figma-token).
compatibility: Python 3.9+, numpy, Pillow
metadata:
  author: workspace-architect
  version: "1.0"
---

# Brand palette from images

Generic workflow that turns images into reviewable brand/theme options. It is not tied to any
project: no theme, name, hue or status color is assumed. Scripts do the math; the agent makes
the creative choices (which hues, which names) and presents the result.

## Inputs

- One or more image paths (required for extraction).
- Optional intent: attributes ("calm, trustworthy"), hue preference ("blue-ish"), number of options
  (default 3), existing themes to keep (pass them as fixed seeds in the spec), custom status
  families (spec `system`), and whether status hues may be nudged (`autoshift`, default true).

## Workflow

1. **Extract.** Run `python3 scripts/extract_palette.py IMG... -k 8` and read `clusters`,
   `hue_histogram_30deg_bins` and `candidates`. Look at the images too; dominant pixels can be
   background (sky, wall) rather than the subject.
2. **Choose options.** Pick 1 to N seeds (default 3): distinct hues at least 25 degrees apart,
   mid lightness (OKLCH L 0.40 to 0.60), moderate chroma, usable as a filled button with white
   text (4.5:1). Prefer a seed that is already a real color in the images. Rules in
   [references/selection-and-naming.md](references/selection-and-naming.md).
3. **Name in English.** One short, evocative, single-word English name per option, drawn from
   the images or the color itself. Naming rules in the same reference.
4. **Build.** Write a spec (see `assets/example-spec.json`) and run
   `python3 scripts/build_theme.py spec.json --out theme-data.json`.
   Read `notes`, `collisions` and each status family's `shifted` flag; adjust seeds if a clash
   (< 25 degrees) remains after auto-shift.
5. **Show in chat**, in this order (details in [references/presentation.md](references/presentation.md)):
   1. Options: each theme with its name and selected color (hex, family, OKLCH) and its light
      and dark rest colors.
   2. Explanation: why it fits, contrast numbers, hue gaps to status families.
   3. Components per theme, **light and dark always shown side by side** (navigation, buttons in
      every state, stats, tabs, inputs, controls, badges, alerts, table, toast).
   4. Role tokens: the same roles resolved in light vs dark.
   5. Full palette in a single view (all brand scales, status families, neutral, white, black).
   Use `python3 scripts/render_preview.py theme-data.json --out preview.html --fragment` and
   display the fragment with the host's inline visual tool when one exists. Otherwise build it
   with the host's native widgets, or send the HTML file.
6. **Documents: one file per theme.** Every document output is split by theme, never one
   combined file. Per theme `<id>`: `<id>.html` (full visual page, light and dark), `<id>.md`
   (report with light and dark role tables) and `<id>.tokens.json` (DTCG color tokens).
   ```
   python3 scripts/build_theme.py spec.json --out theme-data.json --outdir OUT
   python3 scripts/render_preview.py theme-data.json --outdir OUT
   ```
   Each file contains the theme's own scale plus the shared status families, neutral, white and
   black, so it stands alone. Use the host's document or page artifact type per file when
   available. Combined `--out/--md/--tokens` files exist only for side-by-side comparison in
   chat. Never overwrite existing token files without being asked.
7. **Confirm.** Ask which option becomes the default and which to drop. Do not edit the
   repository's token sources unless asked; hand off to `design-tokens-workflow` for that.

## Conventions this skill encodes

- Brand is an alias to a base hue family (no family called `brand`); themes are brand overrides
  on top of light/dark mode.
- Scales are generated in OKLCH with gamut clamping (`scripts/oklch.py`); the seed replaces its
  nearest step and becomes the rest color when it sits at 600 to 800 and passes 4.5:1 on white.
- Light roles: subtle 100, text 700, rest 600/700, hover/pressed one/two steps darker. Dark roles:
  rest 400, hover 300, pressed 200, subtle 900, label `#0E1117`.
- Status families default to red (danger), amber (warning), green (success), teal (info),
  purple (discovery). Their hues are nudged within a semantic range to keep >= 30 degrees from
  the brand hues; override families or disable the nudge via the spec (`system`, `autoshift`).
- Every document or preview the skill produces includes both light and dark versions.
- Hue gap to a status family: ok >= 45, watch 25 to 44, clash < 25. Status colors always pair
  with icon and text, never color alone.
- English only for names, labels and generated text.

## Output checklist

- [ ] Every option has an English name, hex, family and OKLCH.
- [ ] Contrast numbers shown (rest on white, text on white, dark rest vs label).
- [ ] Hue-gap table against status families; clashes called out.
- [ ] Light and dark versions of every theme shown together, never only one or a toggle.
- [ ] Role tokens shown for light and dark.
- [ ] One full-palette view includes brand scales, status, neutral, white and black.
- [ ] Documents produced as one file per theme (html, md, tokens), each with light and dark.
