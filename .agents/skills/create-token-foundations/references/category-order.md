# Default category order

A starting order for the base layer. The project's own order, if it has one, wins. The status of
each category (approved, open decisions) lives in the project's foundations doc and decision
register, not here. Read them in stage 1.

The order follows dependencies: a category comes after the categories whose values it uses or
pairs with.

| # | Category | Typical token group | Depends on |
| :-- | :--- | :--- | :--- |
| 1 | Color | `color` | none |
| 2 | Typography | `font` | none |
| 3 | Breakpoints | `breakpoint` | none |
| 4 | Sizing | `size` | Typography (icon sizes) |
| 5 | Border | `border` | Color (border roles) |
| 6 | Radius | `radius` | Sizing (focus ring rule) |
| 7 | Shadow | `shadow` | Color and themes (shadow color) |
| 8 | Z-index | `z-index` | Semantic layer (layer names) |
| 9 | Motion | `motion` | none in base |
| 10 | Opacity and spacing | `opacity`, `space` | none |

## Rules for the order

- Work the list top to bottom. Color first, because semantic roles and themes depend on it.
- A category can be defined before its dependency is finished. Mark the dependent decision as open.
- Tool spikes (for example how a design tool imports a type) run as separate tests. They are not
  decided in a foundations chat.
- Contrast tests belong to the project's test suite. The chat sets the expected pairs; the test run
  confirms them.
