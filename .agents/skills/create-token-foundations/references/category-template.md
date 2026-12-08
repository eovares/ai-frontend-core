# Category block template

Use this structure for every category. Table columns are exactly `| Token | Value | Meaning | Use |`
unless the project profile sets another header.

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
- Design tool: `<group>/<key>` (or the import limit, if it differs)

**Open decisions:**
- **<register ID>:** <what must be decided, in one sentence>
```

## Writing rules

- **Definition:** general and short. No token names beyond the group.
- **Meaning:** what the value is. Short. Plain words.
- **Use:** where it is applied, in plain language. Documentation only; it is not part of the token.
- **Short notes:** plain language, one idea per line. Move WCAG numbers, ratios and decision IDs to
  Open decisions or Format.
- **What stays out:** name the group or file where the excluded item belongs.
- **Open decisions:** each open item has its register ID and an owner. No item without an owner.
- Do not write placeholder values (`TBD`, `?`). If a value is unknown, it is an open decision.
