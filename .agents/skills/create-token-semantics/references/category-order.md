# Category order and status

Status as of 2026-12-03, from `claude/design-tokens-semantic.md` and `claude/decisions.md`. Update
this table when a category is saved.

The order follows dependencies: a category comes after the categories whose tokens it aliases or
pairs with.

| # | Category | Token roots | Block name | Status | Open decisions | Depends on |
| :-- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Color roles | `surface`, `background`, `text`, `icon`, `border` | `color` | Approved (C-1 to C-4); repo pending | A11-i (contrast CI), E-1 (accent contrast in the repo) | Base color scales |
| 2 | Emphasis, accent and states | `background` (subtle, bold, accent), `text` (link states) | `emphasis` | Approved (E-1, E-2) | E-1 in the repo | 1 |
| 3 | Typography | `typography` | `typography` | Approved (T-1 to T-3) | Heading contrast at wrapped line count; 56 px cover reflow (review) | Base font tokens |
| 4 | Space | `space` | `space` | Approved (SP-1, SP-2, mobile rule) | None | Base space scale |
| 5 | Size | `size` | `size` | Approved (TM-1) | None | 3, 4 |
| 6 | Radius | `radius` | `radius` | Approved | None | Base radius scale |
| 7 | Border width | `border` | `border` | Approved | None | 1, 6 |
| 8 | Elevation | `elevation` | `elevation` | Approved (EL recipe) | Alphas tuned in the visual pass (A10-l) | 1, 7, base shadow |
| 9 | Layer | `layer` | `layer` | Approved (option A) | None | Base z-index |
| 10 | Motion | `motion` | `motion` | Approved; reduced-motion emission open | A11-l (in the repo), A10-n (Figma round trip) | Base motion |
| 11 | Opacity | `opacity` | `opacity` | Reserved; no token until a component needs one | None | Components |

## Closing passes (after all categories)

- Unused base tokens: list them; keep them (tokens may remain unused).
- Full contrast run across brands and modes, in the repo CI.
- Alias resolution over the whole tree, in the repo build.
- Consistency pass across the project docs and the register.

## Constraints by category

These are the DTCG 2025.10 constraints each category must respect. Check them in Analyze.

| Category | Constraint | Consequence |
| :--- | :--- | :--- |
| Color roles | Color values need `colorSpace` and `components`; semantic color tokens alias base colors | One alias per role per mode |
| Typography | `dimension` takes only `px` and `rem`; letter spacing stored in `em` is not a dimension | Per-property groups instead of the composite (S-1) |
| Space, size, radius | `dimension` needs `unit`, even for zero | Every value is an alias; no literals |
| Border width | `border` composite needs `color`, `width` and `style`; `style` can reference `strokeStyle` | Width and color stay separate; no composite border (A10-i) |
| Elevation | `shadow` needs `color`, `offsetX`, `offsetY`, `blur`, `spread`; `$value` can be an array | Literal zero only for `offsetX` and `spread`; color is its own token |
| Layer | `number` is unitless | Aliases of the z-index scale |
| Motion | `duration` takes `ms` or `s`; `transition` needs `delay` | Groups of `duration` and `easing`, not `transition` (S-2) |
| Opacity | `number` | Reserved until a component needs it |

## Rules for the order

- Work the list top to bottom, except that a category may be defined before its dependency is
  finished. Mark the dependent decision as open.
- Repository and Figma spikes are not decided in a semantic chat. Record them as Pending repo.
- Contrast tests belong to the repository CI. The chat sets the expected pairs; the run confirms
  them.
