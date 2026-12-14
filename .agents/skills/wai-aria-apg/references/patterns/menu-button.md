<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/menu-button/ -->

# Menu Button Pattern

## About This Pattern

A menu button is a [button](https://www.w3.org/WAI/ARIA/apg/patterns/button/button-pattern.html) that opens a menu as described in the [Menu and Menubar Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/menu-and-menubar-pattern.html). It is often styled as a typical push button with a downward pointing arrow or triangle to hint that activating the button will display a menu.

## Examples

- [Action Menu Button Example Using aria-activedescendant](https://www.w3.org/WAI/ARIA/apg/patterns/menu-button/examples/menu-button-actions-active-descendant.html): A button that opens a menu of actions or commands where focus in the menu is managed using aria-activedescendant.
- [Action Menu Button Example Using element.focus()](https://www.w3.org/WAI/ARIA/apg/patterns/menu-button/examples/menu-button-actions.html): A menu button made from an HTML `button` element that opens a menu of actions or commands where focus in the menu is managed using `element.focus()`.
- [Navigation Menu Button](https://www.w3.org/WAI/ARIA/apg/patterns/menu-button/examples/menu-button-links.html): A menu button made from an HTML `a` element that opens a menu of items that behave as links.

## Keyboard Interaction

- With focus on the button:
  - `Enter`: opens the menu and places focus on the first menu item.
  - `Space`: Opens the menu and places focus on the first menu item.
  - (Optional) `Down Arrow`: opens the menu and moves focus to the first menu item.
  - (Optional) `Up Arrow`: opens the menu and moves focus to the last menu item.
- The keyboard behaviors needed after the menu is open are described in the [Menu and Menubar Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/menu-and-menubar-pattern.html).

## WAI-ARIA Roles, States, and Properties

- The element that opens the menu has role [button](https://www.w3.org/WAI/ARIA/apg/patterns/menu-button/#button).
- The element with role `button` has [aria-haspopup](https://www.w3.org/WAI/ARIA/apg/patterns/menu-button/#aria-haspopup) set to either `menu` or `true`.
- When the menu is displayed, the element with role `button` has [aria-expanded](https://www.w3.org/WAI/ARIA/apg/patterns/menu-button/#aria-expanded) set to `true`. When the menu is hidden, `aria-expanded` is set to `false`.
- The element that contains the menu items displayed by activating the button has role [menu](https://www.w3.org/WAI/ARIA/apg/patterns/menu-button/#menu).
- Optionally, the element with role `button` has a value specified for [aria-controls](https://www.w3.org/WAI/ARIA/apg/patterns/menu-button/#aria-controls) that refers to the element with role `menu`.
- Additional roles, states, and properties needed for the menu element are described in the [Menu and Menubar Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/menu-and-menubar-pattern.html).

---

## Pattern Examples

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/menu-button/examples/menu-button-actions-active-descendant/ -->

### Actions Menu Button Example Using aria-activedescendant

#### About This Example

This example demonstrates how the [Menu Button Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/menu-button-pattern.html) can be used to create a button that opens an actions menu. In this example, choosing an action from the menu will cause the chosen action to be displayed in the Last Action edit box.

This implementation manages focus in the menu as described in the section on [Managing Focus in Composites Using aria-activedescendant](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_focus_activedescendant).

Similar examples include:

- [Action Menu Button Example Using element.focus()](https://www.w3.org/WAI/ARIA/apg/patterns/menu-button/menu-button-actions.html): A button that opens a menu of actions or commands where focus in the menu is managed using `element.focus()`.
- [Navigation Menu Button](https://www.w3.org/WAI/ARIA/apg/patterns/menu-button/menu-button-links.html): A button that opens a menu of items that behave as links.

#### Example

Actions

- Action 1
- Action 2
- Action 3
- Action 4

Last Action:

#### Accessibility Features

1. A down arrow icon is included to help users understand that the button opens a menu.
2. To support operating system high contrast settings:
  - Because transparent borders are visible on some systems with operating system high contrast settings enabled, transparency cannot be used to create a visual difference between the element that is focused and other elements. Instead of using transparency, the focused element has a thicker border and less padding. When an element receives focus, its border changes from 1 to 3 pixels and padding is reduced by 2 pixels. When an element loses focus, its border changes from 3 pixels to 1 and padding is increased by 2 pixels.
  - Because background color and text color styles can be overridden by operating system high contrast settings, a border is used to ensure the button has a visible boundary when high contrast mode is enabled.
  - To ensure the arrow icons used to indicate the expanded or collapsed state have sufficient contrast with the background when high contrast settings invert colors, the CSS `currentcolor` value for the `fill` and `stroke` properties of the SVG `polygon` element is used to synchronize the color with text content. If specific colors are used to specify the `fill` and `stroke` properties, these colors will remain the same in high contrast mode, which could lead to insufficient contrast between the icon and the background or even make the icon invisible if its color matches the high contrast mode background.

#### Keyboard Support

##### Menu Button

| Key | Function |
| --- | --- |
| `Down Arrow` `Space` `Enter` | Opens `menu` and moves focus to first `menuitem` |
| `Up Arrow` | Opens `menu` and moves focus to last `menuitem` |

##### Menu

| Key | Function |
| --- | --- |
| `Enter` | Activates the menu item, causing the Last Action textbox to be updated. Closes the menu. Sets focus on the menu button |
| `Escape` | Closes the menu. Sets focus to the menu button. |
| `Up Arrow` | Moves focus to the previous menu item. If focus is on the first menu item, moves focus to the last menu item. |
| `Down Arrow` | Moves focus to the next menu item. If focus is on the last menu item, moves focus to the first menu item. |
| `Home` | Moves focus to the first menu item. |
| `End` | Moves focus to the last menu item. |
| `A-Z` `a-z` | Moves focus to the next menu item with a label that starts with the typed character if such an menu item exists. Otherwise, focus does not move. |

#### Role, Property, State, and Tabindex Attributes

##### Menu Button

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
|  | `aria-haspopup="true"` | `button` | Indicates the `button` element opens a menu. **NOTE:** While ARIA does not include a role specifically for menu buttons, most platform accessibility APIs include a menubutton role. Consequently, on such platforms, assistive technologies, such as screen readers, identify buttons that have `aria-haspopup` set to either `true` or `menu` as menu buttons. |
|  | `aria-controls="ID_REFERENCE"` | `button` | Refers to the menu element controlled by the menu button. Optional attribute: assistive technology users can operate the menu if not present. |
|  | `aria-expanded="false"` | `button` | Indicates the menu is not displayed and that activating the menu button opens the menu. |
|  | `aria-expanded="true"` | `button` | Indicates the menu is displayed and that activating the menu button closes the menu. |

##### Menu

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `menu` |  | `ul` | Identifies the `ul` element as a `menu`. |
|  | `aria-labelledby="ID_REFERENCE"` | `ul` | Refers to the element that contains the accessible name for the `menu`. The menu is labeled by the menu button. |
|  | `tabindex="-1"` | `ul` | Allows DOM focus to be set on the menu container with the JavaScript focus method. Dynamically added by the JavaScript. Note that users never perceive the menu container as focused. When the menu is open, only menu items are perceived as focused. |
|  | `aria-activedescendant="ID_REFERENCE"` | `ul` | Refers to the descendant `menuitem` element that is visually indicated as focused. The `ID_REFERENCE` value is updated when keys that move the focus indicator among menu items are pressed. Enables assistive technologies to know which element the application regards as focused while DOM focus remains on the `ul` element with role `menu`. For more information about this focus management technique, see [Managing Focus in Composites Using aria-activedescendant](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_focus_activedescendant). |
| `menuitem` |  | `li` | Identifies the `li` element as a `menuitem`. The text content of the `li` element provides the accessible name of the `menuitem`. |

#### Assistive Technology Support

[Learn how to interpret and use assistive technology support data](https://www.w3.org/WAI/ARIA/about/at-support-tables/at-support-tables.html)

#### JavaScript and CSS Source Code

- CSS: [menu-button-actions.css](https://www.w3.org/WAI/ARIA/apg/patterns/menu-button/css/menu-button-actions.css)
- JavaScript: [menu-button-actions-active-descendant.js](https://www.w3.org/WAI/ARIA/apg/patterns/menu-button/js/menu-button-actions-active-descendant.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/menu-button/examples/menu-button-actions/ -->

### Actions Menu Button Example Using `element.focus()`

#### About This Example

This example demonstrates how the [Menu Button Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/menu-button-pattern.html) can be used to create a button that opens an actions menu. In this example, choosing an action from the menu will cause the chosen action to be displayed in the Last Action edit box.

In this implementation, each item in the menu is made focusable by setting `tabindex="-1"` so the JavaScript can use `element.focus()` to set focus in response to events that trigger focus movement inside the menu. An alternative technique for managing focus movement among menu items is demonstrated in [the action menu button example that uses aria-activedescendant.](https://www.w3.org/WAI/ARIA/apg/patterns/menu-button/menu-button-actions-active-descendant.html)

Similar examples include:

- [Action Menu Button Example Using aria-activedescendant](https://www.w3.org/WAI/ARIA/apg/patterns/menu-button/menu-button-actions-active-descendant.html): A button that opens a menu of actions or commands where focus in the menu is managed using aria-activedescendant.
- [Navigation Menu Button](https://www.w3.org/WAI/ARIA/apg/patterns/menu-button/menu-button-links.html): A button that opens a menu of items that behave as links.

#### Example

Actions

- Action 1
- Action 2
- Action 3
- Action 4

Last Action:

#### Accessibility Features

1. A down arrow icon is included to help users understand that the button opens a menu.
2. To support operating system high contrast settings:
  - Because transparent borders are visible on some systems with operating system high contrast settings enabled, transparency cannot be used to create a visual difference between the element that is focused and other elements. Instead of using transparency, the focused element has a thicker border and less padding. When an element receives focus, its border changes from 1 to 3 pixels and padding is reduced by 2 pixels. When an element loses focus, its border changes from 3 pixels to 1 and padding is increased by 2 pixels.
  - Because background color and text color styles can be overridden by operating system high contrast settings, a border is used to ensure the button has a visible boundary when high contrast mode is enabled.
  - To ensure the arrow icons used to indicate the expanded or collapsed state have sufficient contrast with the background when high contrast settings invert colors, the CSS `currentcolor` value for the `fill` and `stroke` properties of the SVG `polygon` element is used to synchronize the color with text content. If specific colors are used to specify the `fill` and `stroke` properties, these colors will remain the same in high contrast mode, which could lead to insufficient contrast between the icon and the background or even make the icon invisible if its color matches the high contrast mode background.

#### Keyboard Support

##### Menu Button

| Key | Function |
| --- | --- |
| `Down Arrow` `Space` `Enter` | Opens `menu` and moves focus to first `menuitem` |
| `Up Arrow` | Opens `menu` and moves focus to last `menuitem` |

##### Menu

| Key | Function |
| --- | --- |
| `Enter` | Activates the menu item, causing the Last Action textbox to be updated. Closes the menu. Sets focus on the menu button. |
| `Escape` | Closes the menu. Sets focus to the menu button. |
| `Up Arrow` | Moves focus to the previous menu item. If focus is on the first menu item, moves focus to the last menu item. |
| `Down Arrow` | Moves focus to the next menu item. If focus is on the last menu item, moves focus to the first menu item. |
| `Home` | Moves focus to the first menu item. |
| `End` | Moves focus to the last menu item. |
| `A-Z` `a-z` | Moves focus to the next menu item with a label that starts with the typed character if such an menu item exists. Otherwise, focus does not move. |

#### Role, Property, State, and Tabindex Attributes

##### Menu Button

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
|  | `aria-haspopup="true"` | `button` | Indicates the `button` element opens a menu. **NOTE:** While ARIA does not include a role specifically for menu buttons, most platform accessibility APIs include a menubutton role. Consequently, on such platforms, assistive technologies, such as screen readers, identify buttons that have `aria-haspopup` set to either `true` or `menu` as menu buttons. |
|  | `aria-controls="ID_REFERENCE"` | `button` | Refers to the menu element controlled by the menu button. Optional attribute: assistive technology users can operate the menu if not present. |
|  | `aria-expanded="false"` | `button` | Indicates the menu is not displayed and that activating the menu button opens the menu. |
|  | `aria-expanded="true"` | `button` | Indicates the menu is displayed and that activating the menu button closes the menu. |

##### Menu

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `menu` |  | `ul` | Identifies the `ul` element as a `menu`. |
|  | `aria-labelledby="ID_REFERENCE"` | `ul` | Refers to the element that contains the accessible name for the `menu`. The menu is labeled by the menu button. |
| `menuitem` |  | `li` | Identifies the `li` element as a `menuitem`. The text content of the `li` element provides the accessible name of the `menuitem`. |
|  | `tabindex="-1"` | `li` | Allows DOM focus to be set on the menu item with the JavaScript focus method. Dynamically added by the JavaScript. |

#### Assistive Technology Support

[Learn how to interpret and use assistive technology support data](https://www.w3.org/WAI/ARIA/about/at-support-tables/at-support-tables.html)

#### JavaScript and CSS Source Code

- CSS: [menu-button-actions.css](https://www.w3.org/WAI/ARIA/apg/patterns/menu-button/css/menu-button-actions.css)
- JavaScript: [menu-button-actions.js](https://www.w3.org/WAI/ARIA/apg/patterns/menu-button/js/menu-button-actions.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/menu-button/examples/menu-button-links/ -->

### Navigation Menu Button Example

#### About This Example

This example demonstrates the [Menu Button Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/menu-button-pattern.html) for a button that displays a menu of link targets. The menu items are made from HTML links, so they maintain their HTML link behaviors. That is, activating a menuitem loads the link target, and the browser's link context menu and associated actions are available.

In this implementation, an HTML `button` element reveals a menu structure made with an HTML `ul` element. The `menuitem` role is on the HTML `a` element contained by each `li` element so link behaviors are available when focus is set on the menu item. Another reason for applying the `menuitem` role to the `a` element instead of the `li` element is that the semantics of descendants of `menuitem` elements are not exposed in the accessibility tree. That is, an item in a menu can only be a `menuitem` because accessibility APIs do not enable assistive technologies to render elements contained inside of an item in a menu. For a more detailed description of this constraint, see [Roles That Automatically Hide Semantics by Making Their Descendants Presentational](https://www.w3.org/WAI/ARIA/practices/hiding-semantics/hiding-semantics-practice.html#children_presentational).

Similar examples include:

- [Action Menu Button Example Using element.focus()](https://www.w3.org/WAI/ARIA/apg/patterns/menu-button/menu-button-actions.html): A button that opens a menu of actions or commands where focus in the menu is managed using `element.focus()`.
- [Action Menu Button Example Using aria-activedescendant](https://www.w3.org/WAI/ARIA/apg/patterns/menu-button/menu-button-actions-active-descendant.html): A button that opens a menu of actions or commands where focus in the menu is managed using aria-activedescendant.

#### Example

WAI-ARIA Quick Links

- [W3C Home Page](https://www.w3.org/)
- [W3C Web Accessibility Initiative](https://www.w3.org/standards/webdesign/accessibility)
- [Accessible Rich Internet Application Specification](https://www.w3.org/TR/wai-aria/)
- [WAI-ARIA Authoring Practices](https://www.w3.org/TR/wai-aria-practices/)
- [WAI-ARIA Implementation Guide](https://www.w3.org/TR/wai-aria-implementation/)
- [Accessible Name and Description](https://www.w3.org/TR/accname-aam-1.1/)

#### Accessibility Features

1. A down arrow icon is included to help users understand that the button opens a menu.
2. To support operating system high contrast settings:
  - Because transparent borders are visible on some systems with operating system high contrast settings enabled, transparency cannot be used to create a visual difference between the element that is focused and other elements. Instead of using transparency, the focused element has a thicker border and less padding. When an element receives focus, its border changes from 1 to 3 pixels and padding is reduced by 2 pixels. When an element loses focus, its border changes from 3 pixels to 1 and padding is increased by 2 pixels.
  - Because background color and text color styles can be overridden by operating system high contrast settings, a border is used to ensure the button has a visible boundary when high contrast mode is enabled.
  - To ensure the arrow icons used to indicate the expanded or collapsed state have sufficient contrast with the background when high contrast settings invert colors, the CSS `currentcolor` value for the `fill` and `stroke` properties of the SVG `polygon` element is used to synchronize the color with text content. If specific colors are used to specify the `fill` and `stroke` properties, these colors will remain the same in high contrast mode, which could lead to insufficient contrast between the icon and the background or even make the icon invisible if its color matches the high contrast mode background.

#### Keyboard Support

##### Menu Button

| Key | Function |
| --- | --- |
| `Down Arrow` `Space` `Enter` | Opens `menu` and moves focus to first `menuitem` |
| `Up Arrow` | Opens `menu` and moves focus to last `menuitem` |

##### Menu

| Key | Function |
| --- | --- |
| `Space` `Enter` | Activates the menu item, which is equivalent to activating the link element from which the menu item is made. |
| `Escape` | Closes the menu. Sets focus to the menu button. |
| `Up Arrow` | Moves focus to the previous menu item. If focus is on the first menu item, moves focus to the last menu item. |
| `Down Arrow` | Moves focus to the next menu item. If focus is on the last menu item, moves focus to the first menu item. |
| `Home` | Moves focus to the first menu item. |
| `End` | Moves focus to the last menu item. |
| `A-Z` `a-z` | Moves focus to the next menu item with a label that starts with the typed character if such an menu item exists. Otherwise, focus does not move. |

#### Role, Property, State, and Tabindex Attributes

##### Menu Button

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
|  | `aria-haspopup="true"` | `button` | Indicates the button opens a menu. **NOTE:** While ARIA does not include a role specifically for menu buttons, most platform accessibility APIs include a menubutton role. Consequently, on such platforms, assistive technologies, such as screen readers, identify buttons that have `aria-haspopup` set to either `true` or `menu` as menu buttons. |
|  | `aria-controls="ID_REFERENCE"` | `button` | Refers to the menu element controlled by the menu button. Optional attribute: assistive technology users can operate the menu if not present. |
|  | `aria-expanded="false"` | `button` | Indicates the menu is not displayed and that activating the menu button opens the menu. |
|  | `aria-expanded="true"` | `button` | Indicates the menu is displayed and that activating the menu button closes the menu. |

###### Note

The label for the button is provided by the text content of the `button` element.

##### Menu

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `menu` |  | `ul` | Identifies the `ul` element as a `menu`. |
|  | `aria-labelledby="ID_REFERENCE"` | `ul` | Refers to the element that contains the accessible name for the `menu`. The menu is labeled by the menu button. |
| `none` |  | `li` | Hides the implied `listitem` role of the `li` element from assistive technologies. For more details, see [Hiding Semantics with the `presentation` Role](https://www.w3.org/WAI/ARIA/practices/hiding-semantics/hiding-semantics-practice.html). |
| `menuitem` |  | `a` | Identifies the element as a `menuitem`. The text content of the `a` element provides the accessible name of the `menuitem`. |
|  | `tabindex="-1"` | `a` | removes the `a` element from the page tab sequence but keeps it focusable with JavaScript. |

#### Assistive Technology Support

[Learn how to interpret and use assistive technology support data](https://www.w3.org/WAI/ARIA/about/at-support-tables/at-support-tables.html)

#### JavaScript and CSS Source Code

- CSS: [menu-button-links.css](https://www.w3.org/WAI/ARIA/apg/patterns/menu-button/css/menu-button-links.css)
- JavaScript: [menu-button-links.js](https://www.w3.org/WAI/ARIA/apg/patterns/menu-button/js/menu-button-links.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```
