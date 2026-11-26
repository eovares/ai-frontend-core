# Decorators and TypeScript

> Sources: https://lit.dev/docs/components/decorators/, https://lit.dev/docs/api/decorators/, https://lit.dev/docs/tools/requirements/

## Contents

- [Built-in Decorators](#built-in-decorators)
- [Decorator APIs and Signatures](#decorator-apis-and-signatures)
- [TypeScript Configuration](#typescript-configuration)
- [Standard Decorators and Migration](#standard-decorators-and-migration)
- [Babel Configuration](#babel-configuration)
- [Using Lit Without Decorators](#using-lit-without-decorators)
- [Toolchain and Browser Requirements](#toolchain-and-browser-requirements)
- [Pitfalls](#pitfalls)

## Built-in Decorators

Import all decorators from the barrel module or import individually for smaller bundles:

```ts
import {customElement, property, state, query} from 'lit/decorators.js';
// Individual imports (smaller bundle):
import {customElement} from 'lit/decorators/custom-element.js';
import {eventOptions} from 'lit/decorators/event-options.js';
```

| Decorator | Target | Purpose | Individual Import |
| :--- | :--- | :--- | :--- |
| `@customElement` | Class | Registers the custom element tag | `lit/decorators/custom-element.js` |
| `@property` | Field / Accessor | Public reactive property (attribute-backed) | `lit/decorators/property.js` |
| `@state` | Field / Accessor | Private/protected reactive state (no attribute) | `lit/decorators/state.js` |
| `@query` | Field / Accessor | Getter running `querySelector` on `renderRoot` | `lit/decorators/query.js` |
| `@queryAll` | Field / Accessor | Getter running `querySelectorAll` on `renderRoot` | `lit/decorators/query-all.js` |
| `@queryAsync` | Field / Accessor | Getter returning `Promise` from `querySelector` after `updateComplete` | `lit/decorators/query-async.js` |
| `@queryAssignedElements` | Field / Accessor | Getter returning `HTMLSlotElement.assignedElements()` | `lit/decorators/query-assigned-elements.js` |
| `@queryAssignedNodes` | Field / Accessor | Getter returning `HTMLSlotElement.assignedNodes()` | `lit/decorators/query-assigned-nodes.js` |
| `@eventOptions` | Method | Attaches `AddEventListenerOptions` to template event handlers | `lit/decorators/event-options.js` |

## Decorator APIs and Signatures

### `@customElement(tagName)`

- **Signature**: `customElement(tagName: string): (classOrDescriptor: ClassDescriptor | CustomElementClass) => any`
- Defines the decorated `LitElement` subclass in `CustomElementRegistry` under `tagName`.
- Augment `HTMLElementTagNameMap` so `document.createElement` and `querySelector` infer the element type:

```ts
import {LitElement, html} from 'lit';
import {customElement} from 'lit/decorators.js';

@customElement('my-element')
export class MyElement extends LitElement {
  render() {
    return html`<p>Hello</p>`;
  }
}

declare global {
  interface HTMLElementTagNameMap {
    'my-element': MyElement;
  }
}
```

### `@property(options?)`

- **Signature**: `property(options?: PropertyDeclaration<unknown, unknown>): (protoOrDescriptor: Object | ClassElement, name?: PropertyKey) => any`
- Creates a public reactive property that triggers an update/render when set and optionally syncs with an HTML attribute.
- Use only for public API fields settable by consumers via property or attribute. If element code mutates a public property (e.g., a checkbox updating `checked` on click), do so only on user interaction and dispatch an event. Avoid mutating non-primitive (object/array) public properties in place.

```ts
import {LitElement} from 'lit';
import {customElement, property} from 'lit/decorators.js';

@customElement('my-toggle')
export class MyToggle extends LitElement {
  @property({type: Boolean})
  checked = false;
}
```

### `@state(options?)`

- **Signature**: `state(options?: InternalPropertyDeclaration<unknown>): (protoOrDescriptor: Object | ClassElement, name?: PropertyKey) => any`
- `InternalPropertyDeclaration`: `{ hasChanged?(value: Type, oldValue: Type): boolean }` — returns `true` if setting the property should schedule an update.
- Declares internal reactive state (typically `private` or `protected`) that triggers updates without attribute reflection.
- Must not be bound from HTML or external templates; optimization tools (such as Closure Compiler) may rename `@state` properties.

```ts
import {LitElement} from 'lit';
import {customElement, state} from 'lit/decorators.js';

@customElement('my-counter')
export class MyCounter extends LitElement {
  @state()
  private _count = 0;
}
```

### `@query(selector, cache?)`

- **Signature**: `query(selector: string, cache?: boolean): (protoOrDescriptor: ReactiveElement | ClassElement, name?: PropertyKey) => any`
- Converts the property into a getter executing `this.renderRoot.querySelector(selector)`.
- Set `cache = true` to query the DOM once and cache the element reference.

### `@queryAll(selector)`

- **Signature**: `queryAll(selector: string): (protoOrDescriptor: ReactiveElement | ClassElement, name?: PropertyKey) => any`
- Converts the property into a getter executing `this.renderRoot.querySelectorAll(selector)`.

### `@queryAsync(selector)`

- **Signature**: `queryAsync(selector: string): (protoOrDescriptor: ReactiveElement | ClassElement, name?: PropertyKey) => any`
- Converts the property into a getter returning a `Promise` that awaits `this.updateComplete` and then resolves to `this.renderRoot.querySelector(selector)`. Use when the queried node may depend on pending state updates.

### `@queryAssignedElements(options?)`

- **Signature**: `queryAssignedElements(options?: QueryAssignedElementsOptions): (protoOrDescriptor: ReactiveElement | ClassElement, name?: PropertyKey) => any`
- `QueryAssignedElementsOptions` extends `AssignedNodesOptions` (`flatten?: boolean`) with:
  - `slot?: string` — slot name to query; omit for the default unnamed slot.
  - `selector?: string` — CSS selector to filter returned elements (e.g., `'.item'`).
- Annotate the property type as `Array<HTMLElement>`.

```ts
import {LitElement, html} from 'lit';
import {customElement, queryAssignedElements} from 'lit/decorators.js';

@customElement('my-list')
export class MyList extends LitElement {
  @queryAssignedElements({slot: 'list', selector: '.item'})
  listItems!: Array<HTMLElement>;

  @queryAssignedElements()
  defaultSlotEls!: Array<HTMLElement>;

  render() {
    return html`<slot name="list"></slot><slot></slot>`;
  }
}
```

### `@queryAssignedNodes(options?)`

- **Signature**: `queryAssignedNodes(options?: QueryAssignedNodesOptions): TSDecoratorReturnType`
- `QueryAssignedNodesOptions` extends `AssignedNodesOptions` (`flatten?: boolean`) with:
  - `slot?: string` — slot name to query; omit for the default unnamed slot.
- Annotate the property type as `Array<Node>`. Prefer `@queryAssignedElements` when only elements are needed.

```ts
import {LitElement, html} from 'lit';
import {customElement, queryAssignedNodes} from 'lit/decorators.js';

@customElement('my-slot-reader')
export class MySlotReader extends LitElement {
  @queryAssignedNodes({slot: 'list', flatten: true})
  listNodes!: Array<Node>;

  render() {
    return html`<slot name="list"></slot>`;
  }
}
```

### `@eventOptions(options)`

- **Signature**: `eventOptions(options: AddEventListenerOptions): (protoOrDescriptor: ReactiveElement | ClassElement, name?: PropertyKey) => any`
- `options`: `AddEventListenerOptions` (`capture`, `once`, `passive`, `signal`) passed to `addEventListener` when bound in a `lit-html` template (e.g., `@touchstart=${this._onTouch}`).

```ts
import {LitElement, html} from 'lit';
import {customElement, eventOptions} from 'lit/decorators.js';

@customElement('my-scroller')
export class MyScroller extends LitElement {
  @eventOptions({passive: true})
  private _onTouchStart(e: TouchEvent) {
    // handle touch
  }

  render() {
    return html`<div @touchstart=${this._onTouchStart}></div>`;
  }
}
```

## TypeScript Configuration

Lit recommends TypeScript **experimental decorators** for production because compiler output is significantly smaller than standard decorators.

```json
{
  "compilerOptions": {
    "target": "ES2021",
    "experimentalDecorators": true,
    "useDefineForClassFields": false
  }
}
```

- `experimentalDecorators: true` enables TypeScript's experimental decorator transform.
- `useDefineForClassFields: false` is **required** when `target` is `ES2022` or higher (and recommended explicitly for all targets) so class field initializers do not overwrite Lit's prototype-defined reactive property accessors.
- `emitDecoratorMetadata` is not required and not recommended.

## Standard Decorators and Migration

TC39 Stage 3 standard decorators cannot change the kind of a class member (field vs. accessor vs. method). Decorators that generate accessors (`@property`, `@state`, `@query`, `@queryAll`, `@queryAsync`, `@queryAssignedElements`, `@queryAssignedNodes`) must therefore be applied to **auto-accessors** (`accessor` keyword) or explicit getter/setter pairs.

```ts
import {LitElement} from 'lit';
import {customElement, property} from 'lit/decorators.js';

@customElement('my-element')
export class MyElement extends LitElement {
  @property()
  accessor greeting = 'Welcome';
}
```

- **Compiler requirements**: `accessor` requires TypeScript ≥ 4.9; standard decorators with metadata require TypeScript ≥ 5.2.
- **Output size caveat**: Standard decorators currently emit larger compiled output (private storage, accessor wrappers, metadata objects) than experimental decorators.
- **Incremental migration**:
  1. Add `accessor` to all decorated class fields while keeping `"experimentalDecorators": true` (Lit decorators support `accessor` in experimental mode with no behavior change).
  2. Once all decorated fields use `accessor`, update `tsconfig.json`:

```json
{
  "compilerOptions": {
    "experimentalDecorators": false,
    "useDefineForClassFields": true
  }
}
```

## Babel Configuration

Babel (≥ 7.23) supports **standard decorators only** (not TypeScript experimental decorators), so all decorated fields must use the `accessor` keyword.

```json
{
  "plugins": [
    ["@babel/plugin-proposal-decorators", {"version": "2023-05"}]
  ]
}
```

- Lit 3 requires `"version": "2023-05"`. Earlier versions such as `"2018-09"` are not supported.

## Using Lit Without Decorators

Lit works without any compiler decorator transforms using `static properties` and `customElements.define`:

```ts
import {LitElement, html} from 'lit';

export class MyElement extends LitElement {
  static properties = {
    greeting: {type: String},
    _count: {state: true},
  };

  // Use `declare` + constructor initialization so class fields do not shadow
  // Lit's reactive prototype accessors when `useDefineForClassFields: true`.
  declare greeting: string;
  declare private _count: number;

  constructor() {
    super();
    this.greeting = 'Welcome';
    this._count = 0;
  }

  get inputEl(): HTMLInputElement | null {
    return this.renderRoot.querySelector('input');
  }

  render() {
    return html`<p>${this.greeting} (${this._count})</p><input />`;
  }
}

customElements.define('my-element', MyElement);

declare global {
  interface HTMLElementTagNameMap {
    'my-element': MyElement;
  }
}
```

## Toolchain and Browser Requirements

- **Format & target**: Lit 3 ships as **ES2021** using **bare module specifiers** (e.g., `'lit-html'`) and standard DOM APIs (`<template>`, Custom Elements, Shadow DOM, `ParentNode`).
- **Resolution**: Modern bundlers (Vite, Webpack) resolve bare specifiers automatically; Rollup needs `@rollup/plugin-node-resolve`; unbundled browsers need Import Maps.
- **Browser support**: Current Chromium and Safari (plus 2 prior major versions) and current Firefox (plus ESR). IE11 and Classic Edge are unsupported in Lit 3 (use Lit 2 with polyfills if required).

## Pitfalls

- **`useDefineForClassFields: true` with experimental decorators (`ES2022`+ target)**: Class fields emit `Object.defineProperty` on `this`, shadowing Lit's reactive getter/setter on the prototype so updates stop firing. Always set `"useDefineForClassFields": false` when `"experimentalDecorators": true`.
- **Omitting `accessor` under standard decorators or Babel**: Standard decorators cannot convert a plain class field into an accessor. Add `accessor` to `@property`, `@state`, and `@query*` fields when using Babel or TypeScript standard decorators.
- **Wrong Babel decorator plugin version**: Using `"version": "2018-09"` with `@babel/plugin-proposal-decorators` fails in Lit 3. Always use `"version": "2023-05"` on Babel ≥ 7.23.
- **Enabling `emitDecoratorMetadata`**: Adds unnecessary emitted metadata without benefit for Lit; keep it disabled/omitted.
- **Binding `@state()` properties from HTML attributes or external templates**: `@state()` does not observe attributes and may be renamed by minifiers/optimizers. Use `@property()` for public, attribute-backed APIs.
- **Mutating `@property()` objects or arrays in place**: In-place mutation does not trigger an update (`hasChanged` sees the same reference) and violates one-way data flow for public props. Prefer `@state()` for internal mutable state, or assign a new reference and dispatch an event for user-driven changes.
- **Serving unbundled Lit to browsers without specifier resolution**: Bare imports like `'lit'` fail natively unless resolved by a bundler (`@rollup/plugin-node-resolve`, Webpack, Vite) or mapped via an `<script type="importmap">`.
- **Omitting `HTMLElementTagNameMap` augmentation**: Without `declare global { interface HTMLElementTagNameMap { 'my-element': MyElement; } }`, DOM queries like `document.querySelector('my-element')` fall back to `HTMLElement` instead of `MyElement`.
