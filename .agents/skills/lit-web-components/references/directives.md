# Lit Directives

> Sources: https://lit.dev/docs/templates/directives/, https://lit.dev/docs/templates/custom-directives/, https://lit.dev/docs/api/directives/, https://lit.dev/docs/api/custom-directives/

## Contents

- [Built-in Directives Summary](#built-in-directives-summary)
- [Styling Directives](#styling-directives)
- [Loops & Conditionals](#loops--conditionals)
- [Caching & Change Detection](#caching--change-detection)
- [Referencing DOM & Special Values](#referencing-dom--special-values)
- [Asynchronous Directives](#asynchronous-directives)
- [Custom Directives (`Directive`)](#custom-directives-directive)
- [Async Custom Directives (`AsyncDirective`)](#async-custom-directives-asyncdirective)
- [Directive Helpers (`lit/directive-helpers.js`)](#directive-helpers-litdirective-helpersjs)
- [Pitfalls](#pitfalls)

---

## Built-in Directives Summary

Each built-in directive is a separate module under `lit/directives/*`, so apps bundle only what they import.

| Directive | Import Path | Usable Location | Purpose |
| :--- | :--- | :--- | :--- |
| `classMap` | `lit/directives/class-map.js` | `class` attribute (sole expr) | Toggles classes from an object via `classList`. |
| `styleMap` | `lit/directives/style-map.js` | `style` attribute (sole expr) | Sets/removes inline styles from an object. |
| `when` | `lit/directives/when.js` | Any | Evaluates `trueCase` or `falseCase` by condition. |
| `choose` | `lit/directives/choose.js` | Any | Matches value (`===`) against `[case, fn]` pairs. |
| `map` | `lit/directives/map.js` | Any | Transforms an `Iterable` in place. |
| `repeat` | `lit/directives/repeat.js` | Child | Keyed list rendering with DOM node movement. |
| `join` | `lit/directives/join.js` | Any | Interleaves a joiner value/fn between items. |
| `range` | `lit/directives/range.js` | Any | Yields integers `[start, end)` by `step`. |
| `ifDefined` | `lit/directives/if-defined.js` | Attribute (no-op elsewhere) | Sets attr if defined; removes if `null`/`undefined`. |
| `cache` | `lit/directives/cache.js` | Child | Caches DOM when switching between templates. |
| `keyed` | `lit/directives/keyed.js` | Any | Disposes and recreates DOM when key changes. |
| `guard` | `lit/directives/guard.js` | Any | Re-evaluates `valueFn` only if deps (`===`) change. |
| `live` | `lit/directives/live.js` | Attribute / Property | Diffs against live DOM value instead of last set. |
| `ref` / `createRef` | `lit/directives/ref.js` | Element | Captures element reference via `Ref` or callback. |
| `templateContent` | `lit/directives/template-content.js` | Child | Clones static `<template>` content (trusted only). |
| `unsafeHTML` | `lit/directives/unsafe-html.js` | Child | Parses string as HTML via `innerHTML` (trusted only). |
| `unsafeSVG` | `lit/directives/unsafe-svg.js` | Child (`<svg>`) | Parses string as SVG (trusted only). |
| `until` | `lit/directives/until.js` | Any | Renders fallback until higher-priority Promises resolve. |
| `asyncAppend` | `lit/directives/async-append.js` | Child | Appends values yielded by an `AsyncIterable`. |
| `asyncReplace` | `lit/directives/async-replace.js` | Any | Replaces rendered value with latest `AsyncIterable` yield. |

---

## Styling Directives

### `classMap`
- Import: `import {classMap, ClassInfo} from 'lit/directives/class-map.js';`
- Signature: `classMap(classInfo: {[name: string]: string | boolean | number}): DirectiveResult<ClassMapDirective>`
- Must be the **only expression** in the `class` attribute (static classes alongside it are allowed: `class="base ${classMap(obj)}"`). Truthy values add the class; falsy values remove it.

```ts
html`<div class="card ${classMap({active: this.active, hidden: false})}"></div>`;
```

### `styleMap`
- Import: `import {styleMap, StyleInfo} from 'lit/directives/style-map.js';`
- Signature: `styleMap(styleInfo: Readonly<{[name: string]: string | undefined | null}>): DirectiveResult<StyleMapDirective>`
- Must be the **only expression** in the `style` attribute (static styles alongside it are allowed). Accepts camelCase (`fontFamily`), quoted kebab-case (`'font-family'`), and CSS custom properties (`'--gap'`). Setting `undefined` or `null` removes the property.

```ts
html`<p style="color: white; ${styleMap({backgroundColor: this.bg, '--pad': '8px'})}"></p>`;
```

---

## Loops & Conditionals

### `when`
- Import: `import {when} from 'lit/directives/when.js';`
- Signature: `when<T, F>(condition: boolean, trueCase: () => T, falseCase?: () => F): T | F | undefined`
- Convenience wrapper around ternary for inline conditionals, especially without an `else` branch.

```ts
html`${when(this.user, () => html`Hi ${this.user!.name}`, () => html`Sign in`)}`;
```

### `choose`
- Import: `import {choose} from 'lit/directives/choose.js';`
- Signature: `choose<T, V>(value: T, cases: Array<[T, () => V]>, defaultCase?: () => V): V | undefined`
- Matches `value` to `caseValue` via strict equality (`===`), selects first match, no fallthrough.

```ts
html`${choose(this.tab, [['home', () => html`Home`], ['about', () => html`About`]], () => html`404`)}`;
```

### `map`
- Import: `import {map} from 'lit/directives/map.js';`
- Signature: `map<T>(items: Iterable<T> | undefined, f: (value: T, index: number) => unknown): Generator<unknown, void, unknown>`
- Transforms any `Iterable` in place without key diffing or DOM movement. Smaller and faster than `repeat`.

```ts
html`<ul>${map(this.items, (item, i) => html`<li>${i}: ${item}</li>`)}</ul>`;
```

### `repeat`
- Import: `import {repeat} from 'lit/directives/repeat.js';`
- Signature: `repeat<T>(items: Iterable<T>, keyFnOrTemplate: KeyFn<T> | ItemTemplate<T>, template?: ItemTemplate<T>): unknown`
- Maintains key-to-DOM mapping when `keyFn: (item: T, index: number) => unknown` is provided. Keys **must be unique** across all items in the call (duplicate keys produce undefined behavior).

```ts
html`<ul>${repeat(this.items, (i) => i.id, (i, idx) => html`<li>${idx}: ${i.name}</li>`)}</ul>`;
```

### `join`
- Import: `import {join} from 'lit/directives/join.js';`
- Signature: `join<I, J>(items: Iterable<I> | undefined, joiner: J | ((index: number) => J)): Iterable<I | J>`
- Interleaves `joiner` (value or index-based factory) between items of `items`.

```ts
html`${join(map(links, (l) => html`<a href=${l.href}>${l.label}</a>`), html` | `)}`;
```

### `range`
- Import: `import {range} from 'lit/directives/range.js';`
- Signatures: `range(end: number): Iterable<number>` and `range(start: number, end: number, step?: number): Iterable<number>`
- Yields integers from `start` (default `0`) up to `end` (exclusive) by `step` (default `1`).

```ts
html`${map(range(1, 5), (n) => html`<span>${n}</span>`)}`;
```

### `ifDefined`
- Import: `import {ifDefined} from 'lit/directives/if-defined.js';`
- Signature: `ifDefined<T>(value: T): typeof nothing | NonNullable<T>`
- In attribute expressions, removes the attribute when `value` is `undefined` or `null`; no-op in other part types.

```ts
html`<img src="/img/${ifDefined(this.dir)}/${ifDefined(this.file)}">`;
```

---

## Caching & Change Detection

### `cache`
- Import: `import {cache} from 'lit/directives/cache.js';`
- Signature: `cache(v: unknown): DirectiveResult<CacheDirective>`
- Caches rendered DOM nodes and `TemplateInstance`s when switching between templates in a child expression, restoring them on switch-back.

```ts
html`${cache(this.showDetails ? detailView(this.data) : summaryView(this.data))}`;
```

### `keyed`
- Import: `import {keyed} from 'lit/directives/keyed.js';`
- Signature: `keyed(k: unknown, v: unknown): DirectiveResult<Keyed>`
- Opts out of Lit's DOM reuse: when `k` changes (`!==`), disposes previous DOM and creates fresh DOM even if `v` is the same template.

```ts
html`${keyed(this.userId, html`<my-user-card .userId=${this.userId}></my-user-card>`)}`;
```

### `guard`
- Import: `import {guard} from 'lit/directives/guard.js';`
- Signature: `guard(dependencies: unknown, f: () => unknown): DirectiveResult<GuardDirective>`
- Re-evaluates `f()` only when `dependencies` (or any element of a dependency array, compared with `===`) changes. Designed for immutable data.

```ts
html`<div>${guard([this.items], () => this.items.map((i) => html`<span>${i}</span>`))}</div>`;
```

### `live`
- Import: `import {live} from 'lit/directives/live.js';`
- Signature: `live(value: unknown): DirectiveResult<LiveDirective>`
- Compares `value` against the **live DOM value** (`===`) rather than Lit's last-rendered value. Use for `<input .value>`, `contenteditable`, or elements that mutate their own properties/attributes. On attribute bindings, pass **strings only** to avoid type-conversion mismatches causing updates every render.

```ts
html`<input .value=${live(this.text)}>`;
```

---

## Referencing DOM & Special Values

### `ref` & `createRef`
- Import: `import {ref, createRef, Ref, RefOrCallback} from 'lit/directives/ref.js';`
- Signatures: `createRef<T extends Element = Element>(): Ref<T>`, `ref(refOrCallback: RefOrCallback): DirectiveResult<RefDirective>`
- `Ref.value` is populated after render and readable in `firstUpdated()` / `updated()`.
- A callback `(el: Element | undefined) => void` is called when the element changes, and called with `undefined` before removal or reassignment; auto-bound to host in `LitElement`.

```ts
private inputRef: Ref<HTMLInputElement> = createRef();

render() {
  return html`<input ${ref(this.inputRef)}>`;
}
firstUpdated() {
  this.inputRef.value?.focus();
}
```

### `templateContent`
- Import: `import {templateContent} from 'lit/directives/template-content.js';`
- Signature: `templateContent(template: HTMLTemplateElement): DirectiveResult<TemplateContentDirective>`
- Clones an `HTMLTemplateElement`'s content into a child expression; no-ops if the element reference is unchanged. **Trusted templates only** (XSS risk).

```ts
const tpl = document.querySelector('template#card') as HTMLTemplateElement;
html`${templateContent(tpl)}`;
```

### `unsafeHTML` & `unsafeSVG`
- Imports: `import {unsafeHTML} from 'lit/directives/unsafe-html.js';` and `import {unsafeSVG} from 'lit/directives/unsafe-svg.js';`
- Signature: `(value: string | undefined | null | typeof nothing | typeof noChange) => DirectiveResult<...>`
- Parses raw markup strings as HTML (`innerHTML`) or SVG. `undefined`, `null`, and `nothing` render no content. **Trusted developer-controlled strings only**—never pass unsanitized user input (XSS risk).

```ts
html`<div>${unsafeHTML(trustedHtml)}</div>`;
html`<svg viewBox="0 0 100 100">${unsafeSVG(trustedSvg)}</svg>`;
```

---

## Asynchronous Directives

### `until`
- Import: `import {until} from 'lit/directives/until.js';`
- Signature: `until(...values: unknown[]): DirectiveResult<UntilDirective>`
- Renders arguments in priority order (first = highest). While a higher-priority `Promise` is pending, the next lower-priority non-promise value renders.

```ts
html`${until(this.dataPromise, html`<span>Loading...</span>`)}`;
```

### `asyncAppend`
- Import: `import {asyncAppend} from 'lit/directives/async-append.js';`
- Signature: `asyncAppend<T>(value: AsyncIterable<T>, mapper?: (v: T, index?: number) => unknown): DirectiveResult<AsyncAppendDirective>`
- Child expression only. Appends each value yielded by an `AsyncIterable` / async generator after previous values.

```ts
html`<ul>${asyncAppend(this.logStream, (line) => html`<li>${line}</li>`)}</ul>`;
```

### `asyncReplace`
- Import: `import {asyncReplace} from 'lit/directives/async-replace.js';`
- Signature: `asyncReplace<T>(value: AsyncIterable<T>, mapper?: (v: T, index?: number) => unknown): DirectiveResult<AsyncReplaceDirective>`
- Any expression. Replaces the previous rendered value each time the `AsyncIterable` yields.

```ts
html`<span>${asyncReplace(this.countdownStream)}</span>`;
```

---

## Custom Directives (`Directive`)

Use a plain function `(arg) => ...` for stateless transformations. Extend `Directive` when you need persistent per-expression state, imperative `Part`/DOM access, or `PartInfo` validation.

```ts
import {noChange} from 'lit';
import {Directive, directive, PartInfo, PartType, Part, DirectiveParameters} from 'lit/directive.js';
```

### Lifecycle & `PartInfo` Validation

1. **`constructor(partInfo: PartInfo)`**: Runs once when Lit first encounters the directive in an expression. Instance state (class fields) persists across re-renders of that expression. Validate `partInfo.type` against `PartType`:
   - `PartType.ATTRIBUTE` (`1`), `PartType.CHILD` (`2`), `PartType.PROPERTY` (`3`), `PartType.BOOLEAN_ATTRIBUTE` (`4`), `PartType.EVENT` (`5`), `PartType.ELEMENT` (`6`).
   - `AttributePartInfo` also exposes `name`, `tagName`, and `strings?`.
2. **`render(...args)`** (required): Returns any renderable value or `noChange`. Its parameter types define the signature of the `directive(MyDirective)` function.
3. **`update(part: Part, props: DirectiveParameters<this>)`** (optional): Default implementation calls `this.render(...props)`. Override for imperative DOM access via `part.element` or `ChildPart.parentNode`. Return `noChange` if you mutated the DOM imperatively.
4. **SSR caveat**: `@lit-labs/ssr` (Labs: API may change) only invokes `render()`, not `update()`. Keep DOM-free rendering logic in `render()`.

---

## Async Custom Directives (`AsyncDirective`)

Extend `AsyncDirective` (`import {AsyncDirective, directive} from 'lit/async-directive.js'`) to push updates outside the render cycle via `this.setValue(val)` and manage subscriptions cleanly.

- **`this.setValue(value)`**: Updates the directive's `Part` asynchronously. **Never** call synchronously inside `render()` or `update()`.
- **`disconnected()`**: Called when the DOM subtree is removed, the host disconnects, or the expression switches away from this directive. Release subscriptions/timers here.
- **`reconnected()`**: Called when a disconnected subtree is reattached. **Always** implement alongside `disconnected()` to restore subscriptions.
- **`this.isConnected`**: Boolean flag. Always check `if (this.isConnected)` before subscribing in `render()`/`update()`, because updates can still arrive while disconnected.

```ts
import {noChange} from 'lit';
import {AsyncDirective, directive, PartInfo, PartType} from 'lit/async-directive.js';

interface Subscribable<T> {
  subscribe(cb: (val: T) => void): () => void;
}

class ObserveDirective extends AsyncDirective {
  private source?: Subscribable<unknown>;
  private unsubscribe?: () => void;

  constructor(partInfo: PartInfo) {
    super(partInfo);
    if (partInfo.type !== PartType.CHILD) {
      throw new Error('observe() is only valid in child expressions');
    }
  }

  render(source: Subscribable<unknown>) {
    if (this.source !== source) {
      this.unsubscribe?.();
      this.source = source;
      if (this.isConnected) {
        this._subscribe(source);
      }
    }
    return noChange;
  }

  private _subscribe(source: Subscribable<unknown>) {
    this.unsubscribe = source.subscribe((v) => this.setValue(v));
  }

  disconnected() {
    this.unsubscribe?.();
    this.unsubscribe = undefined;
  }

  reconnected() {
    if (this.source) {
      this._subscribe(this.source);
    }
  }
}

export const observe = directive(ObserveDirective);
```

---

## Directive Helpers (`lit/directive-helpers.js`)

| Helper | Purpose |
| :--- | :--- |
| `isSingleExpression(part)` | Returns `true` if `AttributePart`/`PropertyPart` has no static `strings`. |
| `insertPart(containerPart, refPart?, part?)` | Inserts a `ChildPart` into `containerPart` (before `refPart` or at end). |
| `removePart(part)` | Removes a `ChildPart` and its DOM nodes. |
| `clearPart(part)` | Clears content of a `ChildPart`. |
| `setChildPartValue(part, value)` | Sets value on a user-created `ChildPart` (not the directive's own part). |
| `getCommittedValue(part)` / `setCommittedValue(part, val?)` | Reads or overrides a `ChildPart`'s committed value for change detection. |
| `isDirectiveResult(v)` / `isTemplateResult(v, type?)` / `isPrimitive(v)` | Runtime type guards (`TemplateResultType`: `{HTML: 1, SVG: 2}`). |
| `getDirectiveClass(v)` | Returns the `DirectiveClass` for a `DirectiveResult`. |

---

## Pitfalls

- **Multiple expressions with `classMap` or `styleMap`**: Putting two `classMap()` calls or another dynamic expression in the same `class`/`style` attribute throws/fails. Combine into one object (static string + one `classMap`/`styleMap` is fine).
- **Duplicate keys in `repeat()`**: Causes undefined DOM reuse/ordering bugs. Keys must be unique within each `repeat()` call.
- **Using `live()` on type-converting attributes**: `live()` uses `===` against the DOM attribute string; passing a number or boolean causes re-assignment every render. Pass strings for attribute bindings, or use `.prop=${live(val)}`.
- **Returning `undefined` instead of `noChange` in a directive**: `undefined` clears the rendered part; `noChange` preserves existing DOM.
- **Calling `setValue()` synchronously inside `render()` or `update()`**: Unsupported; return the initial value from `render()`/`update()` instead.
- **Implementing `disconnected()` without `reconnected()` or omitting `this.isConnected` checks**: Breaks cached/moved DOM subtrees and leaks subscriptions when updates occur while disconnected.
- **Passing untrusted user input to `unsafeHTML`, `unsafeSVG`, or `templateContent`**: Directly introduces XSS vulnerabilities.
