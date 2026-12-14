<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/button/ -->

# Button Pattern

## About This Pattern

A [button](https://www.w3.org/WAI/ARIA/apg/patterns/button/#button) is a widget that enables users to trigger an action or event, such as submitting a form, opening a dialog, canceling an action, or performing a delete operation. A common convention for informing users that a button launches a dialog is to append "…" (ellipsis) to the button label, e.g., "Save as…".

In addition to the ordinary button widget, WAI-ARIA supports 2 other types of buttons:

- Toggle button: A two-state button that can be either off (not pressed) or on (pressed). To tell assistive technologies that a button is a toggle button, specify a value for the attribute [aria-pressed](https://www.w3.org/WAI/ARIA/apg/patterns/button/#aria-pressed). For example, a button labelled mute in an audio player could indicate that sound is muted by setting the pressed state true. **Important:** it is critical the label on a toggle does not change when its state changes. In this example, when the pressed state is true, the label remains "Mute" so a screen reader would say something like "Mute toggle button pressed". Alternatively, if the design were to call for the button label to change from "Mute" to "Unmute," the aria-pressed attribute would not be needed.
- Menu button: as described in the [menu button pattern](https://www.w3.org/WAI/ARIA/apg/patterns/menu-button/menu-button-pattern.html), a button is revealed to assistive technologies as a menu button if it has the property [aria-haspopup](https://www.w3.org/WAI/ARIA/apg/patterns/button/#aria-haspopup) set to either `menu` or `true`.

### Note

The types of actions performed by buttons are distinctly different from the function of a link (see [link pattern](https://www.w3.org/WAI/ARIA/apg/patterns/link/link-pattern.html)). It is important that both the appearance and role of a widget match the function it provides. Nevertheless, elements occasionally have the visual style of a link but perform the action of a button. In such cases, giving the element role `button` helps assistive technology users understand the function of the element. However, a better solution is to adjust the visual design so it matches the function and ARIA role.

## Examples

- [Button Examples](https://www.w3.org/WAI/ARIA/apg/patterns/button/examples/button.html): Examples of clickable HTML `div` and `span` elements made into accessible command and toggle buttons.
- [Button Examples (IDL)](https://www.w3.org/WAI/ARIA/apg/patterns/button/examples/button_idl.html): Examples of clickable HTML `div` and `span` elements made into accessible command and toggle buttons. This example uses the [IDL Interface](https://www.w3.org/WAI/ARIA/apg/patterns/button/#idl-interface).

## Keyboard Interaction

When the button has focus:

- `Space`: Activates the button.
- `Enter`: Activates the button.
- Following button activation, focus is set depending on the type of action the button performs. For example:
  - If activating the button opens a dialog, the focus moves inside the dialog. (see [dialog pattern](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/dialog-modal-pattern.html))
  - If activating the button closes a dialog, focus typically returns to the button that opened the dialog unless the function performed in the dialog context logically leads to a different element. For example, activating a cancel button in a dialog returns focus to the button that opened the dialog. However, if the dialog were confirming the action of deleting the page from which it was opened, the focus would logically move to a new context.
  - If activating the button does not dismiss the current context, then focus typically remains on the button after activation, e.g., an Apply or Recalculate button.
  - If the button action indicates a context change, such as move to next step in a wizard or add another search criteria, then it is often appropriate to move focus to the starting point for that action.
  - If the button is activated with a shortcut key, the focus usually remains in the context from which the shortcut key was activated. For example, if `Alt` + `U` were assigned to an "Up" button that moves the currently focused item in a list one position higher in the list, pressing `Alt` + `U` when the focus is in the list would not move the focus from the list.

## WAI-ARIA Roles, States, and Properties

- The button has role of [button](https://www.w3.org/WAI/ARIA/apg/patterns/button/#button).
- The `button` has an accessible label. By default, the accessible name is computed from any text content inside the button element. However, it can also be provided with [aria-labelledby](https://www.w3.org/WAI/ARIA/apg/patterns/button/#aria-labelledby) or [aria-label](https://www.w3.org/WAI/ARIA/apg/patterns/button/#aria-label).
- If a description of the button's function is present, the button element has [aria-describedby](https://www.w3.org/WAI/ARIA/apg/patterns/button/#aria-describedby) set to the ID of the element containing the description.
- When the action associated with a button is unavailable, the button has [aria-disabled](https://www.w3.org/WAI/ARIA/apg/patterns/button/#aria-disabled) set to `true`.
- If the button is a toggle button, it has an [aria-pressed](https://www.w3.org/WAI/ARIA/apg/patterns/button/#aria-pressed) state. When the button is toggled on, the value of this state is `true`, and when toggled off, the state is `false`.

---

## Pattern Examples

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/button/examples/button/ -->

### Button Examples

#### About This Example

The following command and toggle button examples demonstrate the [Button Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/button-pattern.html).

Similar examples include:

- [Navigation Menu Button](https://www.w3.org/WAI/ARIA/apg/menu-button/examples/menu-button-links.html): A button that opens a menu of items that behave as links.
- [Action Menu Button Example Using `element.focus()`](https://www.w3.org/WAI/ARIA/apg/menu-button/examples/menu-button-actions.html): A button that opens a menu of actions or commands where focus in the menu is managed using `element.focus()`.
- [Action Menu Button Example Using `aria-activedescendant`](https://www.w3.org/WAI/ARIA/apg/menu-button/examples/menu-button-actions-active-descendant.html): A button that opens a menu of actions or commands where focus in the menu is managed using `aria-activedescendant`.

#### Example

This Print action button uses a `div` element.

Print Page

This Mute toggle button uses an `a` element.

Mute

#### Keyboard Support

| Key | Function |
| --- | --- |
| `Enter` | Activates the button. |
| `Space` | Activates the button. |

#### Role, Property, State, and Tabindex Attributes

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `button` |  | `div`, `a` | Identifies the element as a `button` widget. Accessible name for the button is defined by the text content of the element. |
|  | `tabindex="0"` | `div`, `a` | Includes the element in the tab sequence. Needed on the `a` element because it does not have a `href` attribute. |
|  | `aria-pressed="false"` | `a` | Identifies the button as a toggle button. Indicates the toggle button is not pressed. |
|  | `aria-pressed="true"` | `a` | Identifies the button as a toggle button. Indicates the toggle button is pressed. |

#### Assistive Technology Support

[Learn how to interpret and use assistive technology support data](https://www.w3.org/WAI/ARIA/about/at-support-tables/at-support-tables.html)

##### Command Button

##### Toggle Button

#### JavaScript and CSS Source Code

- CSS: [button.css](https://www.w3.org/WAI/ARIA/apg/patterns/button/css/button.css)
- JavaScript: [button.js](https://www.w3.org/WAI/ARIA/apg/patterns/button/js/button.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/button/examples/button_idl/ -->

### Button Examples (IDL Version)

#### About This example

The following examples of the [Button Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/button-pattern.html) demonstrate a new JavaScript syntax for coding ARIA attributes.

The JavaScript for the example buttons on this page uses the [IDL Interface defined in ARIA 1.2](https://www.w3.org/WAI/ARIA/apg/patterns/button/examples/button_idl/#idl-interface). The purpose of these examples is to illustrate how to use ARIA Attribute Reflection and provide a test case for browser and assistive technology interoperability. Specifically, the `role` and `ariaPressed` attributes are accessed using dot notation instead of `setAttribute()` and `getAttribute()`. In all other respects, these examples are identical to the [Button Examples](https://www.w3.org/WAI/ARIA/apg/patterns/button/button.html).

#### Example

##### Important

This example is coded using syntax that was not introduced until version 1.2 of the ARIA specification. When using a [browser that does not yet provide support for ARIA attribute reflection](https://github.com/w3c/aria-practices/issues/1692), the buttons will not be styled correctly.

This Print action button uses a `div` element.

Print Page

This Mute toggle button uses an `a` element.

Mute

#### Keyboard Support

| Key | Function |
| --- | --- |
| `Enter` | Activates the button. |
| `Space` | Activates the button. |

#### Role, Property, State, and Tabindex Attributes

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `button` |  | `div`, `a` | Set in javascript with `element.role = 'button';`. Identifies the element as a `button` widget. Accessible name for the button is defined by the text content of the element. |
|  | `tabindex="0"` | `div`, `a` | Includes the element in the tab sequence. Needed on the `a` element because it does not have a `href` attribute. |
|  | `aria-pressed="false"` | `a` | Set in javascript with `button.ariaPressed = 'false';`. Identifies the button as a toggle button. Indicates the toggle button is not pressed. |
|  | `aria-pressed="true"` | `a` | Set in javascript with `button.ariaPressed = 'true';`. Identifies the button as a toggle button. Indicates the toggle button is pressed. |
|  | `aria-hidden="true"` | `svg` | Excludes SVG from accessible name calculation for the button. |

#### JavaScript and CSS Source Code

- CSS: [button.css](https://www.w3.org/WAI/ARIA/apg/patterns/button/css/button.css)
- JavaScript: [button_idl.js](https://www.w3.org/WAI/ARIA/apg/patterns/button/js/button_idl.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```
