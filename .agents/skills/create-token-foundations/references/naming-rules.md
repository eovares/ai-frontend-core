# Naming rules for the base layer (defaults)

These are defaults based on the DTCG format and common practice. The project's own naming rules
win: read them in stage 1 and, if the project wants the checker to enforce some of them, put them
in the profile (see [profile.md](profile.md)).

1. Lowercase, kebab-case inside each segment. Dots separate levels. Hyphens only for compound
   concepts (`line-height`, `ease-out`, `z-index`).
2. DTCG forbids `{`, `}` and `.` inside a name and `$` at the start of a name.
3. Tools may show groups with other separators (a design tool may use slashes). The source keeps
   dots.
4. Scales are keyed by the value in its unit or by an ordinal, not by a use (`space.16`,
   `z-index.500`). Many projects also avoid t-shirt names (`small`, `large`) in the base layer and
   keep them for the semantic layer; check the project's rule.
5. No names with a range (`50-900`), a use (`text`, `action`, `modal`) or a value that may change.
   Value keys such as `space.16` are allowed because the value is the identity.
6. No path may appear in two files. A test should fail if one does.
7. In base documentation, refer to tokens by their full name, not by a semantic alias.
8. Base names usually avoid `primary` and `brand`: those are roles, set in the semantic or theme
   layer.
