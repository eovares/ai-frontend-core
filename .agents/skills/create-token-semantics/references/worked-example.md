# Worked example: decisions reached on this project

This file records the decisions made while defining the semantic layer of the project
`eovares/design-tokens`, on 2026-12-03. Use it to calibrate the skill: how many options to offer,
how the recommendations were framed, and what a finished block looks like.

These are not requirements for another project. A new project brings its own base layer,
brands and decisions. Do not copy values from here without a new Analyze phase.

## Base layer assumed

Nine hue families in 11 steps (50 to 950), plus white and black outside the scale. Space on a 4px
base with a 2px half step. Size, radius and border width as separate scales. Shadow geometry
without color. Motion durations in `ms`, six values, plus a zero for reduced motion. Breakpoints
640, 768, 1024, 1280 and 1536 px. Z-index with steps of 100. Opacity with 15 two-digit steps.
Fonts: Inter (sans) and Geist Mono (code).

## Cross-cutting proposals (S-1 to S-12)

| ID | Decision | Why |
| :--- | :--- | :--- |
| S-1 | Typography roles as per-property groups, not the DTCG `typography` composite | `letterSpacing` must be a dimension; the base stores it in `em` |
| S-2 | Motion as `duration` and `easing` groups; add `motion.duration.0`; reduced motion as a modifier | `transition` needs a `delay`; reduced motion needs a zero token |
| S-3 | Keep the composite `shadow`, with color routed through `elevation.color.*`; literal zero allowed for `offsetX` and `spread` | Each mode changes only the color |
| S-4 | `text.subtle` is `neutral.700`, not 600; `background.selected` is neutral | `neutral.600` fails 4.5:1 on the sunken surface |
| S-5 | Control heights 40, 48, 64; target minimum 24 and comfortable 48 | Touch target 48 for touch pointers (A11-a) |
| S-6 | Space and radius names by use | Names describe the role, not the value |
| S-7 | Border width in its own semantic file (default, emphasis, focus) | Focus thickness can change without touching other borders |
| S-8 | Only breakpoints stay public | Components read them directly; CSS variables do not work in `@media` |
| S-9 | Hover and pressed allowed on `text.link` as a named exception | A link is the only interactive text |
| S-10 | `warning.bold` hover is `amber.500`; no pressed | Contrast of text on the fill |
| S-11 | Mode and brand through a brand contract of fixed slots | Removes the family-plus-step alias problem; a hypothesis until a build spike proves it |
| S-12 | Unused base tokens are kept, never removed | Removing a token is a breaking change |

## Color roles (C-1 to C-4)

- Five categories grouped by property: `surface`, `background`, `text`, `icon`, `border`.
- Status names: `info`, `success`, `warning`, `danger`, `discovery`.
- `border.discovery` added (C-1), so every category has the same status set.
- Accent hue inside the name (`background.accent.<hue>.subtle`), a documented exception (C-2).
- `accent.gray` is an alias of `neutral`, not a sixth hue (C-3).
- Text on strong fills has no token; the pairing is enforced by tests (C-4).
- Contrast: 249 pairs checked with two independent implementations, 0 failures. Tight pairs were
  recorded, for example a neutral border on a sunken surface at 3.02:1 against a 3:1 target.

## Emphasis, accent and states (E-1, E-2)

- Two emphasis levels, `subtle` and `bold`, only on status backgrounds and accents.
- States `hover` and `pressed` only on bold and neutral backgrounds, one step darker; reversed in
  dark. No state layers with opacity.
- E-1: accent contrast is verified when the CI exists.
- E-2: an accent must not share a family with a status or brand fill (review rule, no token).

## Typography (T-1 to T-3)

- Roles `body`, `label`, `heading`, `code`, each aliasing the base per property.
- T-1: text of 12 and 14 px uses line height 1.5.
- T-2: the three largest headings use line height 1.2; the three smallest keep 1.4, because their
  titles often wrap.
- T-3: no emphasis role; bold inside a paragraph is decided by the content.
- Heading names by T-shirt size, seven steps from `xx-large` to `xx-small`. The HTML level is a
  component rule, not a token.

## Space (SP-1, SP-2)

- Section gaps 48, 64 and 96 px. 96 px only for landing and cover pages.
- Below the 768 breakpoint, each section gap steps down one level. This is a component rule that
  reuses existing tokens; no new token was created, and no fluid `clamp()` value was used because
  the DTCG `dimension` type accepts only `px` and `rem`.
- Control padding is separate from general inset, so a control can change alone.

## Size (TM-1)

- Control 40, 48, 64; icon 16, 20, 24, 32; target 24 and 48.
- Default icon is 24 px and pairs with the medium control.

## Radius, border width

- Radius: small, control, container, dialog, pill. Focus ring radius is computed in code, not
  tokenized (A11-d).
- Border width: default 1, emphasis 2, focus 2. No composite `border` and no stroke-style token
  (A10-i): DTCG requires color, width and style together, and Figma variables have no stroke-style
  type. Dashed lines are a component rule.

## Elevation

- Three levels: raised, overlay, modal. Each pairs a surface, a shadow, a layer and a border.
- Shadow color is its own token per level, so dark mode changes only the color.
- Alphas are starting values, tuned later on real screens (A10-l). Second sources for the
  geometry were Fluent 2 and UX4G (A10-k).

## Layer (option A)

- Aliases of the z-index scale: below, base, sticky, dropdown, scrim, modal, popover, toast,
  tooltip, skip-link.
- Anything inside a modal uses the popover layer.
- `layer.raised` left out of v1; added only when a component needs it (adding is not breaking).

## Motion

- Groups: feedback, hover, reveal (enter, exit), dialog (enter, exit), move, page, decorative,
  progress.
- Exits are faster than entries.
- Reduced motion collapses durations to the zero token inside the media query and a
  `data-motion="reduce"` attribute. Components must still complete open and close at 0 ms (event
  test).

## Opacity

- Reserved. No token until a component needs one. Assignment rule: each token is decided on the
  first component page that uses it, checked against real images.

## What stayed open after the block work

- Build tool spike, contrast CI implementation, reduced-motion emission, Figma round trip: all
  waited for the repository to exist.
- Visual pass for shadow alphas and transparent blacks: one task, later, on real screens.
- Brand naming review: kept, with notes to decide before a brand is activated.
