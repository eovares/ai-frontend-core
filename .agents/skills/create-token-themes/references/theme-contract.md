# Theme contract and default rules

Source of truth: the project's theme docs and its resolver file. This file lists the defaults the
checker uses when there is no profile, and the rules it can enforce. If the project disagrees, the
project wins; put its contract in the profile (see [profile.md](profile.md)).

## Layers

| Layer | Folder (typical) | Holds |
| :--- | :--- | :--- |
| Foundations | `tokens/base/` | Raw values. No meaning. |
| Semantics | `tokens/semantic/` | Roles. Each points at a base step. |
| Themes | `tokens/themes/` | References only. A mode re-points semantic roles. A brand fills slots. |

Resolver order is usually: base, semantic, mode, brand, with a default mode and a default brand.

## Brand slot contract

A brand file defines a fixed set of slots under one root (default `brand`), one group per mode:
`<root>.<mode>.<slot>`. Typical slots: a fill with hover and pressed states, text, icon, focus
and selected. The mode files connect the semantic roles (for example a brand background, brand
text, focus and selected borders) to the slots.

A brand never overrides a semantic role and never depends on the active mode.

Without a profile the checker takes the slot set from the first brand file and requires every
other brand to match it. With a profile it takes `modes` and `brand_slots` from it.

## Default rule set the checker enforces

| Rule | Check |
| :--- | :--- |
| Resolver | Every modifier file is a resolver reference, and no theme file references a modifier file |
| Brand keys | Brands define only keys under the brand root; modes define none |
| Brand files | Each brand holds both modes side by side and the same slot set |
| No literals | Every theme value is `{<color root>.<family>.<step>}` or another alias; no literal color |
| No new names | Every key in a mode file exists in the semantic layer |
| Geometry | Modes do not override space, radius, size, border width, layer, typography, opacity, motion (`geometry_roots` and `geometry_prefixes` in the profile replace this list) |
| One family | One base family per brand; all slots use it |
| Step direction | Optional warning: with `step_directions` in the profile, hover and pressed must move the expected way across the fill chain |

## Rules checked elsewhere

| Rule | Where |
| :--- | :--- |
| Contrast pairs (text on fill, brand text on surfaces, focus and selected) | the project's contrast test |
| Color-vision distance between a brand and the state colors | `cvd_sweep.mjs` (review aid) |
| Mode and brand switching, sequence of changes | the project's browser tests, per engine |
| State indicators, forced colors | the components work |

## Runtime rules for consumers (common practice, confirm with the project)

1. Read roles with `var()`, for example `background-color: var(--background-brand)`.
2. Avoid `light-dark()` for mode-dependent values where an ancestor can set `color-scheme`
   through an attribute: WebKit versions have returned the wrong value. Check the project's
   browser support notes.
3. Do not set `color-scheme: light` or `dark` as the default on `:root` if the system preference
   should apply.
4. Components use semantic names, never base names.

## Hue change rule (family change)

To change the hue of a family: keep each step's OKLCH lightness and chroma, set the new hue, clamp
chroma to sRGB. Check text on fill, brand text on surfaces and the color-vision sweep. This is a
large change: use SDD.
