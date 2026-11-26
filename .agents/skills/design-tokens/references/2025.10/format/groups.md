<!-- Design Tokens Format Module 2025.10, Final Community Group Report 28 October 2025. Source: https://www.w3.org/community/reports/design-tokens/CG-FINAL-format-20251028/#groups . Read-only. -->

<a id="groups"></a>

<a id="x6-groups"></a>

## 6. Groups

Groups organize design tokens into logical collections and provide a hierarchical structure for token files. Groups are arbitrary and tools *SHOULD NOT* use them to infer the type or purpose of design tokens.

<a id="group-structure"></a>

<a id="x6-1-group-structure"></a>

### 6.1 Group Structure

A group is identified as a JSON object that does NOT contain a [`$value`](design-token.md#name-and-value) property. Groups *MAY* contain:

- **Child tokens** - Objects with a `$value` property
- **Nested groups** - Objects without a `$value` property
- **Group properties** - Properties prefixed with `$` (e.g., `$description`, `$type`)

**Important:** The presence of a `$value` property definitively identifies an object as a token. If an object contains both `$value` and child tokens/groups, this creates an invalid structure where the object cannot be both a token and a group simultaneously. Tools *MUST* report this as an error.

<a id="root-tokens-in-groups"></a>

<a id="x6-2-root-tokens-in-groups"></a>

### 6.2 Root Tokens in Groups

Groups *MAY* contain a **root token** alongside child tokens and nested groups. A root token provides a base value for the group while allowing for variants or extensions.

Groups support root tokens using the reserved name `$root` as the token name:

<a id="example-root-tokens"></a>

> [Example 10](#example-root-tokens): Root tokens
>
> ```jsonc
> {
>   "color": {
>     "accent": {
>       "$root": {
>         "$type": "color",
>         "$value": {
>           "colorSpace": "srgb",
>           "components": [0.867, 0, 0],
>           "hex": "#dd0000",
>         },
>         // {color.accent.$root} resolves to {"colorSpace": "srgb", "components": [0.867, 0, 0], "hex": "#dd0000"} (the root token)
>         // {color.accent} is an invalid token reference (refers to a group, not a token)
>       },
>       "light": {
>         "$type": "color",
>         "$value": {
>           "colorSpace": "srgb",
>           "components": [1, 0.133, 0.133],
>           "hex": "#ff2222",
>         },
>       },
>       "dark": {
>         "$type": "color",
>         "$value": {
>           "colorSpace": "srgb",
>           "components": [0.667, 0, 0],
>           "hex": "#aa0000",
>         },
>       },
>     },
>   },
> }
> ```

**Rationale:** Using `$root` as a reserved token name eliminates ambiguity between group references and token references while maintaining clear, explicit syntax. The `$` prefix prevents naming conflicts with user-defined tokens and aligns with other reserved properties in the specification.

<a id="group-properties"></a>

<a id="x6-3-group-properties"></a>

### 6.3 Group Properties

Groups *MAY* include the following properties:

| Property | Required | Description |
| --- | --- | --- |
| `$description` | No | A plain JSON string describing the group's purpose |
| `$type` | No | Acts as a default type for tokens within the group that do not explicitly declare their own type. Type inheritance applies to nested groups and their tokens unless overridden |
| `$extends` | No | Inherits tokens and properties from another group. See [Extending Groups](#extending-groups) for details |
| `$deprecated` | No | Marks the group as deprecated. Value can be `true`, `false`, or a string explanation |
| `$extensions` | No | Vendor-specific extensions where tools *MAY* add proprietary data |

<a id="example-group-description"></a>

> [Example 11](#example-group-description): Group description
>
> ```jsonc
> {
>   "spacing": {
>     "$description": "All spacing-related design tokens organized by usage context",
>     "margin": {
>       /* tokens */
>     },
>     "padding": {
>       /* tokens */
>     },
>   },
> }
> ```

<a id="example-group-type-inheritance"></a>

> [Example 12](#example-group-type-inheritance): Group type inheritance
>
> ```json
> {
>   "color": {
>     "$type": "color",
>     "primary": {
>       "$value": {
>         "colorSpace": "srgb",
>         "components": [0, 0.4, 0.8],
>         "hex": "#0066cc"
>       }
>     },
>     "secondary": {
>       "$value": {
>         "colorSpace": "srgb",
>         "components": [0.4, 0.6, 1],
>         "hex": "#6699ff"
>       }
>     },
>     "semantic": {
>       "success": {
>         "$value": {
>           "colorSpace": "srgb",
>           "components": [0, 0.8, 0.4],
>           "hex": "#00cc66"
>         }
>       },
>       "warning": { "$type": "string", "$value": "amber" }
>     }
>   }
> }
> ```

<a id="deprecated-0"></a>

<a id="x6-3-1-deprecated"></a>

#### 6.3.1 `$deprecated`

Groups *MAY* include an optional `$deprecated` property to mark the entire group as deprecated. This extends to all child tokens within the group unless explicitly overridden.

| Value | Explanation |
| --- | --- |
| `true` | This group is deprecated (no explanation provided) |
| `string` | This group is deprecated AND this is an explanation |
| `false` | This group is NOT deprecated (may override parent group defaults) |

<a id="extensions-0"></a>

<a id="x6-3-2-extensions"></a>

#### 6.3.2 `$extensions`

Groups *MAY* include an optional [`$extensions`](design-token.md#extensions) property where tools *MAY* add proprietary, user-, team- or vendor-specific data. Each tool *MUST* use a vendor-specific key whose value *MAY* be any valid JSON data.

<a id="extending-groups"></a>

<a id="x6-4-extending-groups"></a>

### 6.4 Extending Groups

Groups *MAY* include an optional `$extends` property to inherit tokens and properties from another group. `$extends` *MUST NOT* reference a token. The `$extends` property is syntactic sugar for JSON Schema's `$ref` keyword and follows the same semantic behavior as defined in \[[json-schema-2020-12](appendix.md#bib-json-schema-2020-12)\].

<a id="example-group-extension"></a>

> [Example 13](#example-group-extension): Group extension
>
> ```json
> {
>   "button": {
>     "$type": "color",
>     "background": {
>       "$value": {
>         "colorSpace": "srgb",
>         "components": [0, 0.4, 0.8],
>         "hex": "#0066cc"
>       }
>     },
>     "text": {
>       "$value": {
>         "colorSpace": "srgb",
>         "components": [1, 1, 1],
>         "hex": "#ffffff"
>       }
>     }
>   },
>   "button-primary": {
>     "$extends": "{button}",
>     "background": {
>       "$value": {
>         "colorSpace": "srgb",
>         "components": [0.8, 0, 0.4],
>         "hex": "#cc0066"
>       }
>     }
>   }
> }
> ```

<a id="equivalence-to-json-schema-ref"></a>

<a id="x6-4-1-equivalence-to-json-schema-ref"></a>

#### 6.4.1 Equivalence to JSON Schema `$ref`

The `$extends` property is semantically equivalent to JSON Schema's `$ref` keyword as specified in \[[json-schema-2020-12](appendix.md#bib-json-schema-2020-12)\] and later versions. The following two group definitions are functionally identical:

**Using `$extends` (Design Token syntax):**

```json
{
  "button-primary": {
    "$extends": "{button}",
    "background": {
      "$value": {
        "colorSpace": "srgb",
        "components": [0.8, 0, 0.4],
        "hex": "#cc0066"
      }
    },
    "focus": {
      "$value": {
        "colorSpace": "srgb",
        "components": [1, 0.2, 0.6],
        "hex": "#ff3399"
      }
    }
  }
}
```

**Using `$ref` (JSON Schema syntax):**

```json
{
  "button-primary": {
    "$ref": "#/button",
    "background": {
      "$value": {
        "colorSpace": "srgb",
        "components": [0.8, 0, 0.4],
        "hex": "#cc0066"
      }
    },
    "focus": {
      "$value": {
        "colorSpace": "srgb",
        "components": [1, 0.2, 0.6],
        "hex": "#ff3399"
      }
    }
  }
}
```

<a id="reference-resolution-and-evaluation"></a>

<a id="x6-4-2-reference-resolution-and-evaluation"></a>

#### 6.4.2 Reference Resolution and Evaluation

Extension resolution follows a straightforward process:

1. **Find the target:** Resolve the `$extends` reference to locate the target group
2. **Copy inherited content:** Start with all tokens and properties from the target group
3. **Apply local overrides:** Replace any inherited tokens/properties where local ones exist at the same path
4. **Add new content:** Include any local tokens/properties that don't exist in the inherited group

This creates a new resolved group that combines inherited and local content according to the override rules above.

<a id="issue-container-generatedID-2"></a>

> <a id="h-note"></a>
>
> Note: Implementation
>
> > While this specification references JSON Schema `$ref` behavior for technical implementation guidance, the user-visible behavior is the straightforward deep merge described above. Tools may implement this merge behavior directly or by leveraging JSON Schema libraries.

<a id="inheritance-semantics"></a>

<a id="x6-4-3-inheritance-semantics"></a>

#### 6.4.3 Inheritance Semantics

Group extension follows **deep merge** behavior where local properties override inherited properties at the same path:

1. **Inheritance:** All tokens and properties from the referenced group are inherited (circular references are not allowed)
2. **Override:** Local tokens and properties replace inherited ones with the same path
3. **Addition:** Local tokens and properties with new paths are added alongside inherited ones

**Override Rules:**

- **Same path = override:** If both the inherited group and local group define a token at the same path, the local definition wins
- **Different paths = merge:** Tokens at different paths coexist in the final result
- **Complete replacement:** When overriding, the entire token definition is replaced (not merged property-by-property)

<a id="example-override-example"></a>

> [Example 14](#example-override-example): Override example
>
> ```jsonc
> {
>   "input": {
>     "field": {
>       "width": {
>         "$type": "dimension",
>         "$value": { "value": 12, "unit": "rem" },
>       },
>       "background": {
>         "$value": {
>           "colorSpace": "srgb",
>           "components": [1, 1, 1],
>           "hex": "#ffffff",
>         },
>       },
>     },
>   },
>   "input-amount": {
>     "$extends": "{input}",
>     "field": {
>       "width": { "$value": "100px" }, // Overrides field.width completely
>     },
>   },
> }
> ```

**Result for `input-amount`:**

| Token | Final Value |
| --- | --- |
| `field.width` | `"100px"` (local override wins) |
| `field.background` | `{"colorSpace": "srgb", "components": [1, 1, 1], "hex": "#ffffff"}` (inherited, no local override) |

**Multi-level Override Example:**

<a id="example-multi-level-override"></a>

> [Example 15](#example-multi-level-override): Multi-level override
>
> ```json
> {
>   "base": {
>     "color": { "$value": "#blue" },
>     "spacing": { "$value": "16px" }
>   },
>   "extended": {
>     "$extends": "{base}",
>     "color": { "$value": "#red" }, // Overrides base.color
>     "border": { "$value": "1px solid" } // Adds new token
>   }
> }
> ```

**Result for `extended`:**

| Token | Final Value | Source |
| --- | --- | --- |
| `color` | `"#red"` | overridden |
| `spacing` | `"16px"` | inherited |
| `border` | `"1px solid"` | added |

<a id="circular-reference-prevention"></a>

<a id="x6-4-4-circular-reference-prevention"></a>

#### 6.4.4 Circular Reference Prevention

Groups *MUST NOT* create circular inheritance chains. The following patterns are **invalid**:

<a id="example-invalid-circular-reference"></a>

> [Example 16](#example-invalid-circular-reference): Invalid circular reference
>
> ```jsonc
> {
>   "button": {
>     "color": { "$value": "#blue" },
>     "border": { "$value": "1px solid" },
>     "secondary": {
>       "$extends": "{button}", // ❌ Invalid: circular reference
>     },
>   },
> }
> ```

<a id="example-another-circular-reference"></a>

> [Example 17](#example-another-circular-reference): Another circular reference
>
> ```jsonc
> {
>   "groupA": {
>     "$extends": "{groupB}",
>     "token": { "$value": "valueA" },
>   },
>   "groupB": {
>     "$extends": "{groupA}", // ❌ Invalid: circular reference
>     "token": { "$value": "valueB" },
>   },
> }
> ```

**Valid inheritance patterns:**

<a id="example-valid-inheritance-patterns"></a>

> [Example 18](#example-valid-inheritance-patterns): Valid inheritance patterns
>
> ```jsonc
> {
>   "button": {
>     "color": { "$value": "#blue" },
>     "border": { "$value": "1px solid" },
>   },
>   "button-secondary": {
>     "$extends": "{button}", // ✅ Valid: references parent group
>     "color": { "$value": "#gray" },
>   },
>   "button-large": {
>     "$extends": "{button}", // ✅ Valid: siblings can reference same parent
>     "padding": { "$value": "16px" },
>   },
> }
> ```

<a id="supported-reference-formats"></a>

<a id="x6-4-5-supported-reference-formats"></a>

#### 6.4.5 Supported Reference Formats

`$extends` supports the same reference formats as [design token aliases](#references-and-json-pointer-integration).

<a id="error-conditions"></a>

<a id="x6-4-6-error-conditions"></a>

#### 6.4.6 Error Conditions

`$extends` error handling follows JSON Schema `$ref` error patterns:

- **Unresolvable references:** When the target group cannot be found
- **Invalid targets:** When the reference points to a non-group (e.g., a token)
- **Circular references:** When extension chains create cycles
- **Constraint violations:** When local properties violate inherited constraints

Tools *MUST* implement the same error detection and reporting patterns used by JSON Schema validators for `$ref` resolution.

<a id="implementation-guidance"></a>

<a id="x6-4-7-implementation-guidance"></a>

#### 6.4.7 Implementation Guidance

Tools implementing design token parsing *MAY* choose to:

1. **Transform to `$ref`:** Convert `$extends` to standard JSON Schema `$ref` syntax and use existing JSON Schema libraries for validation
2. **Native implementation:** Implement `$extends` directly using the same algorithms as JSON Schema `$ref` processing
3. **Hybrid approach:** Use JSON Schema libraries for validation while maintaining design token-specific reference syntax

Regardless of implementation approach, the semantic behavior *MUST* be equivalent to JSON Schema `$ref` as specified in JSON Schema 2020-12 or later.

<a id="relationship-to-json-schema-specifications"></a>

<a id="x6-4-8-relationship-to-json-schema-specifications"></a>

#### 6.4.8 Relationship to JSON Schema Specifications

This specification defines `$extends` as syntactic sugar for JSON Schema's `$ref` keyword, providing design token-specific reference syntax while maintaining equivalent behavior. The deep merge semantics described above align with how JSON Schema 2020-12 handles `$ref` with sibling properties.

For implementers familiar with JSON Schema, the `$extends` behavior is equivalent to:

- Converting `"$extends": "{group}"` to `"$ref": "#/group"`
- Applying JSON Schema 2020-12 `$ref` resolution with sibling property evaluation

Tools implementing this specification *MAY* choose to:

1. **Transform approach:** Convert `$extends` to `$ref` and use JSON Schema libraries
2. **Direct implementation:** Implement the deep merge behavior described above
3. **Hybrid approach:** Use JSON Schema for validation while maintaining design token syntax

Regardless of implementation approach, the user-visible behavior *MUST* match the deep merge semantics described in this specification.

<a id="empty-groups"></a>

<a id="x6-5-empty-groups"></a>

### 6.5 Empty Groups

Groups *MAY* be empty (contain no tokens or nested groups). While they may appear to serve no immediate purpose, they:

- Cause no harm to processing or validation
- Support work-in-progress organization during token development
- May contain metadata via group properties (`$description`, `$extensions`)
- Provide placeholder structure for future token development

<a id="example-empty-group"></a>

> [Example 19](#example-empty-group): Empty group
>
> ```json
> {
>   "experimental": {
>     "$description": "Tokens for experimental features - currently empty",
>     "$deprecated": "This group is being phased out"
>   }
> }
> ```

<a id="issue-container-generatedID-3"></a>

> <a id="h-note-0"></a>
>
> Note: Token vs Group Ambiguity
>
> > Objects without a `$value` property are interpreted as groups by definition. This can potentially create ambiguity in cases where a token lacks required properties (such as `$value` or a determinable type) and might be incorrectly parsed as an empty group. Tools *SHOULD* provide clear error messages when an object appears to be an incomplete token rather than an intentional empty group.

<a id="references-and-json-pointer-integration"></a>

<a id="x6-6-references-and-json-pointer-integration"></a>

### 6.6 References and JSON Pointer Integration

The current [token reference syntax](#references-and-json-pointer-integration) using curly braces (`{group.token}`) is maintained for backward compatibility and developer ergonomics. However, tools *MAY* also support JSON Pointer notation for advanced use cases.

<a id="current-reference-syntax-recommended"></a>

<a id="x6-6-1-current-reference-syntax-recommended"></a>

#### 6.6.1 Current Reference Syntax (Recommended)

<a id="example-current-reference-syntax"></a>

> [Example 20](#example-current-reference-syntax): Current reference syntax
>
> ```json
> {
>   "base": {
>     "$value": {
>       "colorSpace": "srgb",
>       "components": [0, 0.4, 0.8],
>       "hex": "#0066cc"
>     }
>   },
>   "alias": { "$value": "{base}" }
> }
> ```

<a id="json-pointer-support"></a>

<a id="x6-6-2-json-pointer-support"></a>

#### 6.6.2 JSON Pointer Support

Tools *MUST* support JSON Pointer references as defined by \[[rfc6901](appendix.md#bib-rfc6901)\], using the `$ref` property:

<a id="example-json-pointer-references"></a>

> [Example 21](#example-json-pointer-references): JSON Pointer references
>
> ```json
> {
>   "base": {
>     "$value": {
>       "colorSpace": "srgb",
>       "components": [0, 0.4, 0.8],
>       "hex": "#0066cc"
>     }
>   },
>   "alias": { "$ref": "#/base" }
> }
> ```

<a id="processing-rules"></a>

<a id="x6-7-processing-rules"></a>

### 6.7 Processing Rules

<a id="token-resolution-order"></a>

<a id="x6-7-1-token-resolution-order"></a>

#### 6.7.1 Token Resolution Order

When processing groups, tools *MUST* follow this resolution order:

1. **Local tokens** - Direct children with `$value` properties
2. **Root tokens** - Tokens with `$root` names
3. **Extended tokens** - Tokens inherited via `$extends` (if not overridden)
4. **Nested groups** - Process recursively

<a id="path-construction"></a>

<a id="x6-7-2-path-construction"></a>

#### 6.7.2 Path Construction

Token paths are constructed by concatenating group names and token names with periods (`.`). The reserved token name `$root` is included in the path to maintain explicit, unambiguous references.

Examples:

| Location | Path | Notes |
| --- | --- | --- |
| `/color/accent/$root` | `color.accent.$root` | Token path |
| `/color/accent/light` | `color.accent.light` | Token path |
| `/color/accent` | — | Invalid for token resolution, valid for groups |

<a id="type-inheritance"></a>

<a id="x6-7-3-type-inheritance"></a>

#### 6.7.3 Type Inheritance

Type resolution follows these rules in order of precedence:

1. **Token's explicit [`$type`](terminology.md#type) property** (highest precedence)
2. **Resolved group's `$type` property** (after extension resolution)
3. **Parent group's `$type` property** (walking up the hierarchy)
4. **Token is invalid** if no type can be determined

**Type Resolution with Extensions:** Since `$extends` follows JSON Schema `$ref` semantics, type inheritance behavior is determined by constraint validation rather than explicit merge rules. Local type constraints are evaluated alongside inherited constraints according to JSON Schema validation patterns.

<a id="example-type-resolution-with-extensions"></a>

> [Example 22](#example-type-resolution-with-extensions): Type resolution with extensions
>
> ```jsonc
> {
>   "base": {
>     "$type": "color",
>     "primary": {
>       "$value": {
>         "colorSpace": "srgb",
>         "components": [0, 0.4, 0.8],
>         "hex": "#0066cc",
>       },
>     },
>   },
>   "extended": {
>     "$extends": "{base}",
>     "$type": "dimension", // Local constraint
>     "spacing": { "$value": { "value": 16, "unit": "px" } },
>   },
> }
> ```

In this example, the group `extended` must satisfy both its local `$type: "dimension"` constraint and any applicable constraints from the referenced `base` group, following JSON Schema constraint resolution rules.

<a id="circular-reference-detection"></a>

<a id="x6-7-4-circular-reference-detection"></a>

#### 6.7.4 Circular Reference Detection

Tools *MUST* detect and throw an error on circular references in:

- Token [aliases](#references-and-json-pointer-integration) (`{token}` references)
- Group extensions (`$extends` references)
- JSON Pointer references (`$ref` properties, if supported)

Circular reference detection for `$extends` follows the same requirements as JSON Schema `$ref` circular reference detection. Tools *SHOULD* implement the same algorithms used by JSON Schema validators for cycle detection.

<a id="example-circular-reference-detection"></a>

> [Example 23](#example-circular-reference-detection): Circular reference detection
>
> ```jsonc
> {
>   "a": { "$extends": "{b}" },
>   "b": { "$extends": "{c}" },
>   "c": { "$extends": "{a}" }, // Creates circular reference: a → b → c → a
> }
> ```

Tools *MUST* report this as an error affecting groups `a`, `b`, and `c`.

<a id="migration-and-compatibility"></a>

<a id="x6-8-migration-and-compatibility"></a>

### 6.8 Migration and Compatibility

This specification is designed to be backward compatible with existing design token files. Tools implementing this specification:

- *MUST* continue to support existing group syntax
- *SHOULD* provide warnings for deprecated patterns
- *MAY* implement new features incrementally
- *MUST* validate that token names do not conflict with reserved properties

<a id="examples"></a>

<a id="x6-9-examples"></a>

### 6.9 Examples

<a id="basic-group-with-root-token"></a>

<a id="x6-9-1-basic-group-with-root-token"></a>

#### 6.9.1 Basic Group with Root Token

<a id="example-basic-group-with-root-token"></a>

> [Example 24](#example-basic-group-with-root-token): Basic group with root token
>
> ```json
> {
>   "spacing": {
>     "$type": "dimension",
>     "$description": "Base spacing scale",
>     "$root": { "$value": { "value": 16, "unit": "px" } },
>     "small": { "$value": { "value": 8, "unit": "px" } },
>     "large": { "$value": { "value": 32, "unit": "px" } }
>   }
> }
> ```

<a id="group-extension-with-override-example"></a>

<a id="x6-9-2-group-extension-with-override-example"></a>

#### 6.9.2 Group Extension with Override Example

<a id="example-group-extension-with-override"></a>

> [Example 25](#example-group-extension-with-override): Group extension with override
>
> ```json
> {
>   "input": {
>     "$type": "dimension",
>     "field": {
>       "width": { "$value": { "value": 100, "unit": "%" } },
>       "background": {
>         "$value": {
>           "colorSpace": "srgb",
>           "components": [1, 1, 1],
>           "hex": "#ffffff"
>         }
>       }
>     }
>   },
>   "input-amount": {
>     "$extends": "{input}",
>     "field": {
>       "width": { "$value": { "value": 100, "unit": "px" } }
>     }
>   }
> }
> ```

**Resolved tokens:**

- `{input-amount.field.width}` → `{ "value": 100, "unit": "px" }` (overridden)
- `{input-amount.field.background}` → `#ffffff` (inherited from input)

This demonstrates the key use case where a component extends a base component but overrides specific tokens while inheriting others.

<a id="complex-hierarchical-structure"></a>

<a id="x6-9-3-complex-hierarchical-structure"></a>

#### 6.9.3 Complex Hierarchical Structure

<a id="example-complex-hierarchical-structure"></a>

> [Example 26](#example-complex-hierarchical-structure): Complex hierarchical structure
>
> ```json
> {
>   "color": {
>     "$type": "color",
>     "$description": "Complete color system",
>     "brand": {
>       "$root": {
>         "$value": {
>           "colorSpace": "srgb",
>           "components": [0, 0.4, 0.8],
>           "hex": "#0066cc"
>         }
>       },
>       "light": {
>         "$value": {
>           "colorSpace": "srgb",
>           "components": [0.2, 0.533, 0.867],
>           "hex": "#3388dd"
>         }
>       },
>       "dark": {
>         "$value": {
>           "colorSpace": "srgb",
>           "components": [0, 0.267, 0.6],
>           "hex": "#004499"
>         }
>       }
>     },
>     "semantic": {
>       "$extends": "{color.brand}",
>       "success": {
>         "$root": {
>           "$value": {
>             "colorSpace": "srgb",
>             "components": [0, 0.8, 0.4],
>             "hex": "#00cc66"
>           }
>         },
>         "light": {
>           "$value": {
>             "colorSpace": "srgb",
>             "components": [0.2, 0.867, 0.533],
>             "hex": "#33dd88"
>           }
>         },
>         "dark": {
>           "$value": {
>             "colorSpace": "srgb",
>             "components": [0, 0.6, 0.267],
>             "hex": "#009944"
>           }
>         }
>       },
>       "error": {
>         "$root": {
>           "$value": {
>             "colorSpace": "srgb",
>             "components": [0.8, 0, 0],
>             "hex": "#cc0000"
>           }
>         },
>         "light": {
>           "$value": {
>             "colorSpace": "srgb",
>             "components": [1, 0.2, 0.2],
>             "hex": "#ff3333"
>           }
>         },
>         "dark": {
>           "$value": {
>             "colorSpace": "srgb",
>             "components": [0.6, 0, 0],
>             "hex": "#990000"
>           }
>         }
>       }
>     }
>   }
> }
> ```

This structure creates tokens accessible as:

| Token Reference | Resolved Value |
| --- | --- |
| `{color.brand.$root}` | `{"colorSpace": "srgb", "components": [0, 0.4, 0.8], "hex": "#0066cc"}` |
| `{color.brand.light}` | `{"colorSpace": "srgb", "components": [0.2, 0.533, 0.867], "hex": "#3388dd"}` |
| `{color.semantic.success.$root}` | `{"colorSpace": "srgb", "components": [0, 0.8, 0.4], "hex": "#00cc66"}` |
| `{color.semantic.error.dark}` | `{"colorSpace": "srgb", "components": [0.6, 0, 0], "hex": "#990000"}` |

<a id="use-cases"></a>

<a id="x6-10-use-cases"></a>

### 6.10 Use-cases

<a id="file-authoring-organization"></a>

<a id="x6-10-1-file-authoring-organization"></a>

#### 6.10.1 File authoring & organization

Groups let token file authors better organize their token files. Related tokens can be nested into groups to align with the team's naming conventions and/or mental model. When manually authoring files, using groups is also less verbose than a flat list of tokens with repeating prefixes.

For example:

<a id="example-organized-token-groups"></a>

> [Example 27](#example-organized-token-groups): Organized token groups
>
> ```json
> {
>   "brand": {
>     "color": {
>       "$type": "color",
>       "acid green": {
>         "$value": {
>           "colorSpace": "srgb",
>           "components": [0, 1, 0.4]
>         }
>       },
>       "hot pink": {
>         "$value": {
>           "colorSpace": "srgb",
>           "components": [1, 0, 1]
>         }
>       }
>     },
>     "typeface": {
>       "$type": "fontFamily",
>       "primary": {
>         "$value": "Comic Sans MS"
>       },
>       "secondary": {
>         "$value": "Times New Roman"
>       }
>     }
>   }
> }
> ```

...is likely to be more convenient to type and, arguably, easier to read, than:

<a id="example-flat-token-structure"></a>

> [Example 28](#example-flat-token-structure): Flat token structure
>
> ```json
> {
>   "brand-color-acid-green": {
>     "$type": "color",
>     "$value": {
>       "colorSpace": "srgb",
>       "components": [0, 1, 0.4]
>     }
>   },
>   "brand-color-hot-pink": {
>     "$type": "color",
>     "$value": {
>       "colorSpace": "srgb",
>       "components": [1, 0, 1]
>     }
>   },
>   "brand-typeface-primary": {
>     "$value": "Comic Sans MS",
>     "$type": "fontFamily"
>   },
>   "brand-typeface-secondary": {
>     "$value": "Times New Roman",
>     "$type": "fontFamily"
>   }
> }
> ```

<a id="gui-tools"></a>

<a id="x6-10-2-gui-tools"></a>

#### 6.10.2 GUI tools

Tools that let users pick or edit tokens via a GUI *MAY* use the grouping structure to display a suitable form of progressive disclosure, such as a collapsible tree view.

<a id="figure-group-progressive-disclosure"></a>

![](group-progressive-disclosure.png)

*[Figure 1](#figure-group-progressive-disclosure) Progressive disclosure groups*

<a id="translation-tools"></a>

<a id="x6-10-3-translation-tools"></a>

#### 6.10.3 Translation tools

Token names are not guaranteed to be unique within the same file. The same name can be used in different groups. Also, translation tools *MAY* need to export design tokens in a uniquely identifiable way, such as variables in code. Translation tools *SHOULD* therefore use design tokens' paths as these *are* unique within a file.

For example, a <a id="ref-for-dfn-translation-tool-4"></a>[translation tool](terminology.md#dfn-translation-tool) like [Style Dictionary](https://amzn.github.io/style-dictionary/) might use the following design token file:

<a id="example-translation-tool-input"></a>

> [Example 29](#example-translation-tool-input): Translation tool input
>
> ```json
> {
>   "brand": {
>     "color": {
>       "$type": "color",
>       "acid green": {
>         "$value": {
>           "colorSpace": "srgb",
>           "components": [0, 1, 0.4]
>         }
>       },
>       "hot pink": {
>         "$value": {
>           "colorSpace": "srgb",
>           "components": [1, 0, 1]
>         }
>       }
>     },
>     "typeface": {
>       "$type": "fontFamily",
>       "primary": {
>         "$value": "Comic Sans MS"
>       },
>       "secondary": {
>         "$value": "Times New Roman"
>       }
>     }
>   }
> }
> ```

...and output it as Sass variables like so by concatenating the path to create variable names:

<a id="example-translation-tool-output"></a>

> [Example 30](#example-translation-tool-output): Translation tool output
>
> ```scss
> $brand-color-acid-green: #00ff66;
> $brand-color-hot-pink: #ff00ff;
> $brand-typeface-primary: 'Comic Sans MS';
> $brand-typeface-secondary: 'Times New Roman';
> ```
