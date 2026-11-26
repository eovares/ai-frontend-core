<!-- Design Tokens Color Module 2025.10, Final Community Group Report 28 October 2025. Source: https://www.w3.org/community/reports/design-tokens/CG-FINAL-color-20251028/#token-naming . Read-only. -->

<a id="token-naming"></a>

<a id="x7-token-naming"></a>

## 7. Token naming

*This section is non-normative.*

<a id="categorization"></a>

<a id="x7-1-categorization"></a>

### 7.1 Categorization

There are 3 main categories of design tokens that we will continue to reference in this specification.

<a id="base"></a>

<a id="x7-1-1-base"></a>

#### 7.1.1 Base

Base tokens are the lowest level tokens.

<a id="example-18"></a>

> [Example 18](#example-18)
>
> ```json
> {
>   "color": {
>     "green": {
>       "$type": "color",
>       "$value": {
>         "colorSpace": "srgb",
>         "components": [0.67, 0.79, 0.74]
>       }
>     },
>     "shadow": {
>       "$type": "color",
>       "$value": {
>         "colorSpace": "srgb",
>         "components": [0, 0, 0],
>         "alpha": 0.53
>       }
>     }
>   }
> }
> ```

<a id="alias"></a>

<a id="x7-1-2-alias"></a>

#### 7.1.2 Alias

A design token’s value *MAY* be a *reference* to another token. The same value *MAY* have multiple names or aliases.

<a id="example-19"></a>

> [Example 19](#example-19)
>
> ```json
> {
>   "color": {
>     "palette": {
>       "black": {
>         "$type": "color",
>         "$value": {
>           "colorSpace": "srgb",
>           "components": [0, 0, 0]
>         }
>       }
>     },
>     "text": {
>       "base": {
>         "$value": "{color.palette.black}"
>       }
>     }
>   }
> }
> ```

<a id="component"></a>

<a id="x7-1-3-component"></a>

#### 7.1.3 Component

Component-specific tokens provide design decisions at the component level and improve the separation of concerns in your token architecture.

<a id="example-20"></a>

> [Example 20](#example-20)
>
> ```json
> {
>   "color": {
>     "button": {
>       "primary": {
>         "$value": "{color.brand.primary}"
>       }
>     },
>     "banner": {
>       "background": {
>         "$value": "{color.palette.black}"
>       }
>     }
>   }
> }
> ```

<a id="naming-strategies"></a>

<a id="x7-2-naming-strategies"></a>

### 7.2 Naming strategies

There are many naming options when it comes to design tokens, especially color type tokens. We’ve identified two that seem to be most commonly implemented, **descriptive and numerical**.

<a id="base-tokens"></a>

<a id="x7-2-1-base-tokens"></a>

#### 7.2.1 Base Tokens

For **Base tokens**, here’s how they *MAY* be represented in each version:

<a id="descriptive"></a>

<a id="x7-2-1-1-descriptive"></a>

##### 7.2.1.1 Descriptive

Descriptive names can be more emotional and human-friendly because they often relate to tangible things that people interact with, like grass or watermelon.

| Pros | Cons |
| --- | --- |
| Easier for some people to identify with, could be used to distinguish brand colors from product colors | Harder to determine the scale of colors (for example: which ones are lighter vs. darker? How well do they pair together?) |
|  | Names may not be easily recognized by non-English speakers. For teams working across languages, this may not be a good choice |

<a id="example-21"></a>

> [Example 21](#example-21)
>
> ```json
> {
>   "color": {
>     "grass": {
>       "$type": "color",
>       "$value": {
>         "colorSpace": "srgb",
>         "components": [0.67, 0.79, 0.74]
>       }
>     },
>     "brand": {
>       "watermelon": {
>         "$type": "color",
>         "$value": {
>           "colorSpace": "srgb",
>           "components": [0.91, 0.28, 0.42]
>         }
>       }
>     }
>   }
> }
> ```

<a id="numerical"></a>

<a id="x7-2-1-2-numerical"></a>

##### 7.2.1.2 Numerical

<a id="ordered-scales"></a>

<a id="x7-2-1-2-1-ordered-scales"></a>

###### 7.2.1.2.1 Ordered scales

Numerical tokens often follow a scale to help delineate how the colors progress. For example, when using an ordered scale, `color.blue.500` may be the base color, where the lightest color value is `color.blue.100`, and the darkest value could be `color.blue.900`, and these values are ordered in increments of 100s in between. We recommend not using sequential numbers (ex: 1, 2, 3, 4) for scalability in case future colors need to be added in between two existing colors.

<a id="example-22"></a>

> [Example 22](#example-22)
>
> ```json
> {
>   "color": {
>     "green": {
>       "400": {
>         "$type": "color",
>         "$value": {
>           "colorSpace": "srgb",
>           "components": [0.42, 0.73, 0.63]
>         }
>       },
>       "500": {
>         "$type": "color",
>         "$value": {
>           "colorSpace": "srgb",
>           "components": [0.15, 0.56, 0.42]
>         }
>       },
>       "600": {
>         "$type": "color",
>         "$value": {
>           "colorSpace": "srgb",
>           "components": [0.07, 0.5, 0.36]
>         }
>       }
>     }
>   }
> }
> ```

Numerical token names can also allow for further specificity when needed. For example, when creating neutral palette tokens (like grays), the scale may increase by increments of 25 instead of 100 at the lightest values, and then increment by 100 thereafter.

<a id="example-23"></a>

> [Example 23](#example-23)
>
> ```jsonc
> {
>   "color": {
>     "gray": {
>       "25": {
>         "$type": "color",
>         "$value": {
>           "colorSpace": "srgb",
>           "components": [0.93, 0.93, 0.93],
>         },
>       },
>       "50": {
>         "$type": "color",
>         "$value": {
>           "colorSpace": "srgb",
>           "components": [0.87, 0.87, 0.87],
>         },
>       },
>       "75": {
>         "$type": "color",
>         "$value": {
>           "colorSpace": "srgb",
>           "components": [0.8, 0.8, 0.8],
>         },
>       },
>       "100": {
>         "$type": "color",
>         "$value": {
>           "colorSpace": "srgb",
>           "components": [0.73, 0.73, 0.73],
>         },
>       },
>       // etc...
>     },
>   },
> }
> ```

<a id="bounded-scales"></a>

<a id="x7-2-1-2-2-bounded-scales"></a>

###### 7.2.1.2.2 Bounded scales

Numerical tokens can also be named through **bounded scales**. These tokens utilize a distinguishing value based on the actual color used for the token, such as in HSL’s lightness value to vary shades of a tint.

<a id="example-24"></a>

> [Example 24](#example-24)
>
> ```json
> {
>   "color": {
>     "gray": {
>       "22": {
>         "$type": "color",
>         "$value": {
>           "colorSpace": "hsl",
>           "components": [0, 0, 22]
>         }
>       },
>       "49": {
>         "$type": "color",
>         "$value": {
>           "colorSpace": "hsl",
>           "components": [0, 0, 49]
>         }
>       },
>       "73": {
>         "$type": "color",
>         "$value": {
>           "colorSpace": "hsl",
>           "components": [0, 0, 73]
>         }
>       },
>       "99": {
>         "$type": "color",
>         "$value": {
>           "colorSpace": "hsl",
>           "components": [0, 0, 99]
>         }
>       }
>     }
>   }
> }
> ```

<a id="computer-generated-scales"></a>

<a id="x7-2-1-2-3-computer-generated-scales"></a>

###### 7.2.1.2.3 Computer generated scales

Token names *MAY* also be generated by tools, where the user specifies the base name, and the tool appends scale numbers based on changes to the underlying value.

<a id="example-25"></a>

> [Example 25](#example-25)
>
> ```jsonc
> // User specified name: color-green
> // Tool generated names for 6 steps of opacity
> {
>   "color": {
>     "green": {
>       "10": {
>         "$type": "color",
>         "$value": {
>           "colorSpace": "srgb",
>           "components": [0.13, 0.7, 0.67],
>           "alpha": 0.1,
>         },
>       },
>       "20": {
>         "$type": "color",
>         "$value": {
>           "colorSpace": "srgb",
>           "components": [0.13, 0.7, 0.67],
>           "alpha": 0.2,
>         },
>       },
>       // etc...
>     },
>   },
> }
> ```

| Pros | Cons |
| --- | --- |
| Easy mapping between different tokens for color contrast. For example, all 100-400 tokens pair with 500-900 tokens in order to create accessible color combinations. | Less memorable and less obvious difference between tokens |
| If using bounded scales, the token name can help indicate something about the underlying value |  |

<a id="alias-tokens"></a>

<a id="x7-2-2-alias-tokens"></a>

#### 7.2.2 Alias Tokens

For **Alias Tokens**, we recommend grouping tokens with similar intentions by prioritizing the category + property within the name. For example, all background color Alias tokens would likely start with `color.background.XXX`.

We recommend avoiding abbreviations. For example, use “background” instead of “bg”, to help with clarity.

Here’s how alias tokens may be represented:

<a id="example-26"></a>

> [Example 26](#example-26)
>
> ```json
> {
>   "color": {
>     "background": {
>       "error": {
>         "$value": "{color.red.600}"
>       },
>       "success": {
>         "$value": "{color.green.400}"
>       }
>     },
>     "text": {
>       "base": {
>         "$value": "{color.palette.black}"
>       },
>       "errorHover": {
>         "$value": "{color.red.700}"
>       }
>     }
>   }
> }
> ```

Color alias tokens could also be grouped by concept, like so:

<a id="example-27"></a>

> [Example 27](#example-27)
>
> ```jsonc
> // These can be used for background, border, or text colors
> {
>   "color": {
>     "background": {
>       "error": {
>         "$value": "{color.red.600}",
>       },
>       "success": {
>         "$value": "{color.green.400}",
>       },
>     },
>   },
> }
> ```

<a id="component-tokens"></a>

<a id="x7-2-3-component-tokens"></a>

#### 7.2.3 Component Tokens

Component-specific names should start with the component they support and be located close to the component code. They commonly refer to alias tokens and can be helpful when trying to use consistent styles across components while still maintaining separation of concerns.

<a id="example-28"></a>

> [Example 28](#example-28)
>
> ```json
> {
>   "color": {
>     "badge": {
>       "background": {
>         "error": {
>           "$value": "{color.background.error}"
>         },
>         "success": {
>           "$value": "{color.background.success}"
>         }
>       },
>       "text": {
>         "error": {
>           "$value": "{color.text.error}"
>         },
>         "success": {
>           "$value": "{color.text.success}"
>         }
>       }
>     }
>   }
> }
> ```
