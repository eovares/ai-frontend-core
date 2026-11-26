/**
 * Component test template: Web Test Runner + @open-wc/testing (real browser).
 * Install: npm i -D @web/test-runner @web/dev-server-esbuild @open-wc/testing
 * Run:     npx web-test-runner "src/**/*.test.ts" --node-resolve
 *
 * Replace MyElement / my-element with the component under test.
 */
import {fixture, html, expect, oneEvent} from '@open-wc/testing';
import '../my-element.js';
import type {MyElement} from '../my-element.js';

describe('my-element', () => {
  it('renders the label', async () => {
    const el = await fixture<MyElement>(html`<my-element label="Name"></my-element>`);
    const label = el.shadowRoot!.querySelector('[part="label"]');
    expect(label?.textContent).to.contain('Name');
  });

  it('reflects the disabled property to an attribute', async () => {
    const el = await fixture<MyElement>(html`<my-element></my-element>`);
    el.disabled = true;
    await el.updateComplete;
    expect(el.hasAttribute('disabled')).to.be.true;
  });

  it('dispatches my-element-change on input', async () => {
    const el = await fixture<MyElement>(html`<my-element .items=${['a', 'b']}></my-element>`);
    const input = el.shadowRoot!.querySelector('input')!;
    setTimeout(() => {
      input.value = 'b';
      input.dispatchEvent(new Event('input'));
    });
    const event = await oneEvent(el, 'my-element-change');
    expect(event.detail).to.deep.equal({value: 'b'});
    expect(event.composed).to.be.true;
  });

  it('passes automated accessibility checks', async () => {
    const el = await fixture<MyElement>(html`<my-element label="Name"></my-element>`);
    await expect(el).to.be.accessible();
  });
});
