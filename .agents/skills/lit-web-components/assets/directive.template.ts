/**
 * Custom directive templates (Lit 3, TypeScript).
 * Prefer a plain function returning a template unless you need part access,
 * state across renders, or async updates.
 */
import {noChange, type ElementPart} from 'lit';
import {
  Directive,
  directive,
  PartType,
  type PartInfo,
} from 'lit/directive.js';
import {AsyncDirective} from 'lit/async-directive.js';

/** Sync, element-part directive: `<div ${autofocusOnce()}>`. */
class AutofocusOnceDirective extends Directive {
  private _done = false;

  constructor(partInfo: PartInfo) {
    super(partInfo);
    if (partInfo.type !== PartType.ELEMENT) {
      throw new Error('autofocusOnce() must be used in element position');
    }
  }

  /** Used for SSR / first render; element directives render nothing. */
  render() {
    return noChange;
  }

  override update(part: ElementPart) {
    if (!this._done) {
      this._done = true;
      queueMicrotask(() => (part.element as HTMLElement).focus());
    }
    return noChange;
  }
}
export const autofocusOnce = directive(AutofocusOnceDirective);

/**
 * Async directive: renders the latest value of an observable-like source.
 * Uses `unknown` because `directive()` erases class-level generics.
 */
interface Subscribable<T> {
  subscribe(next: (value: T) => void): {unsubscribe(): void};
}

class ObserveDirective extends AsyncDirective {
  private _source?: Subscribable<unknown>;
  private _subscription?: {unsubscribe(): void};

  render(source: Subscribable<unknown>) {
    if (source !== this._source) {
      this._unsubscribe();
      this._source = source;
      if (this.isConnected) this._subscribe(source);
    }
    return noChange;
  }

  private _subscribe(source: Subscribable<unknown>) {
    this._subscription = source.subscribe((value) => this.setValue(value));
  }

  private _unsubscribe() {
    this._subscription?.unsubscribe();
    this._subscription = undefined;
  }

  /** Release resources when the part is removed from the DOM. */
  protected override disconnected() {
    this._unsubscribe();
  }

  /** Re-acquire when the part is re-attached. */
  protected override reconnected() {
    if (this._source) this._subscribe(this._source);
  }
}
export const observe = directive(ObserveDirective);
