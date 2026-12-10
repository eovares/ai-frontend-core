# Prompt: Scaffold New Accessible Lit Web Component

## Purpose
Design and implement a production-ready Lit 3 Web Component in TypeScript with Shadow DOM accessibility, design token styling, and unit/E2E test coverage.

## Inputs
- `component_tag`: Custom element tag name (must include a hyphen, e.g., `<prefix>-button`).
- `requirements`: Functional props, slots, events, and visual states.
- `tokens_prefix`: CSS custom property prefix (e.g., `--<prefix>-`).
- `interactive_pattern`: Applicable ARIA pattern (button, dialog, combobox, tabs, etc.).

## Checklist / Execution Steps
1. Read `.agents/instructions/web-components.md`, `.agents/instructions/tokens.md`, and `.agents/instructions/a11y.md`.
2. Load `.agents/skills/lit-web-components/SKILL.md` and `.agents/skills/web-component-specialist/SKILL.md` (plus `.agents/skills/aria-specialist/SKILL.md` or `.agents/skills/modal-specialist/SKILL.md` when applicable).
3. Author the TypeScript `LitElement` class with:
   - Strictly typed reactive properties (`@property`, `@state`) and `ElementInternals` for form-associated or semantic role defaults where needed.
   - CSS styling consuming semantic design tokens (`var(--<prefix>-...)`) with zero hardcoded colors or raw spacing literals.
   - Full keyboard navigation, focus visibility (`:focus-visible`), and Shadow DOM boundary compliance (`delegatesFocus`, named slots).
4. Add unit tests (Vitest / Web Test Runner) and Playwright + axe-core accessibility tests covering keyboard interaction and ARIA states.

## Expected Output
- Component TypeScript file and exported types.
- Tokenized stylesheet or static `styles` block.
- Passing unit and accessibility test suite with zero axe violations.
