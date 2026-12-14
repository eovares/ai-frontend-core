<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/switch/ -->

# Switch Pattern

## About This Pattern

A [switch](https://www.w3.org/WAI/ARIA/apg/patterns/switch/#switch) is an input widget that allows users to choose one of two values: on or off. Switches are similar to [checkboxes](https://www.w3.org/WAI/ARIA/apg/patterns/checkbox/checkbox-pattern.html) and [toggle buttons](https://www.w3.org/WAI/ARIA/apg/patterns/button/button-pattern.html), which can also serve as binary inputs. One difference, however, is that switches can only be used for binary input while checkboxes and toggle buttons allow implementations the option of supporting a third middle state. Checkboxes can be checked or not checked and can optionally also allow for a partially checked state. Toggle buttons can be pressed or not pressed and can optionally allow for a partially pressed state.

Since switch, checkbox, and toggle button all offer binary input, they are often functionally interchangeable. Choose the role that best matches both the visual design and semantics of the user interface. For instance, there are some circumstances where the semantics of on or off would be easier for assistive technology users to understand than the semantics of checked or unchecked, and vice versa. Consider a widget for turning lights on or off. In this case, screen reader output of Lights switch on is more user friendly than Lights checkbox checked. However, if the same input were in a group of inputs labeled Which of the following must be included in your pre-takeoff procedures?, Lights checkbox checked would make more sense.

**Important:** it is critical the label on a switch does not change when its state changes.

## Examples

- [Switch Example](https://www.w3.org/WAI/ARIA/apg/patterns/switch/examples/switch.html): A switch based on a `div` element that turns a notification preference on and off.
- [Switch Example Using HTML Button](https://www.w3.org/WAI/ARIA/apg/patterns/switch/examples/switch-button.html): A group of 2 switches based on HTML `button` elements that turn lights on and off.
- [Switch Example Using HTML Checkbox Input](https://www.w3.org/WAI/ARIA/apg/patterns/switch/examples/switch-checkbox.html): A group of 2 switches based on HTML `input[type="checkbox"]` elements that turn accessibility preferences on and off.

## Keyboard Interaction

- `Space`: When focus is on the switch, changes the state of the switch.
- `Enter` (Optional): When focus is on the switch, changes the state of the switch.

## WAI-ARIA Roles, States, and Properties

- The switch has role [switch](https://www.w3.org/WAI/ARIA/apg/patterns/switch/#switch).
- The switch has an accessible label provided by one of the following:
  - Visible text content contained within the element with role `switch`.
  - A visible label referenced by the value of [aria-labelledby](https://www.w3.org/WAI/ARIA/apg/patterns/switch/#aria-labelledby) set on the element with role `switch`.
  - [aria-label](https://www.w3.org/WAI/ARIA/apg/patterns/switch/#aria-label) set on the element with role `switch`.
- When `on`, the switch element has state [aria-checked](https://www.w3.org/WAI/ARIA/apg/patterns/switch/#aria-checked) set to `true`.
- When `off`, the switch element has state [aria-checked](https://www.w3.org/WAI/ARIA/apg/patterns/switch/#aria-checked) set to `false`.
- If the switch element is an HTML `input[type="checkbox"]`, it uses the HTML `checked` attribute instead of the `aria-checked` property.
- If a set of switches is presented as a logical group with a visible label, either:
  - The switches are included in an element with role [group](https://www.w3.org/WAI/ARIA/apg/patterns/switch/#group) that has the property [aria-labelledby](https://www.w3.org/WAI/ARIA/apg/patterns/switch/#aria-labelledby) set to the ID of the element containing the group label.
  - The set is contained in an HTML `fieldset` and the label for the set is contained in an HTML `legend` element.
- If the presentation includes additional descriptive static text relevant to a switch or switch group, the switch or switch group has the property [aria-describedby](https://www.w3.org/WAI/ARIA/apg/patterns/switch/#aria-describedby) set to the ID of the element containing the description.

---

## Pattern Examples

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/switch/examples/switch-button/ -->

### Switch Example Using HTML Button

#### About This Example

This example illustrates implementing the [Switch Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/switch-pattern.html) with an HTML `button` as a switch element and using an `SVG` element to provide graphical rendering of switch states. It also demonstrates using the `group` role to present multiple switches in a labeled group.

Similar examples include:

- [Switch Example](https://www.w3.org/WAI/ARIA/apg/patterns/switch/switch.html): A switch based on a `div` element that turns a notification preference on and off.
- [Switch Example Using HTML Checkbox Input](https://www.w3.org/WAI/ARIA/apg/patterns/switch/switch-checkbox.html): A group of 2 switches based on HTML `input[type="checkbox"]` elements that turn accessibility preferences on and off.

#### Example

##### Environmental Controls

Living Room Lights On Off Outdoor Lights On Off

#### Accessibility Features

- To help assistive technology users understand that the Environmental Controls are a group of two switches, the switches are wrapped in a `group` labeled by the heading that labels the set of switches.
- To make understanding the state of the switch easier for users with visual or cognitive disabilities, a text equivalent of the state (on or off) is displayed adjacent to the graphical state indicator. CSS attribute selectors ensure the label displayed is synchronized with the value of the `aria-checked` attribute. 
 **NOTE:** To prevent redundant announcement of the state by screen readers, the text indicators of state are hidden from assistive technologies with `aria-hidden`.
- Spacing, stroke widths, and fill are important to ensure the graphical states will be visible and discernible to people with visual impairments, including when browser or operating system high contrast settings are enabled:
  - To make the graphical representation of the state of a switch readily perceivable, two pixel stroke width is used for the switch state container and a solid color is used to fill the rectangles indicating the on and off states.
  - To ensure users can perceive the difference between the container and the rectangles used to indicate the state of the switch, there are two pixels of space between the container border and the rectangles.
- To enhance perceivability when operating the switches, visual keyboard focus and hover are styled using the CSS `:hover` and `:focus` pseudo-classes:
  - To make it easier to perceive focus and the relationship between a label and its associated switch, focus creates a border around both the switch and the label and also changes the background color.
  - To make it easier to perceive that clicking either the label or switch will activate the switch, the hover indicator is the same as the focus indicator.
  - To help people with visual impairments identify the switch as an interactive element, the cursor is changed to a pointer when hovering over the switch.
- To ensure the SVG graphics have sufficient contrast with the background when high contrast settings invert colors, the CSS `currentcolor` value for the `stroke` and `fill` properties is used to synchronize the colors with text content. If specific colors were used to specify the `stroke` and `fill` properties, the color of these elements would remain the same in high contrast mode, which could lead to insufficient contrast between them and their background or even make them invisible if their color were to match the high contrast mode background. The `fill-opacity` of the container `rect` is set to zero for the background color of the page to provide the contrasting color to the `stroke` and `fill` colors. 
 NOTE: The SVG elements need to set the CSS `forced-color-adjust` property to `auto` for some browsers to support the `currentcolor` value.

#### Keyboard Support

| Key | Function |
| --- | --- |
| `Tab` | Moves keyboard focus to the `switch`. |
| `Space`, `Enter` | Toggle switch between on and off. |

#### Role, Property, State, and Tabindex Attributes

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `switch` |  | `button` | Identifies the `button` element as a `switch`. |
|  | `aria-checked="false"` | `button` | Indicates the `switch` is off. CSS attribute selectors (e.g. `[aria-checked="false"]`) are used to synchronize the visual states with the value of the `aria-checked` attribute. |
|  | `aria-checked="true"` | `button` | Indicates the `switch` is on. CSS attribute selectors (e.g. `[aria-checked="true"]`) are used to synchronize the visual states with the value of the `aria-checked` attribute. |
|  | `aria-hidden="true"` | `span.on` and `span.off` | Removes the strings on and off that appear to the right of the switch from the accessible name of the switch. These strings are included only for enhancing visual comprehension of the state; element states are not permitted in accessible names. |
|  |  | `h3` | Provides a grouping label for the group of switches. |
| `group` |  | `div` | Identifies the `div` element as a `group` container for the switches. |
|  | `aria-labelledby` | `div` | References the `h3` element to define the accessible name for the group of switches. |

#### Assistive Technology Support

[Learn how to interpret and use assistive technology support data](https://www.w3.org/WAI/ARIA/about/at-support-tables/at-support-tables.html)

#### JavaScript and CSS Source Code

- CSS: [switch-button.css](https://www.w3.org/WAI/ARIA/apg/patterns/switch/css/switch-button.css)
- JavaScript: [switch-button.js](https://www.w3.org/WAI/ARIA/apg/patterns/switch/js/switch-button.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/switch/examples/switch-checkbox/ -->

### Switch Example Using HTML Checkbox Input

#### About This Example

This example illustrates implementing the [Switch Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/switch-pattern.html) with an HTML `input[type="checkbox"]` as the switch element and using CSS borders to provide graphical rendering of switch states. It also demonstrates using the HTML `fieldset` and `legend` elements to present multiple switches in a labeled group.

Similar examples include:

- [Switch Example](https://www.w3.org/WAI/ARIA/apg/patterns/switch/switch.html): A switch based on a `div` element that turns a notification preference on and off.
- [Switch Example Using HTML Button](https://www.w3.org/WAI/ARIA/apg/patterns/switch/switch-button.html): A group of 2 switches based on HTML `button` elements that turn lights on and off.

#### Example

Accessibility Preferences Reduced motion On Off Show captions On Off

#### Accessibility Features

- To help assistive technology users understand that each switch belongs to a set of switches related to Accessibility Preferences, the switches are wrapped in a `fieldset` element labeled with a `legend` element.
- To make understanding the state of the switch easier for users with visual or cognitive disabilities, a text equivalent of the state (on or off) is displayed adjacent to the graphical state indicator. CSS attribute selectors ensure the label displayed is synchronized with the value of the `input`. 
 **NOTE:** To prevent redundant announcement of the state by screen readers, the text indicators of state are hidden from assistive technologies with `aria-hidden`.
- Spacing, border widths and fill are important to ensure the graphical states are visible and discernible to people with visual impairments, including when browser or operating system high contrast settings are enabled:
  - To make the graphical representation of the state of a switch readily perceivable, two pixel borders are used for the switch state container and a solid color is used for the fill of the circles indicating the on and off states.
  - To ensure users can perceive the difference between the container and the circles used to indicate the state of the switch, there are two pixels of space between the container border and the circles.
- To enhance perceivability when operating the switches, visual keyboard focus and hover are styled using the CSS `:hover` pseudo-class and `onfocus` and `onblur` event handlers:
  - To make it easier to perceive focus and the relationship between a label and its associated switch, focus creates a border around both the switch and the label and also changes the background color.
  - To make it easier to perceive that clicking either the label or switch will activate the switch, the hover indicator is the same as the focus indicator.
  - To help people with visual impairments identify the switch as an interactive element, the cursor is changed to a pointer when hovering over the switch.
  - Note: Because transparent borders are visible on some systems with operating system high contrast settings enabled, transparency cannot be used to create a visual difference between the element that is focused and other elements. Instead of using transparency, the focused element has a thicker border and less padding. When an element receives focus, its border changes from zero to two pixels and padding is reduced by two pixels. When an element loses focus, its border changes from two pixels to zero and padding is increased by two pixels.

#### Keyboard Support

| Key | Function |
| --- | --- |
| `Tab` | Moves keyboard focus to the `switch`. |
| `Space` | Toggles the state of the switch between on and off. |

#### Role, Property, State, and Tabindex Attributes

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `switch` |  | `input[type="checkbox"]` | Identifies the element as an ARIA `switch`. The accessible name is defined using the `label` element. |
|  | `aria-hidden="true"` | `span.on` and `span.off` | Removes the strings on and off that appear to the right of the switch from the accessible name of the switch. These strings are included only for enhancing visual comprehension of the state; element states are not permitted in accessible names. |

#### JavaScript and CSS Source Code

- CSS: [switch-checkbox.css](https://www.w3.org/WAI/ARIA/apg/patterns/switch/css/switch-checkbox.css)
- JavaScript: [switch-checkbox.js](https://www.w3.org/WAI/ARIA/apg/patterns/switch/js/switch-checkbox.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/switch/examples/switch/ -->

### Switch Example

#### About This Example

This example illustrates implementation of the [Switch Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/switch-pattern.html) for a notification preferences control. It uses a `div` element for the switch and CSS borders to provide graphical rendering of switch states.

Similar examples include:

- [Switch Example Using HTML Button](https://www.w3.org/WAI/ARIA/apg/patterns/switch/switch-button.html): A group of 2 switches based on HTML `button` elements that turn lights on and off.
- [Switch Example Using HTML Checkbox Input](https://www.w3.org/WAI/ARIA/apg/patterns/switch/switch-checkbox.html): A group of 2 switches based on HTML `input[type="checkbox"]` elements that turn accessibility preferences on and off.

#### Example

Notifications OnOff

#### Accessibility Features

- To make understanding the state of the switch easier for users with visual or cognitive disabilities, a text equivalent of the state (on or off) is displayed adjacent to the graphical state indicator. CSS attribute selectors ensure the label displayed is synchronized with the value of the `aria-checked` attribute. 
 **NOTE:** To prevent redundant announcement of the state by screen readers, the text indicators of state are hidden from assistive technologies with `aria-hidden`.
- Spacing, border widths and fill are important to ensure the graphical states are visible and discernible to people with visual impairments, including when browser or operating system high contrast settings are enabled:
  - To make the graphical representation of the state of a switch readily perceivable, two pixel borders are used for the switch state container and a solid color is used for the fill of the circles indicating the on and off states.
  - To ensure users can perceive the difference between the container and the circles used to indicate the state of the switch, there are two pixels of space between the container border and the circles.
- To enhance perceivability when operating the switches, visual keyboard focus and hover are styled using the CSS `:hover` and `:focus` pseudo-classes:
  - To make it easier to perceive focus and the relationship between a label and its associated switch, focus creates a border around both the switch and the label and also changes the background color.
  - To make it easier to perceive that clicking either the label or switch will activate the switch, the hover indicator is the same as the focus indicator.
  - To help people with visual impairments identify the switch as an interactive element, the cursor is changed to a pointer when hovering over the switch.
  - Note: Because transparent borders are visible on some systems with operating system high contrast settings enabled, transparency cannot be used to create a visual difference between the element that is focused and other elements. Instead of using transparency, the focused element has a thicker border and less padding. When an element receives focus, its border changes from zero to two pixels and padding is reduced by two pixels. When an element loses focus, its border changes from two pixels to two and padding is increased by two pixels.

#### Keyboard Support

| Key | Function |
| --- | --- |
| `Tab` | Moves keyboard focus to the `switch`. |
| `Space` `Enter` | Toggle switch between on and off. |

#### Role, Property, State, and Tabindex Attributes

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `switch` |  | `div` | Identifies the `div` element as a `switch`. |
|  | `tabindex="0"` | `div` | Includes the switch in the page `Tab` sequence. |
|  | `aria-checked="false"` | `div` | Indicates the `switch` is off. CSS attribute selectors (e.g. `[aria-checked="false"]`) are used to synchronize the visual states with the value of the `aria-checked` attribute. |
|  | `aria-checked="true"` | `div` | Indicates the `switch` is on. CSS attribute selectors (e.g. `[aria-checked="true"]`) are used to synchronize the visual states with the value of the `aria-checked` attribute. |
|  | `aria-hidden="true"` | `span.on` and `span.off` | Removes the strings on and off that appear to the right of the switch from the accessible name of the switch. These strings are included only for enhancing visual comprehension of the state; element states are not permitted in accessible names. |

#### Assistive Technology Support

[Learn how to interpret and use assistive technology support data](https://www.w3.org/WAI/ARIA/about/at-support-tables/at-support-tables.html)

#### JavaScript and CSS Source Code

- CSS: [switch.css](https://www.w3.org/WAI/ARIA/apg/patterns/switch/css/switch.css)
- JavaScript: [switch.js](https://www.w3.org/WAI/ARIA/apg/patterns/switch/js/switch.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```
