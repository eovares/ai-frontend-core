---
name: design-tokens
description: Explains what a design token is and how it is structured: anatomy (name, value, type, description), tiers (primitive, semantic, component), types, aliases, groups, naming rules, modes and themes, and the W3C DTCG rules. Use when the question is conceptual, such as "what is a design token", "how is a token structured", "which types exist", "how do themes work", or "what does the spec say about X". Do not use for creating, changing, or validating token files (use design-tokens-workflow). Do not use for Figma variables (use cc-figma-tokens or sync-figma-token).
---

# Design tokens

A design token is a named design decision. Instead of hardcoding `#3b82f6` in a component, a token records the decision once under a name such as `color.action.primary`. Everything that uses the token follows the decision when it changes.

Tokens are stored as JSON in the W3C Design Tokens (DTCG) format. Code outputs, such as CSS custom properties, are generated from that JSON.

## Anatomy of a token

Every token has a name and a value. The DTCG format adds a type and optional metadata.

| Part | Key | Required | Meaning |
| :--- | :--- | :--- | :--- |
| Name | the object's key | yes | Identifies the decision within its group path |
| Value | `$value` | yes | The data for the decision |
| Type | `$type` | no (inherited) | The kind of value and the rules it must follow |
| Description | `$description` | no | Why the decision exists |
| Extensions | `$extensions` | no | Vendor data under reverse-domain keys, e.g. `"com.example.tool"` or `"com.design-system.lifecycle"` (`validate_tokens.py` validates SemVer, `status`, and `$deprecated` coherence) |
| Deprecated | `$deprecated` | no | `true`, `false`, or an explanation with the replacement |

```json
{
  "color": {
    "$type": "color",
    "palette": {
      "blue": {
        "500": { "$value": { "colorSpace": "srgb", "components": [0.23, 0.51, 0.96], "hex": "#3b82f6" } }
      }
    },
    "action": {
      "primary": { "$value": "{color.palette.blue.500}", "$description": "Background of primary buttons." }
    }
  }
}
```

Read this as: `color.action.primary` is a color, and it is an alias of `color.palette.blue.500`. The type `color` comes from the group, so the token does not repeat it.

## Tiers

- **Primitive**: raw values with no intent, e.g. `color.palette.blue.500`. Named by appearance. Components never use them directly.
- **Semantic**: a role, e.g. `color.action.primary`. An alias of a primitive. Components use these.
- **Component** (optional): a decision for one component, e.g. `button.background.default`. Add one only when a semantic token cannot express the difference, such as a button and a badge that need different values for the same role.

Two tiers suit most projects. Several brands or tenants make the third tier necessary.

A chain of three levels, from the value to the decision:

```
color.action.disabled.background  →  color.palette.gray.200  →  "#e6e6e6"
(semantic, public)                    (primitive, private)        (raw value)
```

The semantic token is an alias of a primitive, and the primitive holds the raw value. A semantic token never aliases another semantic token. Applications consume the semantic token; the primitive can change without breaking them.

The dotted paths are notation for the JSON nesting (see the naming rules in `.agents/instructions/tokens.md`, if present). The same chain is written in JSON as nested groups, with `"$value": "{color.palette.gray.200}"` at the semantic level.

With a component tier, the chain has four levels. The component token says where a style is used; it never points to a primitive:

```
button.primary.background  →  color.action.primary  →  color.palette.blue.500  →  "#0265dc"
(component, where)            (semantic, how)           (primitive, what)           (raw value)
```

Each level points only to the level directly below it. Adding a component token adds one level at most; it does not justify a new layer for every component.

## Types

Base types: `color`, `dimension`, `fontFamily`, `fontWeight`, `duration`, `cubicBezier`, `number`.

| Type | Value shape | Notes |
| :--- | :--- | :--- |
| `color` | `{ "colorSpace": "srgb", "components": [0, 0.4, 0.8], "alpha": 1, "hex": "#0066cc" }` | `colorSpace` and `components` required. Fourteen spaces, including `srgb`, `oklch`, `display-p3`. |
| `dimension` | `{ "value": 16, "unit": "px" }` | `unit` is `px` or `rem` and is required even for `0`. A string such as `"16px"` is invalid. |
| `duration` | `{ "value": 200, "unit": "ms" }` | `unit` is `ms` or `s`. |
| `fontFamily` | `"Inter"` or `["Inter", "sans-serif"]` | A name or an ordered list of fallbacks. |
| `fontWeight` | `400` or `"bold"` | A number from 1 to 1000, or a named weight (case-sensitive). |
| `cubicBezier` | `[0.2, 0, 0, 1]` | Four numbers; the first and third are in 0 to 1. |
| `number` | `1.5` | Unitless. |

Composite types are objects or arrays built from the base types: `border`, `shadow`, `transition`, `gradient`, `typography`, and `strokeStyle`. Their exact sub-values are in the composite-types reference.

A token's type is never inferred from its value.

Some tools define types the DTCG format does not have, such as `asset`, `boolean`, `text`, `opacity`, or the legacy `composition`. They are not valid in this workspace unless the data sits in `$extensions`.

## Aliases

- **Curly braces** `"{group.token}"` point to a complete token and resolve to its `$value`. They never point to a property or a group. Aliases may chain. A circular chain is an error.
- **JSON Pointer** `"$ref": "#/color/palette/blue/$value"` reaches part of a value, such as one component of a color. Use it only when a curly-brace alias cannot express the reference.
- An alias must resolve to a token of the same type.
- Math such as `"{a} + {b}"` is not part of DTCG.

## Groups

- A group is an object without `$value`. It organizes tokens. Tools must not infer a token's type or purpose from the group it sits in.
- Group properties: `$description`, `$type` (default for children), `$extends`, `$deprecated`, `$extensions`.
- `$root` holds a group's own value: `{color.accent.$root}`. `{color.accent}` names a group, so it is not a valid reference.
- `$extends` inherits another group's tokens. Local entries add to or replace inherited ones at the same path. A replaced token is replaced whole, not merged property by property.
- An object with both `$value` and child tokens is invalid. Use `$root` for the group's own value.

## Type inheritance

When a token has no `$type`, the type is resolved in this order:
1. The referenced token's type, if the value is an alias.
2. The nearest parent group's `$type`.
3. Otherwise the token is invalid.

## Naming

DTCG rules:
- Names are case-sensitive and cannot start with `$` (except `$root`).
- Names cannot contain `{`, `}`, or `.`.
- Names that differ only by case are discouraged.

Project conventions live in `.agents/instructions/tokens.md` (if present). The main ones:
- Semantic tokens follow `category.role.variant[.state]`, e.g. `color.action.primary`.
- Names describe the role, not the appearance: `color.action.primary`, not `color.blue.button`.
- Spell words out. Avoid abbreviations.
- Component tokens start with the component name.

## Modes, themes and resolvers

Values often depend on context, such as light or dark mode, or a brand. DTCG handles this with a resolver file (`*.resolver.json`, version `2025.10`) rather than duplicated token files.

- **Set**: a group of token sources, either inline or referenced files.
- **Modifier**: one choice among contexts, e.g. `theme` with `light` and `dark`. Each context is a list of sources. A modifier cannot reference another modifier.
- **resolutionOrder**: the order in which sets and modifiers are merged. On conflict, the later entry wins.
- **Input**: the context to use, as strings, e.g. `{ "theme": "dark" }`.
- Aliases are resolved after all sources are merged.

Tokens Studio uses the same idea with token sets and themes. The concepts match; the file format does not.

Figma Variables uses collections and modes for the same purpose: a collection groups variables, and each variable has one value per mode. The W3C DTCG 2025.10 format defines neither collections nor themes. The mapping to sets and modifiers is an interpretation, not part of the specification. Source: Contentful, "Design token system" (2024), which describes the Figma model.

## Other tools

Tools such as Style Dictionary and Figma variables read token data with their own keys. This workspace keeps the DTCG `$` keys in the source. Conversion belongs in the build step.

Tokens Studio is a Figma plugin, not a standalone system, and this workspace does not use it. Its default format is legacy (`value`, `type`, `description`). It also has an optional DTCG mode (`$value`, `$type`, `$description`), chosen in its settings and possibly different per Git branch. In DTCG mode it rejects `{`, `}`, and `$` in token names and needs Style Dictionary v4 with SD-Transforms to build. Source: Tokens Studio documentation, token format and Figma import and export pages (read in review; some of its pages give different token type counts, so none of them is used here).

## Source of truth

Two read-only sets of specification files live in this skill. Read the file instead of relying on memory.

| Priority | Version | Local copy | Use it for |
| :--- | :--- | :--- | :--- |
| 1. Principal (default) | 2025.10 Final Community Group Report, 28 October 2025 | `references/2025.10/{format,color,resolver}/` | Every question about format, color, and resolver; deciding contradictions |
| 2. Support and preview | Working draft | `references/drafts/{format,color,resolver}/` | Clarifications, upcoming changes, and preview reference when 2025.10 is silent |

2025.10 official W3C reports (what the local `2025.10/` files are converted from):
- Format: https://www.w3.org/community/reports/design-tokens/CG-FINAL-format-20251028/
- Color: https://www.w3.org/community/reports/design-tokens/CG-FINAL-color-20251028/
- Resolver: https://www.w3.org/community/reports/design-tokens/CG-FINAL-resolver-20251028/

2025.10 support pages on designtokens.org (not the official page):
- Format: https://www.designtokens.org/tr/2025.10/format/
- Color: https://www.designtokens.org/tr/2025.10/color/
- Resolver: https://www.designtokens.org/tr/2025.10/resolver/

Draft web pages (the published form of the supporting draft files):
- Format: https://www.designtokens.org/tr/drafts/format/
- Color: https://www.designtokens.org/tr/drafts/color/
- Resolver: https://www.designtokens.org/tr/drafts/resolver/

Draft sources on GitHub (`main` branch):
- format: https://github.com/design-tokens/community-group/tree/main/technical-reports/format
- color: https://github.com/design-tokens/community-group/tree/main/technical-reports/color
- resolver: https://github.com/design-tokens/community-group/tree/main/technical-reports/resolver

Other links:
- Community Group: https://www.w3.org/community/design-tokens/
- Technical reports: https://www.designtokens.org/technical-reports/
- Code of conduct: https://github.com/design-tokens/community-group/blob/main/CODE_OF_CONDUCT.md

Secondary sources (not the specification; use for structure and examples only):
- Contentful, "Design token system" (2024): https://www.contentful.com/blog/design-token-system/. The page is promotional, and its final sections were not read in full. Its architecture, tiers, and Figma collection model are used as examples, not as rules.

Rules:
- **Read-only.** Never edit, reformat, add, or delete anything under `references/`. `2025.10/` changes only through `scripts/import_stable.py`; `drafts/` only through `scripts/sync_spec.py`.
- **They win over everything local.** When this skill, `.agents/instructions/tokens.md`, another source, or your memory disagrees about the format, follow the references. Project conventions may be stricter than the spec but must not contradict it.
- The 2025.10 Final Community Group Report is the default, authoritative specification in this workspace; the working draft (`references/drafts/`, labelled "preview draft" upstream) is kept as a supporting preview reference.

## Resolving contradictions

When anything about the specification contradicts something else (two sections, draft against 2025.10, or any local rule), verify it first in the principal 2025.10 official files in `references/2025.10/` and use what they say.

1. Read the relevant section in `references/2025.10/`.
2. State the contradiction, the section checked, and the result in your change summary.
3. If 2025.10 is also contradictory or silent, check the support pages on designtokens.org and `references/drafts/`, say so, and ask before choosing, unless the table below already records a choice.
4. Never edit `references/` to remove a contradiction.

The official W3C pages and the designtokens.org 2025.10 pages are **not identical** (compared 2026-11-25): the support pages use updated `$extends` examples in Format section 6 and write the resolver version as `2025.10` with `$schema`. Color differs only in `http`/`https` links.

| Contradiction | Handling |
| :--- | :--- |
| Format §5.1 says `$value` is required, but §7.1.2 shows tokens with only `$ref` and `$type` (also in 2025.10) | Accept both forms when reading. Write `$value` with a curly-brace alias unless a property-level reference is needed |
| Type of an untyped alias: §5.2.2 takes the referenced token's type first; §6.7.3 lists no reference step (also in 2025.10) | Follow §5.2.2. Report an error if a group `$type` disagrees with the referenced type |
| Color §7.2.3 says component names start with the component; its example starts with `color` (also in 2025.10) | Section 7 is non-normative. Follow the sentence: `button.background.default` |
| Draft `aliases.md` writes `"$ref": "#/colors/blue"`; 2025.10 writes `"#/colors/blue/$value"` | Use the 2025.10 form, ending in `/$value` |
| Official resolver report requires `version` `2025-10-01` in its table and `2025-11-01` in its text; the support page and the draft require `2025.10` | The official report contradicts itself. Write `"2025.10"` (draft and support page) and mention it in the change summary |
| Official format §6 examples use string values such as `"16px"` and `"#blue"`, against its own type rules | Follow the type rules (§8 and §9); the support page's examples are corrected |
| `references/drafts/resolver/http-headers.md` has a garbled sentence; 2025.10 has no such section | Send `application/json` in `Content-Type` (Resolver §3.3) |

## Reference file index

Task-oriented reading order is in `design-tokens-workflow`. Paths below are relative to this skill. Principal 2025.10 files are under `references/2025.10/`; the matching supporting draft file is under `references/drafts/`.

### Format (Draft — support / preview)

| File | Covers | Read when |
| :--- | :--- | :--- |
| [format/terminology.md](references/drafts/format/terminology.md) | Definitions: token, tool kinds, type, group, alias, composite token | A term is ambiguous |
| [format/file-format.md](references/drafts/format/file-format.md) | JSON file rules, media types, `.tokens` / `.tokens.json` extensions | Creating, naming, or serving a token file |
| [format/design-token.md](references/drafts/format/design-token.md) | Token name rules, `$value`, `$description`, `$type` resolution, `$extensions`, `$deprecated` | Adding, renaming, validating, or deprecating a token |
| [format/groups.md](references/drafts/format/groups.md) | Group properties, `$root`, `$extends` deep merge, empty groups, type inheritance, processing order | Organizing groups or reusing one group as a base |
| [format/aliases.md](references/drafts/format/aliases.md) | `{group.token}` and `$ref` JSON Pointer, property-level references, chains, circular errors | Writing or debugging any reference |
| [format/types.md](references/drafts/format/types.md) | `dimension`, `fontFamily`, `fontWeight`, `duration`, `cubicBezier`, `number`; pointer to color | Writing the value of a base type |
| [format/composite-types.md](references/drafts/format/composite-types.md) | `strokeStyle`, `border`, `transition`, `shadow`, `gradient`, `typography`, array aliasing | Writing the value of a composite type |

### Color (Draft — support / preview)

| File | Covers | Read when |
| :--- | :--- | :--- |
| [color/overview.md](references/drafts/color/overview.md) | Scope of the Color module | Starting any color work |
| [color/color-type.md](references/drafts/color/color-type.md) | Color `$value` shape, `none`, supported color spaces and component ranges | Writing or validating any color value |
| [color/color-terminology.md](references/drafts/color/color-terminology.md) | Color space, model, gamut, hue, chroma, lightness, alpha | A color term is unclear |
| [color/token-naming.md](references/drafts/color/token-naming.md) | Base, alias, and component categories; descriptive and numerical scales | Naming colors or building a palette |
| [color/gamut-mapping.md](references/drafts/color/gamut-mapping.md) | Converting between color spaces of different gamut | Producing sRGB output from wide-gamut colors |
| [color/interpolation.md](references/drafts/color/interpolation.md) | Blending colors and the effect of the color space | Gradients, mixes, or generated shades |

### Resolver (Draft — support / preview)

| File | Covers | Read when |
| :--- | :--- | :--- |
| [resolver/introduction.md](references/drafts/resolver/introduction.md) | Why resolvers exist (themes, modes, permutations) | Deciding whether a resolver is needed |
| [resolver/terminology.md](references/drafts/resolver/terminology.md) | Orthogonality, permutation, and related terms | Designing several modifiers together |
| [resolver/filetype.md](references/drafts/resolver/filetype.md) | JSON syntax, `.resolver.json`, MIME type | Creating a resolver file |
| [resolver/syntax.md](references/drafts/resolver/syntax.md) | Root keys, sets, modifiers, contexts, `resolutionOrder`, reference objects, `$extensions`, `$defs` | Writing or editing a resolver |
| [resolver/inputs.md](references/drafts/resolver/inputs.md) | Input object, validation, case sensitivity, string values | Selecting a theme or building a resolver consumer |
| [resolver/resolution-logic.md](references/drafts/resolver/resolution-logic.md) | Input validation, ordering and flattening, when aliases resolve | Implementing or debugging resolution |
| [resolver/bundling.md](references/drafts/resolver/bundling.md) | Inlining files and using `$defs` to ship one document | Distributing a resolver as a single file |
| [resolver/conformance.md](references/drafts/resolver/conformance.md) | What conforming tools must do | Building or choosing a tool |
| [resolver/http-headers.md](references/drafts/resolver/http-headers.md) | `Content-Type` when served over HTTP | Serving resolver documents |
| [resolver/CHANGELOG.md](references/drafts/resolver/CHANGELOG.md) | History of the Resolver draft. Not current rules; older entries mention removed features | Explaining why behavior changed |

### 2025.10 files (principal / default)

| File | Sections |
| :--- | :--- |
| [format/aliases-references.md](references/2025.10/format/aliases-references.md) | 7. Aliases / References; 7.1 Reference Syntax; 7.1.1 Curly Brace Syntax (Token References); 7.1.2 JSON Pointer Syntax (Required Support); 7.2 Reference Resolution; 7.2.1 Resolution Algorithms |
| [format/appendix.md](references/2025.10/format/appendix.md) | A. Issue summary; B. References; B.1 Normative references |
| [format/composite-types.md](references/2025.10/format/composite-types.md) | 9. Composite types; 9.1 Array aliasing in composite types; 9.2 Groups versus composite tokens; 9.3 Stroke style; 9.3.1 String value; 9.3.2 Object value |
| [format/design-token.md](references/2025.10/format/design-token.md) | 5. Design token; 5.1 Name and value; 5.1.1 Character restrictions; 5.2 Additional properties; 5.2.1 Description; 5.2.2 Type |
| [format/file-format.md](references/2025.10/format/file-format.md) | 4. File format; 4.1 Media type (MIME type); 4.2 File extensions |
| [format/groups.md](references/2025.10/format/groups.md) | 6. Groups; 6.1 Group Structure; 6.2 Root Tokens in Groups; 6.3 Group Properties; 6.3.1 `$deprecated`; 6.3.2 `$extensions` |
| [format/overview.md](references/2025.10/format/overview.md) | Abstract; Status of This Document; 1. Conformance; 2. Introduction |
| [format/terminology.md](references/2025.10/format/terminology.md) | 3. Terminology; 3.1 (Design) Token; 3.2 (Design) Token Properties; 3.3 Design tool; 3.4 Translation tool; 3.5 Documentation tool |
| [format/types.md](references/2025.10/format/types.md) | 8. Types; 8.1 Color; 8.2 Dimension; 8.2.1 Validation; 8.3 Font family; 8.4 Font weight |
| [color/appendix.md](references/2025.10/color/appendix.md) | A. Issue summary; B. References; B.1 Normative references |
| [color/color-terminology.md](references/2025.10/color/color-terminology.md) | 3. Color terminology |
| [color/color-type.md](references/2025.10/color/color-type.md) | 4. Color type; 4.1 Format; 4.1.1 The `none` keyword; 4.1.1.1 Using the `none` keyword; 4.2 Supported Color spaces; 4.2.1 sRGB |
| [color/gamut-mapping.md](references/2025.10/color/gamut-mapping.md) | 5. Gamut mapping |
| [color/interpolation.md](references/2025.10/color/interpolation.md) | 6. Interpolation |
| [color/overview.md](references/2025.10/color/overview.md) | Abstract; Status of This Document; 1. Conformance; 2. Introduction; 2.1 Color Tokens |
| [color/token-naming.md](references/2025.10/color/token-naming.md) | 7. Token naming; 7.1 Categorization; 7.1.1 Base; 7.1.2 Alias; 7.1.3 Component; 7.2 Naming strategies |
| [resolver/appendix.md](references/2025.10/resolver/appendix.md) | A. Acknowledgments; B. References; B.1 Normative references |
| [resolver/bundling.md](references/2025.10/resolver/bundling.md) | 7. Bundling; 7.1 Inlining files; 7.2 Using $defs for files |
| [resolver/filetype.md](references/2025.10/resolver/filetype.md) | 3. Filetype; 3.1 Format; 3.2 File extension; 3.3 MIME type |
| [resolver/inputs.md](references/2025.10/resolver/inputs.md) | 5. Inputs; 5.1 Case sensitivity; 5.2 Enforcing strings |
| [resolver/overview.md](references/2025.10/resolver/overview.md) | Abstract; Status of This Document; 1. Introduction; 8. Conformance |
| [resolver/resolution-logic.md](references/2025.10/resolver/resolution-logic.md) | 6. Resolution logic; 6.1 Input validation; 6.2 Ordering; 6.3 Aliases; 6.4 Resolution |
| [resolver/syntax.md](references/2025.10/resolver/syntax.md) | 4. Syntax; 4.1 Root level properties; 4.1.1 Name; 4.1.2 Version; 4.1.3 Description; 4.1.4 Sets |
| [resolver/terminology.md](references/2025.10/resolver/terminology.md) | 2. Terminology; 2.1 Orthogonality; 2.2 Permutation |

Figure used by `format/groups.md`: [group-progressive-disclosure.png](references/2025.10/format/group-progressive-disclosure.png).
