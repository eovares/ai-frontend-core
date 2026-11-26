<!-- Design Tokens Format Module 2025.10, Final Community Group Report 28 October 2025. Source: https://www.w3.org/community/reports/design-tokens/CG-FINAL-format-20251028/#composite-types . Read-only. -->

<a id="composite-types"></a>

<a id="x9-composite-types"></a>

## 9. Composite types

The types defined in the previous chapters such as color and dimension all have singular values. For example, the value of a color token is *one* color. However, there are other aspects of UI designs that are a combination of multiple values. For instance, a shadow style is a combination of a color, X & Y offsets, a blur radius and a spread radius.

Every shadow style has the exact same parts (color, X & Y offsets, etc.), but their respective values will differ. Furthermore, each part's value (which is also known as a "sub-value") is always of the same type. A shadow's color must always be a [color](types.md#color) value, its X offset must always be a [dimension](types.md#dimension) value, and so on. Shadow styles are therefore combinations of values *that follow a pre-defined structure*. In other words, shadow styles are themselves a type. Types like this are called **composite types**.

Specifically, a composite type has the following characteristics:

- Its value is an object or array, potentially containing nested objects or arrays, following a pre-defined structure where the properties of the (nested) object(s) or the elements of the (nested) arrays are sub-values.
- Sub-values may be explicit values (e.g. `color` values) or references to other design tokens that have the sub-value's type (e.g. `"{some.other.token}"`).

<a id="array-aliasing-in-composite-types"></a>

<a id="x9-1-array-aliasing-in-composite-types"></a>

### 9.1 Array aliasing in composite types

When a composite type contains array properties, each element in the array may be either an explicit value or a reference to a token of the appropriate type. References in arrays resolve to single values and do not cause array expansion or flattening. This allows for flexible composition where some array elements are references while others are explicit values.

Array aliasing follows these principles:

1. **Single value resolution**: References in arrays always resolve to a single value of the appropriate type, never to arrays themselves.
2. **No flattening**: When referencing an array, the entire referenced array is treated as a single element in the referencing array.
3. **Type safety**: Each array element (explicit or referenced) must conform to the expected sub-value type for that composite type.
4. **Mixed composition**: Arrays may freely mix explicit values and references.

For example, a shadow token with an array value can mix references to other shadow tokens with explicit shadow objects:

```json
{
  "layered-shadow": {
    "$type": "shadow",
    "$value": [
      "{base.shadow}",
      {
        "color": "{brand.accent}",
        "offsetX": { "value": 4, "unit": "px" },
        "offsetY": { "value": 4, "unit": "px" },
        "blur": { "value": 8, "unit": "px" },
        "spread": { "value": 0, "unit": "px" }
      }
    ]
  }
}
```

A design token whose type happens to be a composite type is sometimes also called a composite (design) token. Besides their type, there is nothing special about composite tokens. They can have all the other additional properties like [`$description`](design-token.md#description) or [`$extensions`](design-token.md#extensions). They can also be referenced by other design tokens.

<a id="example-composite-token-example"></a>

> [Example 45](#example-composite-token-example): Composite token example
>
> ```json
> {
>   "shadow-token": {
>     "$type": "shadow",
>     "$value": {
>       "color": {
>         "colorSpace": "srgb",
>         "components": [0, 0, 0],
>         "alpha": 0.5,
>         "hex": "#000000"
>       },
>       "offsetX": { "value": 0.5, "unit": "rem" },
>       "offsetY": { "value": 0.5, "unit": "rem" },
>       "blur": { "value": 1.5, "unit": "rem" },
>       "spread": { "value": 0, "unit": "rem" }
>     }
>   }
> }
> ```

<a id="example-advanced-composite-token-example"></a>

> [Example 46](#example-advanced-composite-token-example): Advanced composite token example
>
> ```json
> {
>   "space": {
>     "small": {
>       "$type": "dimension",
>       "$value": { "value": 0.5, "unit": "rem" }
>     }
>   },
>
>   "color": {
>     "shadow-050": {
>       "$type": "color",
>       "$value": {
>         "colorSpace": "srgb",
>         "components": [0, 0, 0],
>         "alpha": 0.5,
>         "hex": "#000000"
>       }
>     }
>   },
>
>   "shadow": {
>     "medium": {
>       "$type": "shadow",
>       "$description": "A composite token where some sub-values are references to tokens that have the correct type and others are explicit values",
>       "$value": {
>         "color": "{color.shadow-050}",
>         "offsetX": "{space.small}",
>         "offsetY": "{space.small}",
>         "blur": { "value": 1.5, "unit": "rem" },
>         "spread": { "value": 0, "unit": "rem" }
>       }
>     }
>   },
>
>   "component": {
>     "card": {
>       "box-shadow": {
>         "$description": "This token is an alias for the composite token {shadow.medium}",
>         "$value": "{shadow.medium}"
>       }
>     }
>   }
> }
> ```

<a id="groups-versus-composite-tokens"></a>

<a id="x9-2-groups-versus-composite-tokens"></a>

### 9.2 Groups versus composite tokens

At first glance, groups and composite tokens might look very similar. However, they are intended to solve different problems and therefore have some important differences:

- **[Groups](groups.md#groups)** are for arbitrarily grouping tokens for the purposes of naming and/or organization.

  - They impose no rules or restrictions on how many tokens or nested groups you put within them, what they are called, or what the types of the tokens within should be. As such, tools *MUST NOT* try to infer any special meaning or typing of tokens based on a group they happen to be in.
  - Different design systems are likely to group their tokens differently.
  - You can think of groups as containers that exist "outside" of design tokens.
- **Composite tokens** are individual design tokens whose values are made up of several sub-values.

  - Since they are design tokens, they can be referenced by other design tokens. This is not true for groups.
  - Their type must be one of the composite types defined in this specification. Therefore their names and types of their sub-values are pre-defined. Adding additional sub-values or setting values that don't have the correct type make the composite token invalid.
  - Tools *MAY* provide specialized functionality for composite tokens. For example, a <a id="ref-for-dfn-design-tool-7"></a>[design tool](terminology.md#dfn-design-tool) may let the user pick from a list of all available shadow tokens when applying a drop shadow effect to an element.

<a id="stroke-style"></a>

<a id="x9-3-stroke-style"></a>

### 9.3 Stroke style

Represents the style applied to lines or borders. The `$type` property *MUST* be set to the string `strokeStyle`. The value *MUST* be either:

- a string value as defined in the corresponding section below, or
- an object value as defined in the corresponding section below

<a id="issue-container-number-98"></a>

> <a id="h-issue-0"></a>
>
> [Issue 98](https://github.com/design-tokens/community-group/issues/98): Stroke style type feedback [Composite Type Feedback](https://github.com/design-tokens/community-group/issues/?q=is%3Aissue+is%3Aopen+label%3A%22Composite+Type+Feedback%22)
>
> Is the current specification for stroke styles fit for purpose? Does it need more sub-values (e.g. equivalents to SVG's `stroke-linejoin`, `stroke-miterlimit` and `stroke-dashoffset` attributes)?

<a id="string-value"></a>

<a id="x9-3-1-string-value"></a>

#### 9.3.1 String value

String stroke style values *MUST* be set to one of the following, pre-defined values:

- `solid`
- `dashed`
- `dotted`
- `double`
- `groove`
- `ridge`
- `outset`
- `inset`

These values have the same meaning as the equivalent ["line style" values in CSS](https://drafts.csswg.org/css-backgrounds/#typedef-line-style). As per the CSS spec, their exact rendering is therefore implementation specific. For example, the length of dashes and gaps in the `dashed` style may vary between different tools.

<a id="example-string-stroke-style-example"></a>

> [Example 47](#example-string-stroke-style-example): String stroke style example
>
> ```json
> {
>   "focus-ring-style": {
>     "$type": "strokeStyle",
>     "$value": "dashed"
>   }
> }
> ```

<a id="object-value"></a>

<a id="x9-3-2-object-value"></a>

#### 9.3.2 Object value

Object stroke style values *MUST* have the following properties:

- `dashArray`: An array of [dimension values](types.md#dimension) and/or references to dimension tokens, which specify the lengths of alternating dashes and gaps. Each element in the array must be either an explicit dimension value or a reference to a dimension token. If an odd number of values is provided, then the list of values is repeated to yield an even number of values.
- `lineCap`: One of the following pre-defined string values: `"round"`, `"butt"` or `"square"`. These values have the same meaning as those of [the `stroke-linecap` attribute in SVG](https://www.w3.org/TR/SVG11/painting.html#StrokeLinecapProperty).

<a id="example-object-stroke-style-example"></a>

> [Example 48](#example-object-stroke-style-example): Object stroke style example
>
> ```json
> {
>   "alert-border-style": {
>     "$type": "strokeStyle",
>     "$value": {
>       "dashArray": [
>         { "value": 0.5, "unit": "rem" },
>         { "value": 0.25, "unit": "rem" }
>       ],
>       "lineCap": "round"
>     }
>   }
> }
> ```

<a id="example-stroke-style-obj-ref"></a>

> [Example 49](#example-stroke-style-obj-ref): Object stroke style example using references
>
> ```json
> {
>   "notification-border-style": {
>     "$type": "strokeStyle",
>     "$value": {
>       "dashArray": ["{dash-length-medium}", { "value": 0.25, "unit": "rem" }],
>       "lineCap": "butt"
>     }
>   },
>
>   "mixed-dash-style": {
>     "$type": "strokeStyle",
>     "$value": {
>       "dashArray": [
>         "{dash-length-long}",
>         "{dash-gap-short}",
>         { "value": 0.125, "unit": "rem" },
>         "{dash-gap-short}"
>       ],
>       "lineCap": "round"
>     }
>   },
>
>   "dash-length-medium": {
>     "$type": "dimension",
>     "$value": {
>       "value": 10,
>       "unit": "px"
>     }
>   },
>
>   "dash-length-long": {
>     "$type": "dimension",
>     "$value": { "value": 1, "unit": "rem" }
>   },
>
>   "dash-gap-short": {
>     "$type": "dimension",
>     "$value": { "value": 0.25, "unit": "rem" }
>   }
> }
> ```

<a id="fallbacks"></a>

<a id="x9-3-3-fallbacks"></a>

#### 9.3.3 Fallbacks

The string and object values are mutually exclusive means of expressing stroke styles. For example, some of the string values like `inset` or `groove` cannot be expressed in terms of a `dashArray` and `lineCap` as they require some implementation-specific means of lightening or darkening the *color* for portions of a border or outline. Conversely, a precisely defined combination of `dashArray` and `lineCap` sub-values is not guaranteed to produce the same visual result as the `dashed` or `dotted` keywords as they are implementation-specific.

Furthermore, some tools and platforms may not support the full range of stroke styles that design tokens of this type can represent. When displaying or exporting a `strokeStyle` token whose value they don't natively support, they should therefore fallback to the closest approximation that they do support.

The specifics of how a "closest approximation" is chosen are implementation-specific. However, the following examples illustrate what fallbacks tools *MAY* use in some scenarios.

<a id="example-fallback-for-object-stroke-style"></a>

> [Example 50](#example-fallback-for-object-stroke-style): Fallback for object stroke style
>
> CSS does not allow detailed control of the dash pattern or line caps on dashed borders. So, a tool exporting the `"notification-border-style"` design token from the [example in the previous section](#example-stroke-style-obj-ref), might use the CSS `dashed` line style as a fallback:
>
> ```css
> :root {
>   --notification-border-style: dashed;
> }
> ```

<a id="example-fallback-for-string-stroke-style"></a>

> [Example 51](#example-fallback-for-string-stroke-style): Fallback for string stroke style
>
> Some <a id="ref-for-dfn-design-tool-8"></a>[design tools](terminology.md#dfn-design-tool) like Figma don't support inset, outset or double style lines. When a user applies a `stroke-style` token with those values, such tools might therefore fallback to displaying a solid line instead.

<a id="border"></a>

<a id="x9-4-border"></a>

### 9.4 Border

Represents a border style. The `$type` property *MUST* be set to the string `border`. The value *MUST* be an object with the following properties:

- `color`: The color of the border. The value of this property *MUST* be a valid [color value](types.md#color) or a reference to a color token.
- `width`: The width or thickness of the border. The value of this property *MUST* be a valid [dimension value](types.md#dimension) or a reference to a dimension token.
- `style`: The border's style. The value of this property *MUST* be a valid [stroke style value](#stroke-style) or a reference to a stroke style token.

<a id="example-border-composite-token-examples"></a>

> [Example 52](#example-border-composite-token-examples): Border composite token examples
>
> ```json
> {
>   "border": {
>     "heavy": {
>       "$type": "border",
>       "$value": {
>         "color": {
>           "colorSpace": "srgb",
>           "components": [0.218, 0.218, 0.218]
>         },
>         "width": {
>           "value": 3,
>           "unit": "px"
>         },
>         "style": "solid"
>       }
>     },
>     "focusring": {
>       "$type": "border",
>       "$value": {
>         "color": "{color.focusring}",
>         "width": {
>           "value": 1,
>           "unit": "px"
>         },
>         "style": {
>           "dashArray": [
>             { "value": 0.5, "unit": "rem" },
>             { "value": 0.25, "unit": "rem" }
>           ],
>           "lineCap": "round"
>         }
>       }
>     }
>   }
> }
> ```

<a id="issue-container-number-99"></a>

> <a id="h-issue-1"></a>
>
> [Issue 99](https://github.com/design-tokens/community-group/issues/99): Border type feedback [Composite Type Feedback](https://github.com/design-tokens/community-group/issues/?q=is%3Aissue+is%3Aopen+label%3A%22Composite+Type+Feedback%22)
>
> Is the current specification for borders fit for purpose? Does it need more sub-values to account for features like outset, border images, multiple borders, etc. that some platforms and <a id="ref-for-dfn-design-tool-9"></a>[design tools](terminology.md#dfn-design-tool) have?

<a id="transition"></a>

<a id="x9-5-transition"></a>

### 9.5 Transition

Represents a animated transition between two states. The `$type` property *MUST* be set to the string `transition`. The value *MUST* be an object with the following properties:

- `duration`: The duration of the transition. The value of this property *MUST* be a valid [duration](types.md#duration) value or a reference to a duration token.
- `delay`: The time to wait before the transition begins. The value of this property *MUST* be a valid [duration](types.md#duration) value or a reference to a duration token.
- `timingFunction`: The timing function of the transition. The value of this property *MUST* be a valid [cubic Bézier curve](types.md#cubic-bezier) value or a reference to a cubic Bézier curve token.

<a id="example-transition-composite-token-examples"></a>

> [Example 53](#example-transition-composite-token-examples): Transition composite token examples
>
> ```json
> {
>   "transition": {
>     "emphasis": {
>       "$type": "transition",
>       "$value": {
>         "duration": { "value": 200, "unit": "ms" },
>         "delay": { "value": 0, "unit": "ms" },
>         "timingFunction": [0.5, 0, 1, 1]
>       }
>     }
>   }
> }
> ```

<a id="issue-container-number-103"></a>

> <a id="h-issue-2"></a>
>
> [Issue 103](https://github.com/design-tokens/community-group/issues/103): Transition type feedback [Composite Type Feedback](https://github.com/design-tokens/community-group/issues/?q=is%3Aissue+is%3Aopen+label%3A%22Composite+Type+Feedback%22)
>
> Is the current specification for transitions fit for purpose? Are these transitions parameters by themselves useful considering that they don't let you specify what aspect of a UI is being transitioned and what the start and end states are?

<a id="shadow"></a>

<a id="x9-6-shadow"></a>

### 9.6 Shadow

Represents a shadow style. The `$type` property *MUST* be set to the string `shadow`. The value *MUST* be either:

- a single shadow object with the properties defined below, or
- an array of shadow objects and/or references to shadow tokens

When the value is an array, each element must be either an explicit shadow object or a reference to another shadow token. References in the array resolve to single shadow objects and do not cause array flattening.

Each shadow object (whether explicit or referenced) *MUST* have the following properties:

- `color`: The color of the shadow. The value of this property *MUST* be a valid [color value](types.md#color) or a reference to a color token.
- `offsetX`: The horizontal offset that shadow has from the element it is applied to. The value of this property *MUST* be a valid [dimension value](types.md#dimension) or a reference to a dimension token.
- `offsetY`: The vertical offset that shadow has from the element it is applied to. The value of this property *MUST* be a valid [dimension value](types.md#dimension) or a reference to a dimension token.
- `blur`: The blur radius that is applied to the shadow. The value of this property *MUST* be a valid [dimension value](types.md#dimension) or a reference to a dimension token.
- `spread`: The amount by which to expand or contract the shadow. The value of this property *MUST* be a valid [dimension value](types.md#dimension) or a reference to a dimension token.
- `inset`: (optional) Whether this shadow is inside the containing shape (“inner shadow”), rather than a “drop shadow” or “box shadow” which is rendered outside the container (default, or `false`).

<a id="example-shadow-token-example"></a>

> [Example 54](#example-shadow-token-example): Shadow token example
>
> ```json
> {
>   "shadow-token": {
>     "$type": "shadow",
>     "$value": {
>       "color": {
>         "colorSpace": "srgb",
>         "components": [0, 0, 0],
>         "alpha": 0.5
>       },
>       "offsetX": { "value": 0.5, "unit": "rem" },
>       "offsetY": { "value": 0.5, "unit": "rem" },
>       "blur": { "value": 1.5, "unit": "rem" },
>       "spread": { "value": 0, "unit": "rem" }
>     }
>   },
> "layered-shadow": {
>   "$type": "shadow",
>   "$value": [
>     {
>       "color": {
>         "colorSpace": "srgb",
>         "components": [0, 0, 0],
>         "alpha": 0.1
>       },
>       "offsetX": { "value": 0, "unit": "px" },
>       "offsetY": { "value": 24, "unit": "px" },
>       "blur": { "value": 22, "unit": "px" },
>       "spread": { "value": 0, "unit": "px" }
>     },
>     {
>       "color": {
>         "colorSpace": "srgb",
>         "components": [0, 0, 0],
>         "alpha": 0.2
>       },
>       "offsetX": { "value": 0, "unit": "px" },
>       "offsetY": { "value": 42.9, "unit": "px" },
>       "blur": { "value": 44, "unit": "px" },
>       "spread": { "value": 0, "unit": "px" }
>     },
>     {
>       "color": {
>         "colorSpace": "srgb",
>         "components": [0, 0, 0],
>         "alpha": 0.3
>       },
>       "offsetX": { "value": 0, "unit": "px" },
>       "offsetY": { "value": 64, "unit": "px" },
>       "blur": { "value": 64, "unit": "px" },
>       "spread": { "value": 0, "unit": "px" }
>     }
>   ]
> },
>
> "mixed-reference-shadow": {
>   "$type": "shadow",
>   "$value": [
>     "{base.shadow}",
>     {
>       "color": "{brand.accent}",
>       "offsetX": { "value": 2, "unit": "px" },
>       "offsetY": { "value": 2, "unit": "px" },
>       "blur": { "value": 4, "unit": "px" },
>       "spread": { "value": 1, "unit": "px" }
>     },
>     "{highlight.shadow}"
>   ]
> }
> "inner-shadow": {
>   "$type": "shadow",
>   "$value": {
>     "color": {
>       "colorSpace": "srgb",
>       "components": [0, 0, 0],
>       "alpha": 0.5
>     },
>     "offsetX": { "value": 2, "unit": "px" },
>     "offsetY": { "value": 2, "unit": "px" },
>     "blur": { "value": 4, "unit": "px" },
>     "spread": { "value": 0, "unit": "px" },
>     "inset": true
>   }
> }
> ```

<a id="issue-container-number-100"></a>

> <a id="h-issue-3"></a>
>
> [Issue 100](https://github.com/design-tokens/community-group/issues/100): Shadow type feedback [Composite Type Feedback](https://github.com/design-tokens/community-group/issues/?q=is%3Aissue+is%3Aopen+label%3A%22Composite+Type+Feedback%22)
>
> Is the current specification for shadows fit for purpose? Does it need to support multiple shadows, as some tools and platforms do?

<a id="gradient"></a>

<a id="x9-7-gradient"></a>

### 9.7 Gradient

Represents a color gradient. The `$type` property *MUST* be set to the string `gradient`. The value *MUST* be an array of gradient stop objects and/or references to gradient tokens. Each element in the array must be either an explicit gradient stop object or a reference to a gradient token. References resolve to single gradient objects and do not cause array flattening.

Each gradient stop object (whether explicit or referenced) *MUST* have the following structure:

- `color`: The color value at the stop's position on the gradient. The value of this property *MUST* be a valid [color value](types.md#color) or a reference to a color token.
- `position`: The position of the stop along the gradient's axis. The value of this property *MUST* be a valid number value or reference to a number token. The number values must be in the range \[0, 1\], where 0 represents the start position of the gradient's axis and 1 the end position. If a number value outside of that range is given, it *MUST* be considered as if it were clamped to the range \[0, 1\]. For example, a value of 42 should be treated as if it were 1, i.e. the end position of the gradient axis. Similarly, a value of -99 should be treated as if it were 0, i.e. the start position of the gradient axis.

If there are no stops at the very beginning or end of the gradient axis (i.e. with `position` 0 or 1, respectively), then the color from the stop closest to each end should be extended to that end of the axis.

<a id="example-gradient-token-example"></a>

> [Example 55](#example-gradient-token-example): Gradient token example
>
> ```json
> {
>   "blue-to-red": {
>     "$type": "gradient",
>     "$value": [
>       {
>         "color": {
>           "colorSpace": "srgb",
>           "components": [0, 0, 1]
>         },
>         "position": 0
>       },
>       {
>         "color": {
>           "colorSpace": "srgb",
>           "components": [1, 0, 0]
>         },
>         "position": 1
>       }
>     ]
>   }
> }
> ```
>
> Describes a gradient that goes from blue to red:

<a id="example-gradient-token-with-omitted-start-stop-example"></a>

> [Example 56](#example-gradient-token-with-omitted-start-stop-example): Gradient token with omitted start stop example
>
> ```json
> {
>   "mostly-yellow": {
>     "$type": "gradient",
>     "$value": [
>       {
>         "color": {
>           "colorSpace": "srgb",
>           "components": [1, 1, 0]
>         },
>         "position": 0.666
>       },
>       {
>         "color": {
>           "colorSpace": "srgb",
>           "components": [1, 0, 0]
>         },
>         "position": 1
>       }
>     ]
>   }
> }
> ```
>
> Describes a gradient that is solid yellow for the first 2/3 and then fades to red:

<a id="example-gradient-token-using-references-example"></a>

> [Example 57](#example-gradient-token-using-references-example): Gradient token using references example
>
> ```json
> {
>   "brand-primary": {
>     "$type": "color",
>     "$value": {
>       "colorSpace": "srgb",
>       "components": [0, 1, 0.4]
>     }
>   },
>
>   "position-end": {
>     "$type": "number",
>     "$value": 1
>   },
>
>   "brand-in-the-middle": {
>     "$type": "gradient",
>     "$value": [
>       {
>         "color": {
>           "colorSpace": "srgb",
>           "components": [0, 0, 0]
>         },
>         "position": 0
>       },
>       {
>         "color": "{brand-primary}",
>         "position": 0.5
>       },
>       {
>         "color": {
>           "colorSpace": "srgb",
>           "components": [0, 0, 0]
>         },
>         "position": "{position-end}"
>       }
>     ]
>   },
>
>   "gradient-with-references": {
>     "$type": "gradient",
>     "$value": [
>       "{gradient.start-stop}",
>       {
>         "color": "{brand.secondary}",
>         "position": 0.333
>       },
>       "{gradient.end-stop}"
>     ]
>   },
>
>   "gradient": {
>     "start-stop": {
>       "$type": "gradient",
>       "$value": [
>         {
>           "color": { "colorSpace": "srgb", "components": [1, 1, 1] },
>           "position": 0
>         }
>       ]
>     },
>     "end-stop": {
>       "$type": "gradient",
>       "$value": [
>         {
>           "color": { "colorSpace": "srgb", "components": [0, 0, 0] },
>           "position": 1
>         }
>       ]
>     }
>   }
> }
> ```
>
> Describes a color token called "brand-primary", which is referenced as the mid-point of a gradient is black at either end.

<a id="issue-container-number-101"></a>

> <a id="h-issue-4"></a>
>
> [Issue 101](https://github.com/design-tokens/community-group/issues/101): Gradient type feedback [Color Type Enhancements](https://github.com/design-tokens/community-group/issues/?q=is%3Aissue+is%3Aopen+label%3A%22Color+Type+Enhancements%22)
>
> Is the current specification for gradients fit for purpose? Does it need to also specify the type of gradient (.e.g linear, radial, conical, etc.)?

<a id="typography"></a>

<a id="x9-8-typography"></a>

### 9.8 Typography

Represents a typographic style. The `$type` property *MUST* be set to the string `typography`. The value *MUST* be an object with the following properties:

- `fontFamily`: The typography's font. The value of this property *MUST* be a valid [font family value](types.md#font-family) or a reference to a font family token.
- `fontSize`: The size of the typography. The value of this property *MUST* be a valid [dimension value](types.md#dimension) or a reference to a dimension token.
- `fontWeight`: The weight of the typography. The value of this property *MUST* be a valid [font weight](types.md#font-weight) or a reference to a font weight token.
- `letterSpacing`: The horizontal spacing between characters. The value of this property *MUST* be a valid [dimension value](types.md#dimension) or a reference to a dimension token.
- `lineHeight`: The vertical spacing between lines of typography. The value of this property *MUST* be a valid [number value](types.md#number) or a reference to a number token. The number *SHOULD* be interpreted as a multiplier of the `fontSize`.

<a id="example-typography-composite-token-examples"></a>

> [Example 58](#example-typography-composite-token-examples): Typography composite token examples
>
> ```json
> {
>   "type styles": {
>     "heading-level-1": {
>       "$type": "typography",
>       "$value": {
>         "fontFamily": "Roboto",
>         "fontSize": {
>           "value": 42,
>           "unit": "px"
>         },
>         "fontWeight": 700,
>         "letterSpacing": {
>           "value": 0.1,
>           "unit": "px"
>         },
>         "lineHeight": 1.2
>       }
>     },
>     "microcopy": {
>       "$type": "typography",
>       "$value": {
>         "fontFamily": "{font.serif}",
>         "fontSize": "{font.size.smallest}",
>         "fontWeight": "{font.weight.normal}",
>         "letterSpacing": {
>           "value": 0,
>           "unit": "px"
>         },
>         "lineHeight": 1
>       }
>     }
>   }
> }
> ```

<a id="issue-container-number-102"></a>

> <a id="h-issue-5"></a>
>
> [Issue 102](https://github.com/design-tokens/community-group/issues/102): Typography type feedback [Typography Type Enhancements](https://github.com/design-tokens/community-group/issues/?q=is%3Aissue+is%3Aopen+label%3A%22Typography+Type+Enhancements%22)
>
> Is the current specification for typography styles fit for purpose? [Should the `lineHeight` sub-value use a number value, dimension or a new lineHeight type](https://github.com/design-tokens/community-group/pull/86#discussion_r768137006)?
