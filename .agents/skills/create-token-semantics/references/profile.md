# Project profile (optional)

The skills `create-token-foundations`, `create-token-semantics` and `create-token-themes` are
general. A project can add one JSON file with its own rules so the checkers enforce them. Default
location: `.agents/token-skills.profile.json` in the repo where the checker runs (override with
`--profile`). Every section and key is optional. Without a profile, only the structure checks run.

Section for this skill, `semantic`:

```json
{
  "semantic": {
    "forbidden_segments": ["primary", "brand-primary", "display", "h1", "h2", "h3", "h4", "h5", "h6"],
    "group_roots": {
      "color": ["surface", "background", "text", "icon", "border"],
      "space": ["space"]
    },
    "tshirt_groups": ["typography", "size"],
    "tshirt_segments": ["xx-small", "x-small", "small", "medium", "large", "x-large", "xx-large"],
    "required_sections": ["definition", "what goes in", "short notes", "what stays out", "format", "open decisions"],
    "table_header": ["Token", "Value", "Meaning", "Use"]
  }
}
```

- `forbidden_segments`: name segments that must not appear in a semantic token name.
- `group_roots`: for each block (`--group`), the first segments its tokens may use.
- `tshirt_groups`: blocks where a T-shirt segment is the rule; elsewhere it gives a warning.
- `tshirt_segments`: the T-shirt words; defaults to the CSS font-size names.
- `required_sections`, `table_header`: the block format; defaults are shown above.

The same file holds the sections `foundations` and `themes` for the sibling skills. Keep the
project's rules in this file, not in the skill.
