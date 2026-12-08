# Project profile (optional)

The skills `create-token-foundations`, `create-token-semantics` and `create-token-themes` are
general. A project can add one JSON file with its own rules so the checkers enforce them. Default
location: `.agents/token-skills.profile.json` in the repo where the checker runs (override with
`--profile`). Every section and key is optional. Without a profile, the checkers derive what they
can from the files.

Section for this skill, `themes`:

```json
{
  "themes": {
    "modes": ["light", "dark"],
    "brand_root": "brand",
    "base_color_root": "color",
    "brand_slots": ["fill.$root", "fill.hover", "fill.pressed", "text", "icon", "focus", "selected"],
    "step_directions": { "light": 1, "dark": -1 },
    "state_chain": ["fill.$root", "fill.hover", "fill.pressed"],
    "geometry_roots": ["space", "radius", "size", "layer", "typography", "opacity", "motion"],
    "geometry_prefixes": ["border.width"],
    "cvd": {
      "threshold": 4.5,
      "families": ["green", "red", "amber", "teal"],
      "states": ["danger", "success", "warning", "info"],
      "brand_fill_role": "background.brand.$root",
      "brand_text_role": "text.brand",
      "state_fill_roles": ["background.{state}.bold.$root"],
      "state_mark_roles": ["border.{state}", "icon.{state}", "text.{state}"],
      "json_dir": "dist/json",
      "json_name": "{mode}-{brand}.json",
      "css": "dist/css/tokens.css"
    }
  }
}
```

`verify_theme_files.py` keys:

- `modes`: mode file names that must exist. Absent: not checked.
- `brand_root`: first segment of brand keys (default `brand`).
- `base_color_root`: first segment of base color aliases (default `color`).
- `brand_slots`: slot suffixes each mode must define. With `modes`, they give the exact expected
  key set. Absent: taken from the first brand file.
- `step_directions`: per mode, `1` if hover and pressed use higher steps than the fill, `-1` if
  lower. Absent: no step warning.
- `state_chain`: the slots checked for step direction (default fill, hover, pressed).
- `geometry_roots`, `geometry_prefixes`: what a mode may not override; replace the defaults.

`cvd_sweep.mjs` keys (`cvd`): defaults for its flags, plus the role keys of the built JSON. Flags
win over the profile. `{state}` in a role is replaced by each state name.

The same file holds the sections `foundations` and `semantic` for the sibling skills. Keep the
project's rules in this file, not in the skill.
