# Category order and status

Status as of 2026-12-03, from `claude/design-tokens-foundations.md`. Update this table when a category is saved.

| # | Category | Token group | Status | Open decisions | Depends on |
| :-- | :--- | :--- | :--- | :--- | :--- |
| 1 | Color | `color` | Approved, saved in English | A10-ac, A10-ar (contrast tests), A10-as (green hue), A10-aw (`warning.bold` states), A10-au (link underline), dark theme check | none |
| 2 | Typography | `font` | Approved | A10-ab (visual check), A10-aa (Geist Mono self-host or subset), A10-z (metric overrides), A10-y (Inter 4.1 year), A10-h (Figma spike) | none |
| 3 | Breakpoints | `breakpoint` | Approved (scale) | A10-f (`em` in `@media`, browser test), check that each step is used | none |
| 4 | Sizing | `size` | Accepted | A10-q (48px touch target, `size.40` padding) | Typography (icon sizes) |
| 5 | Border | `border` | Accepted | A10-s (`border.width.8`), A10-i (`dashed` in semantic) | Color (border roles) |
| 6 | Radius | `radius` | Accepted | A10-t (`radius.20`, `radius.24`) | Sizing (focus ring rule) |
| 7 | Shadow | `shadow` | Accepted | A10-k (second source), A10-l (xlarge alpha, `blur.12`) | Color and themes (shadow color) |
| 8 | Z-index | `z-index` | Accepted | Check layer names against `semantic/` | Semantic layer |
| 9 | Motion | `motion` | Accepted | A10-n (Figma `cubicBezier` and `duration` spike) | none in base |
| 10 | Opacity and Spacing | `opacity`, `space` | Accepted | A10-h (Figma `number` spike) | none |

## Rules for the order

- Work the list top to bottom. Color first, because semantic roles and themes depend on it.
- A category can be defined before its dependency is finished. Mark the dependent decision as open.
- Figma spikes (A10-h, A10-n) run as separate tests. They are not decided in a foundations chat.
- Contrast tests (A10-ac, A10-ar) belong to `tests/`. The chat can set the expected pairs; the test run confirms them.
