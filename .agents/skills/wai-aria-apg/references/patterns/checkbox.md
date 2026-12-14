<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/checkbox/ -->

# Checkbox Pattern

## About This Pattern

WAI-ARIA supports two types of [checkbox](https://www.w3.org/WAI/ARIA/apg/patterns/checkbox/#checkbox) widgets: dual-state checkboxes toggle between two choices -- checked and not checked -- and tri-state checkboxes, which allow an additional third state known as partially checked.

One common use of a tri-state checkbox can be found in software installers where a single tri-state checkbox is used to represent and control the state of an entire group of install options. And, each option in the group can be individually turned on or off with a dual state checkbox.

- If all options in the group are checked, the overall state is represented by the tri-state checkbox displaying as checked.
- If some of the options in the group are checked, the overall state is represented with the tri-state checkbox displaying as partially checked.
- If none of the options in the group are checked, the overall state of the group is represented with the tri-state checkbox displaying as not checked.

The user can use the tri-state checkbox to change all options in the group with a single action:

- Checking the overall checkbox checks all options in the group.
- Unchecking the overall checkbox will uncheck all options in the group.
- And, In some implementations, the system may remember which options were checked the last time the overall status was partially checked. If this feature is provided, activating the overall checkbox a third time recreates that partially checked state where only some options in the group are checked.

## Examples

- [Checkbox (Two-State) Example](https://www.w3.org/WAI/ARIA/apg/patterns/checkbox/examples/checkbox.html): Demonstrates a simple 2-state checkbox.
- [Checkbox (Mixed-State) Example](https://www.w3.org/WAI/ARIA/apg/patterns/checkbox/examples/checkbox-mixed.html): Demonstrates a checkbox that uses the mixed value for aria-checked to reflect and control checked states within a group of two-state HTML checkboxes contained in an HTML `fieldset`.

## Keyboard Interaction

When the checkbox has focus, pressing the `Space` key changes the state of the checkbox.

## WAI-ARIA Roles, States, and Properties

- The checkbox has role [checkbox](https://www.w3.org/WAI/ARIA/apg/patterns/checkbox/#checkbox).
- The checkbox has an accessible label provided by one of the following:
  - Visible text content contained within the element with role `checkbox`.
  - A visible label referenced by the value of [aria-labelledby](https://www.w3.org/WAI/ARIA/apg/patterns/checkbox/#aria-labelledby) set on the element with role `checkbox`.
  - [aria-label](https://www.w3.org/WAI/ARIA/apg/patterns/checkbox/#aria-label) set on the element with role `checkbox`.
- When checked, the checkbox element has state [aria-checked](https://www.w3.org/WAI/ARIA/apg/patterns/checkbox/#aria-checked) set to `true`.
- When not checked, it has state [aria-checked](https://www.w3.org/WAI/ARIA/apg/patterns/checkbox/#aria-checked) set to `false`.
- When partially checked, it has state [aria-checked](https://www.w3.org/WAI/ARIA/apg/patterns/checkbox/#aria-checked) set to `mixed`.
- If a set of checkboxes is presented as a logical group with a visible label, the checkboxes are included in an element with role [group](https://www.w3.org/WAI/ARIA/apg/patterns/checkbox/#group) that has the property [aria-labelledby](https://www.w3.org/WAI/ARIA/apg/patterns/checkbox/#aria-labelledby) set to the ID of the element containing the label.
- If the presentation includes additional descriptive static text relevant to a checkbox or checkbox group, the checkbox or checkbox group has the property [aria-describedby](https://www.w3.org/WAI/ARIA/apg/patterns/checkbox/#aria-describedby) set to the ID of the element containing the description.

---

## Pattern Examples

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/checkbox/examples/checkbox-mixed/ -->

### Checkbox Example (Mixed-State)

#### About This Example

This example demonstrates using the [Checkbox Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/checkbox-pattern.html) to create a tri-state, or mixed-state, checkbox. In this implementation, the mixed-state checkbox represents the state of a set of standard HTML checkboxes. If none of the checkboxes in the set are checked, the mixed state checkbox is not checked, and if all members of the set are checked, the mixed state checkbox is checked. If the set contains both some checked and unchecked checkboxes, the mixed state checkbox is partially checked. Activating the tri-state checkbox changes the states of the checkboxes in the set.

Similar examples include:

- [Checkbox (Two State)](https://www.w3.org/WAI/ARIA/apg/patterns/checkbox/checkbox.html): Simple two state checkbox.

#### Example

Sandwich Condiments All condiments Lettuce Tomato Mustard Sprouts

#### Accessibility Features

- To help assistive technology users understand that the checkboxes are all part of a group of related checkboxes named Sandwich Condiments, the checkboxes are wrapped in a `fieldset` element which is labeled by a `legend` element.
- To make it easier to perceive that clicking either the label or checkbox will activate the checkbox, when a pointer hovers over either the checkbox or label, the background color changes, a border appears, and the cursor changes to a pointer.
- Because transparent borders are visible on some systems when operating system high contrast settings are enabled, transparency cannot be used to create a visual difference between the element that is focused and other elements. Instead of using transparency, the focused element has a thicker border and less padding. When an element receives focus, its border changes from 0 to 2 pixels and padding is reduced by 2 pixels. When an element loses focus, its border changes from 2 pixels to 0 and padding is increased by 2 pixels.
- To ensure the borders of the inline SVG checkbox graphics in the CSS have sufficient contrast with the background when high contrast settings invert colors, the color of the borders are synchronized with the color of the text content. For example, the color of the checkbox borders is set to match the foreground color of high contrast mode text by specifying the CSS `currentcolor` value for the `stroke` property of the `rect` and `polyline` elements used to draw the checkbox. To make the background of the checkbox graphics match the high contrast background color, the `fill-opacity` attribute of the `rect` element is set to zero. If specific colors were instead used to specify the `stroke` and `fill` properties, those colors would remain the same in high contrast mode, which could lead to insufficient contrast between the checkbox and the background or even make the checkbox invisible if the color matched the high contrast mode background. 
Note: The SVG element needs to have the CSS `forced-color-adjust` property set to `auto` for the `currentcolor` value to be updated in high contrast mode. Some browsers do not use `auto` for the default value.

#### Keyboard Support

| Key | Function |
| --- | --- |
| `Tab` | Moves keyboard focus among the checkboxes. |
| `Space` | Cycles the tri-state checkbox among unchecked, mixed, and checked states. When the tri-state checkbox is unchecked, all the controlled checkboxes are unchecked. When the tri-state checkbox is mixed, the controlled checkboxes return to the last combination of states they had when the tri-state checkbox was last mixed or to the default combination of states they had when the page loaded. When the tri-state checkbox is checked, all the controlled checkboxes are checked. |

#### Role, Property, State, and Tabindex Attributes

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `checkbox` |  | `div` | Identifies the `div` element as a `checkbox`. The child text content of this `div` provides the accessible name of the checkbox. |
|  | `tabindex="0"` | `div` | Includes the checkbox in the page tab sequence. |
|  | `aria-controls="[IDREFS]"` | `div` | identifies the set of checkboxes controlled by the mixed checkbox. |
|  | `aria-checked="false"` | `div` | Indicates the tri-state `checkbox` is **not** checked. In this state, all controlled checkboxes are unchecked. CSS attribute selectors (e.g. `[aria-checked="false"]`) are used to synchronize the visual states with the value of the `aria-checked` attribute. To support operating system and browser high contrast settings, the CSS `::before` pseudo element and `content` property are used to generate the visual indicators of the checkbox state. |
|  | `aria-checked="true"` | `div` | Indicates the tri-state `checkbox` is checked. In this state, all controlled checkboxes are checked. CSS attribute selectors (e.g. `[aria-checked="true"]`) are used to synchronize the visual states with the value of the `aria-checked` attribute. To support operating system and browser high contrast settings, the CSS `::before` pseudo element and `content` property are used to generate the visual indicators of the checkbox state. |
|  | `aria-checked="mixed"` | `div` | Indicates the tri-state `checkbox` is mixed. In this state, some controlled checkboxes are unchecked and some are checked. CSS attribute selectors (e.g. `[aria-checked="mixed"]`) are used to synchronize the visual states with the value of the `aria-checked` attribute. To support operating system and browser high contrast settings, the CSS `::before` pseudo element and `content` property are used to generate the visual indicators of the checkbox state. |

#### JavaScript and CSS Source Code

- CSS: [checkbox-mixed.css](https://www.w3.org/WAI/ARIA/apg/patterns/checkbox/css/checkbox-mixed.css)
- JavaScript: [checkbox-mixed.js](https://www.w3.org/WAI/ARIA/apg/patterns/checkbox/js/checkbox-mixed.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/checkbox/examples/checkbox/ -->

### Checkbox Example (Two State)

#### About This Example

This example implements the [Checkbox Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/checkbox-pattern.html) for a two state checkbox using `div` elements.

Similar examples include:

- [Checkbox (Mixed-State)](https://www.w3.org/WAI/ARIA/apg/patterns/checkbox/checkbox-mixed.html): Demonstrates a checkbox that uses the mixed value for aria-checked to reflect and control checked states within a group of two-state HTML checkboxes contained in an HTML `fieldset`.

#### Example

##### Sandwich Condiments

- Lettuce
- Tomato
- Mustard
- Sprouts

#### Accessibility Features

- To help assistive technology users understand that each checkbox is part of a set of related checkboxes named Sandwich Condiments, the checkboxes are wrapped in a `group` labeled by the `h3` heading element.
- To enable assistive technology users to perceive the set of checkboxes as a list of four items, each `div` element that serves as a checkbox is contained within a `li` element contained by a `ul` element.
- To make it easier to perceive that clicking either the label or checkbox will activate the checkbox, when a pointer hovers over either the checkbox or label, the background color changes, a border appears, and the cursor changes to a pointer.
- Because transparent borders are visible on some systems when operating system high contrast settings are enabled, transparency cannot be used to create a visual difference between the element that is focused and other elements. Instead of using transparency, the focused element has a thicker border and less padding. When an element receives focus, its border changes from 0 to 2 pixels and padding is reduced by 2 pixels. When an element loses focus, its border changes from 2 pixels to 0 and padding is increased by 2 pixels.
- To ensure the borders of the inline SVG checkbox graphics in the CSS have sufficient contrast with the background when high contrast settings invert colors, the color of the borders are synchronized with the color of the text content. For example, the color of the checkbox borders is set to match the foreground color of high contrast mode text by specifying the CSS `currentcolor` value for the `stroke` property of the `rect` and `polyline` elements used to draw the checkbox. To make the background of the checkbox graphics match the high contrast background color, the `fill-opacity` attribute of the `rect` element is set to zero. If specific colors were instead used to specify the `stroke` and `fill` properties, those colors would remain the same in high contrast mode, which could lead to insufficient contrast between the checkbox and the background or even make the checkbox invisible if the color matched the high contrast mode background. 
 Note: The SVG element needs to have the CSS `forced-color-adjust` property set to `auto` for the `currentcolor` value to be updated in high contrast mode. Some browsers do not use `auto` for the default value.

#### Keyboard Support

| Key | Function |
| --- | --- |
| `Tab` | Moves keyboard focus to the `checkbox`. |
| `Space` | Toggles checkbox between checked and unchecked states. |

#### Role, Property, State, and Tabindex Attributes

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
|  |  | `h3` | Provides a grouping label for the group of checkboxes. |
| `group` |  | `div` | Identifies the `div` element as a `group` container for the checkboxes. |
|  | `aria-labelledby` | `div` | References the `id` attribute of the `h3` element to define the accessible name for the group of checkboxes. |
| `checkbox` |  | `div` | Identifies the `div` element as a `checkbox`. The child text content of this `div` provides the accessible name of the checkbox. |
|  | `tabindex="0"` | `div` | Includes the checkbox in the page tab sequence. |
|  | `aria-checked="false"` | `div` | Indicates the `checkbox` is **not** checked. CSS attribute selectors (e.g. `[aria-checked="false"]`) are used to synchronize the visual states with the value of the `aria-checked` attribute. To support operating system and browser high contrast settings, the CSS `::before` pseudo element and `content` property are used to generate the visual indicators of the checkbox state. |
|  | `aria-checked="true"` | `div` | Indicates the `checkbox` is checked. CSS attribute selectors (e.g. `[aria-checked="true"]`) are used to synchronize the visual states with the value of the `aria-checked` attribute. To support operating system and browser high contrast settings, the CSS `::before` pseudo element and `content` property are used to generate the visual indicators of the checkbox state. |

#### JavaScript and CSS Source Code

- CSS: [checkbox.css](https://www.w3.org/WAI/ARIA/apg/patterns/checkbox/css/checkbox.css)
- JavaScript: [checkbox.js](https://www.w3.org/WAI/ARIA/apg/patterns/checkbox/js/checkbox.js)

#### HTML Source Code

##### Simple Two-State Checkbox Example

To copy the following HTML code, please open it in CodePen.

```

```
