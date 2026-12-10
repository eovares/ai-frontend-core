---
name: generate-design-token-docs
description: Exports the design tokens in tokens/ (W3C DTCG JSON) as documentation, either Markdown files under docs/design-system/design-tokens/ or one self-contained HTML file under dist/, and updates existing exports when the tokens change. Asks first whether to export as docs or HTML; HTML exports Foundations by default and asks whether to add Semantics, Components or Themes. Use when asked to document, export, render, show or update the design tokens as docs or HTML. Do not use to edit token JSON (use design-tokens-workflow), to validate token files (use design-tokens), or to sync Figma variables (use sync-figma-token or cc-figma-tokens).
compatibility: Python 3.9+ (standard library only). Reads a tokens/ folder with the parts base or foundations, semantic or semantics, components and themes.
metadata:
  author: Edward Ovares
  version: "1.1"
---

# Export design tokens

Turns the DTCG token files in `tokens/` into readable documentation. The script `scripts/export_design_tokens.py` does the work; this procedure decides the mode, the parts and the output, then checks the result.

The four parts of the design tokens are **Foundations**, **Semantics**, **Components** and **Themes**. They map to folders under `tokens/`:

| Part | Folders under `tokens/` |
| :--- | :--- |
| Foundations | `base/` or `foundations/` |
| Semantics | `semantic/` or `semantics/` |
| Components | `components/` |
| Themes | `themes/` |

## Procedure

1. **Ask the output mode first.** Ask the user to choose one of two options: `docs` (Markdown tree in `docs/design-system/design-tokens/`) and `html` (one file in `dist/`). Do not start before the answer, unless the user already named the mode.
2. **If the mode is `docs`:** export every part. Do not ask for parts.
3. **If the mode is `html`:** Foundations is always included. Ask one multi-select question for the extra parts: Semantics, Components, Themes. Skip the question if the user already named the parts.
4. **Find the tokens.** Look for `tokens/` at the root of the target repository. If it is missing or has no JSON tokens, stop and report it. Never invent tokens.
5. **Run a dry run first:** `python3 <skill>/scripts/export_design_tokens.py --tokens tokens --mode <docs|html> [--parts ...] --dry-run`. Show the list of new, updated, unchanged and stale files to the user.
6. **Run the export** without `--dry-run`. In `docs` mode, pass `--out docs/design-system/design-tokens` (the default). In `html` mode, pass `--out dist` (the default), which writes `dist/design-tokens.html`.
7. **Update mode.** Re-running the export rewrites only the files whose content changed, so it is also how exports are updated after token edits. Files that are no longer generated are reported as `stale` and kept. Add `--prune` only after the user confirms that the stale files can be deleted.
8. **Verify.** Run `python3 -m unittest discover -s <skill>/scripts -p 'test_*.py'`. Open at least one generated file and check that its tokens and aliases look right. Report the summary: counts per part, new, updated, unchanged and stale files, and warnings.
9. **Next step (Figma).** This skill never writes to Figma. If the user wants the tokens in Figma as well, tell them to run `/sync-figma-token` themselves. That skill is user-invoked only and stops for approval before it applies any change, so do not start it from here.

## Output rules

- The exported files are generated. Never edit them by hand; change the source in `tokens/` and export again.
- Definition text comes from the `$description` of the category group. Meaning comes from the `$description` of each token. Use comes from `$extensions.docs.use` of each token. A missing value is written as `-`, and the summary reports how many tokens have no `$description`.
- Aliases are shown as the reference followed by the resolved value, for example `{color.blue.500} -> #1a3380`. An alias that cannot be resolved is marked `(unresolved)` and listed as a warning.
- Deprecated tokens (`$deprecated`) keep their row and say so in Meaning.
- Output is in English.
- Do not copy values into the templates. Everything is read from `tokens/`.
- Markdown tables: Foundations and Components tables have a `Use` column. Semantics and Themes tables do not (the semantic blocks have no Use column in the design-tokens decisions register).
- HTML tables are `Token | Value | Meaning` in every part. There is no Use column in the HTML.
- HTML page structure, one page per category, as in the Figma page templates: a header band with the part as overline and the category as title; a Definition, where the first paragraph of `$description` is the lead and paragraphs are split by a blank line; then the tokens table. Each value has a neutral sample, and its raw value sits below it in mono: a colour swatch for colours, a bar for dimensions and durations, a tile for shadows (offset and blur are resolved one by one), a fill for opacity, and a sample text for font families and sizes.
- The HTML uses the frame roles of the design-system HTML notes (surface, text and border roles, with light values from the brand theme). It is responsive: below 900 px the table stacks.

## HTML page templates

The folder `assets/examples/` holds example HTML pages, one per page template of the Figma structure, generated from one brand's tokens (see `assets/examples/README.md`). They are visual proxies: the values shown must come from `tokens/`, and the page text is written by `scripts/gen_components.py`. The markdown templates for the components (`figma-page-templates.md`) are maintained by hand in the tokens repo, not generated (CMP-93).

| File | Page |
| :--- | :--- |
| `cover.html` | Cover |
| `divider-foundations.html` | `— Foundations —` |
| `divider-semantic.html` | `— Semantic —` |
| `divider-themes.html` | `— Themes —` |
| `themes.html` | `Theme - <Brand>` |
| `divider-components.html` | `— Components —` |
| `component-<name>.html` (20 files: icon, spinner, field, popover, menu-item, link, badge, tag, button, checkbox, radio, toggle, card, tooltip, text-field, alert, dropdown, modal, select, form) | `L<level> - <Name>` (illustrative) |
| `foundations-color.html`, `-typography`, `-space`, `-size`, `-border`, `-radius`, `-shadow`, `-opacity`, `-motion`, `-breakpoint`, `-z-index` | `Foundations - <Name>` |
| `semantic-color.html`, `-typography`, `-space`, `-size`, `-radius`, `-border-width`, `-elevation`, `-layer`, `-motion`, `-opacity` | `Semantic - <Block>` |

Use the file that matches the page name. Do not edit a file to add a value that is not in `tokens/`.

## Component templates

The component pages in `assets/examples/` are generated, not edited by hand. Run the generator from the skill folder, pointing it at the tokens repo:

```
DESIGN_TOKENS_REPO=<repo> python3 <skill>/scripts/gen_components.py
DESIGN_TOKENS_REPO=<repo> python3 <skill>/scripts/check_specimen_pairs.py
```

- `DESIGN_TOKENS_REPO`: root of the repo that has `tokens/`. Default: the current directory.
- `DTOKENS_COMPONENTS_SRC`: components definitions markdown. Default: `<repo>/.agents/context/design-tokens-components.md`.
- `DTOKENS_BRAND`: brand file read from `tokens/themes/brands/` for the component values. Default: the `default` of the resolver's `brand` modifier, else the first brand file.

`gen_components.py` writes the 20 component pages and the divider into `assets/examples/`, and `overview.md` into `<repo>/docs/design-system/design-tokens/components/`. It does not write `figma-page-templates.md`: that file is maintained by hand in the repo, and the run prints `figma-page-templates.md not written`. `check_specimen_pairs.py` runs the generator and fails on a contrast below 4.5:1 for text or 3:1 for non-text, or on a token that the page needs and the tokens do not have.

## Files

- `scripts/export_design_tokens.py`: the exporter (Markdown and HTML, dry run, update, prune), rendering per-module `v<version> · <status>` lifecycle badges and leaf-token lifecycle notes across all 4 tiers (`foundations`, `semantics`, `themes`, `components`) from `$extensions["com.design-system.lifecycle"]`.
- `scripts/test_export_design_tokens.py`: unit tests for the exporter.
- `scripts/gen_components.py`: generator of one `component-*.html` page per component and `divider-components.html` (Specimen, tokens table, notes). It reads `.agents/context/design-tokens-components.md` and `tokens/`, writes the pages to `assets/examples/`, and also writes `overview.md` in `docs/design-system/design-tokens/components/` of the tokens repo. It does not write `figma-page-templates.md` (maintained by hand, CMP-93). Importing it runs the whole generation.
- `scripts/a11y.py`: the Accessibility block, the ARIA attribute in each state caption, dropped rows, rules without a token and the TBD list, and the Component tokens table. `scripts/rows.py`: extra Specimen rows (roles, groups, placements, error summary).
- `scripts/instances.py`, `scripts/specimens.py`, `scripts/tokres.py`: real instances, Specimen blocks and token resolution (light and dark, the default brand) used by the generator.
- `scripts/check_examples_fresh.py`: fails when the saved pages in `assets/examples/` differ from what `gen_components.py` produces now, printing a short diff per stale page. It restores every file afterwards; `--update` keeps the regenerated pages (read the diff first). The generator output is deterministic, so the check does not flap.
- `scripts/check_specimen_pairs.py`: contrast check of every Specimen cell (4.5:1 text, 3:1 non-text, disabled exempt) and missing-token check. It runs the generator first, so it rewrites the pages; exit status 1 on any failure.

## Regenerating the component pages

Environment variables: `DESIGN_TOKENS_REPO` (root of the tokens repo, default the current directory), `DTOKENS_COMPONENTS_SRC` (definitions markdown) and `DTOKENS_BRAND` (default: the resolver's brand default). Back up `assets/examples/component-*.html` and the two files in `docs/design-system/design-tokens/components/` first, because they are overwritten. Run `python3 scripts/check_specimen_pairs.py` from the tokens repo; expect `failures: 0`.
- `assets/examples/`: example pages from one brand (Sea); not part of the export.
- `scripts/gen_components.py`: generates the component pages and their markdown templates.
- `scripts/instances.py`, `scripts/specimens.py`: build the example instances and specimen cells used by the generator.
- `scripts/tokres.py`: resolves token values from `tokens/` for the light and dark modes.
- `scripts/check_specimen_pairs.py`: contrast and missing-token check for every specimen cell.

## Limits

- The exporter reads one token per DTCG object (a node with `$value`). It does not evaluate resolver modifiers. Themes are exported as the token files found in `themes/`.
- The HTML file uses system fonts as fallbacks. Self-hosted fonts are not bundled yet.
- The exporter's HTML has no Specimen block and no page-specific layouts (matrix, ruler, stack); the component pages with Specimen come from `gen_components.py`. It uses one generic sample per token type, so a page that needs its own layout must be built by hand.
- The dark-mode colours of the HTML are approximations. They are not read from `tokens/`.
- The component pages use the brand colours of the Sea theme as CSS variables, so they are not yet regenerated for other brands.
- The Definition texts come from the token files, so they must be written there first. A `$description` with no blank line shows as one lead paragraph.
- Exporting `themes` keeps the first definition of a repeated name and reports the rest as warnings. The brand files repeat the same contract slot names, so those warnings are expected. The exporter cannot load one brand at a time yet. Every run reads all the token folders, so these warnings also appear when only Foundations is exported.
