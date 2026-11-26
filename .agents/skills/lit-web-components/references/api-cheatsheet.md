# Lit API Cheatsheet

> Sources: https://lit.dev/docs/api/LitElement/, https://lit.dev/docs/api/ReactiveElement/, https://lit.dev/docs/api/misc/

`LitElement` extends `ReactiveElement`, adding `render()`, `renderOptions`, and `lit-html` template rendering inside `update()`. All exports below are from `'lit'` unless noted.

## Contents

- [Static Members (ReactiveElement and LitElement)](#static-members-reactiveelement-and-litelement)
- [Instance Properties and Methods](#instance-properties-and-methods)
- [Lifecycle and Update Methods](#lifecycle-and-update-methods)
- [Property and Attribute Configuration Types](#property-and-attribute-configuration-types)
- [RenderOptions](#renderoptions)
- [Misc Exports and Types](#misc-exports-and-types)
- [Common Customization Patterns](#common-customization-patterns)
- [Pitfalls](#pitfalls)

## Static Members (`ReactiveElement` and `LitElement`)

| Member | Type / Signature | Default / Behavior | Notes |
| :--- | :--- | :--- | :--- |
| `static properties` | `PropertyDeclarations` | `{}` | Map of reactive property names to `PropertyDeclaration` options |
| `static styles?` | `CSSResultGroup` | `undefined` | `css` tagged templates, `CSSStyleSheet`, or nested arrays |
| `static shadowRootOptions` | `ShadowRootInit` | `{mode: 'open'}` | Passed to `attachShadow()` in `createRenderRoot()` |
| `static observedAttributes` | `string[]` | Auto-generated | Derived from registered reactive properties (`attribute !== false`) |
| `static elementProperties` | `PropertyDeclarationMap` | Lazy on finalize | Memoized map of all properties including superclasses |
| `static elementStyles` | `CSSResultOrNative[]` | Lazy on finalize | Memoized deduplicated styles (last occurrence wins) |
| `static finalized` | `boolean` | `false` / `true` | Optimization flag preventing duplicate `finalize()` calls |
| `static finalize()` | `() => boolean` | — | Creates property accessors, finalizes styles and superclasses |
| `static finalizeStyles(styles?)` | `(styles?: CSSResultGroup) => CSSResultOrNative[]` | Deduplicates, keeps last | Override to integrate custom style systems |
| `static createProperty(name, options?)` | `(name: PropertyKey, options?: PropertyDeclaration) => void` | — | Defines accessor and stores `PropertyDeclaration`; call `super.createProperty` if overridden |
| `static getPropertyDescriptor(name, key, options)` | `(...) => PropertyDescriptor \| undefined` | — | Override to customize generated getter/setter |
| `static getPropertyOptions(name)` | `(name: PropertyKey) => PropertyDeclaration` | — | **Final** — do not override; returns options for `name` |
| `static addInitializer(initializer)` | `(initializer: Initializer) => void` | — | Per-constructor callback run during instance construction (for decorators) |
| `static enableWarning?` | `(warningKind: WarningKind) => void` | Dev mode only | Guard with `?.`, e.g. `MyElement.enableWarning?.('migration')` |
| `static disableWarning?` | `(warningKind: WarningKind) => void` | Dev mode only | Guard with `?.`, e.g. `ReactiveElement.disableWarning?.('change-in-update')` |
| `static enabledWarnings?` | `WarningKind[]` | Dev mode only | Read/set active dev-mode warning categories |

### CSP Nonce for Fallback `<style>` Tags

When `adoptedStyleSheets` is unsupported, Lit injects `<style>` tags. Set `window.litNonce = '<base64-value>'` in HTML before loading app code to satisfy `style-src 'nonce-...'`.

## Instance Properties and Methods

| Member | Type / Signature | Class | Notes |
| :--- | :--- | :--- | :--- |
| `readonly renderRoot` | `HTMLElement \| ShadowRoot` | `ReactiveElement` | Render target; defaults to open `shadowRoot` |
| `readonly renderOptions` | `RenderOptions` | `LitElement` | Options passed to `lit-html` `render()` |
| `hasUpdated` | `boolean` | `ReactiveElement` | `true` after first update; `renderRoot` not guaranteed before this |
| `isUpdatePending` | `boolean` | `ReactiveElement` | Read-only; `true` when an update has been requested |
| `updateComplete` | `Promise<boolean>` | `ReactiveElement` | Resolves `true` if no pending update, `false` if re-triggered; rejects on error |
| `createRenderRoot()` | `() => Element \| ShadowRoot` | `ReactiveElement` | Override (e.g. `return this;` for light DOM) |
| `addController(controller)` | `(c: ReactiveController) => void` | `ReactiveElement` | Registers controller; calls `hostConnected()` immediately if connected |
| `removeController(controller)` | `(c: ReactiveController) => void` | `ReactiveElement` | Unregisters controller |
| `enableUpdating(_requested)` | `(_requested: boolean) => void` | `ReactiveElement` | **Final** — do not override; triggers first update on connection |

## Lifecycle and Update Methods

| Method | Signature | Call `super`? | Notes |
| :--- | :--- | :--- | :--- |
| `connectedCallback()` | `(): void` | **Yes** | Creates `renderRoot`, applies styles, enables/resumes updates |
| `disconnectedCallback()` | `(): void` | **Yes** | Pauses reactive update cycle; clean up external listeners here |
| `attributeChangedCallback(name, _old, value)` | `(name: string, _old: string \| null, value: string \| null): void` | **Yes** | Syncs observed attribute changes to properties |
| `requestUpdate(name?, oldValue?, options?)` | `(name?: PropertyKey, oldValue?: unknown, options?: PropertyDeclaration): void` | If overridden | Schedules async update; pass `name, oldValue` in manual setters |
| `scheduleUpdate()` | `(): void \| Promise<unknown>` | **Yes** | Override to customize update timing (e.g. `requestAnimationFrame`) |
| `performUpdate()` | `(): void \| Promise<unknown>` | If overridden | Executes update cycle; call directly only to flush synchronously |
| `shouldUpdate(_changed)` | `(_changed: PropertyValues): boolean` | No | Default `true`; returning `false` skips `willUpdate`..`updated` |
| `willUpdate(_changed)` | `(_changed: PropertyValues): void` | No | Compute derived properties before `update()`; runs on server |
| `update(changed)` | `(changed: PropertyValues): void` | **Yes** | Reflects attributes; `LitElement` calls `render()` here |
| `render()` | `(): unknown` | No | `LitElement` only; returns `TemplateResult` or renderable; runs on server |
| `firstUpdated(_changed)` | `(_changed: PropertyValues): void` | No | Runs once after first DOM update; setting props triggers new cycle |
| `updated(_changed)` | `(_changed: PropertyValues): void` | No | Runs after every DOM update; setting props triggers new cycle |
| `getUpdateComplete()` | `(): Promise<boolean>` | **Yes** | Override point for `updateComplete`; `await super.getUpdateComplete()` first |

## Property and Attribute Configuration Types

### `PropertyDeclaration<Type, TypeHint>`

| Option | Type | Default | Behavior |
| :--- | :--- | :--- | :--- |
| `attribute` | `string \| boolean` | `true` (lowercased name) | `false` excludes from `observedAttributes`; string sets custom attribute name |
| `type` | `TypeHint` | `String` | Hint for `defaultConverter` (`String`, `Number`, `Boolean`, `Array`, `Object`) |
| `reflect` | `boolean` | `false` | Writes property changes back to attribute using `converter.toAttribute` |
| `useDefault` | `boolean` | `false` | With `reflect: true`, skips reflecting the initial default and resets to default when the attribute is removed (avoid on `Object`/`Array`) |
| `converter` | `AttributeConverter<Type, TypeHint>` | `defaultConverter` | Function `(val) => prop` or `{fromAttribute, toAttribute}` object |
| `hasChanged` | `(value: Type, oldValue: Type) => boolean` | `notEqual` (`!==` / `NaN`-safe) | Return `true` to trigger update when property is set |
| `state` | `boolean` | `false` | Marks internal private/protected state; sets `attribute: false` |
| `noAccessor` | `boolean` | `false` | Skips generating accessor; caller must invoke `requestUpdate(name, old)` |

### `ComplexAttributeConverter<Type, TypeHint>`

- `fromAttribute(value: string | null, type?: TypeHint): Type` — converts attribute string (or `null` when removed) to property value.
- `toAttribute(value: Type, type?: TypeHint): unknown` — converts property value to attribute value (returns `unknown` for Trusted Types compatibility).
- `PropertyDeclarations` — `{[key: string]: PropertyDeclaration}`.

## `RenderOptions`

Only options passed on the **first** `render()` call for a given `container` + `renderBefore` pair are respected for that root's lifetime.

| Option | Type | Default | Description |
| :--- | :--- | :--- | :--- |
| `host` | `object` | `undefined` | `this` value for declarative event listeners (typically the host component) |
| `renderBefore` | `ChildNode \| null` | `null` | DOM node before which content is inserted in `container` |
| `creationScope` | `{importNode: (node: Node, deep?: boolean) => Node}` | `document` | Node used to clone templates (controls `ownerDocument`) |
| `isConnected` | `boolean` | `true` | Initial connected state for `AsyncDirective`s; update later via `part.setConnected()` |

## Misc Exports and Types

| Export | Kind | Signature / Type | Purpose |
| :--- | :--- | :--- | :--- |
| `defaultConverter` | Value | `ComplexAttributeConverter` | Built-in converter for `String`, `Number`, `Boolean`, `Array`, `Object` |
| `notEqual` | Function | `(value: unknown, old: unknown) => boolean` | Default `hasChanged` implementation |
| `isServer` | Value | `boolean` | `true` in Node/SSR (requires `"node"` export condition), `false` in browser |
| `PropertyValues<T>` | Type | `T ? PropertyValueMap<T> : Map<PropertyKey, unknown>` | Typed `changedProperties` map (prefer over deprecated `PropertyValueMap`) |
| `HasChanged` | Type | `(value: unknown, old: unknown) => boolean` | Type for `hasChanged` option |
| `Initializer` | Type | `(element: ReactiveElement) => void` | Callback type for `static addInitializer()` |
| `HTMLTemplateResult` | Type | `TemplateResult<HTML_RESULT>` | Return type of `html\`...\`` |
| `CompiledTemplate` | Type | `{el?: HTMLTemplateElement; h: TrustedHTML; parts: TemplatePart[]}` | Pre-compiled template structure |
| `CompiledTemplateResult` | Type | `{values: unknown[]}` | Result referencing a `CompiledTemplate` |
| `TemplateInstance` | Class | `new TemplateInstance(template, parent)` | Updatable template instance holding `Part` references and `parentNode` |
| `RootPart` | Type | `ChildPart` (`type: 2`, `setConnected(bool)`, `startNode`, `endNode`, `parentNode`, `options`) | Top-level part returned by `render()`; call `part.setConnected(false)` before discarding |
| `DirectiveParent` | Type | — | Parent interface for directives |
| `Disconnectable` | Type | — | Interface for disconnectable directive/part trees |
| `ValueSanitizer` | Type | `(value: unknown) => unknown` | Sanitizer function for DOM sinks |
| `WarningKind` | Type | `'change-in-update' \| 'migration'` | Dev-mode warning category |
| `LitUnstable` / `ReactiveUnstable` / `Unstable` | Namespace | `{DebugLog}` | **Unstable (may change on patch releases)**: dev-mode `'lit-debug'` events via `window.emitLitDebugLogEvents = true` |

## Common Customization Patterns

### Light DOM and Closed Shadow Root

```ts
import {LitElement, html} from 'lit';
import {customElement} from 'lit/decorators.js';

@customElement('my-light-card')
export class MyLightCard extends LitElement {
  override createRenderRoot() {
    return this; // Render into light DOM instead of shadowRoot
  }
  override render() {
    // Note: <slot> and static styles do not work in light DOM.
    return html`<p>Rendered in light DOM</p>`;
  }
}
```

For a closed shadow root, keep default `createRenderRoot()` and set `static override shadowRootOptions: ShadowRootInit = {mode: 'closed'};`.

### Customizing Property Accessors and Options

```ts
import {LitElement, PropertyDeclaration} from 'lit';

export class MyBaseElement extends LitElement {
  static override createProperty(name: PropertyKey, options?: PropertyDeclaration) {
    super.createProperty(name, {...options, myOption: true} as PropertyDeclaration);
  }

  static override getPropertyDescriptor(
    name: PropertyKey,
    key: string | symbol,
    options: PropertyDeclaration,
  ): PropertyDescriptor | undefined {
    const desc = super.getPropertyDescriptor(name, key, options);
    const setter = desc?.set;
    if (!desc || !setter) return desc;
    return {
      get: desc.get,
      set(value: unknown) {
        setter.call(this, value);
      },
      configurable: true,
      enumerable: true,
    };
  }
}
```

> **Standard decorators note**: When using TC39 standard decorators instead of experimental decorators (`useDefineForClassFields: false`), reactive fields use `@property() accessor prop = ...;`.

## Pitfalls

- **Calling `enableWarning` / `disableWarning` without `?.`**: These static methods are stripped from production builds; always use `MyElement.disableWarning?.(...)`.
- **Using `PropertyValueMap` directly**: Deprecated; use `PropertyValues<this>` instead.
- **Overriding `getPropertyOptions()` or `enableUpdating()`**: Both are effectively final and must not be overridden; customize via `createProperty()` or `getPropertyDescriptor()`.
- **Passing `RenderOptions` on subsequent renders**: Only `RenderOptions` from the first `render(tpl, container, opts)` call take effect; `isConnected` changes later require `rootPart.setConnected(...)`.
- **Relying on `LitUnstable` / `ReactiveUnstable` / `Unstable` in production**: Unstable APIs may break on patch releases, and `window.emitLitDebugLogEvents` adds significant overhead.
