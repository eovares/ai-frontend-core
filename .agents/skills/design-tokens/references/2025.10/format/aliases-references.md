<!-- Design Tokens Format Module 2025.10, Final Community Group Report 28 October 2025. Source: https://www.w3.org/community/reports/design-tokens/CG-FINAL-format-20251028/#aliases-references . Read-only. -->

<a id="aliases-references"></a>

<a id="x7-aliases-references"></a>

## 7. Aliases / References

Instead of having explicit values, tokens can reference the value of another token. To put it another way, a token can be an alias for another token. This spec considers the terms "alias" and "reference" to be synonyms and uses them interchangeably.

Aliases are useful for:

- Expressing design choices
- Eliminating repetition of values in token files (DRYing up the code)
- Creating semantic relationships between tokens
- Maintaining consistency across related values

<a id="reference-syntax"></a>

<a id="x7-1-reference-syntax"></a>

### 7.1 Reference Syntax

Design tokens support two distinct syntaxes for referencing content within token files:

<a id="curly-brace-syntax-token-references"></a>

<a id="x7-1-1-curly-brace-syntax-token-references"></a>

#### 7.1.1 Curly Brace Syntax (Token References)

The curly brace syntax is specifically designed for referencing **complete token values** and always resolves to the `$value` property of the target token.

<a id="example-alias-syntax"></a>

> [Example 31](#example-alias-syntax): Alias Syntax
>
> ```json
> {
>   "colors": {
>     "blue": {
>       "$value": {
>         "colorSpace": "srgb",
>         "components": [0, 0.4, 0.8],
>         "hex": "#0066cc"
>       },
>       "$type": "color"
>     }
>   },
>   "semantic": {
>     "primary": {
>       "$value": "{colors.blue}",
>       "$type": "color"
>     }
>   }
> }
> ```

In this example, `{colors.blue}` resolves to the entire color object `{"colorSpace": "srgb", "components": [0, 0.4, 0.8], "hex": "#0066cc"}`.

**Important:** Curly brace references can ONLY target complete tokens (objects with `$value` properties), not individual properties within token values or arbitrary document locations.

<a id="json-pointer-syntax-required-support"></a>

<a id="x7-1-2-json-pointer-syntax-required-support"></a>

#### 7.1.2 JSON Pointer Syntax (Required Support)

For advanced use cases requiring access to specific properties within token values or other parts of the document structure, tokens *MUST* support JSON Pointer notation as defined by \[[rfc6901](appendix.md#bib-rfc6901)\], using the `$ref` property. Tools implementing this specification *MUST* support JSON Pointer syntax.

<a id="example-32"></a>

> [Example 32](#example-32)
>
> ```json
> {
>   "colors": {
>     "blue": {
>       "$value": {
>         "colorSpace": "srgb",
>         "components": [0, 0.4, 0.8],
>         "hex": "#0066cc"
>       },
>       "$type": "color"
>     }
>   },
>   "semantic": {
>     "primary": {
>       "$ref": "#/colors/blue/$value",
>       "$type": "color"
>     },
>     "primaryHue": {
>       "$ref": "#/colors/blue/$value/components/0",
>       "$type": "number"
>     }
>   }
> }
> ```

In this example:

- `"$ref": "#/colors/blue/$value"` is equivalent to `"{colors.blue}"`
- `"$ref": "#/colors/blue/$value/components/0"` accesses just the red component (0) of the blue color

**Key Differences:**

| Aspect | Curly Brace `{token}` | JSON Pointer `$ref` |
| --- | --- | --- |
| **Targets** | Complete tokens only | Any document location |
| **Implicit path** | Always appends `/$value` | Explicit full path required |
| **Use case** | Token-to-token references | Property-level references |
| **Syntax** | `{group.token}` | `#/group/token/$value` |

<a id="reference-resolution"></a>

<a id="x7-2-reference-resolution"></a>

### 7.2 Reference Resolution

When a tool needs the actual value of a token it *MUST* resolve the reference - i.e. lookup the token being referenced and fetch its value. Tools *SHOULD* preserve references and therefore only resolve them whenever the actual value needs to be retrieved. For instance, in a <a id="ref-for-dfn-design-tool-5"></a>[design tool](terminology.md#dfn-design-tool), changes to the value of a token being referenced by aliases *SHOULD* be reflected wherever those aliases are being used.

<a id="resolution-algorithms"></a>

<a id="x7-2-1-resolution-algorithms"></a>

#### 7.2.1 Resolution Algorithms

**For Curly Brace References:**

1. **Parse reference:** Extract token path from `{group.token}`
2. **Split path:** Convert to segments `["group", "token"]`
3. **Navigate to token:** Find the target token object
4. **Validate token:** Ensure target has `$value` property
5. **Return token value:** Extract and return the `$value` content
6. **Check for cycles:** Maintain stack of resolving references

**For JSON Pointer References:**

1. **Parse JSON Pointer:** Extract path segments from `#/path/to/target`
2. **Traverse document:** Navigate through each path segment
3. **Apply JSON Pointer rules:**

   - Numeric segments in array contexts become array indices
   - All segments in object contexts become property names
   - Handle escaped characters (`~0`, `~1`)
4. **Validate target:** Ensure the final target exists and is accessible
5. **Return value:** Extract and return the resolved value

<a id="chained-references"></a>

<a id="x7-2-2-chained-references"></a>

#### 7.2.2 Chained References

Aliases *MAY* reference other aliases. In this case, tools *MUST* follow each reference until they find a token with an explicit value.

<a id="example-chained-references"></a>

> [Example 33](#example-chained-references): Chained References
>
> ```json
> {
>   "base": {
>     "primary": {
>       "$value": {
>         "colorSpace": "srgb",
>         "components": [0, 0.4, 0.8],
>         "hex": "#0066cc"
>       },
>       "$type": "color"
>     }
>   },
>   "semantic": {
>     "brand": {
>       "$value": "{base.primary}"
>     },
>     "link": {
>       "$value": "{semantic.brand}"
>     }
>   }
> }
> ```

In this example, `{semantic.link}` resolves to the same color value as `{base.primary}` by following the chain: `semantic.link` → `semantic.brand` → `base.primary`.

<a id="circular-references"></a>

<a id="x7-2-3-circular-references"></a>

#### 7.2.3 Circular References

References *MUST NOT* be circular. If a design token file contains circular references, then the value of all tokens in that chain is unknown and an appropriate error or warning message *SHOULD* be displayed to the user.

<a id="example-34"></a>

> [Example 34](#example-34)
>
> ```json
> {
>   "a": { "$value": "{b}" },
>   "b": { "$value": "{c}" },
>   "c": { "$value": "{a}" } // Creates circular reference: a → b → c → a
> }
> ```

Tools *MUST* detect and report this as an error affecting all tokens in the circular chain.

<a id="property-level-references"></a>

<a id="x7-3-property-level-references"></a>

### 7.3 Property-Level References

JSON Pointer syntax enables references to specific properties within composite tokens, not just entire token values. This enables fine-grained reuse of token components while maintaining semantic relationships.

**Important:** Property-level references require JSON Pointer syntax (`$ref`) and cannot be expressed using curly brace syntax.

<a id="color-component-references"></a>

<a id="x7-3-1-color-component-references"></a>

#### 7.3.1 Color Component References

<a id="example-color-component-references"></a>

> [Example 35](#example-color-component-references): Color Component References
>
> ```json
> {
>   "base": {
>     "blue": {
>       "$value": {
>         "colorSpace": "srgb",
>         "components": [0.2, 0.4, 0.9],
>         "hex": "#3366e6"
>       },
>       "$type": "color"
>     }
>   },
>   "semantic": {
>     // semantic.primary keeps the same red and green components as base.blue
>     // but uses a different blue component (0.7)
>     "primary": {
>       "$value": {
>         "colorSpace": "srgb",
>         "components": [
>           { "$ref": "#/base/blue/$value/components/0" },
>           { "$ref": "#/base/blue/$value/components/1" },
>           0.7
>         ],
>         "hex": "#3366b3"
>       },
>       "$type": "color"
>     },
>     // semantic.secondary keeps the same red and green components as base.blue
>     // but uses a different blue component (0.5)
>     "secondary": {
>       "$value": {
>         "colorSpace": "srgb",
>         "components": [
>           { "$ref": "#/base/blue/$value/components/0" },
>           { "$ref": "#/base/blue/$value/components/1" },
>           0.5
>         ],
>         "hex": "#336680"
>       },
>       "$type": "color"
>     }
>     // Changes to the hue of base.blue will automatically propagate
>     // to both semantic colors
>   }
> }
> ```

<a id="dimension-component-references"></a>

<a id="x7-3-2-dimension-component-references"></a>

#### 7.3.2 Dimension Component References

<a id="example-dimension-component-references"></a>

> [Example 36](#example-dimension-component-references): Dimension Component References
>
> ```json
> {
>   "base": {
>     "spacing": {
>       "$value": { "value": 16, "unit": "px" },
>       "$type": "dimension"
>     }
>   },
>   "layout": {
>     "small": {
>       "$value": {
>         "value": { "$ref": "#/base/spacing/$value/value" },
>         "unit": "rem"
>       },
>       "$type": "dimension"
>     },
>     "large": {
>       "$value": {
>         "value": 32,
>         "unit": { "$ref": "#/base/spacing/$value/unit" }
>       },
>       "$type": "dimension"
>     }
>   }
> }
> ```

In this example:

- `layout.small` uses the same numeric value as `base.spacing` (16) but with a different unit (`rem`)
- `layout.large` uses the same unit as `base.spacing` (`px`) but with a different numeric value (32)

<a id="typography-component-references"></a>

<a id="x7-3-3-typography-component-references"></a>

#### 7.3.3 Typography Component References

<a id="example-typography-component-references"></a>

> [Example 37](#example-typography-component-references): Typography Component References
>
> ```json
> {
>   "base": {
>     "text": {
>       "$value": {
>         "fontFamily": ["Helvetica", "Arial", "sans-serif"],
>         "fontSize": { "value": 16, "unit": "px" },
>         "fontWeight": 400,
>         "lineHeight": 1.5
>       },
>       "$type": "typography"
>     }
>   },
>   "headings": {
>     "h1": {
>       "$value": {
>         "fontFamily": { "$ref": "#/base/text/$value/fontFamily" },
>         "fontSize": { "value": 32, "unit": "px" },
>         "fontWeight": 700,
>         "lineHeight": { "$ref": "#/base/text/$value/lineHeight" }
>       },
>       "$type": "typography"
>     },
>     "h2": {
>       "$value": {
>         "fontFamily": { "$ref": "#/base/text/$value/fontFamily" },
>         "fontSize": { "value": 24, "unit": "px" },
>         "fontWeight": 600,
>         "lineHeight": { "$ref": "#/base/text/$value/lineHeight" }
>       },
>       "$type": "typography"
>     }
>   }
> }
> ```

In this example:

- Both headings inherit the `fontFamily` and `lineHeight` from `base.text`
- Each heading defines its own `fontSize` and `fontWeight`
- Changes to the base font family or line height automatically affect all headings

<a id="json-pointer-path-construction-and-resolution"></a>

<a id="x7-4-json-pointer-path-construction-and-resolution"></a>

### 7.4 JSON Pointer Path Construction and Resolution

JSON Pointer syntax provides direct access to any location within the design token document structure, following standard JSON Pointer rules as defined by \[[rfc6901](appendix.md#bib-rfc6901)\].

<a id="path-construction-rules"></a>

<a id="x7-4-1-path-construction-rules"></a>

#### 7.4.1 Path Construction Rules

- **Root reference:** `#/` (refers to the document root)
- **Object properties:** `/` separates each level (e.g., `#/group/token/$value`)
- **Array indices:** Numeric indices for array elements (e.g., `#/color/$value/components/0`)
- **Special characters:** Must be escaped according to JSON Pointer rules:

  - `~` becomes `~0`
  - `/` becomes `~1`

<a id="token-value-access-patterns"></a>

<a id="x7-4-2-token-value-access-patterns"></a>

#### 7.4.2 Token Value Access Patterns

Since design tokens store their values in `$value` properties, JSON Pointer paths to token values follow a predictable pattern:

| JSON Pointer | Equivalent Curly Brace Reference | Description |
| --- | --- | --- |
| `#/colors/blue/$value` | `{colors.blue}` | Complete token value |
| `#/colors/blue/$value/hex` | N/A | Hex property of color |
| `#/colors/blue/$value/components/0` | N/A | First component of color |
| `#/colors/blue/$type` | N/A | Token type metadata |

<a id="resolution-algorithm-for-json-pointer"></a>

<a id="x7-4-3-resolution-algorithm-for-json-pointer"></a>

#### 7.4.3 Resolution Algorithm for JSON Pointer

1. **Parse JSON Pointer:** Extract path segments from `#/path/to/target`
2. **Traverse document:** Navigate through each path segment
3. **Apply JSON Pointer rules:**

   - Numeric segments in array contexts become array indices
   - All segments in object contexts become property names
   - Handle escaped characters (`~0`, `~1`)
4. **Validate target:** Ensure the final target exists and is accessible
5. **Return value:** Extract and return the resolved value

<a id="curly-brace-resolution-algorithm"></a>

<a id="x7-4-4-curly-brace-resolution-algorithm"></a>

#### 7.4.4 Curly Brace Resolution Algorithm

1. **Parse reference:** Extract token path from `{group.token}`
2. **Split path:** Convert to segments `["group", "token"]`
3. **Navigate to token:** Find the target token object
4. **Validate token:** Ensure target has `$value` property
5. **Return token value:** Extract and return the `$value` content
6. **Check for cycles:** Maintain stack of resolving references

<a id="error-conditions-0"></a>

<a id="x7-4-5-error-conditions"></a>

#### 7.4.5 Error Conditions

Tools *MUST* report errors for:

- **Invalid syntax:** Malformed curly braces or JSON Pointer syntax
- **Unresolvable paths:** Target path does not exist in document
- **Invalid token references:** Curly brace syntax targeting non-tokens
- **Circular references:** Reference chains that loop back to themselves
- **Type mismatches:** Referenced value incompatible with expected type

<a id="path-examples"></a>

<a id="x7-4-6-path-examples"></a>

#### 7.4.6 Path Examples

| Token Path | JSON Pointer | Curly Brace Syntax |
| --- | --- | --- |
| Root token "primary" | `#/primary` | `{primary}` |
| Nested token | `#/colors/blue` | `{colors.blue}` |
| Array element | `#/color/components/0` | not supported |
| Property with space | `#/brand colors/primary` | `{brand colors.primary}` |
| Property with slash | `#/my~1group/token` | `{my/group.token}` |

<a id="implementation-guidance-0"></a>

<a id="x7-5-implementation-guidance"></a>

### 7.5 Implementation Guidance

<a id="for-tool-authors"></a>

<a id="x7-5-1-for-tool-authors"></a>

#### 7.5.1 For Tool Authors

Tools implementing design token parsing *MUST*:

1. **Support curly brace syntax** as the primary reference mechanism for token-to-token references
2. **Support JSON Pointer syntax** for document-level references and property access
3. **Validate reference targets** to ensure they point to valid tokens (for curly brace) or valid document locations (for JSON Pointer)
4. **Resolve references** according to the resolution algorithms defined in this specification ([Resolution Algorithms](#resolution-algorithms))
5. **Detect circular references** before attempting resolution
6. **Preserve references** in memory/storage and resolve only when values are needed
7. **Propagate changes** from referenced tokens to all aliases

<a id="disambiguation-examples"></a>

<a id="x7-5-2-disambiguation-examples"></a>

#### 7.5.2 Disambiguation Examples

<a id="example-38"></a>

> [Example 38](#example-38)
>
> ```json
> {
>   "ambiguous": {
>     "data": [10, 20, 30],
>     "metadata": {
>       "0": "Info about first item",
>       "1": "Info about second item"
>     }
>   }
> }
> ```

**Clear resolution:**

| Reference | Result | Notes |
| --- | --- | --- |
| `#/ambiguous/data/0` | `10` | JSON Pointer array index |
| `{ambiguous.metadata.0}` | `"Info about first item"` | curly brace object property |
| `{ambiguous.data.0}` | Error | curly braces cannot access array indices |
| `{ambiguous.metadata.2}` | Error | property "2" doesn't exist |

<a id="error-conditions-1"></a>

<a id="x7-5-3-error-conditions"></a>

#### 7.5.3 Error Conditions

Tools *MUST* report errors for:

- **Invalid reference syntax:** Malformed curly braces or JSON Pointer syntax
- **Unresolvable references:** Target path does not exist
- **Circular references:** Reference chains that loop back to themselves
- **Type mismatches:** Referenced property type incompatible with token type
- **Invalid property paths:** Attempting to reference non-existent properties

<a id="relationship-to-json-schema"></a>

<a id="x7-6-relationship-to-json-schema"></a>

### 7.6 Relationship to JSON Schema

The reference syntax defined in this specification provides compatibility with JSON Schema patterns while serving the specific needs of design token authoring:

- **JSON Pointer compatibility:** Direct support for RFC 6901 JSON Pointer notation enables integration with JSON Schema tooling
- **Design token semantics:** Curly brace references provide token-specific syntax optimized for common token-to-token relationships
- **Complementary approaches:** Both syntaxes serve different use cases within the design token ecosystem

**Important:** While JSON Pointer references (`$ref`) in design tokens follow the same syntax as JSON Schema `$ref`, curly brace references (`{token}`) are design token-specific and provide different semantics (automatic `$value` resolution and token-only targeting) compared to standard JSON Schema references.

---

*This specification provides a flexible, standards-based approach to token references that balances author ergonomics with technical precision, enabling both simple token aliases and sophisticated property-level relationships.*
