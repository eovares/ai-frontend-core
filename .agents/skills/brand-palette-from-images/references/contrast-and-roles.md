# Contrast and role patterns

- Text on surface: 4.5:1. Non-text (icons, borders, focus rings): 3:1.
- Light roles: brand rest at 600 or 700 (white label), hover +1 step, pressed +2 steps,
  subtle 100, text 700.
- Dark roles: rest 400, hover 300, pressed 200, subtle 900, text 300, label `#0E1117`.
- Status: subtle 100 (dark 900), text 700 (dark 300), icon 600 (dark 400), bold 600 with white
  label (dark 400 with `#0E1117`). Exceptions: success and info bold use 700; warning bold uses
  amber 400 with `text.default`.
- Default neutrals (override in the spec `system`): `#F8F9FA #F1F3F5 #E3E6EA #CED3DA #A9B0BA #858D98 #6B7280 #4B5260 #2F3542
  #1A1E26 #0E1117`.
- `light_rest_vs_subtle` below 3:1 means a brand fill cannot sit on its own subtle surface;
  flag it.
