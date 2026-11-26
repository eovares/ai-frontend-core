---
description: 'Workspace conventions and consolidated standards for Lit 3 and Web Components.'
applyTo: '**/*.ts, **/*.html'
---

# Web Components Standards

Workspace conventions for custom elements and Lit 3 components. General Lit guidance lives in `.agents/skills/lit-web-components/SKILL.md`; shadow DOM accessibility audits live in `.agents/skills/web-component-specialist/SKILL.md`.

## Conventions

- **Stack:** Lit 3 + TypeScript (`experimentalDecorators: true`, `useDefineForClassFields: false`, or standard decorators with `accessor`).
- **Tag prefix:** Define a consistent project prefix (e.g. `my-`) for all custom elements and declare `HTMLElementTagNameMap`.
- **Memory:** Append new project-specific lessons to `.agents/instructions/web-components-memory.md` and consolidate with `memory-merger` when it exceeds ~10 entries.
