# Category block template

Each category is one section in the project's semantic doc. Use these headings in this order. The
block follows the project's language rule (English unless it says otherwise).

```
## <Category name> (<status>, <date>)

### Categories and subcategories

| Category | Subcategories |
| :--- | :--- |
| `<root>` | `<subcategory>`, `<subcategory>` |

**Definition:** One or two sentences: what the category is for.

**What goes in:**

Area name (one table per area; every table has the same four columns):

| Token | Value | Meaning | Use |
| :--- | :--- | :--- | :--- |
| `<root>.<role>` | `{<base.token>}` | Short phrase | Plain-words use |

Short notes:
- Two to five bullets. General, not technical.

**What stays out:** one line of exclusions.

**Format:** file name in `semantic/`, the DTCG type, and any composite used.

**Open decisions:** "none in this category", or the decision register IDs of the open items.
```

Optional sections, when the category needs them: a recipe table (for example the control recipe
in size, or the elevation recipe), and a short mobile or responsive rule.

## Rules for the tables

- Columns are always `Token | Value | Meaning | Use`. Color blocks may add `Light | Dark`
  between Value and Meaning, but only if the category approved that format.
- The Token cell holds the full name in backticks.
- The Value cell holds an alias to a base token, written as its full name in braces, for example
  `{color.neutral.700}`. The `(theme)` marker means the value comes from the active brand.
- `Meaning` is one short phrase. `Use` says where the token is used, in plain words.
- One table per area. A table longer than about twelve rows is split by subcategory.
- A composite (shadow, border) gets one table with one row per field.

## Format line

The Format line says where the tokens will live when the repository exists, for example
`semantic/space.tokens.json`, type `dimension`, every value an alias to `space.*`. Use the name of
the group, so file names match the group in both layers.
