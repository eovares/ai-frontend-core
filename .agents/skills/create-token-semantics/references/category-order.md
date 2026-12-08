# Default category order and format constraints

A starting order for the semantic layer. The project's own order, if it has one, wins. The status
of each category (approved, open decisions) lives in the project's semantic doc and decision
register, not here. Read them in stage 1.

The order follows dependencies: a category comes after the categories whose tokens it aliases or
pairs with.

| # | Category | Typical token roots | Block name | Depends on |
| :-- | :--- | :--- | :--- | :--- |
| 1 | Color roles | `surface`, `background`, `text`, `icon`, `border` | `color` | Base color scales |
| 2 | Emphasis, accent and states | `background` (subtle, bold, accent), `text` (link states) | `emphasis` | 1 |
| 3 | Typography | `typography` | `typography` | Base font tokens |
| 4 | Space | `space` | `space` | Base space scale |
| 5 | Size | `size` | `size` | 3, 4 |
| 6 | Radius | `radius` | `radius` | Base radius scale |
| 7 | Border width | `border` | `border` | 1, 6 |
| 8 | Elevation | `elevation` | `elevation` | 1, 7, base shadow |
| 9 | Layer | `layer` | `layer` | Base z-index |
| 10 | Motion | `motion` | `motion` | Base motion |
| 11 | Opacity | `opacity` | `opacity` | Components |

## Closing passes (after all categories)

- Unused base tokens: list them; decide with the project whether to keep them.
- Full contrast run across brands and modes, in the repo CI.
- Alias resolution over the whole tree, in the repo build.
- Consistency pass across the project docs and the register.

## Format constraints by category

These are DTCG 2025.10 constraints. Check them in Analyze against the version the project uses.

| Category | Constraint | Consequence |
| :--- | :--- | :--- |
| Color roles | Color values need `colorSpace` and `components`; semantic color tokens alias base colors | One alias per role per mode |
| Typography | `dimension` takes only `px` and `rem`; letter spacing stored in `em` is not a dimension | Per-property groups instead of the composite when the base needs it |
| Space, size, radius | `dimension` needs `unit`, even for zero | Every value is an alias; no literals |
| Border width | `border` composite needs `color`, `width` and `style`; `style` can reference `strokeStyle` | Keep width and color separate unless the project needs the composite |
| Elevation | `shadow` needs `color`, `offsetX`, `offsetY`, `blur`, `spread`; `$value` can be an array | Color can be its own token so a mode changes only the color |
| Layer | `number` is unitless | Aliases of the z-index scale |
| Motion | `duration` takes `ms` or `s`; `transition` needs `delay` | Groups of `duration` and `easing` instead of `transition` |
| Opacity | `number` | Reserve it until a component needs it |

## Rules for the order

- Work the list top to bottom, except that a category may be defined before its dependency is
  finished. Mark the dependent decision as open.
- Repository and design-tool spikes are not decided in a semantic chat. Record them as Pending
  repo.
- Contrast tests belong to the repository CI. The chat sets the expected pairs; the run confirms
  them.
