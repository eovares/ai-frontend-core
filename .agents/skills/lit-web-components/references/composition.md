# Composition Strategies

> Sources: https://lit.dev/docs/composition/overview/, https://lit.dev/docs/composition/component-composition/, https://lit.dev/docs/composition/mixins/, https://lit.dev/docs/composition/controllers/, https://lit.dev/docs/api/controllers/

## Table of Contents

- [Choosing a Strategy](#choosing-a-strategy)
- [Component Composition](#component-composition)
- [Class Mixins](#class-mixins)
- [Reactive Controllers](#reactive-controllers)
- [Pitfalls](#pitfalls)

---

## Choosing a Strategy

| Strategy | Relationship | Adds Public API | Multiple Instances | Lifecycle Access | Best For |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Component composition** | Parent-child DOM | Via child element | Yes (in template) | Standard DOM | Breaking UI into reusable elements |
| **Reactive controller** | "Has-a" (owned object) | No (unless exposed) | Yes (per host) | `hostConnected`, `hostDisconnected`, `hostUpdate`, `hostUpdated` | Encapsulated state/behavior, external inputs, async tasks |
| **Class mixin** | "Is-a" (prototype chain) | Yes (inherited) | No (once per class) | Can override any method & control `super` order | Adding shared public API, reactive properties, or granular lifecycle overrides |

Default to **component composition** for UI units and **reactive controllers** for shared logic. Use **mixins** only when you must add public API directly to the element class or need granular control over `super` lifecycle calls.

---

## Component Composition

Break UI into focused elements when a piece has its own state, template, well-defined API, or reuse across views.

### Properties Down, Events Up

Follow the DOM data-flow model:
- **Properties down**: Pass data to shadow children via property/attribute bindings in `render()` rather than calling imperative methods on children.
- **Events up**: Children notify ancestors of user actions or public property changes by dispatching semantic custom events (e.g., `selected-item-changed`).
- **Source of truth**: A host owns the state of its shadow DOM children. Shadow children must never mutate properties or call methods on their host.

```ts
import {LitElement, html} from 'lit';
import {customElement, property} from 'lit/decorators.js';

@customElement('my-menu')
export class MyMenu extends LitElement {
  @property({attribute: false}) items: string[] = [];
  @property() selectedItem = '';

  private _onItemClick(item: string) {
    this.selectedItem = item;
    this.dispatchEvent(new CustomEvent('selected-item-changed', {
      detail: {value: item},
      bubbles: true,
      composed: true,
    }));
  }

  render() {
    return html`${this.items.map(
      (item) => html`<button @click=${() => this._onItemClick(item)}>${item}</button>`
    )}`;
  }
}

declare global {
  interface HTMLElementTagNameMap {
    'my-menu': MyMenu;
  }
}
```

### Cross-Tree Communication (Mediator Pattern)

Siblings or non-descendant components should not communicate directly. Use a **mediator**:
- **Parent mediator**: The owning component listens for events from child A and updates properties passed down to child B.
- **Store / context**: For distant trees, use a shared observable store or `@lit/context`.

### Light DOM vs. Shadow DOM Children

| Aspect | Shadow DOM Children | Light DOM Children |
| :--- | :--- | :--- |
| **Managed by** | The component itself | The component's consumer (outside) |
| **Mutability** | Controlled by component's `render()` | Dynamic; user can add/remove nodes anytime |
| **Rendering** | Directly in `render()` | Projected via `<slot>` elements |
| **Change detection** | Component's own reactive cycle | Listen to `slotchange` event on `<slot>` |

---

## Class Mixins

Mixins are subclass factories: `(superClass) => class extends superClass { ... }`.

### Defining and Applying Mixins

```ts
import {LitElement, html, css} from 'lit';
import {customElement, property} from 'lit/decorators.js';

type Constructor<T = {}> = new (...args: any[]) => T;

export declare class HighlightMixinInterface {
  highlight: boolean;
  protected renderHighlight(content: unknown): unknown;
}

export const HighlightMixin = <T extends Constructor<LitElement>>(superClass: T) => {
  class HighlightMixinClass extends superClass {
    @property({type: Boolean}) highlight = false;

    protected renderHighlight(content: unknown) {
      return html`<div class=${this.highlight ? 'highlighted' : ''}>${content}</div>`;
    }
  }
  return HighlightMixinClass as Constructor<HighlightMixinInterface> & T;
};
```

Apply one or multiple mixins in the `extends` clause, or export a concrete base class:

```ts
@customElement('my-card')
export class MyCard extends HighlightMixin(LitElement) {
  static styles = css`.highlighted { background: yellow; }`;

  render() {
    return this.renderHighlight(html`<slot></slot>`);
  }
}

// Multiple mixins:
// class MyMulti extends MixinA(MixinB(LitElement)) {}

// Pre-composed base class:
// export const HighlightedLitElement = HighlightMixin(LitElement);
```

### TypeScript Rules for Mixins

1. **Constrain `superClass`**: Use `<T extends Constructor<LitElement>>(superClass: T)` so the mixin can rely on `LitElement` APIs.
2. **Avoid TS4023 (`private`/`protected` export error)**: TypeScript cannot infer return types of exported class expressions when the base (`LitElement`) or mixin contains `private`/`protected` members. Always cast the returned class:
   - **No new public/protected API**: `return MyMixinClass as T;`
   - **Adds public/protected API**: Define `export declare class MyMixinInterface { ... }` and return `MyMixinClass as Constructor<MyMixinInterface> & T;`.
3. **Decorators in mixins**: TypeScript requires decorators (`@property`, `@state`) to be inside a **class declaration statement** inside the function body, never an arrow-function shorthand returning an anonymous class expression:
   ```ts
   // Supported:
   export const MyMixin = <T extends Constructor<LitElement>>(superClass: T) => {
     class MyMixinClass extends superClass {
       @property() mode = 'on';
     }
     return MyMixinClass as Constructor<{mode: string}> & T;
   };
   ```
   *(Standard-decorators variant: use `@property() accessor mode = 'on';` with the same class declaration structure.)*
4. **Lifecycle `super` calls**:
   - Standard custom element callbacks (`connectedCallback`, `disconnectedCallback`): always call `super.connectedCallback()`. Choose before/after `super` intentionally.
   - Reactive update callbacks (`updated`, `willUpdate`, `render`): guard with optional chaining `super.updated?.(changedProperties);`.
5. **Document the contract**: If the mixin defines `static styles` or helper render methods (like `renderHighlight()`), document that the host must merge styles or call the helper.

---

## Reactive Controllers

A `ReactiveController` is an object owned by a `ReactiveControllerHost` (such as `LitElement` or `ReactiveElement`) that hooks into the host's reactive update cycle.

### Interfaces and Lifecycle

```ts
import {type ReactiveController, type ReactiveControllerHost} from 'lit';
```

**`ReactiveControllerHost` API:**
- `addController(controller: ReactiveController): void`
- `removeController(controller: ReactiveController): void`
- `requestUpdate(): void` — schedules an asynchronous host update
- `readonly updateComplete: Promise<boolean>` — resolves after update (`true` if no follow-up update was triggered in `updated()`)

**`ReactiveController` optional callbacks** (called *before* the host's corresponding callback):
- `hostConnected()`: Called when host connects to the document, after `renderRoot` (shadow root) exists. Set up listeners, timers, and observers here.
- `hostDisconnected()`: Called when host or an ancestor disconnects. Clean up listeners, timers, and observers here.
- `hostUpdate()`: Called client-side (not in SSR) just before host `update()`/`render()`. Safe for reading DOM pre-update.
- `hostUpdated()`: Called client-side (not in SSR) after update, just before `firstUpdated()`/`updated()`. Safe for reading DOM post-update.

### Complete Controller Example (`ClockController`)

```ts
import {LitElement, html, type ReactiveController, type ReactiveControllerHost} from 'lit';
import {customElement} from 'lit/decorators.js';

export class ClockController implements ReactiveController {
  private host: ReactiveControllerHost;
  private timeout: number;
  private _timerId?: number;
  value = new Date();

  constructor(host: ReactiveControllerHost, timeout = 1000) {
    this.host = host;
    this.timeout = timeout;
    host.addController(this);
  }

  hostConnected() {
    this._timerId = window.setInterval(() => {
      this.value = new Date();
      this.host.requestUpdate();
    }, this.timeout);
  }

  hostDisconnected() {
    window.clearInterval(this._timerId);
    this._timerId = undefined;
  }
}

@customElement('my-clock')
export class MyClock extends LitElement {
  private _clock = new ClockController(this, 1000);

  render() {
    return html`<span>${this._clock.value.toLocaleTimeString()}</span>`;
  }
}

declare global {
  interface HTMLElementTagNameMap {
    'my-clock': MyClock;
  }
}
```

### Composing Controllers, Directives, and Async Tasks

- **Controllers using other controllers**: Instantiate child controllers inside the parent controller's constructor and forward `host`:
  ```ts
  export class DualClockController implements ReactiveController {
    private clock1: ClockController;
    private clock2: ClockController;
    constructor(host: ReactiveControllerHost, d1: number, d2: number) {
      this.clock1 = new ClockController(host, d1);
      this.clock2 = new ClockController(host, d2);
    }
    get time1() { return this.clock1.value; }
    get time2() { return this.clock2.value; }
  }
  ```
- **Controller directives**: A custom directive can call `host.addController(this)` (when given access to host) to hook into lifecycle without being stored as a host field.
- **Controllers owning directives**: Expose a method on the controller (e.g., `this._resize.observe()`) that returns a directive bound to `this` so the controller can observe a specific template element (such as via `ResizeObserver`).
- **Async controllers**: Wrap `@lit/task`'s `Task` inside a domain-specific controller (exposing typed inputs and a `render()` helper) to encapsulate network I/O and race-condition handling.
- **Common use cases**: External inputs (mouse/keyboard listeners, `ResizeObserver`, `MutationObserver`), async data fetching, animations, and store subscriptions.

---

## Pitfalls

- **Arrow-shorthand mixin with decorators**: `const M = (S) => class extends S { @property() x = 1; }` fails in TypeScript. Declare `class MClass extends S { ... }` inside a block and return it.
- **Missing return-type cast in TS mixins**: Exporting a mixin extending `LitElement` without casting triggers TS4023 (`private`/`protected` member exposure). Cast `as T` or `as Constructor<MyInterface> & T`.
- **Skipped `super` calls in mixins**: Omitting `super.connectedCallback()` or `super.updated?.(changed)` breaks Lit's reactive update cycle.
- **Leaked resources in controllers**: Starting intervals, observers, or `window` listeners in `hostConnected()` without tearing them down in `hostDisconnected()` leaks memory on element removal.
- **Mutating host from shadow child**: Breaks unidirectional flow; dispatch a custom event from the child and let the host update its own state.
- **Assuming static light DOM**: Consumers can add/remove slotted children at any time; use `<slot>` and `slotchange` instead of querying children once in `firstUpdated()`.
