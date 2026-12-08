# Project profile (optional)

The skills `create-token-foundations`, `create-token-semantics` and `create-token-themes` are
general. A project can add one JSON file with its own rules so the checkers enforce them. Default
location: `.agents/token-skills.profile.json` in the repo where the checker runs (override with
`--profile`). Every section and key is optional. Without a profile, only the structure checks run.

Section for this skill, `foundations`:

```json
{
  "foundations": {
    "forbidden_segments": ["small", "medium", "large", "primary", "brand"],
    "required_sections": ["definition", "what goes in", "what stays out", "format", "open decisions"],
    "table_header": ["Token", "Value", "Meaning", "Use"]
  }
}
```

- `forbidden_segments`: name segments that must not appear in a base token name.
- `required_sections`: section names the block must have (compared in lowercase).
- `table_header`: the exact header of the token tables.

The same file holds the sections `semantic` and `themes` for the sibling skills. Keep the project's
rules in this file, not in the skill.
