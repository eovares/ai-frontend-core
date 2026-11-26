# Lit Component Lifecycle

> Sources: https://lit.dev/docs/components/lifecycle/, https://lit.dev/docs/api/LitElement/, https://lit.dev/docs/api/ReactiveElement/

## Contents

- [Standard Custom Element Callbacks](#standard-custom-element-callbacks)
- [Reactive Update Cycle](#reactive-update-cycle)
- [Update Cycle Phases](#update-cycle-phases)
- [changedProperties and Property Mutation Rules](#changedproperties-and-property-mutation-rules)
- [Controlling and Awaiting Updates](#controlling-and-awaiting-updates)
- [External Lifecycle Hooks](#external-lifecycle-hooks)
- [Server-Side Lifecycle](#server-side-lifecycle)
- [Pitfalls](#pitfalls)

## Standard Custom Element Callbacks

Lit components inherit standard custom element callbacks. Always call `super.<callback>()` when overriding so Lit's internal setup and teardown run.

| Callback | When Invoked | Lit Behavior | Typical Use |
| :--- | :--- | :--- | :--- |
| `constructor()` | Element created or upgraded | Calls `requestUpdate()`; saves pre-upgrade properties so they override defaults | One-time init before first update; set non-decorator defaults |
| `connectedCallback()` | Added to document DOM | Creates `renderRoot` (usually `shadowRoot`), applies styles, starts/resumes updates | Attach external listeners (`window`, `document`) or observers |
| `disconnectedCallback()` | Removed from document DOM | Pauses the reactive update cycle (resumed on reconnect) | Remove external listeners/references to allow GC |
| `attributeChangedCallback(name, _old, value)` | An `observedAttributes` entry changes | Syncs attribute value to the matching reactive property | Rarely overridden |
| `adoptedCallback()` | Moved to a new `Document` | None (no default behavior; not polyfilled) | Advanced multi-document transfers only |

- Once connected at least once, updates proceed regardless of connection state unless paused by `disconnectedCallback()`.
- Internal event listeners (on `this.renderRoot` or declarative `@event` bindings in `render()`) do not prevent garbage collection and do not need manual removal in `disconnectedCallback()`.
- Elements can be disconnected and reconnected (DOM moves, caching); re-establish in `connectedCallback()` anything torn down in `disconnectedCallback()`.

```ts
import {LitElement, html} from 'lit';
import {customElement, state} from 'lit/decorators.js';

@customElement('my-listener')
export class MyListener extends LitElement {
  @state() private _lastKey = '';

  private _onKeydown = (e: KeyboardEvent) => {
    this._lastKey = e.key;
  };

  override connectedCallback() {
    super.connectedCallback();
    window.addEventListener('keydown', this._onKeydown);
  }

  override disconnectedCallback() {
    super.disconnectedCallback();
    window.removeEventListener('keydown', this._onKeydown);
  }

  override render() {
    return html`<span>Last key: ${this._lastKey}</span>`;
  }
}

declare global {
  interface HTMLElementTagNameMap {
    'my-listener': MyListener;
  }
}
```

## Reactive Update Cycle

Setting a reactive property (when `hasChanged(newVal, oldVal)` returns `true`) or calling `requestUpdate()` schedules an asynchronous update at **microtask timing** (before the browser paints the next frame). Multiple property changes before the update runs are batched into a single cycle.

```text
  reactive property set (hasChanged === true) OR requestUpdate()
        │
        ▼
  scheduleUpdate()              [default: calls performUpdate() immediately]
        │
        ▼
  performUpdate()
    ├─► shouldUpdate(changed)   ── false ──► resolve updateComplete
    │       │ true
    │       ▼
    ├─► willUpdate(changed)     [compute derived values; safe to set props]
    │       │
    │       ▼
    ├─► update(changed)         [reflects attrs; calls render(); safe to set props]
    │       │
    │       ▼
    ├─► render()                [returns TemplateResult; must stay pure — do not set props]
    │       │
    │       ▼
    ├─► firstUpdated(changed)   [first update only; sets hasUpdated = true]
    │       │                   [setting props here schedules a NEW cycle]
    │       ▼
    └─► updated(changed)        [every update; setting props schedules a NEW cycle]
        │
        ▼
  updateComplete resolves       [true if no pending update; false if re-triggered]
```

If an uncaught exception is thrown during `update()` or `render()`, `firstUpdated()` and `updated()` are skipped and `updateComplete` rejects.

## Update Cycle Phases

| Method / Property | Arguments | Call `super`? | Setting Props Triggers New Update? | Called on Server? | Purpose |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `hasChanged(val, old)` | `val`, `old` | N/A (property option) | N/A | Yes | Strict inequality (`notEqual`) by default; return `true` to schedule update |
| `requestUpdate(name?, old?, opts?)` | Optional key, old value, options | Only if overriding | Schedules update | Yes | Request explicit update or notify from custom getter/setter |
| `scheduleUpdate()` | None | **Yes** (`super.scheduleUpdate()`) | N/A | No | Customize update timing by returning/awaiting a `Promise` |
| `performUpdate()` | None | Only if overriding | N/A | No | Executes the cycle synchronously if an update is pending |
| `shouldUpdate(changed)` | `changedProperties` | No | **No** | **No** | Return `false` to skip `willUpdate`/`update`/`render`/`firstUpdated`/`updated` |
| `willUpdate(changed)` | `changedProperties` | No | **No** | **Yes** | Compute derived state before `update()`/`render()` |
| `update(changed)` | `changedProperties` | **Yes** (`super.update(changed)`) | **No** | **No** | Reflects attributes and calls `render()` |
| `render()` | None | No | **No** (avoid — dev `change-in-update` warning, breaks purity) | **Yes** | Return lit-html `TemplateResult` (or any renderable value) |
| `firstUpdated(changed)` | `changedProperties` | No | **Yes** | **No** | One-time post-render DOM setup (focus, observers) |
| `updated(changed)` | `changedProperties` | No | **Yes** | **No** | Post-render DOM work on every update (animations, measurements) |

## changedProperties and Property Mutation Rules

Lifecycle methods from `shouldUpdate` through `updated` receive a `changedProperties` `Map`:
- **Keys**: changed property names (`PropertyKey`).
- **Values**: **previous** property values (read current values via `this.prop`).

### Typing `changedProperties` in TypeScript

- Use `PropertyValues<this>` (imported from `'lit'`) for strong typing of public properties.
- **Limitation**: `PropertyValues<this>` does not include `private` or `protected` properties (such as `@state()` fields). Use `Map<PropertyKey, unknown>` or `Map<string, any>` when checking private/protected keys.

```ts
import {LitElement, html, PropertyValues} from 'lit';
import {customElement, property} from 'lit/decorators.js';

@customElement('my-hash')
export class MyHash extends LitElement {
  @property() firstName = '';
  @property() lastName = '';
  private _fullName = '';

  override willUpdate(changed: PropertyValues<this>) {
    if (changed.has('firstName') || changed.has('lastName')) {
      this._fullName = `${this.firstName} ${this.lastName}`.trim();
    }
  }

  override render() {
    return html`<span>${this._fullName}</span>`;
  }
}
```

### Property Mutation Rules

- **During update (`shouldUpdate`, `willUpdate`, `update`)**: Setting a reactive property updates `changedProperties` for later methods in the *same* cycle and does **not** schedule another update. Never set reactive properties inside `render()`—keep `render()` pure.
- **After render (`firstUpdated`, `updated`)**: Setting a reactive property schedules a **new** update cycle, adds the key to a fresh `changedProperties` map, and causes the current `updateComplete` to resolve to `false`.

## Controlling and Awaiting Updates

### `updateComplete` and `getUpdateComplete()`

- `await el.updateComplete` resolves to `true` when the update finishes with no further pending updates, `false` if `firstUpdated()`/`updated()` triggered another update, or rejects on uncaught lifecycle errors.
- By default, `updateComplete` does **not** wait for child components to finish updating.
- Override `getUpdateComplete()` (never override the `updateComplete` getter directly, due to TypeScript ES5 `super` getter limitations) to await child updates or extra async work. Always `await super.getUpdateComplete()` first.

```ts
override async getUpdateComplete(): Promise<boolean> {
  const result = await super.getUpdateComplete();
  await this._childEl?.updateComplete;
  return result;
}
```

- **Events**: `await this.updateComplete` before dispatching events so listeners observe the rendered DOM.
- **Tests**: `await el.updateComplete` for single-element assertions; await `requestAnimationFrame` when assertions depend on all descendant Lit elements having flushed their microtask updates.

### `scheduleUpdate()` and `performUpdate()`

- Override `scheduleUpdate()` to defer updates (e.g., `await new Promise((r) => setTimeout(r))` or `requestAnimationFrame`) and call `super.scheduleUpdate()`. The next update will not start until the returned `Promise` resolves.
- Call `performUpdate()` only in rare cases to flush a pending update synchronously (`this.requestUpdate(); this.performUpdate();`). Do not override `performUpdate()` for custom scheduling.

### Error Handling

```ts
try {
  await this.updateComplete;
} catch (err) {
  // Handle uncaught errors thrown in render() or update()
}
```

Use `window.onunhandledrejection` as a global fallback for unexpected lifecycle rejections.

## External Lifecycle Hooks

- **`static addInitializer(fn)`**: Registers a callback `(instance: ReactiveElement) => void` run during instance construction. Stored per-constructor (not inherited by subclasses). Runs in class hierarchy order (superclass first). Used by custom decorators to attach controllers.
- **`addController(controller)` / `removeController(controller)`**: Registers or unregisters a `ReactiveController`. If the element is already connected when `addController()` is called, `controller.hostConnected()` runs immediately.

```ts
import type {ReactiveElement} from 'lit';

const withLogger = (proto: ReactiveElement, _key: string) => {
  const ctor = proto.constructor as typeof ReactiveElement;
  ctor.addInitializer((instance) => {
    // Runs on every instance during construction
    instance.addController({
      hostConnected() { /* ... */ },
    });
  });
};
```

## Server-Side Lifecycle

During Lit SSR, only a subset of the reactive update cycle executes:
- **Called on server**: `willUpdate()`, `render()`.
- **Not called on server**: `shouldUpdate()`, `update()`, `firstUpdated()`, `updated()`.

## Pitfalls

- **Forgetting `super` in callbacks**: Omitting `super.connectedCallback()`, `super.disconnectedCallback()`, `super.attributeChangedCallback()`, `super.update()`, or `super.scheduleUpdate()` breaks Lit's rendering, attribute syncing, or controller hooks.
- **Mutating properties in `updated()` unconditionally**: Setting a reactive property in `updated()` without guarding on `changedProperties` or a condition causes an infinite update loop. Compute derived values in `willUpdate()` instead.
- **Checking `@state()` keys with `PropertyValues<this>`**: `PropertyValues<this>` omits `private`/`protected` fields and fails type-checking; use `Map<PropertyKey, unknown>` when inspecting private state in `changedProperties`.
- **Overriding `updateComplete` getter**: Breaks `super.updateComplete` in TS ES5 targets; override `getUpdateComplete()` instead.
- **Assuming `renderRoot` exists before `hasUpdated`**: `renderRoot` is created during `connectedCallback()` before the first update; do not query `this.renderRoot` in the `constructor()`.
- **Assuming `updateComplete` awaits children**: By default it only awaits the host element; override `getUpdateComplete()` or await `requestAnimationFrame` for full-tree settlement.
