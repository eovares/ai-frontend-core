# Naming rules for semantic tokens

Approved on 2026-12-03 (`claude/decisions.md`, section 1.2, semantic naming rules).

## Grammar

`{property}.{role}[.{emphasis}][.{state}]`

Examples: `background.brand.hover`, `text.subtle`, `space.inset.default`.

- Property first, state last.
- Emphasis (`subtle`, `bold`) only on background status roles and accents.
- States (`hover`, `pressed`) only on interactive backgrounds, and on the named link exception
  for `text.link`.

## Rules

1. Grammar as above.
2. Sizes use T-shirt names (`xx-small`, `x-small`, `small`, `medium`, `large`, `x-large`,
   `xx-large`) where the subcategory is a size: headings, `size.control` and `size.icon`.
3. Every other role keeps its name by use: `space`, `radius`, `border.width`, `size.target`, body
   and label roles.
4. T-shirt names are spelled in full and hyphenated, the same words CSS uses for `font-size`.
5. Exception: `enter` and `exit` in `motion.reveal` and `motion.dialog` are directions of movement,
   not states.

## Exceptions that need a recorded decision

- The accent hue inside a name (`background.accent.<hue>.subtle`). Recorded as C-2.
- `accent.gray` is an alias of `neutral`, not a sixth hue (C-3).

Any new exception needs a decision in the register before the name is used.

## Forbidden in semantic names

- Starting with `$`, or containing `{`, `}` or `.` inside a segment.
- Uppercase letters, underscores or spaces.
- Heading level names (`h1` to `h6`) and `display`. Heading roles are named by size; the HTML level
  is a component rule.
- `primary` and `brand` as a standalone role in the base layer. `brand` is allowed inside semantic
  names where it means the brand role (`background.brand`).
- Named values that can change, such as `blue` or `large` used for a value. Names describe the
  role, not the appearance.

## Base layer names (for reference)

- Base keys are numeric (`color.neutral.700`, `space.16`) and never use T-shirt names.
- Every base name is kebab-case inside each segment, with dots for hierarchy.
