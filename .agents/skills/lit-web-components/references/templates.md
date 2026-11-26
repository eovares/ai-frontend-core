# Lit Templates

> Sources: https://lit.dev/docs/templates/overview/, https://lit.dev/docs/templates/expressions/, https://lit.dev/docs/templates/conditionals/, https://lit.dev/docs/templates/lists/, https://lit.dev/docs/api/templates/, https://lit.dev/docs/api/static-html/

## Contents

- [Template Tag & Rendering](#template-tag--rendering)
- [Expression Types](#expression-types)
- [Renderable Values & Sentinels](#renderable-values--sentinels)
- [Well-Formed HTML & Invalid Locations](#well-formed-html--invalid-locations)
- [Conditionals](#conditionals)
- [Lists](#lists)
- [Static Expressions (`lit/static-html.js`)](#static-expressions-litstatic-htmljs)
- [Pitfalls](#pitfalls)

---

## Template Tag & Rendering

Lit templates use JavaScript tagged template literals (`html` or `svg`). Because the browser splits static strings from dynamic expressions, Lit parses the static HTML once and updates only changed expressions on re-render.

- `html(strings, values): TemplateResult<1>` (`import {html} from 'lit'`): Lazy template description; no DOM work happens until rendered.
- `svg(strings, values): TemplateResult<2>` (`import {svg} from 'lit'`): For SVG fragments **inside** an `<svg>` element (`SVGTemplateResult`). Never wrap `<svg>` itself in `svg\`...\`` (use `html\`<svg>...</svg>\``), and never return `svg\`...\`` directly from `LitElement.render()` (shadow roots are HTML context).
- `render(value, container, options?): RootPart` (`import {render} from 'lit'`): Standalone rendering into an `HTMLElement | DocumentFragment`. First call appends; subsequent calls with the same template structure update in place.

```ts
import {html, render, svg} from 'lit';

const rect = svg`<rect width="10" height="10"></rect>`;
render(
  html`<svg viewBox="0 0 10 10">${rect}</svg>`,
  document.body
);
```

---

## Expression Types

Expressions are evaluated when `render()` runs and are interpreted by their position in the template:

| Type | Syntax | Notes |
| :--- | :--- | :--- |
| Child | `<div>${val}</div>` | Renders text, DOM nodes, `TemplateResult`, or iterables. |
| Attribute | `<div class=${cls}>` | Quotes optional for single expression; required for partial (`src="/img/${a}"`). |
| Boolean attribute | `<button ?disabled=${flag}>` | Adds empty-string attribute if truthy; removes attribute if falsy. |
| Property | `<input .value=${val}>` | Sets JS property directly (`el.value = val`); preserves mixed-case names. |
| Event listener | `<button @click=${fn}>` | Calls `addEventListener`. Accepts function or `{handleEvent(e)}`. |
| Element | `<input ${ref(r)}>` | Placed inside opening tag; **only** accepts directives (others ignored). |

### Event Listener Binding

In `LitElement`, event handlers passed as `@click=${this._onClick}` are automatically bound to the host component instance so `this` refers to the element.

```ts
import {LitElement, html} from 'lit';
import {customElement, state} from 'lit/decorators.js';

@customElement('my-counter')
export class MyCounter extends LitElement {
  @state() private count = 0;

  private _increment() {
    this.count++;
  }

  render() {
    return html`<button @click=${this._increment}>${this.count}</button>`;
  }
}

declare global {
  interface HTMLElementTagNameMap {
    'my-counter': MyCounter;
  }
}
```

> Standard-decorators variant: use `accessor` on decorated fields (e.g. `@state() private accessor count = 0;`) when `experimentalDecorators` is disabled.

---

## Renderable Values & Sentinels

| Value | Child Position | Attribute Position | Property Position |
| :--- | :--- | :--- | :--- |
| `string`, `number`, `bigint` | Rendered as text | Stringified | Assigned as-is |
| `boolean` | `'true'` / `'false'` | `'true'` / `'false'` | Assigned as-is |
| `''` (empty string) | Clears content (no node) | `""` | `""` |
| `null` / `undefined` | Clears content (no node) | `""` (empty string) | `null` / `undefined` |
| `nothing` (`import {nothing} from 'lit'`) | Clears content (no node) | **Removes attribute** | `undefined` |
| `noChange` (`import {noChange} from 'lit'`) | Keeps existing DOM | Keeps existing attr | Keeps existing prop |
| `Symbol` | **Throws** | **Throws** | Assigned as-is |
| `TemplateResult` | Nested template | Not valid | Assigned as-is |
| `Node` (DOM node) | Moves node into position | Not valid | Assigned as-is |
| `Iterable` / `Array` | Renders all items in order | Not valid | Assigned as-is |

- **Removing child content**: `null`, `undefined`, `''`, and `nothing` render no DOM nodes, allowing Shadow DOM `<slot>` fallback content to appear.
- **Removing attributes**: Prefer `nothing` (e.g., `this.path ?? nothing`) or `ifDefined(this.path)` (`lit/directives/if-defined.js`). If *any* expression in a multi-part attribute (e.g., `src="/img/${a ?? nothing}/${b ?? nothing}"`) evaluates to `nothing`, the entire attribute is removed. Use `this.label || nothing` to remove on empty string or `false`.
- **Custom sanitization**: `SanitizerFactory` (`import {SanitizerFactory} from 'lit'`), typed `(node: Node, name: string, type: 'property' | 'attribute') => ValueSanitizer`, can be configured via `RenderOptions` to enforce security policies (e.g. Trusted Types) before DOM writes.

---

## Well-Formed HTML & Invalid Locations

Templates are parsed by the browser's HTML parser before values are interpolated:

- A template must be well-formed HTML when every expression is replaced with an empty string.
- Multiple top-level elements and text nodes are allowed.
- Never leave tags unclosed across templates—the HTML parser auto-closes them, breaking subsequent nesting.

### Invalid Expression Locations

| Location | Behavior | Fix |
| :--- | :--- | :--- |
| Tag or attribute names (`<${tag}>`, `<div ${attr}=1>`) | Errors in dev mode | Use `lit/static-html.js` (`literal`) |
| Inside `<template>${x}</template>` | Errors in dev mode (`<template id=${x}>` is OK) | Use `templateContent` directive or attributes |
| Inside `<textarea>${x}</textarea>` | Warns in dev mode; user edits break markers | Bind `.value=${x}` |
| Inside `<div contenteditable>${x}</div>` | User edits break markers | Bind `.innerText=${x}` |
| Inside HTML comments (`<!-- ${x} -->`) | Not updated; renders Lit marker token | Safe for commenting out template blocks |
| Inside `<style>` with ShadyCSS polyfill | Not supported by polyfill | Use `static styles` or CSS custom properties |

---

## Conditionals

Use standard JavaScript control flow or Lit's conditional directives:

- **Ternary (`? :`)**: Inline two-branch rendering. Use `nothing` when one branch should render nothing.
- **`if` / `switch` statements or helper methods**: Compute `TemplateResult | typeof nothing` outside the returned `html` literal.
- **`when` / `choose` directives**: Functional inline conditionals (`lit/directives/when.js`, `lit/directives/choose.js`).
- **Caching heavy branches**: Wrap infrequently-toggled large templates in `cache(...)` (`lit/directives/cache.js`) to preserve DOM instead of discarding and recreating it on every toggle.

```ts
import {html, nothing} from 'lit';

const greeting = (name?: string) =>
  html`<p>${name ? html`Welcome, ${name}` : nothing}</p>`;
```

---

## Lists

Any `Array` or `Iterable` in a child expression renders all items in sequence.

- **Standard JS `.map()` / `for...of` / `map()` directive**: Updates existing DOM nodes in place by index. Smaller and faster when items have no uncontrolled DOM state.
- **Filtering and sorting**: Chain `.filter()` or copy-and-sort (`[...this.items].sort(...)`) before mapping. Never mutate reactive array properties in place inside `render()`.
- **`repeat(items, keyFn, template)`** (`lit/directives/repeat.js`): Maintains key-to-DOM identity across reorderings, insertions, and deletions. Keys returned by `keyFn(item, index)` must be unique.

### When to Use `map` vs `repeat`

- **Use `repeat(items, keyFn, template)`** when:
  - List items contain DOM state not controlled by template bindings (e.g. unchecked/checked `<input type="checkbox">` without `.checked`, user focus, CSS transitions).
  - Rebuilding/updating DOM nodes in place is more expensive than moving existing DOM nodes.
- **Use `map` or `Array.map()`** for all other lists.

```ts
import {html} from 'lit';
import {repeat} from 'lit/directives/repeat.js';

const userList = (users: Array<{id: string; name: string}>) => html`
  <ul>
    ${repeat(users, (u) => u.id, (u) => html`<li><input type="checkbox"> ${u.name}</li>`)}
  </ul>
`;
```

---

## Static Expressions (`lit/static-html.js`)

Static expressions interpolate values **before** HTML parsing, allowing dynamic tag names, attribute names, and other normally invalid locations.

- Import `html`, `svg`, `literal`, `unsafeStatic`, `withStatic` from `'lit/static-html.js'` (replaces `html`/`svg` from `'lit'`).
- `literal(strings, ...values): StaticValue`: Tags static template fragments; nested expressions inside `literal` may only be other `literal` or `unsafeStatic` values.
- `unsafeStatic(value: string): StaticValue`: Wraps a non-literal string. **Developer-controlled strings only**—never pass untrusted user input (XSS vulnerability).
- `withStatic(coreTag)`: Wraps an existing `html` or `svg` tag function to add static expression support.

```ts
import {LitElement} from 'lit';
import {customElement, property} from 'lit/decorators.js';
import {html, literal} from 'lit/static-html.js';

@customElement('my-button')
export class MyButton extends LitElement {
  tag = literal`button`;
  @property() label = 'Click';

  render() {
    return html`<${this.tag}>${this.label}</${this.tag}>`;
  }
}

@customElement('my-link-button')
export class MyLinkButton extends MyButton {
  tag = literal`a`;
}
```

**Performance & memory caveat**: Every unique combination of static values creates, parses, and caches a new template in memory and replaces the entire DOM subtree on change. Do not bind reactive properties that change frequently to static expressions.

---

## Pitfalls

- **Wrapping `<svg>` in `svg\`...\`` or returning `svg` from `LitElement.render()`**: `<svg>` is an HTML element; use `html\`<svg>${svg\`...\`}</svg>\``.
- **Expecting `undefined` or `null` to remove an HTML attribute**: Both render `""` in attribute expressions. Use `nothing` or `ifDefined()`.
- **Using child expressions inside `<textarea>` or `contenteditable`**: User edits corrupt Lit's marker nodes. Bind `.value=${val}` or `.innerText=${val}` instead.
- **Splitting an open tag across templates**: `html\`<div>text\`` is auto-closed by the HTML parser before interpolation. Keep start and end tags in the same template.
- **Reordering lists with `map()` when items have uncontrolled DOM state**: Unbound `<input>` values/checked states stay at their DOM index instead of following the data. Use `repeat()` with unique keys.
- **Passing untrusted input to `unsafeStatic()` or mutating `literal` values via `@property()`**: Causes XSS vulnerabilities, full DOM replacement, and unbounded template cache growth.
- **Interpolating a `Symbol` in a child or attribute expression**: Throws at runtime (`Symbol` cannot convert to string).
