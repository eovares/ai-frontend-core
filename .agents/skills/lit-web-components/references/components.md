# Lit Components

> Sources: https://lit.dev/docs/components/overview/, https://lit.dev/docs/components/defining/, https://lit.dev/docs/components/rendering/, https://lit.dev/docs/components/properties/, https://lit.dev/docs/components/styles/, https://lit.dev/docs/components/shadow-dom/, https://lit.dev/docs/components/events/, https://lit.dev/docs/api/styles/

## Contents

- [Defining a Component](#defining-a-component)
- [Rendering](#rendering)
- [Reactive Properties & State](#reactive-properties--state)
- [Styles](#styles)
- [Shadow DOM & Slots](#shadow-dom--slots)
- [Events](#events)
- [Pitfalls](#pitfalls)

## Defining a Component

`LitElement` extends `ReactiveElement`, which extends `HTMLElement`. Register custom elements with `@customElement` (or `customElements.define` without decorators) and augment `HTMLElementTagNameMap` so `document.createElement` and `querySelector` infer the element type.

```ts
import {LitElement, html, css} from 'lit';
import {customElement, property} from 'lit/decorators.js';

@customElement('my-greeting')
export class MyGreeting extends LitElement {
  static styles = css`:host { display: block; }`;

  @property()
  name = 'World';

  render() {
    return html`<p>Hello, ${this.name}!</p>`;
  }
}

declare global {
  interface HTMLElementTagNameMap {
    'my-greeting': MyGreeting;
  }
}
```

- Without decorators: `customElements.define('my-greeting', MyGreeting);`.
- Custom element tag names must contain a hyphen (`my-*`).

## Rendering

`render()` returns a `TemplateResult` (from `html\`...\``) or any renderable child value:

- Primitives: `string`, `number`, `boolean`.
- `TemplateResult` (note: `SVGTemplateResult` from `svg\`...\`` is valid only inside an `<svg>` child expression, not as `render()`'s root return).
- DOM `Node` instances.
- Sentinels: `nothing` (renders nothing / removes content) and `noChange` (skips updating).
- Arrays or iterables of any of the above.

Rendering guidelines and timing:

- Keep `render()` pure: derive output solely from component properties/state with no side effects or state mutations.
- Initial render runs when the element connects to the DOM. Subsequent reactive property changes batch asynchronously at microtask timing, re-rendering only changed expression parts.
- Templates render into `this.renderRoot` (an open `ShadowRoot` by default). Compose UI by splitting sub-templates into methods or rendering child custom elements.

## Reactive Properties & State

### Public Properties vs. Internal State

- `@property(options?)`: public API, triggers updates on change, and observes a corresponding HTML attribute by default.
- `@state()`: internal reactive state (no attribute, not part of public API). Mark `private` or `protected` in TypeScript; also hints to minifiers that the property name can be mangled. Only `hasChanged` is supported as an option.

### TypeScript Class Fields Requirement

Class fields run on the instance and shadow Lit's prototype accessors unless configured otherwise. Use `"experimentalDecorators": true` with `"useDefineForClassFields": false` in `tsconfig.json`. Alternatives when `useDefineForClassFields` is `true` or decorators are omitted: standard decorators with `accessor` (`@property() accessor count = 0;`), `declare count: number;` + `constructor()` assignment, or `static properties` + `constructor()` initialization in plain JS.

### `@property` Options

| Option | Default | Behavior |
| :--- | :--- | :--- |
| `attribute` | `true` | `true` observes lowercased property name (`myProp` -> `myprop`); string sets custom attribute name (`'my-prop'`); `false` disables attribute observation and ignores `type`, `converter`, `reflect`. |
| `type` | `String` | Hint for the default converter (`String`, `Number`, `Boolean`, `Array`, `Object`). Not a TypeScript type check. |
| `converter` | Default converter | Custom `{fromAttribute, toAttribute}` object or `(value, type) => unknown` function. |
| `reflect` | `false` | Writes property changes back to the attribute. Lit tracks reflection state to prevent infinite loops. |
| `useDefault` | `false` | With `reflect: true`, skips reflecting the initial default value and resets the property to its default when the attribute is removed. Avoid on `Object`/`Array` (retains default reference). |
| `hasChanged` | `newVal !== oldVal` | `(newVal, oldVal) => boolean` controlling whether a set schedules an update. |
| `noAccessor` | `false` | Prevents generating prototype getter/setter when overriding options on a superclass property that already defines accessors. |
| `state` | `false` | Marks property as internal reactive state (equivalent to `@state()`). |

### Attribute Conversion & Reflection

Default converter behavior:

| `type` | Attribute -> Property | Property -> Attribute (`reflect: true`) |
| :--- | :--- | :--- |
| `String` | Attribute string, or default if absent | String value; removes attribute if `null`/`undefined` |
| `Number` | `Number(val)`, or default if absent | String value; removes attribute if `null`/`undefined` |
| `Boolean` | `true` if attribute exists, `false` if absent | `""` if truthy; removes attribute if falsy |
| `Object`, `Array` | `JSON.parse(val)`, or default if absent | `JSON.stringify(val)`; removes attribute if `null`/`undefined` |

- **Boolean attributes must default to `false`**: because attribute presence equals `true`, a `true` default cannot be turned `false` from HTML markup.
- **Custom converter**:

```ts
@property({
  converter: {
    fromAttribute: (value) => (value ? value.split(',') : []),
    toAttribute: (value: string[]) => (value.length ? value.join(',') : null),
  },
})
items: string[] = [];
```

Returning `null` or `undefined` from `toAttribute` removes the attribute. If `converter` is a function, it acts as `fromAttribute` and reflection uses the default converter.
- **Reflection best practices**: reflect sparingly (prefer CSS `:state()` or AOM for internal state), pair `reflect: true` with `useDefault: true` so elements do not spawn unexpected attributes on creation, and avoid reflecting `Object`/`Array`.

### Change Detection, Mutation & Custom Accessors

- **Mutating objects/arrays**: mutating in place keeps the same reference, so `newVal !== oldVal` is `false` and no update triggers. Prefer immutable updates (`this.items = [...this.items, item]`) so child components also detect the new reference. Calling `this.requestUpdate()` after mutation only updates the current component.
- **Custom `hasChanged`**:

```ts
@property({
  hasChanged: (newVal: string, oldVal: string) =>
    newVal?.toLowerCase() !== oldVal?.toLowerCase(),
})
label = '';
```

- **Custom getter/setter**: place `@property()` or `@state()` on the `set` accessor (Lit automatically calls `requestUpdate()`, and will not overwrite your accessors). Prefer `willUpdate()` for derived values and `updated()` for post-update work; use custom setters only for synchronous input coercion/validation.

## Styles

Define scoped styles in `static styles` using the `css` tag. Static styles are evaluated once per class and shared across instances via `adoptedStyleSheets` (when `supportsAdoptingStyleSheets` is `true`, otherwise appended `<style>` tags via `adoptStyles(renderRoot, styles)`).

```ts
import {LitElement, html, css, CSSResultGroup} from 'lit';
import {customElement} from 'lit/decorators.js';

@customElement('my-card')
export class MyCard extends LitElement {
  // Type as CSSResultGroup when subclasses may extend styles with an array
  static styles: CSSResultGroup = css`
    :host {
      display: block;
      background: var(--my-card-bg, #fff);
    }
    :host([disabled]) { opacity: 0.5; }
    ::slotted(p) { margin: 0; }
  `;

  render() {
    return html`<slot></slot>`;
  }
}
```

- **Sharing & inheritance**: export `css\`...\`` constants from a module and compose via arrays: `static styles = [MyBase.styles, sharedStyles, css\`...\`];`. Avoid `super.styles` in TypeScript as the compiler may not emit it reliably.
- **Expressions in `css`**: only numbers and other `css` (or `CSSStyleSheet` / `CSSResultOrNative`) values are allowed. Wrap trusted dynamic strings with `unsafeCSS(val)`—never pass untrusted input.
- **Unicode escapes**: CSS escapes like `\2022` fail in `css` template literals; use `\\2022` or JS `\u2022`.
- **Encapsulation & selectors**:
  - `:host` and `:host(selector)` set default styles for the host element (overridable by outer CSS).
  - `::slotted(selector)` styles only **direct** slotted children (not their descendants) and is overridable by outer CSS.
  - `::part(name)` exposes internal elements with `part="name"` to external styling.
- **Theming**: inherited properties (`color`, `font-*`) and all CSS custom properties (`--*`) pierce shadow boundaries; use `var(--token, fallback)` for per-instance or tree-based theming.
- **Dynamic classes/styles**: use `classMap` (`lit/directives/class-map.js`) and `styleMap` (`lit/directives/style-map.js`) on elements in `render()` rather than `<style>` tags with expressions (which force full stylesheet re-parsing per change) or `<link rel="stylesheet">` (FOUC, document-relative `href`).

## Shadow DOM & Slots

### Render Root & Options

- Customize shadow root options via `static shadowRootOptions`:

```ts
static shadowRootOptions: ShadowRootInit = {
  ...LitElement.shadowRootOptions,
  delegatesFocus: true,
};
```

- Override `createRenderRoot()` to customize root creation (e.g., `return this;` to render into light DOM, which disables style/DOM encapsulation and `<slot>` composition).

### Querying Shadow DOM & Slotted Children

| Decorator | Import (`lit/decorators.js`) | Returns | Notes |
| :--- | :--- | :--- | :--- |
| `@query(sel, cache?)` | `query` | `Element \| null` | `cache: true` queries once and caches. |
| `@queryAll(sel)` | `queryAll` | `NodeListOf<HTMLElement>` | Equivalent to `renderRoot.querySelectorAll(sel)`. |
| `@queryAsync(sel)` | `queryAsync` | `Promise<Element \| null>` | Awaits `updateComplete` before querying. |
| `@queryAssignedElements(opts?)` | `queryAssignedElements` | `HTMLElement[]` | Options: `{slot?, flatten?, selector?}`. |
| `@queryAssignedNodes(opts?)` | `queryAssignedNodes` | `Node[]` | Options: `{slot?, flatten?}`. |

```ts
import {query, queryAssignedElements} from 'lit/decorators.js';

@query('#submit-btn', true)
private _submitBtn!: HTMLButtonElement;

@queryAssignedElements({slot: 'item', flatten: true, selector: '.active'})
private _activeItems!: HTMLElement[];
```

- **Slots**: `<slot></slot>` renders unassigned light-DOM children; `<slot name="header"></slot>` accepts children with `slot="header"`. Fallback content inside `<slot>Fallback</slot>` renders only when **no** nodes (including whitespace text nodes) are assigned.
- Listen to `@slotchange=${this._onSlotChange}` on `<slot>` to react when assigned nodes change. Nodes are not assigned until after initial render (`firstUpdated` / `updated`).

## Events

### Listening

- **Declarative**: `@click=${this._onClick}` binds `this` to the component automatically. Pass `null`, `undefined`, or `nothing` to remove a declarative listener.
- **Options**: use `@eventOptions({passive: true})` on the handler method, or pass a listener object `@click=${{handleEvent: (e: Event) => this._onClick(e), once: true}}`.
- **Host / Shadow Root / External**:
  - Host (`this.addEventListener(...)`): add in `constructor()` to hear slotted and composed shadow events.
  - Shadow root: add in `createRenderRoot()` (after `super.createRenderRoot()`, returning the root) to avoid retargeting during event delegation.
  - External (`window`, `document`): add in `connectedCallback()` and remove in `disconnectedCallback()` using an arrow-function field so `this` stays bound and reconnects cleanly.
- **Delegation**: attach a single listener on a parent and inspect `e.target` (works only for events with `bubbles: true`).

### Dispatching & Shadow Boundaries

- Dispatch events in response to user interaction or async state changes, **not** when the owner sets a property/attribute. Await `await this.updateComplete` before dispatching if listeners expect updated DOM.
- Set `bubbles: true, composed: true` on `CustomEvent` so it crosses shadow boundaries and participates in delegation:

```ts
private _notifySelect(value: string) {
  this.dispatchEvent(
    new CustomEvent('my-select', {
      detail: {value},
      bubbles: true,
      composed: true,
    })
  );
}
```

- **Retargeting**: outside a shadow root, `event.target` is retargeted to the host element. Use `event.composedPath()[0]` only when the exact origin node is required (breaks encapsulation).
- **Two-way communication**: listeners can call `event.preventDefault()` (check `event.defaultPrevented` after `dispatchEvent`) or mutate `event.detail` to customize dispatcher behavior.

## Pitfalls

- **Reactive properties silently fail with class fields**: `useDefineForClassFields: true` (TypeScript default for `target >= ES2022`) creates own instance properties that shadow Lit's prototype accessors. Set `"useDefineForClassFields": false` with experimental decorators, or use standard `accessor` / `declare`.
- **Mutating arrays/objects without reassignment**: `this.items.push(x)` does not trigger `hasChanged` (`newVal !== oldVal` is `false`). Reassign a new reference (`this.items = [...this.items, x]`).
- **Boolean attribute defaults to `true`**: cannot be disabled in HTML because attribute presence always evaluates to `true`. Default boolean attributes to `false` (e.g., `disabled = false` instead of `enabled = true`).
- **Custom event stays trapped inside shadow DOM**: `new CustomEvent('foo')` defaults to `composed: false, bubbles: false`. Pass `{bubbles: true, composed: true}` for events meant for parent components.
- **`super.styles` in TypeScript**: TypeScript may miscompile `super.styles`; reference `[BaseElement.styles, css\`...\`]` explicitly and type base `static styles: CSSResultGroup`.
- **Whitespace breaks slot fallback**: `<my-card> </my-card>` assigns a whitespace text node to the default `<slot>`, hiding fallback content. Render `nothing` in parent expressions when empty.
- **External listeners leaked or lost on reconnect**: attaching `window`/`document` listeners in `constructor()` or `firstUpdated()` without `disconnectedCallback()` cleanup leaks memory and breaks if the element is moved in the DOM. Always pair `connectedCallback()` and `disconnectedCallback()`.
