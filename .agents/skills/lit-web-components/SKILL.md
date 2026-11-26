---
name: lit-web-components
description: >-
  Builds, reviews, and refactors web components with Lit 3 in TypeScript
  (LitElement, reactive properties, lit-html templates, directives, reactive
  controllers, context, task, signals) on top of standard custom elements,
  shadow DOM, and slots. Use when creating or editing Lit components, choosing
  between properties and state, styling shadow DOM, dispatching events,
  composing with mixins or controllers, fetching async data, or setting up Lit
  testing, bundling, and publishing. Do not use for accessibility audits of
  shadow DOM (use web-component-specialist), vanilla non-Lit Web Components or
  general browser API guidance (use modern-web-guidance), or React/Vue/Angular
  code.
compatibility: TypeScript 4.9+ / Lit 3.x
metadata:
  author: Edward Ovares
  version: "1.0"
---

# Lit Web Components (`lit-web-components`)

Guidance, patterns, templates, and review checklists for building, refactoring, and tooling **Lit 3** web components in **TypeScript** on top of standard Web Components APIs.

## 1. Boundaries & Delegation

- **Use this skill for:** Lit 3 components (`LitElement`, `ReactiveElement`), `lit-html` templates and directives, reactive properties/state, lifecycle, Shadow DOM & styling, events, mixins, reactive controllers, `@lit/context`, `@lit/task`, `@lit-labs/signals`, and Lit dev/test/build/publish tooling.
- **Delegate elsewhere:**
  - **Shadow DOM & ARIA accessibility audits** (`ElementInternals`, cross-shadow ARIA, `delegatesFocus` a11y, focus management) → `web-component-specialist`.
  - **General HTML/CSS/DOM web platform APIs** outside Lit → `modern-web-guidance`.
  - **Design token architecture & W3C DTCG specs** → `design-tokens` / `design-tokens-workflow`.

## 2. Workflow

1. **Classify the task:** *Create* (new component/controller/directive/test), *Review* (PR or bug hunt), *Refactor/Migrate*, or *Tooling/Setup*.
2. **Check project memory:** Read `.agents/instructions/web-components.md` and `.agents/instructions/web-components-memory.md` if they exist.
3. **Load only the needed reference(s)** from the routing table in [Section 4](#4-reference-routing-table). Never load all references at once.
4. **Start from a template** in `assets/` when creating new code:
   - [component.template.ts](assets/component.template.ts)
   - [controller.template.ts](assets/controller.template.ts)
   - [directive.template.ts](assets/directive.template.ts)
   - [component.test.template.ts](assets/component.test.template.ts)
5. **Verify** against the [Review Checklist](#5-review-checklist) and project tooling (`tsc`, `lit-analyzer` / ESLint, browser tests).

## 3. Golden Rules (Non-Negotiable)

1. **Tag names & registration:** Always include a hyphen and project prefix (e.g. `my-button`). Register with `@customElement('my-button')` or guard with `if (!customElements.get('my-button'))`. Augment `HTMLElementTagNameMap` (and `HTMLElementEventMap` for custom events).
2. **TypeScript decorators:** With experimental decorators, set `"experimentalDecorators": true` and `"useDefineForClassFields": false` in `tsconfig.json` (or use standard decorators with the `accessor` keyword). Never enable `emitDecoratorMetadata`.
3. **Public API vs. internal state:** Use `@property()` for owner-controlled inputs (`attribute: false` for objects/arrays; `reflect: true` only for small primitives needed for `:host([attr])` styling or a11y). Use `@state()` (`private`/`protected`) for internal reactive state.
4. **Immutability:** Never mutate arrays or objects in place and expect a render. Replace references (`this.items = [...this.items, next]`) or explicitly call `this.requestUpdate()`.
5. **Pure `render()`:** Keep `render()` free of side effects (no fetching, event dispatching, property writes, or DOM queries). Compute derived state in `willUpdate(changed)` and run DOM side effects in `firstUpdated()` / `updated()`.
6. **Lifecycle symmetry:** Always call `super` in `connectedCallback`, `disconnectedCallback`, `update`, and `firstUpdated`. Clean up every global listener, observer, or timer in `disconnectedCallback` (or encapsulate in a `ReactiveController`).
7. **Events across shadow boundaries:** Dispatch `new CustomEvent('my-el-change', {detail, bubbles: true, composed: true})` when events must cross shadow roots. Namespace custom event names to avoid native collisions.
8. **Scoped styles:** Define styles in `static styles = css\`...\``; set `:host { display: block; }` and `:host([hidden]) { display: none; }`. Expose theming via CSS custom properties and `part` attributes. Never pass untrusted input to `unsafeCSS()`.
9. **Templates & lists:** Bind properties with `.prop=${val}`, booleans with `?attr=${bool}`, events with `@event=${this._handler}`. Use `ifDefined()` or `nothing` for optional attributes. Use `repeat(items, keyFn, tplFn)` when items reorder or hold DOM state; use `map()` for simple lists.
10. **Security:** Never pass untrusted user input to `unsafeHTML`, `unsafeSVG`, `unsafeStatic`, or `unsafeCSS`, and never build `html` templates via string concatenation.

## 4. Reference Routing Table

Read only the file(s) matching the task:

| Task / Question | Reference to Read |
| :--- | :--- |
| Native Custom Elements, Shadow DOM, `<template>`, `<slot>` foundations | [web-platform.md](references/web-platform.md) |
| Defining elements, `@property`/`@state`, converters, styles, shadow DOM, slots, events | [components.md](references/components.md) |
| Update cycle order (`willUpdate`, `update`, `firstUpdated`, `updated`, `updateComplete`) | [lifecycle.md](references/lifecycle.md) |
| Quick lookup of `LitElement` / `ReactiveElement` / misc API signatures | [api-cheatsheet.md](references/api-cheatsheet.md) |
| `@customElement`, `@query*`, `@eventOptions`, TS `tsconfig` & `accessor` migration | [decorators-and-typescript.md](references/decorators-and-typescript.md) |
| `html`/`svg` bindings, conditionals, `map` vs `repeat`, `static-html` | [templates.md](references/templates.md) |
| Built-in directives (`classMap`, `styleMap`, `live`, `ref`, `guard`, etc.) & custom directives | [directives.md](references/directives.md) |
| Parent/child composition, TypeScript mixins, `ReactiveController` | [composition.md](references/composition.md) |
| `@lit/context`, `@lit/task`, `@lit-labs/signals` (Labs) | [data.md](references/data.md) |
| Dev server, `lit-analyzer`, ESLint, Web Test Runner, npm publishing, bundling, SSR note | [tooling.md](references/tooling.md) |
| Debugging "not updating" / "event missing" / PR review smells | [anti-patterns.md](references/anti-patterns.md) |
| Canonical source URLs and refresh procedure | [sources.md](references/sources.md) |

## 5. Review Checklist

- [ ] Tag name has a hyphen and prefix; `HTMLElementTagNameMap` is declared.
- [ ] `tsconfig` decorator settings match the decorator syntax used (`useDefineForClassFields: false` for experimental, or `accessor` for standard).
- [ ] Public inputs use `@property()`; internal state uses `@state()`; objects/arrays use `attribute: false` and immutable updates.
- [ ] `render()` is pure; derived values live in `willUpdate()`.
- [ ] `connectedCallback` subscriptions/observers are torn down in `disconnectedCallback` (or in a `ReactiveController`).
- [ ] Outbound `CustomEvent`s use `bubbles: true, composed: true` and are typed in `HTMLElementEventMap`.
- [ ] `:host([hidden]) { display: none; }` is present when `:host` sets `display`.
- [ ] No `unsafeHTML` / `unsafeSVG` / `unsafeCSS` / `unsafeStatic` on untrusted data.
- [ ] Reorderable/stateful lists use `repeat()` with a stable key function.
- [ ] Accessibility of custom controls/ARIA/focus is verified (delegate to `web-component-specialist` if non-trivial).

## 6. Verification

1. Type-check and lint templates: run `tsc --noEmit` and `lit-analyzer` (or `eslint` with `eslint-plugin-lit` / `eslint-plugin-wc`) if configured in the target project.
2. Run browser tests (e.g. Web Test Runner with `@open-wc/testing` or Playwright) and await `el.updateComplete` after property mutations before asserting DOM state.
3. For skill maintenance in this workspace, validate with:
   ```bash
   python3 .agents/skills/audit-skill/scripts/audit_skills.py lit-web-components
   python3 .agents/scripts/agents-manager.py verify
   ```
