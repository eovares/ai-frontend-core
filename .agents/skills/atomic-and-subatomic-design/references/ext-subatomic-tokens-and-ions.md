# Extensions: Subatomic Tokens and Ions

Sources:
- Brad Frost, ["Extending Atomic Design"](https://bradfrost.com/blog/post/extending-atomic-design/) (July 2019)
- Chris Cid, ["Introducing 'Ions', an extension to the Atomic Design"](https://www.cjcid.com/essays/ions-introduction/) (June 2019)
- Brad Frost & Ian Frost, [*Subatomic: The Complete Guide to Design Tokens*](https://designtokenscourse.com/) (course curriculum overview)

Synthesized, not quoted.

## Core Idea
Atomic design explains UI component hierarchy, not every concern in a design system. Two complementary extensions fill structural gaps: **design tokens** sit beneath atoms as the **subatomic layer** of shared design decisions, and **Ions** sit on top of the hierarchy as a shared **property layer** so component variations stay manageable.

Frost's 2019 extended diagram also replaces the 2016 book's unidirectional arrows (`→`) with **bidirectional arrows (`↔`)**:

`design tokens ↔ atoms ↔ molecules ↔ organisms ↔ templates ↔ pages`

## Source Notes (What Each Source Covers)
- **Frost, "Extending Atomic Design" (2019)**: reiterates that atomic design is a mental model for hierarchical UI systems, not rigid dogma. Positions design tokens as subatomic particles—platform-agnostic named values (color, typography, spacing) that only become functional when applied to an atom. Explains the **2016 → 2019 shift**: in 2016 (Ch. 3), Pattern Lab initially placed colors, fonts, and animations under `Atoms > Global`; the 2019 post moves them beneath atoms into the subatomic design-tokens layer. Cautions against turning atomic design into a "silver bullet" and recommends keeping other concerns (motion, user flows, personas, localization, testing) *adjacent* to the component hierarchy. The body does not define quarks; the word appears only in a section heading.
- **Cid, "Introducing 'Ions'" (2019)**: proposes Ions as a third dimension—a shared repository of properties assigned to components across atoms, molecules, and organisms. Motivation: a single button can explode into **190+ variations** across styles, content, states, statuses, languages, and color schemes. Frost later cited Cid's Ions as a useful way to organize the states and properties components can occupy.
- **Frost & Frost, *Subatomic: The Complete Guide to Design Tokens***: an 8-chapter curriculum framing tokens as the answer to *"how do we share a system without making everything look the same?"* (multi-brand, white-label, dark/light modes, sub-brands, localization). Teaches an enterprise **three-tier token architecture** (Tier 1, Tier 2, Tier 3), naming conventions, Figma Variables + code pipelines, pilot adoption, and governance workflows.

## Design Tokens (Subatomic Layer)

### Concept
- A token is a named, platform-agnostic design decision (e.g. a brand color, spacing step, font size, elevation, or duration).
- Tokens are not functional UI elements on their own; they come to life when applied to an atom (a button background, a heading size).
- Tokens give design tools and codebases one shared source of truth.

### Three-Tier Architecture (Subatomic Course Model)
- **Tier 1 — Raw / Global / Primitive tokens**: abstract palette and scale values without UI context (e.g. `blue-500`, `space-4`).
- **Tier 2 — Semantic / Theme tokens**: map Tier 1 values to UI roles and meaning (e.g. primary surface background, error text), enabling dark mode, sub-brands, and white-labeling.
- **Tier 3 — Component-specific tokens**: optional scoped tokens mapped to Tier 2 for localized overrides and special component cases.
- **Dependency rule**: higher tiers reference lower tiers (`Tier 3 → Tier 2 → Tier 1`), never the reverse.
- *Workspace note*: for formal W3C Design Tokens (DTCG) file format rules, types, curly-brace aliases, and resolvers, use the `design-tokens` and `design-tokens-workflow` skills.

### Naming & Governance
- Maintain naming parity between design tools (such as Figma Variables) and code.
- Organize by category (color, typography, spacing, border, shadow, animation, breakpoints, z-index) and keep names predictable across platforms and themes.
- Release deliberately with semantic versioning, clear ownership/stewardship, and pilot adoption before broad rollout.

## Ions (Property Layer)

### Concept
- A shared, categorized repository of properties sitting *on top of* atoms, molecules, and organisms so the structural hierarchy stays clean.
- **Traceability rule**: every Ion must be assigned to at least one component (for example via a JSON mapping) so component-to-property relationships remain auditable.

### Levels
- **Atom-level Ions**: most Ions attach here (e.g. `disabled`, `focus`, `primary` style).
- **Molecule-level Ions**: properties scoped to a small group (e.g. multiline labels in an accordion).
- **Organism-level Ions**: properties scoped to a complex section (e.g. *one-hand usage* on mobile for forms or navigation).

### Eight Proposed Categories (Starting Reference, Not Canon)
1. **Modes**: display types and input methods (pointer vs. touch, print, monochrome/e-paper, contrast screens, fullscreen).
2. **Viewports**: screen width bands, responsive breakpoints, and orientation.
3. **Styles**: visual treatment variants (`primary`, `secondary`, `alternative`).
4. **Variations**: language and content adaptations (long words, RTL, CJK).
5. **Types**: semantic/information roles (`normal`, `emphasized`, `informative`, `warning`, `alert`, `error`, `success`).
6. **States**: **structural, functional, or data conditions** of an element (`default`, `disabled`, `enabled`, `checked`, `indeterminate`, `required`, `valid`, `invalid`, `read-only`, `read-write`, `empty`, `placeholder`, `in-range`, `out-of-range`). Map to CSS selectors or ARIA attributes where possible.
7. **Statuses**: **transient user-interaction or behavioral statuses** (`initial`, `hover`, `focus`, `focus-within`, `active`, `visited`, `:link`/unvisited, `::selection`, tap highlight). Map to CSS pseudo-classes/pseudo-elements where possible.
8. **Situations**: user needs and environmental contexts (`prefers-color-scheme`, `prefers-reduced-motion`, keyboard navigation, single-hand use).

### Practices
- Store Ions in a shared repository and bind them to components via explicit mappings (such as JSON).
- **No cross-category term reuse**: never use the same term in two categories (e.g. keep `default` strictly in States and use `regular`, `standard`, `main`, `initial`, or `neutral` elsewhere).
- Ions can carry non-visual metadata too: linking personas, user-story rules, design-language principles, and unit-test expectations to components.

## Design Tokens vs. Ions

| Dimension | Design Tokens (Subatomic) | Ions (Property Layer) |
| :--- | :--- | :--- |
| **Position** | Beneath atoms (raw & aliased values) | On top of atoms, molecules, and organisms |
| **What it models** | Visual/design *decisions* (color, type, space, radius, motion) | Cross-cutting *properties, states, statuses, modes, and contexts* |
| **Examples** | `color.action.primary`, `space.4`, `font.size.heading` | `disabled`, `:hover`, `primary` style, `RTL`, `prefers-reduced-motion`, `one-hand usage` |
| **Primary goal** | Share design decisions across themes, brands, and platforms | Prevent combinatorial component explosion and document variants systematically |

## Anti-patterns
- Hand-building every combination of style × state × status × locale as separate components.
- Embedding every property inside the atomic folder/component tree until structural hierarchy disappears.
- Leaving Ions unassigned (untraceable) to any component.
- Reusing a single term across multiple Ion categories.
- Treating Cid's 8 categories as rigid canon rather than an adaptable starting point.
- Forcing tokens, Ions, motion, personas, and flows into one overloaded taxonomy instead of keeping adjacent concerns adjacent.

## Key Takeaways
1. Tokens are the subatomic design decisions beneath atoms; apply them to atoms to make them functional.
2. Keep higher token tiers pointing only to lower tiers (`Tier 3 → Tier 2 → Tier 1`).
3. Use Ions to model shared properties, states, and statuses instead of multiplying component variants.
4. Distinguish **States** (structural/data conditions) from **Statuses** (transient user-interaction states) and never reuse terms across Ion categories.
5. Keep adjacent concerns adjacent; do not overload the atomic hierarchy.
