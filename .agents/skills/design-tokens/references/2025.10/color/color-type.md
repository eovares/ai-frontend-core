<!-- Design Tokens Color Module 2025.10, Final Community Group Report 28 October 2025. Source: https://www.w3.org/community/reports/design-tokens/CG-FINAL-color-20251028/#color-type . Read-only. -->

<a id="color-type"></a>

<a id="x4-color-type"></a>

## 4. Color type

Represents a color.

<a id="format"></a>

<a id="x4-1-format"></a>

### 4.1 Format

For color tokens, the `$type` property *MUST* be set to the string `color`.

The `$value` property can then be used to specify the details of the color, The `$value` object contains the following properties:

- `colorSpace` (required): A string that specifies the <a id="ref-for-dfn-color-space-2"></a>[color space](color-terminology.md#dfn-color-space) or <a id="ref-for-dfn-color-model-1"></a>[color model](color-terminology.md#dfn-color-model). For supported color spaces, see the [supported color spaces](#supported-color-spaces) section below.
- `components` (required): An array representing the color <a id="ref-for-dfn-components-1"></a>[components](color-terminology.md#dfn-components). The number of components depends on the color space. Each element of the array *MUST* be either:

  - A number
  - The 'none' keyword
- `alpha` (optional): A number that represents the <a id="ref-for-dfn-alpha-1"></a>[alpha](color-terminology.md#dfn-alpha) value of the color. This value is between `0` and `1`, where `0` is fully transparent and `1` is fully opaque. If omitted, the alpha value of the color *MUST* be assumed to be 1 (fully opaque).
- `hex` (optional): A string that represents a fallback value of the color. The fallback color *MUST* be formatted in [6 digit CSS hex color notation](https://www.w3.org/TR/css-color-4/#hex-notation) format to avoid conflicts with the provided alpha value.

<a id="example-1"></a>

> [Example 1](#example-1)
>
> ```json
> {
>   "Hot pink": {
>     "$type": "color",
>     "$value": {
>       "colorSpace": "srgb",
>       "components": [1, 0, 1],
>       "alpha": 1,
>       "hex": "#ff00ff"
>     }
>   },
>   "Translucent shadow": {
>     "$type": "color",
>     "$value": {
>       "colorSpace": "srgb",
>       "components": [0, 0, 0],
>       "alpha": 0.5,
>       "hex": "#000000"
>     }
>   }
> }
> ```

<a id="the-none-keyword"></a>

<a id="x4-1-1-the-none-keyword"></a>

#### 4.1.1 The `none` keyword

When specifying a color in some color spaces, a value of `0` could be ambiguous. For example, in the HSL color space, colors with a <a id="ref-for-dfn-hue-1"></a>[hue](color-terminology.md#dfn-hue) of `0` are red; while a single color like `hsl(0, 0, 50)` would not be rendered as red, it may be treated as a completely desaturated red when interpolated with other colors. Therefore, in certain color spaces, `0` is insufficient to indicate that there is no value for a given component.

[CSS Color Module Level 4](https://www.w3.org/TR/css-color-4/) has introduced the `none` keyword to indicate that a component is missing, or not applicable. For example, in the HSL color space, the `none` keyword may be used to indicate that there is no angle value for the color; a color with a hue value of `none` *MAY* be rendered differently from a color with a hue angle of `0`, or result in different colors when [interpolating](https://www.w3.org/TR/css-color-4/#interpolation-missing).

<a id="using-the-none-keyword"></a>

<a id="x4-1-1-1-using-the-none-keyword"></a>

##### 4.1.1.1 Using the `none` keyword

The `none` keyword *MAY* be used in the `components` array to indicate that a component is not applicable or not specified.

<a id="example-2"></a>

> [Example 2](#example-2)
>
> ```json
> {
>   "White": {
>     "$type": "color",
>     "$value": {
>       "colorSpace": "hsl",
>       "components": ["none", 0, 100],
>       "alpha": 1,
>       "hex": "#ffffff"
>     }
>   }
> }
> ```

Contrast this with the following example where the Hue is specified as `0`:

<a id="example-3"></a>

> [Example 3](#example-3)
>
> ```json
> {
>   "White": {
>     "$type": "color",
>     "$value": {
>       "colorSpace": "hsl",
>       "components": [0, 0, 100],
>       "alpha": 1,
>       "hex": "#ffffff"
>     }
>   }
> }
> ```

While both examples will render as white, the first example is more explicit about the fact that the hue is not applicable. This is important when interpolating between colors or mixing colors, where using colors with components of `0` or `none` can yield different results.

<a id="supported-color-spaces"></a>

<a id="x4-2-supported-color-spaces"></a>

### 4.2 Supported Color spaces

The following values are supported for the `colorSpace` property. The `components` array will vary depending on the color space.

<a id="issue-container-generatedID-0"></a>

> <a id="h-ednote-0"></a>
>
> Editor's note: Syntax for expressing ranges
>
> > In this table, brackets `[]` indicate that an extrema are included, parentheses `()` indicate that the [extrema](https://en.wikipedia.org/wiki/Maximum_and_minimum) are excluded. For example, in the HSL color space, hue is in the range of [\[0 - 360\]](https://www.w3.org/TR/css-color-4/#hue-syntax), which means that `0` *MAY* be used but `360` *MUST NOT* be used.

<table>
    <thead>
        <tr>
            <th scope="col">Color Space</th>
            <th scope="col">Key</th>
            <th scope="col" colspan="2">Values</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <th scope="rowgroup" rowspan="3">sRGB</th>
            <td rowspan="3"><code>"srgb"</code></td>
            <td>Red</td>
            <td>[0 - 1]</td>
        </tr>
        <tr>
            <td>Green</td>
            <td>[0 - 1]</td>
        </tr>
        <tr>
            <td>Blue</td>
            <td>[0 - 1]</td>
        </tr>
        <tr>
            <th scope="rowgroup" rowspan="3">sRGB linear</th>
            <td rowspan="3"><code>"srgb-linear"</code></td>
            <td>Red</td>
            <td>[0 - 1]</td>
        </tr>
        <tr>
            <td>Green</td>
            <td>[0 - 1]</td>
        </tr>
        <tr>
            <td>Blue</td>
            <td>[0 - 1]</td>
        </tr>
        <tr>
            <th scope="rowgroup" rowspan="3">HSL</th>
            <td rowspan="3"><code>"hsl"</code></td>
            <td>Hue</td>
            <td>[0 - 360)</td>
        </tr>
        <tr>
            <td>Saturation</td>
            <td>[0 - 100]</td>
        </tr>
        <tr>
            <td>Lightness</td>
            <td>[0 - 100]</td>
        </tr>
        <tr>
            <th scope="rowgroup" rowspan="3">HWB</th>
            <td rowspan="3"><code>"hwb"</code></td>
            <td>Hue</td>
            <td>[0 - 360)</td>
        </tr>
        <tr>
            <td>Whiteness</td>
            <td>[0 - 100]</td>
        </tr>
        <tr>
            <td>Blackness</td>
            <td>[0 - 100]</td>
        </tr>
        <tr>
            <th scope="rowgroup" rowspan="3">CIELAB</th>
            <td rowspan="3"><code>"lab"</code></td>
            <td>Lightness</td>
            <td>[0 - 100]</td>
        </tr>
        <tr>
            <td>A</td>
            <td>[-Infinity - Infinity]<a href="#fn-1">*</a></td>
        </tr>
        <tr>
            <td>B</td>
            <td>[-Infinity - Infinity]<a href="#fn-1">*</a></td>
        </tr>
        <tr>
            <th scope="rowgroup" rowspan="3">LCH</th>
            <td rowspan="3"><code>"lch"</code></td>
            <td>Lightness</td>
            <td>[0 - 100]</td>
        </tr>
        <tr>
            <td>Chroma</td>
            <td>[0 - Infinity]<a href="#fn-2">**</a></td>
        </tr>
        <tr>
            <td>Hue</td>
            <td>[0 - 360)</td>
        </tr>
        <tr>
            <th scope="rowgroup" rowspan="3">OKLAB</th>
            <td rowspan="3"><code>"oklab"</code></td>
            <td>Lightness</td>
            <td>[0 - 1]</td>
        </tr>
        <tr>
            <td>A</td>
            <td>[-Infinity - Infinity]<a href="#fn-3">†</a></td>
        </tr>
        <tr>
            <td>B</td>
            <td>[-Infinity - Infinity]<a href="#fn-3">†</a></td>
        </tr>
        <tr>
            <th scope="rowgroup" rowspan="3">OKLCH</th>
            <td rowspan="3"><code>"oklch"</code></td>
            <td>Lightness</td>
            <td>[0 - 1]</td>
        </tr>
        <tr>
            <td>Chroma</td>
            <td>[0 - Infinity]<a href="#fn-4">‡</a></td>
        </tr>
        <tr>
            <td>Hue</td>
            <td>[0 - 360)</td>
        </tr>
        <tr>
            <th scope="rowgroup" rowspan="3">Display P3</th>
            <td rowspan="3"><code>"display-p3"</code></td>
            <td>Red</td>
            <td>[0 - 1]</td>
        </tr>
        <tr>
            <td>Green</td>
            <td>[0 - 1]</td>
        </tr>
        <tr>
            <td>Blue</td>
            <td>[0 - 1]</td>
        </tr>
        <tr>
            <th scope="rowgroup" rowspan="3">A98 RGB</th>
            <td rowspan="3"><code>"a98-rgb"</code></td>
            <td>Red</td>
            <td>[0 - 1]</td>
        </tr>
        <tr>
            <td>Green</td>
            <td>[0 - 1]</td>
        </tr>
        <tr>
            <td>Blue</td>
            <td>[0 - 1]</td>
        </tr>
        <tr>
            <th scope="rowgroup" rowspan="3">ProPhoto RGB</th>
            <td rowspan="3"><code>"prophoto-rgb"</code></td>
            <td>Red</td>
            <td>[0 - 1]</td>
        </tr>
        <tr>
            <td>Green</td>
            <td>[0 - 1]</td>
        </tr>
        <tr>
            <td>Blue</td>
            <td>[0 - 1]</td>
        </tr>
        <tr>
            <th scope="rowgroup" rowspan="3">Rec 2020</th>
            <td rowspan="3"><code>"rec2020"</code></td>
            <td>Red</td>
            <td>[0 - 1]</td>
        </tr>
        <tr>
            <td>Green</td>
            <td>[0 - 1]</td>
        </tr>
        <tr>
            <td>Blue</td>
            <td>[0 - 1]</td>
        </tr>
        <tr>
            <th scope="rowgroup" rowspan="3">XYZ-D65</th>
            <td rowspan="3"><code>"xyz-d65"</code></td>
            <td>X</td>
            <td>[0 - 1]</td>
        </tr>
        <tr>
            <td>Y</td>
            <td>[0 - 1]</td>
        </tr>
        <tr>
            <td>Z</td>
            <td>[0 - 1]</td>
        </tr>
        <tr>
            <th scope="rowgroup" rowspan="3">XYZ-D50</th>
            <td rowspan="3"><code>"xyz-d50"</code></td>
            <td>X</td>
            <td>[0 - 1]</td>
        </tr>
        <tr>
            <td>Y</td>
            <td>[0 - 1]</td>
        </tr>
        <tr>
            <td>Z</td>
            <td>[0 - 1]</td>
        </tr>
    </tbody>
</table>

<a id="fn-1"></a>\* In CIELAB, A and B are unbounded but in practice don't exceed -160 to 160<br> <a id="fn-2"></a>\*\* In LCH, C is unbounded but in practice doesn't exceed 230<br> <a id="fn-3"></a>† In OKLAB, A and B are unbounded but in practice don't exceed -0.5 to 0.5<br> <a id="fn-4"></a>‡ In OKLCH, Chroma is unbounded but in practice doesn't exceed 0.5

<a id="issue-container-generatedID-1"></a>

> <a id="h-ednote-1"></a>
>
> Editor's note: Precision in examples
>
> > The examples below have varying degrees of precision (i.e. numbers after the decimal). This is done to ensure that the `fallback` color is exactly the same as the defined color when converted to HEX. In practice, the numbers used to define each component can have any degree of precision.

<a id="issue-container-generatedID-2"></a>

> <a id="h-ednote-2"></a>
>
> Editor's note: Optional values in examples
>
> > The examples below are given with all optional values (alpha, hex) included for the purpose of completeness. Defining the alpha property for fully-opaque colors is not required, see [#format](#format).

<a id="issue-container-generatedID-3"></a>

> <a id="h-ednote-3"></a>
>
> Editor's note: How does this conform to CSS Color Module 4?
>
> > To provide a logically consistent approach without creating ambiguity around the format, this spec takes the following approach:
> >
> > - If CSS Color Module 4 allows a color space to be referenced by **both** a named function (like `srgb()`) **and** a keyword in the `color()` function, use the format intended for the `color()` function.
> > - If CSS Color Module 4 only defines a color space **either** as a named function (like `hwb()`) **or** a keyword in the `color()` function (like `rec-2020`), use the syntax indicated.
> > - If CSS Color Module 4 allows **both** unit values (like `50`) **and** percentages (like `50%`) for a component, use the unit value.
> >
> > Using this spec as a reference allows us to focus on the design and implementation of the tokens themselves, rather than the underlying color science.

<a id="srgb"></a>

<a id="x4-2-1-srgb"></a>

#### 4.2.1 sRGB

sRGB was the standard color space for all CSS colors before CSS Color Module 4. It is the most widely used color space on the web, and is the default color space for most design tools.

<a id="components"></a>

<a id="x4-2-1-1-components"></a>

##### 4.2.1.1 Components

`[Red, Green, Blue]`

- Red: A number between `0` and `1` representing the red component of the color.
- Green: A number between `0` and `1` representing the green component of the color.
- Blue: A number between `0` and `1` representing the blue component of the color.

<a id="example-4"></a>

> [Example 4](#example-4)
>
> ```json
> {
>   "Hot pink": {
>     "$type": "color",
>     "$value": {
>       "colorSpace": "srgb",
>       "components": [1, 0, 1],
>       "alpha": 1,
>       "hex": "#ff00ff"
>     }
>   }
> }
> ```

For more information on the sRGB color space, see [Multimedia systems and equipment - Colour measurement and management - Part 2-1: Colour management - Default RGB colour space - sRGB](https://webstore.iec.ch/publication/6169).

<a id="srgb-linear"></a>

<a id="x4-2-2-srgb-linear"></a>

#### 4.2.2 sRGB linear

sRGB linear is a linearized version of sRGB. It is used in some design tools to represent colors in a linear color space.

<a id="components-0"></a>

<a id="x4-2-2-1-components"></a>

##### 4.2.2.1 Components

`[Red, Green, Blue]`

- Red: A number between `0` and `1` representing the red component of the color.
- Green: A number between `0` and `1` representing the green component of the color.
- Blue: A number between `0` and `1` representing the blue component of the color.

<a id="example-5"></a>

> [Example 5](#example-5)
>
> ```json
> {
>   "Hot pink": {
>     "$type": "color",
>     "$value": {
>       "colorSpace": "srgb-linear",
>       "components": [1, 0, 1],
>       "alpha": 1,
>       "hex": "#ff00ff"
>     }
>   }
> }
> ```

For more information on the sRGB linear color space, see [Multimedia systems and equipment - Colour measurement and management - Part 2-1: Colour management - Default RGB colour space - sRGB](https://webstore.iec.ch/publication/6169).

<a id="hsl"></a>

<a id="x4-2-3-hsl"></a>

#### 4.2.3 HSL

HSL is a <a id="ref-for-dfn-color-model-2"></a>[color model](color-terminology.md#dfn-color-model) that is a polar transformation of sRGB, supported as early as CSS Color Level 3.

<a id="components-1"></a>

<a id="x4-2-3-1-components"></a>

##### 4.2.3.1 Components

`[Hue, Saturation, Lightness]`

- Hue: A number from `0` up to (but not including) `360`, but representing the <a id="ref-for-dfn-hue-2"></a>[hue](color-terminology.md#dfn-hue) angle of the color on the color wheel.
- Saturation: A number between `0` and `100` representing the percentage of color <a id="ref-for-dfn-saturation-1"></a>[saturation](color-terminology.md#dfn-saturation).
- Lightness: A number between `0` and `100` representing the percentage of <a id="ref-for-dfn-lightness-2"></a>[lightness](color-terminology.md#dfn-lightness).

<a id="example-6"></a>

> [Example 6](#example-6)
>
> ```json
> {
>   "Hot pink": {
>     "$type": "color",
>     "$value": {
>       "colorSpace": "hsl",
>       "components": [330, 100, 50],
>       "alpha": 1,
>       "hex": "#ff00ff"
>     }
>   }
> }
> ```

For more information on the HSL color space, see [HSL: light vs saturation](http://www.cwi.nl/~steven/css/hsl.html).

<a id="hwb"></a>

<a id="x4-2-4-hwb"></a>

#### 4.2.4 HWB

Another <a id="ref-for-dfn-color-model-3"></a>[color model](color-terminology.md#dfn-color-model), a polar transformation of sRGB.

<a id="components-2"></a>

<a id="x4-2-4-1-components"></a>

##### 4.2.4.1 Components

`[Hue, Whiteness, Blackness]`

- Hue: A number from `0` up to (but not including) `360` representing the angle of the color on the color wheel.
- Whiteness: A number between `0` and `100` representing the percentage of white in the color.
- Blackness: A number between `0` and `100` representing the percentage of black in the color.

<a id="example-7"></a>

> [Example 7](#example-7)
>
> ```json
> {
>   "Hot pink": {
>     "$type": "color",
>     "$value": {
>       "colorSpace": "hwb",
>       "components": [330, 0, 0],
>       "alpha": 1,
>       "hex": "#ff00ff"
>     }
>   }
> }
> ```

For more information on the HWB color space, see [HWB — A More Intuitive Hue-Based Color Model](http://alvyray.com/Papers/CG/HWB_JGTv208.pdf).

<a id="cielab"></a>

<a id="x4-2-5-cielab"></a>

#### 4.2.5 CIELAB

CIELAB is a color space that is designed to be perceptually uniform.

<a id="components-3"></a>

<a id="x4-2-5-1-components"></a>

##### 4.2.5.1 Components

`[L, A, B]`

- L: A number between `0` and `100` representing the percentage of lightness of the color.
- A: A signed number representing the green-red axis of the color.
- B: A signed number representing the blue-yellow axis of the color.

A and B are theoretically unbounded, but in practice don't exceed -160 to 160.

<a id="example-8"></a>

> [Example 8](#example-8)
>
> ```json
> {
>   "Hot pink": {
>     "$type": "color",
>     "$value": {
>       "colorSpace": "lab",
>       "components": [60.17, 93.54, -60.5],
>       "alpha": 1,
>       "hex": "#ff00ff"
>     }
>   }
> }
> ```

For more information on the CIELAB color space, see [ISO/CIE 11664-4:2019(E): Colorimetry — Part 4: CIE 1976 L\*a\*b\* colour space](http://cie.co.at/publications/colorimetry-part-4-cie-1976-lab-colour-space-1).

<a id="lch"></a>

<a id="x4-2-6-lch"></a>

#### 4.2.6 LCH

LCH is a cylindrical representation of CIELAB.

<a id="components-4"></a>

<a id="x4-2-6-1-components"></a>

##### 4.2.6.1 Components

`[L, C, Hue]`

- L: A number between `0` and `100` representing the percentage of lightness of the color.
- C: A number representing the chroma of the color.
- Hue: A number from `0` up to (but not including) `360` representing the angle of the color on the color wheel.

The minimum value of C is `0`, which represents a neutral color (gray), and its maximum is theoretically unbounded, but in practice doesn't exceed 230.

<a id="example-9"></a>

> [Example 9](#example-9)
>
> ```json
> {
>   "Hot pink": {
>     "$type": "color",
>     "$value": {
>       "colorSpace": "lch",
>       "components": [60.17, 111.4, 327.11],
>       "alpha": 1,
>       "hex": "#ff00ff"
>     }
>   }
> }
> ```

For more information on the LCH color space, see [the CIELAB and LCH section of CSS Color Module Level 4](https://www.w3.org/TR/css-color-4/#cie-lab).

<a id="oklab"></a>

<a id="x4-2-7-oklab"></a>

#### 4.2.7 OKLAB

OKLAB is a perceptually uniform <a id="ref-for-dfn-color-space-3"></a>[color space](color-terminology.md#dfn-color-space) that is designed to be more accurate than CIELAB.

<a id="components-5"></a>

<a id="x4-2-7-1-components"></a>

##### 4.2.7.1 Components

`[L, A, B]`

- L: A number between `0` and `1` representing the lightness of the color.
- A: A signed number representing the green-red axis of the color.
- B: A signed number representing the blue-yellow axis of the color.

Like in CIELAB, A and B are theoretically unbounded, but in practice don't exceed -0.5 to 0.5.

<a id="example-10"></a>

> [Example 10](#example-10)
>
> ```json
> {
>   "Hot pink": {
>     "$type": "color",
>     "$value": {
>       "colorSpace": "oklab",
>       "components": [0.701, 0.2746, -0.169],
>       "alpha": 1,
>       "hex": "#ff00ff"
>     }
>   }
> }
> ```

For more information on the OKLAB color space, see [OKLAB: A Perceptually Uniform Color Space](https://bottosson.github.io/posts/oklab/).

<a id="oklch"></a>

<a id="x4-2-8-oklch"></a>

#### 4.2.8 OKLCH

OKLCH is a cylindrical <a id="ref-for-dfn-color-model-4"></a>[color model](color-terminology.md#dfn-color-model) of OKLAB.

<a id="components-6"></a>

<a id="x4-2-8-1-components"></a>

##### 4.2.8.1 Components

`[L, Chroma, Hue]`

- L: A number between `0` and `1` representing the lightness of the color.
- Chroma: A number representing the chroma of the color.
- Hue: A number from `0` up to (but not including) `360` representing the angle of the color on the color wheel.

Like in LCH, the minimum value of Chroma is `0`, which represents a neutral color (gray), and its maximum is theoretically unbounded, but in practice doesn't exceed 0.5.

<a id="example-11"></a>

> [Example 11](#example-11)
>
> ```json
> {
>   "Hot pink": {
>     "$type": "color",
>     "$value": {
>       "colorSpace": "oklch",
>       "components": [0.7016, 0.3225, 328.363],
>       "alpha": 1,
>       "hex": "#ff00ff"
>     }
>   }
> }
> ```

For more information on the OKLCH color space, see [OKLAB: A Perceptually Uniform Color Space](https://bottosson.github.io/posts/oklab/).

<a id="display-p3"></a>

<a id="x4-2-9-display-p3"></a>

#### 4.2.9 Display P3

Display P3 is a <a id="ref-for-dfn-color-space-4"></a>[color space](color-terminology.md#dfn-color-space) that is designed to be used in displays with a wide color <a id="ref-for-dfn-gamut-1"></a>[gamut](color-terminology.md#dfn-gamut). It is based on the P3 color space used in digital cinema.

<a id="components-7"></a>

<a id="x4-2-9-1-components"></a>

##### 4.2.9.1 Components

`[Red, Green, Blue]`

- Red: A number between `0` and `1` representing the red component of the color.
- Green: A number between `0` and `1` representing the green component of the color.
- Blue: A number between `0` and `1` representing the blue component of the color.

<a id="example-12"></a>

> [Example 12](#example-12)
>
> ```json
> {
>   "Hot pink": {
>     "$type": "color",
>     "$value": {
>       "colorSpace": "display-p3",
>       "components": [1, 0, 1],
>       "alpha": 1,
>       "hex": "#ff00ff"
>     }
>   }
> }
> ```

For more information on the Display P3 color space, see [the definition of Display P3](https://www.color.org/chardata/rgb/DisplayP3.xalter).

<a id="a98-rgb"></a>

<a id="x4-2-10-a98-rgb"></a>

#### 4.2.10 A98 RGB

A98 RGB is a color space that is designed to be used in displays with a wide color gamut. It is based on the Adobe RGB color space.

<a id="components-8"></a>

<a id="x4-2-10-1-components"></a>

##### 4.2.10.1 Components

`[Red, Green, Blue]`

- Red: A number between `0` and `1` representing the red component of the color.
- Green: A number between `0` and `1` representing the green component of the color.
- Blue: A number between `0` and `1` representing the blue component of the color.

<a id="example-13"></a>

> [Example 13](#example-13)
>
> ```json
> {
>   "Hot pink": {
>     "$type": "color",
>     "$value": {
>       "colorSpace": "a98-rgb",
>       "components": [1, 0, 1],
>       "alpha": 1,
>       "hex": "#ff00ff"
>     }
>   }
> }
> ```

To learn more about the A98 color space, see the [Adobe RGB color space article on Wikipedia](https://en.wikipedia.org/wiki/Adobe_RGB_color_space).

<a id="prophoto-rgb"></a>

<a id="x4-2-11-prophoto-rgb"></a>

#### 4.2.11 ProPhoto RGB

ProPhoto RGB is a color space that is designed to be used in displays with a wide color gamut. It is based on the ProPhoto RGB color space.

<a id="components-9"></a>

<a id="x4-2-11-1-components"></a>

##### 4.2.11.1 Components

`[Red, Green, Blue]`

- Red: A number between `0` and `1` representing the red component of the color.
- Green: A number between `0` and `1` representing the green component of the color.
- Blue: A number between `0` and `1` representing the blue component of the color.

<a id="example-14"></a>

> [Example 14](#example-14)
>
> ```json
> {
>   "Hot pink": {
>     "$type": "color",
>     "$value": {
>       "colorSpace": "prophoto-rgb",
>       "components": [1, 0, 1],
>       "alpha": 1,
>       "hex": "#ff00ff"
>     }
>   }
> }
> ```

For more information on the ProPhoto RGB color space, see [Design and Optimization of the ProPhoto RGB Color Encodings](https://www.realtimerendering.com/blog/2011-color-and-imaging-conference-part-vi-special-session/).

<a id="rec-2020"></a>

<a id="x4-2-12-rec-2020"></a>

#### 4.2.12 Rec 2020

Rec 2020 is a color space that is designed to be used in displays with a wide color gamut. It is based on the Rec 2020 color space.

<a id="components-10"></a>

<a id="x4-2-12-1-components"></a>

##### 4.2.12.1 Components

`[Red, Green, Blue]`

- Red: A number between `0` and `1` representing the red component of the color.
- Green: A number between `0` and `1` representing the green component of the color.
- Blue: A number between `0` and `1` representing the blue component of the color.

<a id="example-15"></a>

> [Example 15](#example-15)
>
> ```json
> {
>   "Hot pink": {
>     "$type": "color",
>     "$value": {
>       "colorSpace": "rec2020",
>       "components": [1, 0, 1],
>       "alpha": 1,
>       "hex": "#ff00ff"
>     }
>   }
> }
> ```

For more information on the Rec 2020 color space, see [Recommendation ITU-R BT.2020-2: Parameter values for ultra-high definition television systems for production and international programme exchange](http://www.itu.int/rec/R-REC-BT.2020/en).

<a id="xyz-d65"></a>

<a id="x4-2-13-xyz-d65"></a>

#### 4.2.13 XYZ-D65

XYZ-D65 is a color space that is designed to be able to represent all colors that can be perceived by the human eye. It is a fundamental color space — all other spaces can be converted to and from XYZ. It is based on the CIE 1931 color space, using the D65 illuminant. XYZ is not commonly used in design tools, but is useful for color conversions.

<a id="components-11"></a>

<a id="x4-2-13-1-components"></a>

##### 4.2.13.1 Components

`[X, Y, Z]`

- X: A number between `0` and `1` representing the X component of the color.
- Y: A number between `0` and `1` representing the Y component of the color.
- Z: A number between `0` and `1` representing the Z component of the color.

<a id="example-16"></a>

> [Example 16](#example-16)
>
> ```json
> {
>   "Hot pink": {
>     "$type": "color",
>     "$value": {
>       "colorSpace": "xyz-d65",
>       "components": [0.5929, 0.2848, 0.9699],
>       "alpha": 1,
>       "hex": "#ff00ff"
>     }
>   }
> }
> ```

For more information on the XYZ-D65 color space, see [Colorimetry, Fourth Edition. CIE 015:2018](http://www.cie.co.at/publications/colorimetry-4th-edition).

<a id="xyz-d50"></a>

<a id="x4-2-14-xyz-d50"></a>

#### 4.2.14 XYZ-D50

XYZ-D50 is similar to XYZ-D65, but uses the D50 illuminant.

<a id="components-12"></a>

<a id="x4-2-14-1-components"></a>

##### 4.2.14.1 Components

`[X, Y, Z]`

- X: A number between `0` and `1` representing the X component of the color.
- Y: A number between `0` and `1` representing the Y component of the color.
- Z: A number between `0` and `1` representing the Z component of the color.

<a id="example-17"></a>

> [Example 17](#example-17)
>
> ```json
> {
>   "Hot pink": {
>     "$type": "color",
>     "$value": {
>       "colorSpace": "xyz-d50",
>       "components": [0.5791, 0.2831, 0.728],
>       "alpha": 1,
>       "hex": "#ff00ff"
>     }
>   }
> }
> ```

For more information on the XYZ-D50 color space, see [Colorimetry, Fourth Edition. CIE 015:2018](http://www.cie.co.at/publications/colorimetry-4th-edition).

<a id="future-color-space-support"></a>

<a id="x4-3-future-color-space-support"></a>

### 4.3 Future color space support

Future versions of this spec may add support for additional color spaces, depending on adoption and support in design tools.
