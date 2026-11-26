<!-- Design Tokens Resolver Module 2025.10, Final Community Group Report 28 October 2025. Source: https://www.w3.org/community/reports/design-tokens/CG-FINAL-resolver-20251028/#terminology . Read-only. -->

<a id="terminology"></a>

<a id="x2-terminology"></a>

## 2. Terminology

<a id="orthogonality"></a>

<a id="x2-1-orthogonality"></a>

### 2.1 Orthogonality

*This section is non-normative.*

A trait describing two or more contexts that each operate on exclusive tokens, i.e. do not overlap. Modifiers *MAY* be orthogonal, but it are not required to be.

Making modifiers orthogonal as much as possible reduces cognitive load and reduces user error.

<a id="example-non-orthogonal-modifiers"></a>

> [Example 1](#example-non-orthogonal-modifiers): Non-orthogonal modifiers
>
> Given the following modifiers:
>
> 1. A **theme** modifier has the values **light** and **dark**. Among its values, it provides a value for the `color.button` token.
> 2. A **brand** modifier has the values **brandA** and **brandB**. Among its values, it provides a value for the `color.button` token.
>
> Since both modifiers provide a value for the `color.button` token, this means array order determines the final value, i.e. **non-orthogonal.**

<a id="permutation"></a>

<a id="x2-2-permutation"></a>

### 2.2 Permutation

A permutation is a single possible permutation of a resolver document. A permutation maps 1:1 to an [input](inputs.md#inputs), but the term “input” emphasizes the [modifier](syntax.md#modifiers) contexts used, where “permutation” emphasizes the final set of tokens.
