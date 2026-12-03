# Naming rules for the base layer

These rules come from `claude/design-tokens-foundations.md`. Check every key against them.

1. Lowercase, kebab-case inside each segment. Dots separate levels. Hyphens only for compound concepts (`line-height`, `ease-out`, `z-index`).
2. In the repo, groups are separated by dots. Figma shows them with slashes (`shadow.offset.y.2` becomes `shadow/offset/y/2`).
3. DTCG forbids `{`, `}`, and `.` inside a name and `$` at the start. Build generates kebab-case for CSS and camelCase for code.
4. No t-shirt names in the base layer: no `xsmall`, `small`, `medium`, `large`, `xl`, or similar. Scales use the value in its unit as the key (`space.16` is 16px). Exceptions: CSS easing names (`ease-in`) and the `minus-` prefix for negatives.
5. Opacity uses two digits (`opacity.05`). Z-index uses the layer order (`z-index.500`). Negatives use `minus-` (`minus-100`). Transparent black uses two digits (`color.black.alpha-50`).
6. No names with a range (`50-900`), a use (`text`, `action`, `modal`), or a value that may change. Value keys such as `space.16` are allowed because the value is the identity.
7. No path may appear in two files. A test should fail if one does.
8. In base documentation, refer to tokens by their full name (`z-index.500`), not by a semantic alias.

Base-layer names never use `primary` or `brand`. Brand is an alias to a family, set in `themes/`.
