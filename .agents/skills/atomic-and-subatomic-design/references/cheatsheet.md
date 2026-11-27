# Cheatsheet

## Level Test
| If the thing... | It is probably a... |
| :--- | :--- |
| Cannot be split without losing function | Atom |
| Is a simple group of atoms doing one single-responsibility job | Molecule |
| Is a distinct region of a page, made of molecules, atoms, or organisms | Organism |
| Is a layout with slots and structure rules, no final content | Template |
| Is a template with real representative content and variations | Page |
| Is a named, platform-agnostic design decision (raw value, semantic role, or component override) | Token (subatomic) |
| Is a property shared across components (state, status, style, viewport, mode, situation) | Ion |

## Decision Rules
- **Same UI structure repeated in 2+ places?** Extract a molecule or organism and nest it (DRY, Ch. 3).
- **Shared visual value (color, space, type, shadow) changing across components?** Move it to a subatomic **token**.
- **Shared behavior, condition, or context (hover, disabled, RTL, viewport, reduced-motion)?** Model it as an **Ion** on top of the component instead of creating a new component variant.
- **Variant count exploding per component?** Separate structural atoms/molecules from property variations using Ions.
- **Real content breaks the layout?** Fix the lowest responsible level (atom, molecule, organism, or template), then re-check the page and template.
- **Stakeholders confused by chemistry names?** Rename the stages for your organization while preserving hierarchy.

## Tells & Smells
- Organism with one-off markup or styles repeated across pages → extract reusable molecules.
- Template with real copy hard-coded → move representative content to pages and keep only structure constraints in templates.
- Same term used in multiple Ion categories (e.g. `default` in both Styles and States) → rename so each category has unique terms.
- Lower-tier token referencing a higher-tier token (e.g. primitive → semantic, or semantic → component) → invert the dependency so higher tiers only reference lower tiers (`Tier 3 → Tier 2 → Tier 1`).
- Component named after its location or sample content (e.g. `homepage-product-card`) → rename after its structure (`card`, Ch. 5).
- Atom with a page-specific override or hack → split or move context rules up to organism/template/Ion.

## Checks Before Shipping a Component
1. Works as an irreducible atom in isolation, or has a single responsibility if it is a molecule?
2. Tested inside at least one real template with short, long, and empty content variations?
3. Every structural state and interaction status is modeled via Ions or documented variants?
4. Subatomic tokens used for raw visual values (no hardcoded colors/spacing/type)?
5. Name is context- and content-agnostic, and its pattern lineage (dependencies and usages) is clear?
