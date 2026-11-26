# Lit Anti-Patterns and Fixes

> Sources: https://lit.dev/docs/components/properties/, https://lit.dev/docs/components/lifecycle/, https://lit.dev/docs/components/events/, https://lit.dev/docs/components/styles/, https://lit.dev/docs/templates/expressions/, https://lit.dev/docs/templates/lists/, https://lit.dev/docs/templates/directives/, https://lit.dev/docs/components/decorators/, https://lit.dev/docs/tools/publishing/

Use this file when reviewing Lit code or debugging "it doesn't update", "styles don't apply", or "event never arrives" problems. Each entry: **symptom → cause → fix**.

## Contents

1. [Reactivity](#1-reactivity)
2. [Lifecycle and rendering](#2-lifecycle-and-rendering)
3. [Templates and directives](#3-templates-and-directives)
4. [Events](#4-events)
5. [Styling and shadow DOM](#5-styling-and-shadow-dom)
6. [Component API design](#6-component-api-design)
7. [Security](#7-security)
8. [Tooling and publishing](#8-tooling-and-publishing)

## 1. Reactivity

| # | Symptom | Cause | Fix |
| :- | :--- | :--- | :--- |
| R1 | Property set, nothing re-renders (TS) | Class field shadows the generated accessor: `useDefineForClassFields: true` (default when `target` ≥ ES2022) with experimental decorators | Set `"useDefineForClassFields": false`, or migrate to standard decorators with `accessor` |
| R2 | Same as R1 in plain JS / `static properties` | Class field initializer (`count = 0`) overwrites the accessor | Initialize in `constructor()` after `super()`, or use decorators |
| R3 | Array/object changes do not render | Mutation keeps the same reference; default `hasChanged` uses `!==` | Replace immutably: `this.items = [...this.items, item]`; or call `this.requestUpdate()` after mutating |
| R4 | Infinite update loop / "change-in-update" dev warning | Setting reactive properties in `updated()` unconditionally | Derive values in `willUpdate()`; in `updated()` guard with `changed.has(...)` |
| R5 | Attribute `foo-bar` ignored | Property `fooBar` maps to attribute `foobar` (lowercased), not `foo-bar` | `@property({attribute: 'foo-bar'}) fooBar` |
| R6 | `disabled="false"` still disabled | Boolean converter: presence = `true`, regardless of value | Remove the attribute to set false; use `?disabled=${bool}` in templates |
| R7 | Rich data serialized as `[object Object]` attribute | Object/array property left with default attribute handling | `@property({attribute: false})` and set via `.prop=${value}` |
| R8 | Internal state leaks into the public API / attributes | Using `@property` for private state | Use `@state()` (no attribute, `protected`/`private`) |
| R9 | Reflection loops or noisy attributes | `reflect: true` on frequently-changing or object properties | Reflect only small primitives needed for `:host([attr])` styling or a11y |
| R10 | Component overwrites its own public input | Treating public properties as internal state | Keep inputs owner-controlled; copy to `@state` if needed; fire an event when user input changes a public value |

## 2. Lifecycle and rendering

| # | Symptom | Cause | Fix |
| :- | :--- | :--- | :--- |
| L1 | Memory leaks / handlers firing after removal | Global listeners/observers/timers added in `connectedCallback` but never removed | Remove them in `disconnectedCallback`, or use a reactive controller (`hostConnected`/`hostDisconnected`) |
| L2 | Lost behavior after element is moved/re-attached | Setup done in `constructor` or `firstUpdated` but torn down in `disconnectedCallback` | Pair setup/teardown in `connectedCallback`/`disconnectedCallback` |
| L3 | `super` behavior broken | Overriding `connectedCallback`, `disconnectedCallback`, `update`, `firstUpdated` without calling `super` | Always call `super.connectedCallback()` etc. (`render()` and `updated()` need no super for LitElement but it is harmless) |
| L4 | Unexpected extra renders, flicker, bugs on SSR | Side effects in `render()` (fetching, dispatching events, setting properties, DOM queries) | Keep `render()` pure; move work to `willUpdate`, `updated`, controllers, or `@lit/task` |
| L5 | `null` when querying shadow DOM | Accessing `renderRoot` in `constructor`/`connectedCallback` before the first render | Use `firstUpdated()`, `await this.updateComplete`, or `@query` (lazy getter) |
| L6 | Expensive work on every render | Computing derived data inside `render()` | Compute in `willUpdate(changed)` only when inputs change |
| L7 | Tests read stale DOM | Asserting immediately after setting a property | `await el.updateComplete` before asserting |
| L8 | Attributes set in constructor throw or are lost | Setting attributes/children in `constructor` (spec forbids) | Set host attributes in `connectedCallback` or `willUpdate` |

## 3. Templates and directives

| # | Symptom | Cause | Fix |
| :- | :--- | :--- | :--- |
| T1 | Template fails or renders literal text | Expression in an invalid position (tag name, attribute name, inside `<template>`/`<textarea>` content, inside comments) | Use `static-html` (`literal`/`unsafeStatic`) for tag names; restructure otherwise |
| T2 | Input loses user edits / caret jumps | Binding `value="${v}"` attribute instead of property | Bind `.value=${v}`; use `live()` when the DOM value can diverge from state |
| T3 | Wrong item state after reorder (focus, input values, animations) | `map()` reuses DOM by index | `repeat(items, (i) => i.id, (i) => html\`...\`)` for reorderable, stateful lists |
| T4 | Unnecessary `repeat` overhead | `repeat` used for small static lists | Plain `map()` or `items.map(...)` is fine and faster |
| T5 | Attribute rendered as `"undefined"` | Optional attribute bound to `undefined` | `attr=${ifDefined(v)}` or `attr=${v ?? nothing}` |
| T6 | Handler loses `this` / creates a closure every render | `@click=${function(){...}}` or rebinding in render | Use class methods: `@click=${this._onClick}` (Lit binds `this` to the host automatically) |
| T7 | Templates recreated every render, focus lost | Building `html` strings with concatenation or new `TemplateStringsArray` (e.g. `html(strings)` dynamically) | Always use literal `html\`\`` tags; vary values, not template strings |
| T8 | Expensive subtree re-rendered constantly | Large static parts re-evaluated | `guard([deps], () => ...)`, `cache()` for toggled views, or split into child components |

## 4. Events

| # | Symptom | Cause | Fix |
| :- | :--- | :--- | :--- |
| E1 | Parent outside the shadow root never receives the event | Dispatched with defaults (`bubbles: false`, `composed: false`) from inside shadow DOM | `new CustomEvent('x-change', {detail, bubbles: true, composed: true})` |
| E2 | `event.target` is the host, not the inner element | Event retargeting across shadow boundary | Use `event.composedPath()[0]`, or put data in `detail` |
| E3 | Name collisions with native events | Custom events named `change`, `click`, `input` with different semantics | Prefix or namespace event names (`my-select-change`) |
| E4 | Scroll jank warnings | Passive-capable listeners declared as active | `@eventOptions({passive: true})` on the handler |
| E5 | Events typed as `Event` in consumers | No global event map augmentation | Augment `HTMLElementEventMap` with `CustomEvent<Detail>` |
| E6 | Event fired during render / initial update | Dispatching in `render()` or `willUpdate()` on first render | Dispatch only in response to user action, or in `updated()` with a guard |

## 5. Styling and shadow DOM

| # | Symptom | Cause | Fix |
| :- | :--- | :--- | :--- |
| S1 | Global CSS / framework classes don't apply inside component | Shadow DOM encapsulation | Expose CSS custom properties and `part` attributes; style hosts from outside |
| S2 | Styles recalculated per instance | `<style>` with `${}` expressions inside the template | Use `static styles = css\`\``; for per-instance values use `styleMap` or CSS custom properties |
| S3 | `css` tag throws on value | Interpolating non-`css` values into `css\`\`` | Interpolate only `css` results or numbers; use `unsafeCSS()` only for trusted, static strings |
| S4 | `display` wrong / element ignores `hidden` | Custom elements are `display: inline` by default and `:host { display: ... }` overrides `[hidden]` | Set `:host { display: block; }` and `:host([hidden]) { display: none; }` |
| S5 | Can't style deep descendants of slotted content | `::slotted()` matches only top-level slotted nodes | Style light-DOM children from the outer scope, or document the limitation |
| S6 | Opting out of shadow DOM breaks slots/styles | `createRenderRoot() { return this; }` | Only opt out deliberately; slots and `static styles` won't work in light DOM |
| S7 | Focus lands on host instead of inner control | Missing `delegatesFocus` | `static shadowRootOptions = {...LitElement.shadowRootOptions, delegatesFocus: true}` |

## 6. Component API design

| # | Smell | Fix |
| :- | :--- | :--- |
| A1 | Tag name without project prefix | Use a unique prefix (`acme-button`) to avoid registry collisions |
| A2 | Element defined twice (bundled twice, HMR) → `NotSupportedError` | Ensure one copy of the package; for non-decorator registration guard with `if (!customElements.get(tag))` |
| A3 | Missing `HTMLElementTagNameMap` augmentation | Add it so `document.createElement('my-el')` and `querySelector` are typed |
| A4 | Deep inheritance hierarchies for code reuse | Prefer reactive controllers, then mixins, over subclassing |
| A5 | Parent reaches into child internals (`child.shadowRoot.querySelector`) | Properties down, events up; public methods for imperative actions |
| A6 | Undocumented slots/parts/events/CSS properties | JSDoc tags `@slot`, `@csspart`, `@cssprop`, `@fires` and generate a Custom Elements Manifest |
| A7 | Accessibility handled by ARIA strings that cross shadow roots | Delegate to the `web-component-specialist` skill (ElementInternals, cross-root ARIA) |

## 7. Security

| # | Risk | Fix |
| :- | :--- | :--- |
| X1 | `unsafeHTML`, `unsafeSVG`, `unsafeStatic`, `unsafeCSS` with user input = XSS | Never pass untrusted data; sanitize with a vetted sanitizer or render via normal bindings |
| X2 | `href=${userUrl}` with `javascript:` URLs | Validate/allow-list URL schemes before binding |
| X3 | Building template strings from data | Lit's auto-escaping only covers bound values; keep template strings static |

## 8. Tooling and publishing

| # | Problem | Fix |
| :- | :--- | :--- |
| P1 | Bare specifier `'lit'` fails in browser | Use a dev server with node resolution (Vite, Web Dev Server `--node-resolve`) |
| P2 | Published package bundles Lit → duplicate Lit copies, larger apps | Publish unbundled ES modules + `.d.ts`; list `lit` in `dependencies` |
| P3 | Dev mode warnings shipped to production | Build with the `production` export condition (Lit picks prod build automatically in most bundlers) |
| P4 | Tests pass in jsdom but fail in browsers | Test in real browsers (Web Test Runner, Vitest browser mode, Playwright) |
| P5 | `emitDecoratorMetadata` enabled | Not needed by Lit; disable it |

## Pitfalls

- When reviewing, check R1/R3/L1/E1/X1 first: they cause most real-world Lit bugs.
- Do not "fix" a non-updating property with `requestUpdate()` everywhere; find the root cause (R1–R3).
- Do not mark everything `reflect: true` or `composed: true` by default; decide per API surface.
