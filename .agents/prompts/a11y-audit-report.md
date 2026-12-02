# Prompt: WCAG 2.2 AA Runtime Accessibility Audit Report

## Purpose
Execute and document an evidence-backed WCAG 2.2 AA accessibility audit covering static semantics, keyboard operability, screen-reader landmarks/ARIA, and automated Playwright/axe scans.

## Inputs
- `target_url_or_component`: Local URL, Storybook story, or component file(s) under test.
- `critical_flows`: User journeys to test (e.g., modal open/close, form submission, data table sorting).
- `rtl_check`: Whether RTL/i18n verification is required (`true` or `false`).

## Checklist / Execution Steps
1. Read `.agents/instructions/a11y.md` and `.agents/agents/accessibility.md`.
2. Inspect static markup and ARIA contracts using `.agents/skills/aria-specialist/SKILL.md`, `.agents/skills/keyboard-navigator/SKILL.md`, and component-specific skills (`modal-specialist`, `forms-specialist`, `tables-data-specialist`, `i18n-accessibility`).
3. Run runtime checks (Playwright + `@axe-core/playwright` per `.agents/skills/kb-playwright-testing/SKILL.md` and `.agents/agents/accessibility-runtime-tester.md`):
   - Tab/Shift+Tab traversal, Escape dismissal, and focus return.
   - Visible focus indicators and contrast checks.
   - Error announcement (`aria-live`, `aria-describedby`) on invalid forms.

## Expected Output
- Executive summary (Pass / Conditional / Fail) with WCAG 2.2 success criteria mapping.
- Reproducible defect list (severity, selector/file, expected vs. actual behavior, fix snippet).
