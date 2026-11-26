<!-- Design Tokens Color Module 2025.10, Final Community Group Report 28 October 2025. Source: https://www.w3.org/community/reports/design-tokens/CG-FINAL-color-20251028/#interpolation . Read-only. -->

<a id="interpolation"></a>

<a id="x6-interpolation"></a>

## 6. Interpolation

*This section is non-normative.*

In many cases, colors may be *interpolated*, or blended, to create new colors. For example, when creating a gradient, colors are often interpolated between two or more key colors.

Interpolation can be done in different <a id="ref-for-dfn-color-space-6"></a>[color spaces](color-terminology.md#dfn-color-space), and the choice of color space can affect the appearance of the resulting colors. Translation tools *MAY* use different interpolation methods depending on the color space and the desired effect. Authors should be aware of the implications of interpolation in different color spaces and validate interpolated colors to ensure they meet design requirements.
