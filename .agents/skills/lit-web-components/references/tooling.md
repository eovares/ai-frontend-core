# Lit Tooling & Workflows

> Sources: https://lit.dev/docs/, https://github.com/lit/lit#readme, https://lit.dev/docs/getting-started/, https://lit.dev/docs/tools/overview/, https://lit.dev/docs/tools/requirements/, https://lit.dev/docs/tools/development/, https://lit.dev/docs/tools/testing/, https://lit.dev/docs/tools/publishing/, https://lit.dev/docs/tools/production/, https://lit.dev/docs/tools/starter-kits/, https://lit.dev/docs/tools/adding-lit/

## Contents

- [Lit Packages Overview](#lit-packages-overview)
- [Requirements & Browser Support](#requirements--browser-support)
- [Getting Started & Project Setup](#getting-started--project-setup)
- [Development Workflow](#development-workflow)
- [Testing](#testing)
- [Publishing Component Libraries (npm)](#publishing-component-libraries-npm)
- [Building Applications for Production](#building-applications-for-production)
- [Server-Side Rendering (SSR)](#server-side-rendering-ssr)
- [Pitfalls](#pitfalls)

## Lit Packages Overview

| Category | Package | Purpose |
| :--- | :--- | :--- |
| Core | `lit` | Primary user-facing package; re-exports `lit-html` and `lit-element` |
| Core | `lit-element` | `LitElement` web component base class |
| Core | `lit-html` | Declarative tagged-template rendering library |
| Core | `@lit/reactive-element` | Low-level reactive attribute/property lifecycle base class |
| Add-on | `@lit/localize`, `@lit/localize-tools` | Runtime localization library and extraction/build CLI |
| Add-on | `@lit/react` | React wrapper for web components |
| Add-on | `@lit/task` | Reactive controller for async tasks |
| Add-on | `@lit/context` | Context protocol for passing data across element trees via events |
| Labs | `@lit-labs/ssr`, `@lit-labs/ssr-client` | *Labs: API may change.* Server-side rendering and client hydration |
| Labs | `@lit-labs/eleventy-plugin-lit`, `@lit-labs/ssr-react`, `@lit-labs/nextjs` | *Labs: API may change.* Framework/SSG SSR integrations |
| Labs | `@lit-labs/router`, `@lit-labs/motion`, `@lit-labs/virtualizer` | *Labs: API may change.* Routing, animation directives, virtual scrolling |
| Labs | `@lit-labs/observers`, `@lit-labs/signals`, `@lit-labs/preact-signals` | *Labs: API may change.* Platform observer controllers and Signals integrations |
| Labs | `@lit-labs/scoped-registry-mixin`, `@lit-labs/testing`, `@lit-labs/compiler` | *Labs: API may change.* Scoped registry mixin, test helpers, template compiler |

## Requirements & Browser Support

Lit 3 is published as **ES2021** using **bare module specifiers** (e.g., `import {html} from 'lit';`) and modern DOM APIs (`<template>`, custom elements, shadow DOM, `ParentNode`).

- **Modern browsers** (current Chromium, Safari, Firefox; two prior major versions for Chromium/Safari; Firefox ESR): natively support ES2021 and Web Components. Tooling only needs to resolve bare module specifiers (or use native import maps).
- **Legacy browsers** (IE11, Classic Edge): **Lit 3 is not tested or supported** on IE11 or Classic Edge due to non-standard DOM behavior. Use Lit 2 with transpilation and polyfills if IE11/Classic Edge support is required.

## Getting Started & Project Setup

### Install via npm (Recommended)

```sh
npm i lit
```

Import from `lit` and `lit/decorators.js`:

```ts
import {LitElement, html, css} from 'lit';
import {customElement, property} from 'lit/decorators.js';

@customElement('my-element')
export class MyElement extends LitElement {
  static styles = css`:host { display: block; }`;
  @property() name = 'World';

  render() {
    return html`<p>Hello, ${this.name}!</p>`;
  }
}

declare global {
  interface HTMLElementTagNameMap {
    'my-element': MyElement;
  }
}
```

### Pre-Built CDN Bundles (No-npm Workflows Only)

Use CDN bundles only when avoiding npm/build tools; do **not** mix CDN bundles with npm installs (prevents deduplication and bloats payloads):

- Core bundle (`lit` main exports): `https://cdn.jsdelivr.net/gh/lit/dist@3/core/lit-core.min.js`
- All bundle (`core` + most subpaths; `lit/static-html.js` `html`/`svg` aliased to `staticHtml`/`staticSvg`): `https://cdn.jsdelivr.net/gh/lit/dist@3/all/lit-all.min.js`

### TypeScript Starter Kit

`lit-starter-ts` (`https://github.com/lit/lit-element-starter-ts`, not on npm) scaffolds a publishable TypeScript component with Web Dev Server, ESLint + `lit-analyzer`, Web Test Runner, and `web-component-analyzer` + Eleventy docs:

- Source component: `src/my-element.ts`; tests: `src/test/my-element_test.ts`.
- Scripts: `npm run build`, `npm run build:watch`, `npm run serve`, `npm run clean`.
- Alternative app scaffolder: Open WC project generator (`npm init @open-wc`).

### Adding Lit to an Existing Project

Install `lit`, define a component anywhere (e.g., `lib/components/my-element.ts`), import the module for its side-effect registration, and render `<my-element></my-element>` in plain HTML (`<script type="module">`), JSX (lowercase custom tag), or any framework template.

## Development Workflow

### TypeScript Configuration

Lit works with `tsc`, Rollup/Vite TypeScript plugins, Webpack, and `esbuild`. Key `tsconfig.json` flags for Lit 3 libraries/apps: `"target": "es2021"`, `"module": "es2015"` (or `"esnext"`), `"moduleResolution": "node"` (or `"bundler"`), `"declaration": true`, `"experimentalDecorators": true`, and `"useDefineForClassFields": false` (required when `target >= es2022` with experimental decorators; omit `experimentalDecorators` and use `accessor` if adopting standard decorators).

### Dev vs. Production Builds & Runtime Warnings

Lit packages expose `"development"` and default (production) builds via Node `exports` conditions. The default is **production** (aggressively minified). Opt into **development** builds in dev tools:

- Optional warning categories: `'migration'` (Lit 2 migration, **off** by default) and `'change-in-update'` (mutating reactive state during update, **on** by default).
- Guard calls with optional chaining (`?.`) because `disableWarning`/`enableWarning` do not exist in production builds:

```ts
import {LitElement, ReactiveElement} from 'lit';

ReactiveElement.disableWarning?.('migration');
LitElement.disableWarning?.('change-in-update');
MyElement.disableWarning?.('change-in-update');
```

Or per class:

```ts
class MyElement extends LitElement {
  static enabledWarnings = ['migration'];
}
```

- **Multiple versions of Lit warning**: triggered in dev mode when multiple versions or duplicate copies of `lit-html`, `lit-element`, or `@lit/reactive-element` load. Inspect `window.litElementVersions`, `window.reactiveElementVersions`, and `window.litHtmlVersions` in the browser console; trace with `npm ls <pkg>` and resolve with `npm dedupe` or hoisting direct dependencies.

### Local Dev Servers (Bare Module Resolution)

Browsers cannot resolve bare specifiers like `'lit'` without import maps or a dev server:

- **Web Dev Server** (`npm i -D @web/dev-server`):

```js
// web-dev-server.config.js
export default {
  open: true,
  watch: true,
  appIndex: 'index.html',
  nodeResolve: {
    exportConditions: ['development'],
  },
};
```

- **Vite**: resolves bare specifiers and TypeScript out of the box and supports export conditions.
- **Legacy dev server support**: add `@web/dev-server-legacy` with `legacyPlugin` placed **last** in `plugins`, enabling `polyfills: { webcomponents: true, custom: [{ name: 'lit-polyfill-support', path: 'node_modules/lit/polyfill-support.js', test: "!('attachShadow' in Element.prototype)", module: false }] }`.

### Linting, Formatting, and IDE Plugins

- **ESLint**: use `eslint-plugin-lit` (Lit template HTML checks and Lit-specific rules) and `eslint-plugin-wc` (Web Components best practices).
- **IDE / Template Type-Checking**: `lit-plugin` (VS Code) and `ts-lit-plugin` (TypeScript compiler plugin) / `lit-analyzer` provide template syntax highlighting, type checking, code completion, hover docs, jump-to-definition, and quick fixes.
- **Formatting**: Prettier or another JS/TS formatter.

## Testing

Lit components rely on real browser APIs (custom elements, shadow DOM, rendering). **Run tests in a real browser**, not in Node with DOM shims (e.g., jsdom).

### Web Test Runner + `@open-wc/testing`

Web Test Runner (`@web/test-runner`) is designed for ES modules, bare specifiers, and browser-native Web Components:

```ts
import {expect, fixture, html} from '@open-wc/testing';
import '../my-element.js';
import type {MyElement} from '../my-element.js';

describe('my-element', () => {
  it('renders with default name', async () => {
    const el = await fixture<MyElement>(html`<my-element></my-element>`);
    expect(el.shadowRoot?.textContent).to.include('Hello, World!');
  });
});
```

For legacy browser testing in `web-test-runner.config.js`, install `@web/dev-server-legacy` and append `legacyPlugin` **last**:

```js
import {legacyPlugin} from '@web/dev-server-legacy';

export default {
  plugins: [
    // Must be last
    legacyPlugin({
      polyfills: {
        webcomponents: true,
        custom: [
          {
            name: 'lit-polyfill-support',
            path: 'node_modules/lit/polyfill-support.js',
            test: "!('attachShadow' in Element.prototype)",
            module: false,
          },
        ],
      },
    }),
  ],
};
```

### Alternative Browser Runners

- **WebdriverIO**: `npm init wdio@latest ./` (choose *Component or Unit Testing - in the browser* + *Lit*); supports mocking, coverage, and Shadow DOM queries.
- **Vitest Browser Mode** and **Playwright**: viable modern browser-based alternatives for component and E2E testing.

## Publishing Component Libraries (npm)

1. **Publish standard ES2021 ES modules + `.d.ts` types**: compile TypeScript, decorators, and non-standard syntax to ES2021, but do **not** down-level to ES5 (consumers can transpile down if needed).
2. **Do not bundle, minify, or pre-optimize**: bundling prevents npm from deduplicating `lit` across packages and blocks app-level optimizations. Keep any CDN bundles separate from the npm package.
3. **Do not import polyfills** in library modules: polyfills are an application concern. Put polyfills in `devDependencies` only if needed for local tests/demos.
4. **Include `.js` file extensions in import specifiers** (e.g., `'./my-child.js'`) for import map compatibility.
5. **Self-define elements and export classes**: call `@customElement('my-element')` or `customElements.define()` in the defining module, export the class for subclassing/future scoped registries, and augment `HTMLElementTagNameMap`.
6. **Generate `custom-elements.json`**: produce a Custom Elements Manifest (e.g., via `web-component-analyzer` or `@custom-elements-manifest/analyzer`) for IDE/docs/framework tooling.

Recommended `package.json` fields:

```json
{
  "type": "module",
  "main": "my-element.js",
  "module": "my-element.js",
  "types": "my-element.d.ts",
  "exports": {
    ".": {
      "types": "./my-element.d.ts",
      "default": "./my-element.js"
    }
  }
}
```

## Building Applications for Production

Recommended app optimizations: bundle modules, minify JS with Terser (`ecma: 2021, module: true`), minify HTML inside tagged template literals (`rollup-plugin-minify-html-literals` or `minify-html-literals-loader`), hash static assets, and serve with gzip/brotli.

### Rollup Configuration (Modern-Only Build)

```sh
npm i -D rollup @web/rollup-plugin-html @web/rollup-plugin-copy \
  @rollup/plugin-node-resolve @rollup/plugin-terser \
  rollup-plugin-minify-html-literals rollup-plugin-summary
```

```js
// rollup.config.js
import html from '@web/rollup-plugin-html';
import {copy} from '@web/rollup-plugin-copy';
import resolve from '@rollup/plugin-node-resolve';
import {terser} from '@rollup/plugin-terser';
import minifyHTML from 'rollup-plugin-minify-html-literals';
import summary from 'rollup-plugin-summary';

export default {
  plugins: [
    html({input: 'index.html'}),
    resolve(),
    minifyHTML(),
    terser({ecma: 2021, module: true, warnings: true}),
    summary(),
    copy({patterns: ['images/**/*']}),
  ],
  output: {dir: 'build'},
  preserveEntrySignatures: 'strict',
};
```

Vite (built on Rollup) is also a common choice for application bundling. For older browsers requiring Web Components polyfills, load `@webcomponents/webcomponentsjs` alongside `lit/polyfill-support.js` (note: Lit 3 does not support IE11 or Classic Edge).

## Server-Side Rendering (SSR)

- `@lit-labs/ssr` (*Labs: API may change*): renders Lit templates and components on the server using Declarative Shadow DOM.
- `@lit-labs/ssr-client` (*Labs: API may change*): client-side hydration support modules for server-rendered Lit components.
- Framework/SSG integrations (*Labs: API may change*): `@lit-labs/eleventy-plugin-lit`, `@lit-labs/ssr-react`, `@lit-labs/nextjs`.

## Pitfalls

- **`useDefineForClassFields: true` with experimental decorators**: breaks `@property()` and `@state()` reactivity by overwriting prototype accessors with class field definitions. Always set `"useDefineForClassFields": false` when using `experimentalDecorators: true` (or switch to standard decorators with `accessor`).
- **Calling `ReactiveElement.disableWarning()` without `?.`**: throws `TypeError` in production builds where warning helpers are stripped. Always use `ReactiveElement.disableWarning?.(...)`.
- **Shipping the development build (or missing dev warnings locally)**: default `exports` resolves to the minified production build. Pass `exportConditions: ['development']` in dev server/bundler dev configs, and never enable it in production builds.
- **Bundling or importing polyfills in published npm libraries**: causes duplicate `lit` copies (triggering `Multiple versions of Lit loaded`) and breaks consumer bundle optimization. Publish unbundled ES2021 modules + `.d.ts` files.
- **Omitting `.js` extensions in relative imports**: bloats browser import maps and breaks native ESM resolution. Always write `import './my-child.js';` even in TypeScript sources.
- **Testing Lit components in Node/jsdom**: misses real Shadow DOM, custom element upgrade timing, and CSS/slot behavior. Use a real browser runner (Web Test Runner, WebdriverIO, Vitest browser mode, or Playwright).
- **Placing `legacyPlugin` before other plugins in WDS/WTR**: breaks module/polyfill injection. Always place `legacyPlugin(...)` last in the `plugins` array.
