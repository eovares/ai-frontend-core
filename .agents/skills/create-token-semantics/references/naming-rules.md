# Naming rules for semantic tokens (defaults)

These are defaults. The project's own naming grammar wins: read it in stage 1 and, if the project
wants the checker to enforce parts of it, put them in the profile (see [profile.md](profile.md)).

## Default grammar

`{property}.{role}[.{emphasis}][.{state}]`

Examples: `background.brand.hover`, `text.subtle`, `space.inset.default`.

- Property first, state last.
- Emphasis (`subtle`, `bold`) only on background status roles and accents.
- States (`hover`, `pressed`) only on interactive backgrounds, plus any named exception the project
  records (for example a link).

## Default rules

1. Follow the grammar above.
2. Sizes use T-shirt names (`x-small`, `small`, `medium`, `large`, `x-large`) where the
   subcategory is a size, such as headings, control sizes and icon sizes.
3. Every other role is named by use: `space`, `radius`, `border.width`, `size.target`, body and
   label roles.
4. T-shirt names are spelled in full and hyphenated, the same words CSS uses for `font-size`.
5. Names describe the role, not the appearance. No color or number that can change inside a name,
   except where the project records an exception.

## Exceptions need a recorded decision

Any name that breaks the grammar (for example an accent hue inside a name) needs a decision in the
project's register before the name is used.

## Forbidden in semantic names

- Starting with `$`, or containing `{`, `}` or `.` inside a segment.
- Uppercase letters, underscores or spaces.
- Heading level names (`h1` to `h6`) when headings are named by size; the HTML level is a component
  rule. Check the project's rule.
- Named values that can change, such as `blue` or `large` used for a value.

## Base layer names (for reference)

- Base keys are usually numeric (`color.neutral.700`, `space.16`) and avoid T-shirt names.
- Every base name is kebab-case inside each segment, with dots for hierarchy.
