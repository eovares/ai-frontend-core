---
name: figma-token-structure
description: Defines and generates a Figma file structure (pages, variable collections, modes, styles and a per-page template) for a design token system. Use when organizing a design system in Figma from DTCG tokens. Do not use for general Figma layout work or for generating token values.
---

# Figma token structure

Use this skill to plan and build the Figma file for a token-based design system: which pages exist, which variable collections and modes hold the values, which Figma styles cover what Variables cannot, and how every token page is laid out. It is project-agnostic. Project specifics (brand names, category lists, token prefixes) come from the project's own context files, never from this skill.

## Inputs

1. The token source: DTCG 2025.10 JSON files, resolved or not.
2. The layer model: usually Foundations (raw values), Semantic (roles that alias Foundations), Themes (modes and brands that change Semantic), and Components (optional).
3. The target Figma file, if one exists (ask for its key or link only when a Figma connector is available).

If any of these is missing, ask once and proceed with the defaults below.

## Step 1: Define the layers

Each layer owns one job:

- **Foundations**: raw scales only (color steps, type sizes, spacing steps, and so on). No use is stated here. Values are the source for Semantic.
- **Semantic**: named roles that alias Foundations, grouped by use (surface, background, text, icon, border, and so on). Roles never hold raw values.
- **Themes**: modes (for example light and dark) and brands. A theme overrides only the roles it changes.
- **Components**: optional. Components consume Semantic roles only.

Rule: a value lives in one layer only. If a Semantic token holds a raw hex, move it to Foundations and alias it.

## Step 2: Build the page list

Pages are named `<Layer> - <Category>` with a plain hyphen, one page per token category, plus a divider page per layer.

- Foundations: `Foundations - <Category>` for each scale, preceded by a `Foundations` divider.
- Semantic: a `Semantic` divider, then `Semantic - <Category>` for each role group.
- Themes: one `Themes` page.
- Components: one page per component family, only when present.

Keep the category order identical in the page list, the Related links and the navigation. Do not put two categories on one page.

## Step 3: Map tokens to Figma primitives

Choose the primitive by what Figma can represent. Do not force a token into a type it does not fit.

| Token type | Figma primitive | Notes |
|---|---|---|
| color | Variable (COLOR) | Holds the modes of Semantic |
| dimension (space, size, radius, border width, breakpoint) | Variable (FLOAT) in px | Breakpoints are px in Figma even when code uses rem |
| number (opacity, z-index, line height) | Variable (FLOAT) | z-index is a reference only: Figma has no stacking order |
| string (font family) | Variable (STRING) | |
| typography (size, line height, weight, spacing together) | Text style | Variables cover the parts, the style holds the combination |
| shadow | Effect style | Shadow is not a variable type; build it from color and dimension variables |
| duration and easing | Variable (FLOAT) for duration; easing stays in code until a spike proves a binding | |

Variable names use `/` as the group separator (`color/surface/default`); the token path uses `.` (`color.surface.default`). Keep the two in one table so both sides can be checked.

## Step 4: Define collections and modes

- One collection per layer that needs modes: Foundations (single mode), Semantic (one mode per color mode, for example Light and Dark), Themes handled as modes of Semantic or as a separate collection, whichever keeps the roles resolvable.
- Brands are a mode axis, separate from light and dark. Only the active brand is resolved in the file; inactive brands stay defined in the source.
- A Figma collection must hold a single value type per variable. Split mixed groups.

## Step 5: Lay out each token page

Every token page uses the same blocks, in this order:

1. **Header band**: layer overline, category title, one-line summary.
2. **Definition**: a lead sentence saying what the category is, then one short paragraph on what it is for and what it is not. For Foundations, say explicitly that values have no use on their own.
3. **Specimen**: a visual of the values at their real size (swatches, bars, squares, shadow tiles, type samples).
4. **Tokens table**: columns Token | Value | Meaning. Value shows the raw value and the alias when the layer aliases. Meaning is one short phrase.
5. **Use column**: include it only on the layers that show usage (Foundations and Components by default). Leave it out of Semantic and Themes unless the project decides otherwise.
6. **Figma location**: the collection, variables or styles, modes, and the count.
7. **Related**: links to the layer divider and the category docs.

Every page is ended by a Related line, never by a table.

## Step 6: Generate

1. Write the full structure as a spec (page list, collections, modes, variable and style list) before touching Figma. Show it to the user for approval.
2. Create divider pages first, then category pages in order.
3. Create collections and modes, then variables, then styles.
4. Fill each page from the template. Values come from the token source, never typed by hand.
5. Set the Figma location text on each page to match what was created.

If no Figma connector or tool is available, output the spec and a page-by-page checklist, and say that nothing was created in Figma.

## Step 7: Verify

- Count: variables per collection and styles per type match the token source.
- Every Semantic alias resolves to an existing Foundations variable.
- Every mode resolves to a value for every variable in its collection.
- Page names follow `<Layer> - <Category>` exactly and appear in the agreed order.
- Each page has the seven blocks in order, and the Use column appears only where allowed.
- No raw value appears on a Semantic page except in the Value column as an alias display.
- Figma location text equals the real counts.

Report any mismatch with the exact token path or page name. Do not mark the structure done while any check fails.

## Rules

- Never invent a token, value, mode or brand. If the source lacks it, ask.
- Keep page names, token paths and variable names in the source language of the project.
- Changes to the structure go through the spec first, then Figma, never the other way round.
- Do not publish or share the Figma file unless the user asks.
