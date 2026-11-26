/**
 * Reactive controller template (Lit 3, TypeScript).
 * Encapsulates reusable stateful logic tied to a host's lifecycle.
 *
 * Usage in a component:
 *   private _size = new ResizeController(this);
 *   render() { return html`${this._size.width}px`; }
 */
import type {ReactiveController, ReactiveControllerHost} from 'lit';

export class ResizeController implements ReactiveController {
  width = 0;
  height = 0;

  private readonly _host: ReactiveControllerHost & Element;
  private _observer?: ResizeObserver;

  constructor(host: ReactiveControllerHost & Element) {
    this._host = host;
    host.addController(this);
  }

  /** Called when the host connects: acquire resources here. */
  hostConnected(): void {
    this._observer = new ResizeObserver(([entry]) => {
      const {width, height} = entry.contentRect;
      if (width !== this.width || height !== this.height) {
        this.width = width;
        this.height = height;
        this._host.requestUpdate();
      }
    });
    this._observer.observe(this._host);
  }

  /** Called when the host disconnects: release everything acquired in hostConnected. */
  hostDisconnected(): void {
    this._observer?.disconnect();
    this._observer = undefined;
  }
}
