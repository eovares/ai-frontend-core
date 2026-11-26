<!-- Design Tokens Resolver Module 2025.10, Final Community Group Report 28 October 2025. Source: https://www.w3.org/community/reports/design-tokens/CG-FINAL-resolver-20251028/#syntax . Read-only. -->

<a id="syntax"></a>

<a id="x4-syntax"></a>

## 4. Syntax

<a id="root-level-properties"></a>

<a id="x4-1-root-level-properties"></a>

### 4.1 Root level properties

A resolver document contains the following properties at the root level:

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| [**name**](#name) | `string` |  | A short, human-readable name for the document. |
| [**version**](#version) | `YYYY-MM-DD` | Y | Version. Must be `2025-10-01`. |
| [**description**](#description) | `string` |  | A human-readable description for this document. |
| [**sets**](#sets) | Map\[`string`, Set\] |  | Definition of sets. |
| [**modifiers**](#modifiers) | Map\[\`string, Modifier\] |  | Definition of modifiers. |
| [**resolutionOrder**](#resolution-order) | `(ReferenceObject \| Set \| Modifier)[]` | Y | Resolution of sets and modifiers. |

<a id="name"></a>

<a id="x4-1-1-name"></a>

#### 4.1.1 Name

The document *MAY* provide a human-readable `name` at the root level. This is helpful to distinguish one resolver document from another, in case the filename itself isn’t enough.

<a id="version"></a>

<a id="x4-1-2-version"></a>

#### 4.1.2 Version

The document *MUST* provide a version at the root level, and it *MUST* be `2025-11-01`. This is reserved for future versions in case breaking changes are introduced.

<a id="description"></a>

<a id="x4-1-3-description"></a>

#### 4.1.3 Description

The document *MAY* provide a `description` at the root level. This may be used to add additional explanation or context not present in [name](#name).

<a id="sets"></a>

<a id="x4-1-4-sets"></a>

#### 4.1.4 Sets

A set is a collection of design tokens in [DTCG format](https://www.w3.org/community/reports/design-tokens/CG-FINAL-format-20251028/). A set *MUST* contain a `sources` array with tokens declared directly, or a [reference object](#reference-objects) pointing to a JSON file containing design tokens, or any combination of the two.

A set *MAY* include a `description` describing the purpose of the set.

If the array declares multiple sources, they will be merged in array order, meaning if a token is declared multiple times, the last occurrence in the array will be the final value. Tools *MUST* respect array ordering.

<a id="example-sets-comprising-remote-files-and-inline-tokens"></a>

> [Example 2](#example-sets-comprising-remote-files-and-inline-tokens): Sets comprising remote files and inline tokens
>
> ```json
> {
>   "sets": {
>     "color": {
>       "description": "Color tokens",
>       "sources": [
>         { "$ref": "base/legacy.json" },
>         { "$ref": "base/foundation.json" },
>         { "$ref": "base/color-ramps.json" },
>         { "$ref": "base/semantic.json" }
>       ]
>     },
>     "size": {
>       "description": "Dimension, margin, and spacing tokens",
>       "sources": [
>         {
>           "space": {
>             "base": {
>               "100": {
>                 "$type": "dimension",
>                 "$value": { "value": 2, "unit": "rem" }
>               }
>             }
>           }
>         }
>       ]
>     }
>   }
> }
> ```

<a id="modifiers"></a>

<a id="x4-1-5-modifiers"></a>

#### 4.1.5 Modifiers

A modifier is similar to a [set](#sets), but allows for conditional inclusion via the [contexts](#contexts) map.

<a id="contexts"></a>

<a id="x4-1-5-1-contexts"></a>

##### 4.1.5.1 Contexts

A modifier *MUST* declare a `contexts` map of a `string` value to an array of token sources. The array of tokens sources *MUST* be a [ReferenceObject](#reference-objects), inline tokens, or any combination of the two.

A modifier *SHOULD* have two or more `contexts`, since one is the equivalent of a [set](#sets). A modifier *MUST NOT* have an empty `contexts` map. Tools *SHOULD* throw an error for modifiers with only 1 context. Tools *MUST* throw an error for modifiers with 0 contexts.

Like [sets](#sets), array order *MUST* be respected such that in case of conflict, the last occurrence of a token in the array produces the final value.

A modifier *MAY* reference a [set](#sets) inside a context value. However a modifier *MUST NOT* reference any other modifier, not even another context inside the same modifier.

<a id="example-color-theme-modifier"></a>

> [Example 3](#example-color-theme-modifier): Color theme modifier
>
> ```json
> {
>   "modifiers": {
>     "theme": {
>       "description": "Color theme",
>       "contexts": {
>         "light": [{ "$ref": "theme/light.json" }],
>         "lightHighContrast": [
>           { "$ref": "theme/light.json" },
>           { "$ref": "theme/dark-high-contrast.json" }
>         ],
>         "dark": [{ "$ref": "theme/dark.json" }],
>         "darkHighContrast": [
>           { "$ref": "theme/dark.json" },
>           { "$ref": "theme/dark-high-contrast.json" }
>         ]
>       },
>       "default": "light"
>     }
>   }
> }
> ```

<a id="example-modifier-referencing-a-set"></a>

> [Example 4](#example-modifier-referencing-a-set): Modifier referencing a set
>
> A modifier *MAY* reference a [set](#sets) inside a context value. This is equivalent to the `sources` being inlined in the same array. For example, the following:
>
> ```json
> {
>   "sets": {
>     "baseSize": {
>       "sources": [{ "$ref": "size/base.json" }]
>     }
>   },
>   "modifiers": {
>     "size": {
>       "description": "Application size",
>       "contexts": {
>         "small": [
>           { "$ref": "#/sets/baseSize" },
>           { "$ref": "device/mobile.json" },
>           { "$ref": "typography/mobile.json" }
>         ],
>         "medium": [
>           { "$ref": "#/sets/baseSize" },
>           { "$ref": "device/tablet.json" },
>           { "$ref": "typography/base.json" }
>         ],
>         "large": [
>           { "$ref": "#/sets/baseSize" },
>           { "$ref": "device/desktop.json" },
>           { "$ref": "typography/base.json" }
>         ]
>       }
>     }
>   }
> }
> ```
>
> Is equivalent to:
>
> ```json
> {
>   "sets": {
>     "baseSize": {
>       // …
>     }
>   },
>   "modifiers": {
>     "size": {
>       "description": "Application size",
>       "contexts": {
>         "small": [
>           { "$ref": "size/base.json" },
>           { "$ref": "device/mobile.json" },
>           { "$ref": "typography/mobile.json" }
>         ],
>         "medium": [
>           { "$ref": "size/base.json" },
>           { "$ref": "device/tablet.json" },
>           { "$ref": "typography/base.json" }
>         ],
>         "large": [
>           { "$ref": "size/base.json" },
>           { "$ref": "device/desktop.json" },
>           { "$ref": "typography/base.json" }
>         ]
>       }
>     }
>   }
> }
> ```

<a id="description-0"></a>

<a id="x4-1-5-2-description"></a>

##### 4.1.5.2 Description

A modifier *MAY* declare a human-readable `description`.

<a id="default"></a>

<a id="x4-1-5-3-default"></a>

##### 4.1.5.3 Default

A modifier *MAY* declare a `default` value that *MUST* match one of the keys in `contexts`. Tools *MUST* throw an error if the value is not present in `contexts`.

<a id="resolution-count"></a>

<a id="x4-1-5-4-resolution-count"></a>

##### 4.1.5.4 Resolution count

The number of possible [resolutions](https://www.w3.org/policies/process/#group-decision) a document may generate may be predicted with the product of all `contexts` across all modifiers.

<a id="example-calculating-resolutions"></a>

> [Example 5](#example-calculating-resolutions): Calculating resolutions
>
> - If a document had 2 modifiers that each had 2 `contexts`, that resolver may produce 4 resolutions, or 2 × 2.
> - If a document had 3 modifiers with 4, 3, and 2 `contexts` respectively, that resolver may produce 24 resolutions, or 4 × 3 × 2.

<a id="resolution-order"></a>

<a id="x4-1-6-resolution-order"></a>

#### 4.1.6 Resolution Order

The `resolutionOrder` key is an array of [sets](#sets) and [modifiers](#modifiers) ordered to produce the final result of tokens. The order is significant, with tokens later in the array overriding any tokens that came before them, in case of conflict.

<a id="example-composing-sets-and-modifiers-together"></a>

> [Example 6](#example-composing-sets-and-modifiers-together): Composing sets and modifiers together
>
> Given a `resolutionOrder` that consists of multiple sets and modifiers:
>
> ```json
> {
>   "sets": {
>     "size": {
>       "sources": [{ "$ref": "foundation/size.json" }]
>     },
>     "typography": {
>       "sources": [{ "$ref": "foundation/typography.json" }]
>     },
>     "animation": {
>       "sources": [{ "$ref": "foundation/animation.json" }]
>     }
>   },
>   "modifiers": {
>     "theme": {
>       "description": "Color theme",
>       "contexts": {
>         "light": [{ "$ref": "theme/light.json" }],
>         "lightHighContrast": [
>           { "$ref": "theme/light.json" },
>           { "$ref": "theme/dark-high-contrast.json" }
>         ],
>         "dark": [{ "$ref": "theme/dark.json" }],
>         "darkHighContrast": [
>           { "$ref": "theme/dark.json" },
>           { "$ref": "theme/dark-high-contrast.json" }
>         ]
>       },
>       "default": "light"
>     }
>   },
>   "resolutionOrder": [
>     { "$ref": "#/sets/size" },
>     { "$ref": "#/sets/typography" },
>     { "$ref": "#/sets/animation" },
>     { "$ref": "#/modifiers/theme" }
>   ]
> }
> ```
>
> This merely describes multiple final results of tokens. We’ll need an [input](inputs.md#inputs) to produce the final sets.
>
> Given the following inputs, we would get the following resolution order:
>
> <table><thead><tr><th>Input</th><th>Result</th></tr></thead><tbody><tr><th>
> <pre><code>{ "theme": "light" }&#10;</code></pre>
> </th><td>
> <ol>
> <li><code>foundation/size.json</code></li>
> <li><code>foundation/typography.json</code></li>
> <li><code>foundation/animation.json</code></li>
> <li><code>theme/light.json</code></li>
> </ol>
> </td></tr><tr><th>
> <pre><code>{ "theme": "lightHighContrast" }&#10;</code></pre>
> </th><td>
> <ol>
> <li><code>foundation/size.json</code></li>
> <li><code>foundation/typography.json</code></li>
> <li><code>foundation/animation.json</code></li>
> <li><code>theme/light.json</code></li>
> <li><code>theme/light-high-contrast.json</code></li>
> </ol>
> </td></tr><tr><th>
> <pre><code>{ "theme": "dark" }&#10;</code></pre>
> </th><td>
> <ol>
> <li><code>foundation/size.json</code></li>
> <li><code>foundation/typography.json</code></li>
> <li><code>foundation/animation.json</code></li>
> <li><code>theme/dark.json</code></li>
> </ol>
> </td></tr><tr><th>
> <pre><code>{ "theme": "darkHighContrast" }&#10;</code></pre>
> </th><td>
> <ol>
> <li><code>foundation/size.json</code></li>
> <li><code>foundation/typography.json</code></li>
> <li><code>foundation/animation.json</code></li>
> <li><code>theme/dark.json</code></li>
> <li><code>theme/dark-high-contrast.json</code></li>
> </ol>
> </td></tr></tbody></table>
>
> In case of any conflict, the last occurrence of a design token produces the final value.

<a id="example-empty-array-in-modifiers"></a>

> [Example 7](#example-empty-array-in-modifiers): Empty array in modifiers
>
> Modifiers *MAY* contain empty context arrays:
>
> ```json
> {
>   "modifiers": {
>     // …
>     "debug": {
>       "description": "Enable debug mode",
>       "contexts": {
>         "false": [],
>         "true": [{ "$ref": "debug.json" }]
>       }
>     }
>   },
>   "resolutionOrder": [
>     // …
>     { "$ref": "#/modifiers/debug" }
>   ]
> }
> ```
>
> This would then load an additional `debug.json` file if it received a `{ "debug": "true" }` [input](inputs.md#inputs).

<a id="inline-sets-and-modifiers"></a>

<a id="x4-1-6-1-inline-sets-and-modifiers"></a>

##### 4.1.6.1 Inline sets and modifiers

In `resolutionOrder`, a [set](#sets) or [modifier](#modifiers) *MAY* be declared inline, so long as `name` and `type` keys are added to the object:

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| **name** | `string` | Y | A unique name that *MUST NOT* conflict with any other `name` in `resolutionOrder`. |
| **type** | `"set" \| "modifier"` | Y | *MUST* be `"set"` or `"modifier"` according to the type. |

Tools *MUST* throw an error in the case where `name` or `type` are missing from an inline object, or if `name` is duplicated among any objects.

<a id="issue-container-generatedID"></a>

> <a id="h-ednote"></a>
>
> Editor's note: Name
>
> > When sets and modifiers appear in their respective root level `sets` and `modifiers` keys, it is valid for a set to share a name with a modifier. It is only invalid to duplicate a `name` inside the `resolutionOrder` array.

<a id="example-resolution-order-with-inline-sets-and-modifiers"></a>

> [Example 8](#example-resolution-order-with-inline-sets-and-modifiers): Resolution Order with inline sets and modifiers
>
> ```json
> {
>   "resolutionOrder": [
>     {
>       "type": "set",
>       "name": "Size",
>       "sources": [{ "$ref": "foundation/size.json" }]
>     },
>     {
>       "type": "set",
>       "name": "Typography",
>       "sources": [{ "$ref": "foundation/typography.json" }]
>     },
>     {
>       "type": "set",
>       "name": "Animation",
>       "sources": [{ "$ref": "#/sets/Animation" }]
>     },
>     {
>       "type": "modifier",
>       "name": "Theme",
>       "description": "Color theme",
>       "contexts": {
>         "light": [{ "$ref": "theme/light.json" }],
>         "lightHighContrast": [
>           { "$ref": "theme/light.json" },
>           { "$ref": "theme/dark-high-contrast.json" }
>         ],
>         "dark": [{ "$ref": "theme/dark.json" }],
>         "darkHighContrast": [
>           { "$ref": "theme/dark.json" },
>           { "$ref": "theme/dark-high-contrast.json" }
>         ]
>       },
>       "default": "light"
>     }
>   ]
> }
> ```

Inline sets and modifiers *MUST NOT* be referenced in any way. Tools *SHOULD* throw an error when a [reference object](#reference-objects) points to a resolution order item.

<a id="example-invalid-inline-set-reference"></a>

> [Example 9](#example-invalid-inline-set-reference): Invalid inline set reference
>
> The following [reference object](#reference-objects) pointer is invalid regardless of where it appears:
>
> ```json
> { "$ref": "#/resolutionOrder/4" }
> ```
>
> This is very likely to create an invalid reference, no matter if it appears in [sets](#sets) (circular dependency), [modifiers](#modifiers) (circular dependency), or in another place in the [resolutionOrder](#resolution-order) array (infinite recursion). The times where this would not cause an invalid reference are rare, and the slightest change may turn it into a circular reference.

<a id="ordering-of-sets-and-modifiers"></a>

<a id="x4-1-6-2-ordering-of-sets-and-modifiers"></a>

##### 4.1.6.2 Ordering of sets and modifiers

*This section is non-normative.*

The `resolutionOrder` array allows for any ordering of sets and modifiers to the user’s choosing. However, in the scenario that many sets must appear after the modifiers to resolve conflicts, it is likely a [smell](https://en.wikipedia.org/wiki/Code_smell) of unpredictable and brittle token organization. Ideally, modifiers handle conditional values so well they require few or no overrides (see [orthogonality](terminology.md#orthogonality)). In practical terms, this means that

<a id="reference-objects"></a>

<a id="x4-2-reference-objects"></a>

### 4.2 Reference objects

When referring to another JSON document or a structure within the same document, a reference object *MUST* be used. This is described in [JSON Schema 2020-12](https://json-schema.org/draft/2020-12/json-schema-core#ref) as an object with a key of `$ref` whose string is a valid JSON pointer as described in \[[RFC6901](appendix.md#bib-rfc6901)\].

Tools *MUST* resolve all reference objects in a resolver document.

Reference objects *MUST NOT* be circular, neither referencing other pointers that reference itself, nor referencing any parent node of the reference object.

Tools *MUST* support same-document reference objects, as that is the minimum requirement to support this resolver module. Beyond that, tools may make individual decisions to not support some URI types such as importing files on a local file system, or remote URIs over TCP/IP.

<a id="example-valid-reference-objects"></a>

> [Example 10](#example-valid-reference-objects): Valid reference objects
>
> Common examples of reference objects include:
>
> <table><thead><tr><th>Code</th><th>Result</th><th>Required Support</th></tr></thead><tbody><tr><th>
> <pre><code>{ "$ref": "#/sets/MySet" }&#10;</code></pre>
> </th><td>
> <p>References <code>sets/MySet</code> within the same document.</p>
> </td><td>Y</td></tr><tr><th>
> <pre><code>{ "$ref": "path/to/example.json" }&#10;</code></pre>
> </th><td>
> <p>References the entire contents of <code>./path/to/example.json</code>, relative to this document.</p>
> </td><td></td></tr><tr><th>
> <pre><code>{ "$ref": "example.json#sets/MySet" }&#10;</code></pre>
> </th><td>
> <p>References only a part of <code>example.json</code>: <code>sets/MySet</code>.</p>
> </td><td></td></tr><tr><th>
> <pre><code>{ "$ref": "https://my-server.com/tokens.json" }&#10;</code></pre>
> </th><td>
> <p>References a remote file hosted at a publicly-available URL.</p>
> </td><td></td></tr></tbody></table>

<a id="example-invalid-reference-objects"></a>

> [Example 11](#example-invalid-reference-objects): Invalid reference objects
>
> ```json
> {
>   "foo": {
>     "bar": { "$ref": "#/baz/bat" }
>   },
>   "baz": {
>     "bat": { "$ref": "#/foo/bar" }
>   }
> }
> ```
>
> This example is invalid because both `foo/bar` and `baz/bat` reference one another and therefore have no final value.
>
> ```json
> {
>   "foo": {
>     "bar": {
>       "baz": { "$ref": "#/foo/bar" }
>     }
>   }
> }
> ```
>
> A single reference object that references its parent is invalid because it will include itself and infinitely recurse.

<a id="invalid-pointers"></a>

<a id="x4-2-1-invalid-pointers"></a>

#### 4.2.1 Invalid pointers

A pointer *MAY* point anywhere within the same document, with the exception of the following:

1. Only [resolutionOrder](#resolution-order) may reference a modifier (`#/modifiers/…`). Sets and modifiers *MUST NOT* reference another modifier.

   - Referencing a modifier from a set could cause [inputs](inputs.md#inputs) to apply conditional logic to a structure that can’t support it, therefore it’s not allowed.
   - Referencing a modifier from another modifier would mean a single input applies to unexpected modifiers, therefore it’s not allowed.
2. A reference object *MUST NOT* point to anything in the [resolutionOrder](#resolution-order) array (`#/resolutionOrder/…`). Resolution ordering, by its nature, references many other parts of the document. Duplicating any part of this will produce complex, hard-to-predict chains.

Tools *MUST* throw an error if encountering any invalid pointers.

<a id="extending"></a>

<a id="x4-2-2-extending"></a>

#### 4.2.2 Extending

As [JSON Schema 2020-12](https://json-schema.org/draft/2020-12/json-schema-core#ref) allows, other keys *MAY* exist on a reference object alongside `$ref`. In these scenarios, the local keys alongside `$ref` *MUST* be treated as overrides.

<a id="example-extending-with-ref"></a>

> [Example 12](#example-extending-with-ref): Extending with $ref
>
> As a generic example:
>
> ```json
> {
>   "animal": {
>     "color": "brown",
>     "legs": 4
>   },
>   "lizard": {
>     "color": "green",
>     "$ref": "#/animal",
>     "size": "small"
>   }
> }
> ```
>
> The final value of `#/lizard` will be equivalent to:
>
> ```json
> {
>   "color": "green",
>   "legs": 4,
>   "size": "small"
> }
> ```
>
> Key order does not matter. Since `color` is declared locally, it will replace the value in `#/animal`. Also adding the new property of `size` will append to the final value.

If a key alongside `$ref` declares an object or array, tools *MUST* flatten these shallowly, meaning objects and arrays are not merged.

<a id="extensions"></a>

<a id="x4-3-extensions"></a>

### 4.3 $extensions

An `$extensions` object *MAY* be added to any [set](#sets), [modifier](#modifiers), or [inline set/modifier](#inline-sets-and-modifiers), to declare arbitrary metadata that is up to individual tools to either use or ignore.

If provided, `$extensions` *MUST* be an object with the keys being vendor-specific namespaces. This allows multiple tools to use this metadata without conflict.

<a id="example-set-with-extensions"></a>

> [Example 13](#example-set-with-extensions): Set with $extensions
>
> Here is an example where a set contains arbitrary metadata for the `figma.com` vendor:
>
> ```json
> {
>   "sets": {
>     "color": {
>       "sources": [
>         { "$ref": "colors/ramps.json" },
>         { "$ref": "colors/semantic.json" }
>       ],
>       "$extensions": {
>         "figma.com": {
>           "sourceFile": "https://figma.com/file/xxxxxx",
>           "updatedAt": "2025-11-01"
>         }
>       }
>     }
>   }
> }
> ```

<a id="defs"></a>

<a id="x4-4-defs"></a>

### 4.4 $defs

Tools *MAY* allow defining structures in JSON Schema [$defs](https://json-schema.org/understanding-json-schema/structuring#defs) but is not a requirement. However, tools *MUST NOT* throw an error when encountering `$defs`, and *MUST* ignore the key if it is not supported.

<a id="issue-container-generatedID-0"></a>

> <a id="h-ednote-0"></a>
>
> Editor's note: $defs
>
> > Using `$defs` is undefined behavior as far as this specification is concerned, so it is up to users and toolmakers to either define a usage or avoid entirely. The specification intentionally avoids using `$defs` so there will be no chance of future conflict.
