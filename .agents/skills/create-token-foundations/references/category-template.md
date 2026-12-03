# Category block template

Use this structure for every category. Labels are in English, as approved. Table columns are exactly `| Token | Value | Meaning | Use |`.

```markdown
# <Category name>

**Definition:** <One or two sentences: what the group holds and what it does not hold. Raw values only.>

**What goes in:**

**<Subgroup name>** (<count and range, or the rule>)

| Token | Value | Meaning | Use |
| :--- | :--- | :--- | :--- |
| `<group>.<key>` | <value with unit> | <what the value is, short> | <where it is used, plain language> |

Short notes:
- <one plain-language note per point>

**What stays out:**
- <item>: <where it goes instead>

**Format:**
- File: `<name>.tokens.json`, group `<group>`, type `<DTCG type>`
- CSS: `--<group>-<key>: <value>;`
- Figma: `<group>/<key>` (or the import limit, if it differs)

**Open decisions:**
- **<A10-ID>:** <what must be decided, in one sentence>
```

## Writing rules

- **Definition:** general and short. No token names beyond the group.
- **Meaning:** what the value is. Short. Plain words.
- **Use:** where it is applied, in plain language. Documentation only; it is not part of the token.
- **Short notes:** plain language, one idea per line. Move WCAG numbers, ratios, and A10 codes to Open decisions or Format.
- **What stays out:** name the group or file where the excluded item belongs.
- **Open decisions:** each open item has its A10 ID. No item without an owner in the list.
- Do not write placeholder values (`TBD`, `?`). If a value is unknown, it is an open decision.
