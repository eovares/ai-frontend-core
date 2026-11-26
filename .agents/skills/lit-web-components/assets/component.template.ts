/**
 * Lit component template (Lit 3, TypeScript, experimental decorators).
 * Requires tsconfig: "experimentalDecorators": true, "useDefineForClassFields": false.
 *
 * Replace: MyElement / my-element / my-element-change and the sample API.
 */
import {LitElement, html, css, nothing, type PropertyValues} from 'lit';
import {customElement, property, state, query} from 'lit/decorators.js';

export interface MyElementChangeDetail {
  value: string;
}

/**
 * Short description of the component.
 *
 * @slot - Default slot content.
 * @slot icon - Optional leading icon.
 * @csspart label - The visible label.
 * @cssprop [--my-element-gap=8px] - Space between icon and label.
 * @fires my-element-change - When the user changes the value.
 */
@customElement('my-element')
export class MyElement extends LitElement {
  static override styles = css`
    :host {
      display: inline-flex;
      align-items: center;
      gap: var(--my-element-gap, 8px);
    }
    :host([hidden]) {
      display: none;
    }
    :host([disabled]) {
      opacity: 0.5;
      pointer-events: none;
    }
  `;

  /** Public API: inputs set by the owner. */
  @property() label = '';

  /** Reflected so it can be styled with :host([disabled]). */
  @property({type: Boolean, reflect: true}) disabled = false;

  /** Rich data: property-only, no attribute. Replace (never mutate) to update. */
  @property({attribute: false}) items: readonly string[] = [];

  /** Internal reactive state: not part of the public API. */
  @state() private _value = '';

  @query('input') private _input!: HTMLInputElement;

  /** Derive state before render; setting properties here does not trigger another update. */
  protected override willUpdate(changed: PropertyValues<this>): void {
    if (changed.has('items') && !this.items.includes(this._value)) {
      this._value = this.items[0] ?? '';
    }
  }

  /** Pure: return a template from current state; no side effects. */
  protected override render() {
    return html`
      <slot name="icon"></slot>
      <label part="label">
        ${this.label || nothing}
        <input
          .value=${this._value}
          ?disabled=${this.disabled}
          @input=${this._onInput}
        />
      </label>
      <slot></slot>
    `;
  }

  /** Public method example. */
  override focus(options?: FocusOptions): void {
    this._input?.focus(options);
  }

  private _onInput(event: Event): void {
    this._value = (event.target as HTMLInputElement).value;
    this.dispatchEvent(
      new CustomEvent<MyElementChangeDetail>('my-element-change', {
        detail: {value: this._value},
        bubbles: true,
        composed: true,
      }),
    );
  }
}

declare global {
  interface HTMLElementTagNameMap {
    'my-element': MyElement;
  }
  interface HTMLElementEventMap {
    'my-element-change': CustomEvent<MyElementChangeDetail>;
  }
}
