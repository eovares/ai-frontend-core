# Web Platform Foundations

> Sources: https://developer.mozilla.org/en-US/docs/Web/API/Web_components, https://developer.mozilla.org/en-US/docs/Web/API/Web_components/Using_custom_elements, https://developer.mozilla.org/en-US/docs/Web/API/Web_components/Using_shadow_DOM, https://developer.mozilla.org/en-US/docs/Web/API/Web_components/Using_templates_and_slots

## Contents

- [Custom Elements](#custom-elements)
- [Lifecycle Callbacks & Observed Attributes](#lifecycle-callbacks--observed-attributes)
- [Shadow DOM](#shadow-dom)
- [Templates and Slots](#templates-and-slots)
- [Pitfalls](#pitfalls)

## Custom Elements

Custom elements extend `HTMLElement` (or a specific built-in element interface) and register with a `CustomElementRegistry`.

| Feature | Autonomous Custom Element | Customized Built-in Element |
| :--- | :--- | :--- |
| Base class | `HTMLElement` (or `LitElement`) | Built-in interface (`HTMLParagraphElement`, etc.) |
| Registration | `customElements.define('my-el', MyEl)` | `customElements.define('my-p', MyP, {extends: 'p'})` |
| HTML usage | `<my-el></my-el>` | `<p is="my-p"></p>` |
| Browser support | All modern browsers | Not supported in Safari (no plans to implement) |
| Lit support | Supported (`LitElement` extends `HTMLElement`) | Not supported |

### Naming, Registration, and TypeScript Mapping

- **Tag names**: Must start with a lowercase ASCII letter and contain at least one hyphen (`-`).
- **Global registry**: `window.customElements.define(name, constructor)`.
- **Lit mapping**: `@customElement('my-card')` calls `customElements.define('my-card', MyCard)`. Always augment `HTMLElementTagNameMap` so `document.createElement('my-card')` and `querySelector('my-card')` return the typed class.

```ts
import {LitElement, html} from 'lit';
import {customElement} from 'lit/decorators.js';

@customElement('my-badge')
export class MyBadge extends LitElement {
  render() {
    return html`<slot></slot>`;
  }
}

declare global {
  interface HTMLElementTagNameMap {
    'my-badge': MyBadge;
  }
}
```

### Scoped Custom Element Registries

To avoid global tag name collisions across libraries, create a scoped `CustomElementRegistry` for a specific `ShadowRoot`:

- `const registry = new CustomElementRegistry();`
- Register elements with `registry.define('my-btn', MyBtn)` — passing `{extends: ...}` throws `NotSupportedError` `DOMException`.
- Attach at creation via `host.attachShadow({mode: 'open', customElementRegistry: registry})`, or defer by passing `customElementRegistry: null` and calling `registry.initialize(shadow)` later.
- For Declarative Shadow DOM, add `shadowrootcustomelementregistry` to `<template shadowrootmode="open">` to leave `customElementRegistry` as `null` until `registry.initialize(shadow)` runs.

### Custom States (`ElementInternals`)

Autonomous custom elements can expose internal states to CSS via `attachInternals()` and `CustomStateSet`:

```ts
import {LitElement, html, css} from 'lit';
import {customElement} from 'lit/decorators.js';

@customElement('my-panel')
export class MyPanel extends LitElement {
  static styles = css`
    :host(:state(collapsed)) .body {
      display: none;
    }
  `;

  private _internals = this.attachInternals();

  get collapsed(): boolean {
    return this._internals.states.has('collapsed');
  }
  set collapsed(value: boolean) {
    if (value) {
      this._internals.states.add('collapsed');
    } else {
      this._internals.states.delete('collapsed');
    }
  }

  render() {
    return html`<div class="body"><slot></slot></div>`;
  }
}
```

External CSS matches this with `my-panel:state(collapsed)` or `my-panel::part(header):state(collapsed)`. Customized built-in elements do not support custom states.

## Lifecycle Callbacks & Observed Attributes

| Callback | When Invoked | Lit Mapping & Rules |
| :--- | :--- | :--- |
| `constructor()` | Element created or upgraded | Call `super()` first. Do not read/set attributes or children here. |
| `connectedCallback()` | Added to document DOM | `super.connectedCallback()` starts Lit's reactive update cycle. Setup listeners/observers here. |
| `disconnectedCallback()` | Removed from document DOM | `super.disconnectedCallback()` pauses updates. Clean up external listeners/timers here. |
| `connectedMoveCallback()` | Moved via `Element.moveBefore()` | Runs *instead of* `disconnectedCallback` + `connectedCallback` to preserve state. `Node.insertBefore()` still fires disconnect + connect. |
| `adoptedCallback()` | Moved to a new `Document` | Standard DOM callback; override if cross-document adoption matters. |
| `attributeChangedCallback(name, oldVal, newVal)` | Observed attribute added, changed, or removed | `LitElement` auto-generates `static observedAttributes` from `@property()` declarations (unless `attribute: false`) and converts strings to typed properties. |

- `attributeChangedCallback` also runs during initial HTML parsing if an observed attribute is present in markup.
- **Decorator syntax**: Experimental decorators (recommended by Lit with `useDefineForClassFields: false`) use `@property() size = 100;`. With standard TC39 decorators, use `@property() accessor size = 100;`.

```ts
import {LitElement, html} from 'lit';
import {customElement, property} from 'lit/decorators.js';

@customElement('my-box')
export class MyBox extends LitElement {
  // Maps to observedAttributes: ['size'] and attributeChangedCallback
  @property({type: Number}) size = 100;

  private _onResize = () => { /* handle window resize */ };

  connectedCallback() {
    super.connectedCallback();
    window.addEventListener('resize', this._onResize);
  }

  disconnectedCallback() {
    super.disconnectedCallback();
    window.removeEventListener('resize', this._onResize);
  }

  render() {
    return html`<div style="width:${this.size}px">${this.size}px</div>`;
  }
}
```

## Shadow DOM

Shadow DOM attaches an encapsulated DOM subtree (`ShadowRoot`) to a shadow host element, separated from the outer document by a shadow boundary.

### Modes and Encapsulation

| Aspect | Behavior |
| :--- | :--- |
| `mode: 'open'` | `host.shadowRoot` returns the `ShadowRoot`. Default for `LitElement` (`createRenderRoot()`). |
| `mode: 'closed'` | `host.shadowRoot` returns `null`. Not a security boundary (can be bypassed by scripts/extensions). |
| DOM / JS | `document.querySelectorAll()` does not match nodes inside a shadow tree. |
| CSS | Outer document styles do not pierce into shadow DOM; shadow styles do not leak out. |
| Events | Events with `composed: true` cross the shadow boundary. `event.composedPath()` omits nodes inside `closed` shadow roots. |
| `lang` & `dir` | Shadow tree inherits `lang` and `dir` from the shadow host. Slotted elements inherit `lang`/`:dir()` from their light DOM parent, while CSS `direction` inherits through the flattened tree. |

### Declarative Shadow DOM (DSD)

HTML can attach a shadow root during parsing without JavaScript using `<template shadowrootmode="open">` (or `"closed"`):

```html
<my-card>
  <template shadowrootmode="open" shadowrootdelegatesfocus>
    <style>:host { display: block; }</style>
    <slot></slot>
  </template>
  <p>Light DOM content</p>
</my-card>
```

Optional `<template>` attributes: `shadowrootclonable`, `shadowrootdelegatesfocus`, `shadowrootslotassignment="manual"`, `shadowrootcustomelementregistry`. The browser replaces `<template>` with the `#shadow-root` on parse.

### Styling Shadow DOM

Platform options for styling a shadow root:
1. **Constructable stylesheets**: `const sheet = new CSSStyleSheet(); sheet.replaceSync('...'); shadow.adoptedStyleSheets = [sheet];` — parsed once and shared across instances.
2. **`<style>` element**: Scoped to that shadow root (modern browsers deduplicate identical `<style>` text, though `<link rel="stylesheet">` inside shadow DOM does not block paint and can cause FOUC).

**Lit mapping**: `static styles = css\`...\`` compiles to `CSSResult` and uses `adoptedStyleSheets` where supported (falling back to `<style>`), sharing one parsed stylesheet across all instances of the component.

| Selector | Scope | Purpose |
| :--- | :--- | :--- |
| `:host` | Inside shadow CSS | Selects the shadow host element itself. |
| `:host(selector)` | Inside shadow CSS | Selects the host only if it matches `selector` (e.g. `:host([disabled])`). |
| `:host-context(selector)` | Inside shadow CSS | Selects the host if any ancestor matches `selector`. |
| `::part(name)` | Outer CSS | Styles an element inside shadow DOM that has `part="name"`. |
| `::slotted(selector)` | Inside shadow CSS | Styles top-level light DOM elements assigned to a `<slot>`. |

```ts
import {LitElement, html, css} from 'lit';
import {customElement, property} from 'lit/decorators.js';

@customElement('my-button')
export class MyButton extends LitElement {
  static styles = css`
    :host {
      display: inline-block;
    }
    :host([disabled]) {
      opacity: 0.5;
      pointer-events: none;
    }
  `;

  @property({type: Boolean, reflect: true}) disabled = false;

  render() {
    return html`<button part="control"><slot></slot></button>`;
  }
}
```

## Templates and Slots

### `<template>` vs. Lit `html`

- Native `<template>` (`HTMLTemplateElement`) holds inert HTML in `template.content`, cloned via `document.importNode(template.content, true)`.
- Lit replaces manual `<template>` cloning with tagged `html\`...\`` templates: Lit parses the static HTML structure once per template literal callsite, caches it in a `<template>`, and updates only dynamic expression bindings on re-render.

### Slots, Named Slots, and Manual Assignment

- **Default (unnamed) slot**: `<slot></slot>` receives all light DOM child nodes without a `slot` attribute.
- **Named slot**: `<slot name="title">` receives light DOM elements with `slot="title"`. Multiple elements can target the same slot; if two `<slot>` elements share a `name`, all matching elements go to the first slot.
- **Fallback content**: Children inside `<slot>Fallback</slot>` render when no light DOM nodes are assigned.
- **Manual slot assignment**: Set `attachShadow({mode: 'open', slotAssignment: 'manual'})` (or `shadowrootslotassignment="manual"`) and call `slot.assign(...nodes)` to assign elements dynamically without `slot` attributes.

### `slotchange`, `assignedElements()`, and `::slotted()`

- `slotchange` fires on an `HTMLSlotElement` when its assigned nodes change (initial assignment or light DOM mutations).
- `slot.assignedElements({flatten: true})` / `slot.assignedNodes({flatten: true})` inspect slotted content; `element.assignedSlot` returns the target `<slot>`.
- `::slotted(selector)` only matches the **top-level** slotted element, never its descendants (`::slotted(div p)` is invalid).

```ts
import {LitElement, html, css} from 'lit';
import {customElement} from 'lit/decorators.js';

@customElement('my-card')
export class MyCard extends LitElement {
  static styles = css`
    ::slotted([slot='header']) {
      font-weight: bold;
    }
  `;

  private _onSlotChange(e: Event) {
    const slot = e.target as HTMLSlotElement;
    const count = slot.assignedElements({flatten: true}).length;
    // react to assigned element count
  }

  render() {
    return html`
      <header><slot name="header">Untitled</slot></header>
      <main><slot @slotchange=${this._onSlotChange}></slot></main>
    `;
  }
}
```

## Pitfalls

- **Skipping `super` calls**: Omitting `super()` in `constructor()` throws; omitting `super.connectedCallback()` or `super.disconnectedCallback()` in `LitElement` breaks Lit's reactive update scheduling and cleanup.
- **Reading attributes or children in `constructor()`**: Attributes and light DOM children are not guaranteed to exist when `constructor()` runs (e.g., `document.createElement` or parser timing). Read them in `connectedCallback()` or Lit's `firstUpdated()`.
- **Using customized built-ins (`extends` / `is="..."`)**: Safari does not support `is`, scoped registries throw `NotSupportedError` for `extends`, and `LitElement` only supports autonomous elements. Use autonomous custom elements wrapping native elements in shadow DOM instead.
- **Forgetting `observedAttributes` or disabling attribute reflection**: In vanilla custom elements, `attributeChangedCallback` never fires unless the lowercase attribute name is in `static observedAttributes`. In Lit, `@property({attribute: false})` disables attribute observation.
- **Invalid `::slotted()` descendant selectors**: `::slotted(.card .title)` matches nothing; `::slotted()` accepts only a single compound selector for the direct slotted node (e.g., `::slotted(.card)`).
- **Using `<link rel="stylesheet">` in shadow DOM**: External `<link>` tags inside a shadow root do not block paint and cause FOUC. Use Lit's `static styles = css\`...\`` (backed by `adoptedStyleSheets`).
- **Assuming `insertBefore()` triggers `connectedMoveCallback()`**: Only `Element.moveBefore()` invokes `connectedMoveCallback()` without disconnecting/reconnecting; `Node.insertBefore()` and `appendChild()` still fire `disconnectedCallback()` then `connectedCallback()`.
- **Relying on `mode: 'closed'` or forgetting `composed: true`**: `mode: 'closed'` is encapsulation, not security. Custom events dispatched inside shadow DOM stop at the shadow boundary unless created with `composed: true`.
