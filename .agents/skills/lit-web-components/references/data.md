# Data Management: Context, Async Tasks, and Signals

> Sources: https://lit.dev/docs/data/context/, https://lit.dev/docs/data/task/, https://lit.dev/docs/data/signals/

## Table of Contents

- [Context (`@lit/context`)](#context-litcontext)
- [Async Tasks (`@lit/task`)](#async-tasks-littask)
- [Signals (`@lit-labs/signals` — Labs)](#signals-lit-labssignals--labs)
- [Pitfalls](#pitfalls)

---

## Context (`@lit/context`)

`@lit/context` implements the W3C Context Community Protocol over DOM events (`context-request`, bubbling and `composed: true`), enabling ancestor-to-descendant data sharing without prop drilling—including across light DOM children and non-Lit elements.

Install: `npm i @lit/context`

### When to Use Context

- App-wide or subtree-wide state: current user, locale, UI theme, data stores.
- Late-bound services (loggers, analytics, formatters) easily mocked in tests.
- Providing APIs/data to **light DOM children** where template property bindings are unavailable.

### Context Keys and Type Safety

Define context keys in a standalone module so providers and consumers import the same identity:

```ts
import {createContext} from '@lit/context';

export interface Logger {
  log(msg: string): void;
}

// Unique key (recommended): prevents collisions across modules
export const loggerContext = createContext<Logger>(Symbol('logger'));
```

- Signature: `createContext<ValueType, K = unknown>(key: K): Context<K, ValueType>`.
- Matching uses strict equality (`===`):
  - **Unique keys** (`Symbol('x')`, `{}`): distinct per `createContext()` call.
  - **Shared keys** (`'my-context'`, `Symbol.for('my-context')`): equal across separate `createContext()` calls; risk of collision if names are generic.
- TypeScript checks `ValueType` against `@provide()` public fields.

### Providing and Consuming

| API | Role | Key Options / Members |
| :--- | :--- | :--- |
| `@provide({context})` | Property decorator (creates `ContextProvider`) | Combine with `@property({attribute: false})` or `@state()` to trigger host + consumer updates |
| `ContextProvider` | Reactive controller | `new ContextProvider(host, {context, initialValue?})`; `setValue(v, force = false)` |
| `@consume({context, subscribe?})` | Property decorator (creates `ContextConsumer`) | `subscribe` defaults to `false`; set `true` to receive updates |
| `ContextConsumer` | Reactive controller | `new ContextConsumer(host, {context, callback?, subscribe?})`; read via `.value` |
| `ContextRoot` | Late-upgrade coordinator | `attach(el)` / `detach(el)`; queues unsatisfied `context-request` events and re-dispatches when providers mount/upgrade |

*(Standard-decorators note: `@provide` / `@consume` can also decorate `accessor` fields if using standard decorators.)*

**Decorator usage:**

```ts
import {LitElement, html} from 'lit';
import {customElement, property, state} from 'lit/decorators.js';
import {provide, consume} from '@lit/context';
import {loggerContext, type Logger} from './logger-context.js';

@customElement('my-provider')
export class MyProvider extends LitElement {
  @provide({context: loggerContext})
  @state()
  private _logger: Logger = {log: (m) => console.log(m)};

  render() {
    return html`<slot></slot>`;
  }
}

@customElement('my-consumer')
export class MyConsumer extends LitElement {
  @consume({context: loggerContext, subscribe: true})
  @property({attribute: false})
  logger?: Logger;

  render() {
    return html`<button @click=${() => this.logger?.log('clicked')}>Log</button>`;
  }
}

declare global {
  interface HTMLElementTagNameMap {
    'my-provider': MyProvider;
    'my-consumer': MyConsumer;
  }
}
```

**Controller usage** (no decorators required; `setValue(v, true)` forces notification after deep object mutations):

```ts
private _provider = new ContextProvider(this, {context: loggerContext, initialValue: defaultLogger});
// Later: this._provider.setValue(nextLogger);

private _consumer = new ContextConsumer(this, {context: loggerContext, subscribe: true});
// Read in render(): this._consumer.value
```

---

## Async Tasks (`@lit/task`)

`Task` is a reactive controller for request/response async work (e.g., `fetch()`, DB queries). It tracks status, cancels superseded runs via `AbortSignal`, avoids race conditions, and triggers host updates. (Not suited for open-ended streams.)

Install: `npm i @lit/task`

### Configuration and Execution Modes

| Option / Member | Type / Default | Behavior |
| :--- | :--- | :--- |
| `task` | `(args, {signal}) => Promise<R>` | Async function; use arrow function so `this` is the host |
| `args` | `() => Args` (optional) | Returns dependency array; use `as const` in TS for tuple inference |
| `autoRun` | `boolean` (default `true`) | Runs automatically on host update when `args()` values change |
| `run(args?)` | `(args?: Args) => Promise<void>` | Manual trigger; uses `args()` if no arguments are passed |
| `status` | `TaskStatus` | `INITIAL`, `PENDING`, `COMPLETE`, or `ERROR` |
| `value` / `error` | `R \| undefined` / `unknown` | Latest resolved value or thrown error |
| `render(config)` | `{initial?, pending?, complete?, error?}` | Returns the template matching current `status` |

- **Auto-run mode** (`autoRun: true`, `args` provided): runs whenever `args()` changes; `args: () => []` runs once.
- **Manual mode** (`autoRun: false` or `args` omitted): call `this._task.run()` (e.g., from a click handler).
- **Aborting superseded runs**: Forward `{signal}` to `fetch(url, {signal})` or `addEventListener`, and call `signal.throwIfAborted()` after intermediate `await`s.
- **Task chaining**: Reference `this._firstTask.value` inside the second task's `args: () => [this._firstTask.value, this.param] as const` to cache the first result.

```ts
import {LitElement, html} from 'lit';
import {customElement, property} from 'lit/decorators.js';
import {Task} from '@lit/task';

interface Product {
  name: string;
  price: number;
}

@customElement('my-product')
export class MyProduct extends LitElement {
  @property() productId = '1';
  @property() currency = 'USD';

  private _productTask = new Task(this, {
    args: () => [this.productId, this.currency] as const,
    task: async ([id, currency], {signal}) => {
      const res = await fetch(`/api/products/${id}?currency=${currency}`, {signal});
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json() as Promise<Product>;
    },
  });

  render() {
    return this._productTask.render({
      pending: () => html`<p>Loading...</p>`,
      complete: (p) => html`<h1>${p.name}</h1><p>${p.price}</p>`,
      error: (e) => html`<p>Error: ${e}</p>`,
    });
  }
}

declare global {
  interface HTMLElementTagNameMap {
    'my-product': MyProduct;
  }
}
```

---

## Signals (`@lit-labs/signals` — Labs)

> **Labs: API may change.** `@lit-labs/signals` integrates the TC39 Signals Proposal (`signal-polyfill`) with Lit. Manage versions carefully and test thoroughly before production use.

Install: `npm i @lit-labs/signals`

### Core APIs

- `signal(initialValue)`: Creates a mutable state signal (`.get()`, `.set(next)`).
- `computed(() => ...)` / `new Signal.Computed(() => ...)`: Lazy, memoized derived signal that tracks read dependencies.
- `SignalWatcher(LitElement)`: Mixin that tracks signals read during `render()` / lifecycle methods and triggers a host update when those signals change.
- `watch(sig)`: Directive for **pinpoint updates** on a single template binding (batched with Lit's update cycle; skips template identity & other binding checks when only `watch()` triggers the update).
- `html` (from `@lit-labs/signals`) and `withWatch()`: Template tag that automatically wraps signal bindings in `watch()`.

```ts
import {LitElement} from 'lit';
import {customElement} from 'lit/decorators.js';
import {SignalWatcher, html, signal, computed} from '@lit-labs/signals';

const count = signal(0);
const doubled = computed(() => count.get() * 2);

@customElement('my-counter')
export class MyCounter extends SignalWatcher(LitElement) {
  render() {
    return html`
      <p>Count: ${count} (doubled: ${doubled})</p>
      <button @click=${() => count.set(count.get() + 1)}>+1</button>
    `;
  }
}

declare global {
  interface HTMLElementTagNameMap {
    'my-counter': MyCounter;
  }
}
```

### Effects, `signal-utils`, and Current Limitations

- **Effects / `Signal.subtle.Watcher`**: Watcher notify callbacks cannot read signals synchronously (schedule async work, e.g., `await 0`) and must re-enable tracking with `watcher.watch()`.
- **`signal-utils`**: Companion package providing observable collections (`SignalArray`, `SignalMap`, `SignalSet`, `SignalObject`), `@signal accessor` class field decorators, and effect utilities.
- **Not yet in `@lit-labs/signals`**: No signal-aware `repeat()` directive (array mutations trigger full renders), and no `@property()` / `@computed()` / `@effect()` decorators in `@lit-labs/signals` itself yet.
- **Tooling caveat**: `lit-analyzer` currently reports type errors on `${mySignal}` bindings when using `@lit-labs/signals`'s `html` tag (sees `Signal<T>` assigned to `T`). Use `lit`'s `html` with `watch(mySignal)` or `mySignal.get()` if `lit-analyzer` is enforced.

---

## Pitfalls

- **`@provide` without reactivity**: Decorating a plain field with `@provide()` provides the initial value, but reassigning it will not update the provider or subscribed consumers unless it is also `@property()` / `@state()` or updated via `ContextProvider.setValue()`.
- **Missing `subscribe: true` on `@consume`**: Consumers only read the context once on connect by default (`subscribe: false`); set `subscribe: true` to receive future updates.
- **Mismatched `Symbol()` context keys**: Calling `createContext(Symbol('x'))` in two separate files creates two unequal keys (`!==`). Export one shared context instance or use a string / `Symbol.for()`.
- **Widened `Task` `args` tuple**: Writing `args: () => [this.num, this.str]` infers `(number | string)[]`. Always append `as const` (`[this.num, this.str] as const`) for accurate positional tuple types.
- **Ignoring `AbortSignal` in `Task`**: Superseded `Task` runs are ignored by Lit, but network requests keep running unless you pass `{signal}` to `fetch` or call `signal.throwIfAborted()`.
- **Duplicate `signal-polyfill` copies**: Multiple copies of `signal-polyfill` in `node_modules` split the global signal graph and silently break reactivity. Run `npm ls signal-polyfill` and fix duplicates with `npm dedupe`.
