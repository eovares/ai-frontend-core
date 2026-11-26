<!-- Design Tokens Resolver Module 2025.10, Final Community Group Report 28 October 2025. Source: https://www.w3.org/community/reports/design-tokens/CG-FINAL-resolver-20251028/#resolution-logic . Read-only. -->

<a id="resolution-logic"></a>

<a id="x6-resolution-logic"></a>

## 6. Resolution logic

Tools *MUST* handle the resolution stages in order to produce the correct output.

1. [Input validation](#input-validation): verifying the [input](inputs.md#inputs) is valid for the given resolver document.
2. [Ordering](#ordering): tracing the `resolutionOrder` array to produce the final tokens structure.
3. [Aliases](#aliases): resolving token aliases in the final tokens structure.
4. [Resolution](#resolution): the final end result

<a id="input-validation"></a>

<a id="x6-1-input-validation"></a>

### 6.1 Input validation

Tools *MUST* require all [inputs](https://html.spec.whatwg.org/multipage/input.html#the-input-element) match the provided [modifier](syntax.md#modifiers) contexts.

If a resolver does NOT declare any modifiers, skip this step and proceed to [ordering](#ordering).

1. For every key in the input object:

   1. Verify it corresponds with a valid modifier. If it does not, throw an error.
   2. Verify that key’s value corresponds with that modifier’s allowed values. If it does not, throw an error.
2. For every modifier in the resolver:

   1. If that resolver does NOT declare a default value, verify a key is provided in the input. If not, throw an error.

<a id="ordering"></a>

<a id="x6-2-ordering"></a>

### 6.2 Ordering

Tools *MUST* iterate over the [resolutionOrder](syntax.md#resolution-order) array in order.

1. For every item in the array, determine whether it’s a [set](syntax.md#sets) or [modifier](syntax.md#modifiers), flattening into a single tokens structure in array order.

   1. If the item is a set, combine the `sources` in array order to produce a single tokens structure.
   2. Otherwise, if the item is a modifier, select only the `context` that matches the [input](inputs.md#inputs), combining the array in order to produce a single tokens structure.
   3. In case of a conflict, take the most recent occurrence in the array.
2. Repeat until you’ve reached the end of the `resolutionOrder` array.

The final result will be a tokens structure that behaves the same as if it were one source to begin with.

<a id="example-conflict-resolution"></a>

> [Example 16](#example-conflict-resolution): Conflict resolution
>
> ```json
> {
>   "sets": {
>     "foundation": {
>       "sources": [
>         {
>           "color": {
>             "text": {
>               "default": {
>                 "$value": { "colorSpace": "srgb", "components": [0, 0, 0] },
>                 "$type": "color"
>               }
>             }
>           }
>         },
>         {
>           "color": {
>             "text": {
>               "default": {
>                 "$value": {
>                   "colorSpace": "srgb",
>                   "components": [0.1, 0.1, 0.1]
>                 },
>                 "$type": "color"
>               }
>             }
>           }
>         }
>       ]
>     }
>   },
>   "resolutionOrder": [{ "$ref": "#/sets/foundation" }]
> }
> ```
>
> Here, two `color.text.default` tokens were encountered. Since order matters, the last declaration “wins” and the final result will be:
>
> ```json
> {
>   "color": {
>     "text": {
>       "default": {
>         "$value": { "colorSpace": "srgb", "components": [0.1, 0.1, 0.1] },
>         "$type": "color"
>       }
>     }
>   }
> }
> ```

<a id="aliases"></a>

<a id="x6-3-aliases"></a>

### 6.3 Aliases

Aliases *MUST NOT* be resolved until this step.

After the [ordering](#ordering) has been flattened into a single tokens structure, the only remaining step is resolving aliases. Aliases are resolved the exact same way as outlined in the [format](../format/aliases-references.md#aliases-references):

- Deep aliases are allowed, so long as they’re not circular
- An alias must point to the correct `$type`.

<a id="resolution"></a>

<a id="x6-4-resolution"></a>

### 6.4 Resolution

<a id="example-theme-resolution"></a>

> [Example 17](#example-theme-resolution): Theme resolution
>
> We’ll start with the following file structure, followed by walking through the resolution stages step-by-step.
>
> <table>
> <thead><tr><th>Name</th><th>Contents</th></tr></thead>
> <tbody><tr><th>
> <p>Resolver</p>
> </th><td>
> <pre><code>{&#10;  "sets": {&#10;    "foundation": {&#10;      "sources": [{ "$ref": "foundation.json" }]&#10;    },&#10;    "components": {&#10;      "sources": [{ "$ref": "components/button.json" }]&#10;    }&#10;  },&#10;  "modifiers": {&#10;    "theme": {&#10;      "context": {&#10;        "light": [{ "$ref": "themes/light.json" }],&#10;        "dark": [{ "$ref": "themes/dark.json" }]&#10;      }&#10;    }&#10;  },&#10;  "resolutionOrder": [&#10;    { "$ref": "#/sets/foundation" },&#10;    { "$ref": "#/sets/components" },&#10;    { "$ref": "#/modifiers/theme" }&#10;  ]&#10;}&#10;</code></pre>
> </td></tr><tr><th>
> <p>Input</p>
> </th><td>
> <pre><code>{ "theme": "dark" }&#10;</code></pre>
> </td></tr><tr><th>
> <p>foundation.json</p>
> </th><td>
> <ul>
> <li><code>color.brand.primary</code> (color)</li>
> </ul>
> </td></tr><tr><th>
> <p>components/button.json</p>
> </th><td>
> <ul>
> <li><code>button.background</code> (color)</li>
> <li><code>button.padding</code> (dimension)</li>
> </ul>
> </td></tr><tr><th>
> <p>themes/light.json</p>
> </th><td>
> <ul>
> <li><code>theme.accent</code></li>
> </ul>
> </td></tr><tr><th>
> <p>themes/dark.json</p>
> </th><td>
> <ul>
> <li><code>theme.accent</code> (alternate value)</li>
> </ul>
> </td></tr></tbody></table>
>
> 1. Input Validation
>
>    1. Verify that `theme` is a defined modifier (it passes).
>    2. Verify that `dark` is a valid value for the `theme` modifier (it passes).
> 2. Ordering
>
>    1. The first item is the `foundation` set, providing `color.brand.primary`.
>    2. The second item is the `components` set, providing `button.background` and `button.padding`.
>    3. The third and final item is the `theme` modifier, providing `theme.accent`.
>    4. Thus, the final resolution includes 4 tokens.
> 3. Alias
>
>    1. If any tokens contain aliases, only at this point may they be resolved
> 4. Resolution
>
>    1. The final tokens spread looks like:
>
>       1. `color.brand.primary` (from `foundation.json`)
>       2. `button.background` (from `components/button.json`)
>       3. `button.padding` (from `components/button.json`)
>       4. `theme.accent` (from `themes/dark.json`)
>
> Key takeaways:
>
> - `themes/light.json` was never used since the input was `{ "theme": "dark" }`.
