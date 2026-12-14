<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/radio/ -->

# Radio Group Pattern

## About This Pattern

A radio group is a set of checkable buttons, known as radio buttons, where no more than one of the buttons can be checked at a time. Some implementations may initialize the set with all buttons in the unchecked state in order to force the user to check one of the buttons before moving past a certain point in the workflow.

## Examples

- [Radio Group Example Using Roving tabindex](https://www.w3.org/WAI/ARIA/apg/patterns/radio/examples/radio.html)
- [Radio Group Example Using aria-activedescendant](https://www.w3.org/WAI/ARIA/apg/patterns/radio/examples/radio-activedescendant.html)
- [Rating Radio Group Example](https://www.w3.org/WAI/ARIA/apg/patterns/radio/examples/radio-rating.html): Radio group that provides input for a five-star rating scale.

## Keyboard Interaction

### For Radio Groups Not Contained in a Toolbar

This section describes the keyboard interaction implemented for most radio groups. For the special case of a radio group nested inside a [toolbar](https://www.w3.org/WAI/ARIA/apg/patterns/toolbar/toolbar-pattern.html), use the keyboard interaction described in the following section.

- `Tab` and `Shift` + `Tab`: Move focus into and out of the radio group. When focus moves into a radio group:
  - If a radio button is checked, focus is set on the checked button.
  - If none of the radio buttons are checked, focus is set on the first radio button in the group.
- `Space`: checks the focused radio button if it is not already checked.
- `Right Arrow` and `Down Arrow`: move focus to the next radio button in the group, uncheck the previously focused button, and check the newly focused button. If focus is on the last button, focus moves to the first button.
- `Left Arrow` and `Up Arrow`: move focus to the previous radio button in the group, uncheck the previously focused button, and check the newly focused button. If focus is on the first button, focus moves to the last button.

### Note

The initial focus behavior described above differs slightly from the behavior provided by some browsers for native HTML radio groups. In some browsers, if none of the radio buttons are selected, moving focus into the radio group with `Shift` + `Tab` will place focus on the last radio button instead of the first radio button.

### For Radio Group Contained in a Toolbar

Because arrow keys are used to navigate among elements of a toolbar and the `Tab` key moves focus in and out of a toolbar, when a radio group is nested inside a toolbar, the keyboard interaction of the radio group is slightly different from that of a radio group that is not inside of a toolbar. For instance, users need to be able to navigate among all toolbar elements, including the radio buttons, without changing which radio button is checked. So, when navigating through a radio group in a toolbar with arrow keys, the button that is checked does not change. The keyboard interaction of a radio group nested in a toolbar is as follows.

- `Space`: If the focused radio button is not checked, unchecks the currently checked radio button and checks the focused radio button. Otherwise, does nothing.
- `Enter` (optional): If the focused radio button is not checked, unchecks the currently checked radio button and checks the focused radio button. Otherwise, does nothing.
- `Right Arrow`:
  - When focus is on a radio button and that radio button is **not** the last radio button in the radio group, moves focus to the next radio button.
  - When focus is on the last radio button in the radio group and that radio button is **not** the last element in the toolbar, moves focus to the next element in the toolbar.
  - When focus is on the last radio button in the radio group and that radio button is also the last element in the toolbar, moves focus to the first element in the toolbar.
- `Left Arrow`:
  - When focus is on a radio button and that radio button is **not** the first radio button in the radio group, moves focus to the previous radio button.
  - When focus is on the first radio button in the radio group and that radio button is **not** the first element in the toolbar, moves focus to the previous element in the toolbar.
  - When focus is on the first radio button in the radio group and that radio button is also the first element in the toolbar, moves focus to the last element in the toolbar.
- `Down Arrow` (optional): Moves focus to the next radio button in the radio group. If focus is on the last radio button in the radio group, moves focus to the first radio button in the group.
- `Up Arrow` (optional): Moves focus to the previous radio button in the radio group. If focus is on the first radio button in the radio group, moves focus to the last radio button in the group.

#### Note

Radio buttons in a toolbar are frequently styled in a manner that appears more like toggle buttons. For an example, See the [Simple Editor Toolbar Example](https://www.w3.org/WAI/ARIA/apg/patterns/toolbar/examples/toolbar.html).

## WAI-ARIA Roles, States, and Properties

- The radio buttons are contained in or owned by an element with role [radiogroup](https://www.w3.org/WAI/ARIA/apg/patterns/radio/#radiogroup).
- Each radio button element has role [radio](https://www.w3.org/WAI/ARIA/apg/patterns/radio/#radio).
- If a radio button is checked, the `radio` element has [aria-checked](https://www.w3.org/WAI/ARIA/apg/patterns/radio/#aria-checked) set to `true`. If it is not checked, it has [aria-checked](https://www.w3.org/WAI/ARIA/apg/patterns/radio/#aria-checked) set to `false`.
- Each `radio` element is labelled by its content, has a visible label referenced by [aria-labelledby](https://www.w3.org/WAI/ARIA/apg/patterns/radio/#aria-labelledby), or has a label specified with [aria-label](https://www.w3.org/WAI/ARIA/apg/patterns/radio/#aria-label).
- The `radiogroup` element has a visible label referenced by [aria-labelledby](https://www.w3.org/WAI/ARIA/apg/patterns/radio/#aria-labelledby) or has a label specified with [aria-label](https://www.w3.org/WAI/ARIA/apg/patterns/radio/#aria-label).
- If elements providing additional information about either the radio group or each radio button are present, those elements are referenced by the `radiogroup` element or `radio` elements with the [aria-describedby](https://www.w3.org/WAI/ARIA/apg/patterns/radio/#aria-describedby) property.

---

## Pattern Examples

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/radio/examples/radio-activedescendant/ -->

### Radio Group Example Using aria-activedescendant

#### About This Example

This example implements the features of the [Radio Group Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/radio-group-pattern.html) for two radio groups -- one for choosing a pizza crust and another for choosing a delivery method. This implementation uses `aria-activedescendant` for informing assistive technologies which radio button has visual focus.

Similar examples include:

- [Radio Group Example Using Roving tabindex](https://www.w3.org/WAI/ARIA/apg/patterns/radio/radio.html): A radio button group that uses roving `tabindex` for managing keyboard focus.
- [Rating Radio Group Example](https://www.w3.org/WAI/ARIA/apg/patterns/radio/radio-rating.html): Radio group that provides input for a five-star rating scale.

#### Example

##### Pizza Crust

- Regular crust
- Deep dish
- Thin crust

##### Pizza Delivery

- Pick up
- Home Delivery
- Dine in Restaurant

#### Accessibility Features

- The radio button referenced by `aria-activedescendant` is scrolled into view when it is not visible in the graphical rendering. This can occur under many conditions, but is most common when people with visual impairments use a browser's zoom feature to increase the size of content.
- Uses CSS attribute selectors for synchronizing `aria-checked` state with the visual state indicator.
- Uses CSS `:hover` and `:focus` pseudo-classes for styling visual keyboard focus and hover.
  - The focus indicator encompasses both the radio button and label, making it easier to perceive which option is being chosen.
  - Hover changes background of both the radio button and label, making it easier to perceive that clicking either the label or button will activate the radio button.
  - The cursor is changed to a pointer when hovering over the radio button to help people with visual impairments identify it as an interactive element.
- Because transparent borders are visible on some systems with high contrast enabled, only the focused element has a visible border. When focusable elements are not focused, they have a 0-width border and additional padding equal in width to the border that is used to indicate focus.
- To ensure the inline SVG radio button graphics in the CSS file have sufficient contrast with the background when high contrast settings change the color of text content, CSS `forced-color-adjust` is set to `auto` on the `svg` graphics. This causes the colors of the `stroke` and `fill` of the circle elements to be overridden by the high contrast color setting. To make the background of the `circle` elements match the high contrast background color, the `fill-opacity` attribute of the outer `circle` is set to zero and the `stroke-opacity` attribute of the inner `circle` is set to zero. If `forced-color-adjust` were not used to override the colors specified for the `stroke` and `fill` properties, those colors would remain the same in high contrast mode, which could lead to insufficient contrast between the radio circle elements and the background or even make them invisible if their color matched the high contrast mode background. 
 Note: The explicit setting of `forced-color-adjust` is necessary because some browsers do not use `auto` as the default value for SVG graphics.

#### Keyboard Support

**NOTE:** When visual focus is on a radio button in the radio group, DOM focus remains on the radio group container and the value of `aria-activedescendant` on the radio group refers to the radio button that is visually indicated as focused. Where the following descriptions of keyboard commands mention focus, they are referring to the visual focus indicator, not DOM focus. For more information about this focus management technique, see [Managing Focus in Composites Using aria-activedescendant](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_focus_activedescendant).

| Key | Function |
| --- | --- |
| `Tab` | Moves focus to the checked `radio` button in the `radiogroup`. If a `radio` button is not checked, focus moves to the first `radio` button in the group. |
| `Space` | If the `radio` button with focus is not checked, changes the state to `checked`. Otherwise, does nothing. Note: The state where a radio is not checked only occurs on page load. |
| `Down arrow` `Right arrow` | Moves focus to and checks the next `radio` button in the group. If focus is on the last `radio` button, moves focus to the first `radio` button. The state of the previously checked radio button is changed to unchecked. |
| `Up arrow` `Left arrow` | Moves focus to and checks the previous `radio` button in the group. If focus is on the first `radio` button, moves focus to and checks the last `radio` button. The state of the previously checked radio button is changed to unchecked. |

#### Role, Property, State, and Tabindex Attributes

| Role | Attributes | Element | Usage |
| --- | --- | --- | --- |
| `radiogroup` |  | `ul` | Identifies the element as a container for a group of `radio` buttons. |
|  | `aria-labelledby="[IDREF]"` | `ul` | Refers to the element that contains the label of the radio group. |
|  | `tabindex="0"` | `ul` | Includes the radio group in the page `Tab` sequence. Applied to the radio group because `aria--activedescendant` is used to manage focus as described below. |
|  | `aria-activedescendant="[IDREF]"` | `ul` | When a radio button in the radio group is visually indicated as having keyboard focus, refers to that radio button. When arrow keys are pressed, the JavaScript changes the value. Enables assistive technologies to know which element the application regards as focused while DOM focus remains on the radio group element. For more information about this focus management technique, see [Managing Focus in Composites Using aria-activedescendant](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_focus_activedescendant). |
| `radio` |  | `li` | Identifies the element as an ARIA `radio` button. The accessible name is computed from the child text content of the element. |
|  | `aria-checked="false"` | `li` | Identifies `radio` buttons which are not checked. CSS attribute selectors (e.g. `[aria-checked="false"]`) are used to synchronize the visual states with the value of the `aria-checked` attribute. The CSS `::before` pseudo-element is used to indicate visual state of unchecked radio buttons to support high contrast settings in operating systems and browsers. |
|  | `aria-checked="true"` | `li` | Identifies the `radio` button which is checked. CSS attribute selectors (e.g. `[aria-checked="true"]`) are used to synchronize the visual states with the value of the `aria-checked` attribute. The CSS `::before` pseudo-element is used to indicate visual state of checked radio buttons to support high contrast settings in operating systems and browsers. |

#### Assistive Technology Support

[Learn how to interpret and use assistive technology support data](https://www.w3.org/WAI/ARIA/about/at-support-tables/at-support-tables.html)

#### JavaScript and CSS Source Code

- CSS: [radio.css](https://www.w3.org/WAI/ARIA/apg/patterns/radio/css/radio.css)
- JavaScript: [radio-activedescendant.js](https://www.w3.org/WAI/ARIA/apg/patterns/radio/js/radio-activedescendant.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/radio/examples/radio-rating/ -->

### Rating Radio Group Example

#### About This Example

Following is an example of a rating input that demonstrates the [Radio Group Pattern.](https://www.w3.org/WAI/ARIA/apg/patterns/radio-group-pattern.html) The rating is indicated by the number of stars selected by the user.

Similar examples include:

- [Rating Slider Example](https://www.w3.org/WAI/ARIA/apg/slider/examples/slider-rating.html): Horizontal slider that demonstrates using `aria-valuetext` to make it easy for assistive technology users to understand the meaning of the current value chosen on a ten-point satisfaction scale.
- [Radio Group Example Using aria-activedescendant](https://www.w3.org/WAI/ARIA/apg/patterns/radio/radio-activedescendant.html): Radio button group that uses `aria-activedescendant` for managing keyboard focus.
- [Radio Group Example Using Roving tabindex](https://www.w3.org/WAI/ARIA/apg/patterns/radio/radio.html): A radio button group that uses roving `tabindex` for managing keyboard focus.

#### Example

Rating

#### Accessibility Features

- To enhance perceivability when operating the radios, visual keyboard focus and hover are styled using CSS:
  - The focus ring has a width of 2 pixels and at least 2 pixels of spacing between it and the star borders.
  - The cursor changes to a pointer when hovering over the stars so it is easier to perceive that the rating stars are interactive.
- To ensure the borders of the stars and the focus ring have sufficient contrast with the background when high contrast settings invert colors, the color of the borders are synchronized with the color of the text content. For example, the color of the focus ring border is set to match the foreground color of high contrast mode text by specifying the CSS `currentcolor` value for the `stroke` property of the inline SVG `polygon` to draw the star borders and `rect` element used to draw the focus ring border. To make the background of the `polygon` and `rect` elements match the high contrast background color, the `fill-opacity` attribute of the `rect` is set to zero. If specific colors were instead used to specify the `stroke` and `fill` properties, those colors would remain the same in high contrast mode, which could lead to insufficient contrast between the star and the background or even make them invisible if their color matched the high contrast mode background. 
 Note: The SVG element needs to have the CSS `forced-color-adjust` property set to `auto` for the `currentcolor` value to be updated in high contrast mode. Some browsers do not use `auto` for the default value.

#### Keyboard Support

| Key | Function |
| --- | --- |
| `Tab` | Moves focus to the checked `radio` button in the `radiogroup`. If a `radio` button is not checked, focus moves to the first `radio` button in the group. |
| `Space` | If the `radio` button with focus is not checked, changes the state to `checked`. Otherwise, does nothing. Note: The state where a radio is not checked only occurs on page load. |
| `Down arrow` `Right arrow` | Moves focus to and checks the next `radio` button in the group. If focus is on the last `radio` button, moves focus to the first `radio` button. The state of the previously checked radio button is changed to unchecked. |
| `Up arrow` `Left arrow` | Moves focus to and checks the previous `radio` button in the group. If focus is on the first `radio` button, moves focus to and checks the last `radio` button. The state of the previously checked radio button is changed to unchecked. |

#### Role, Property, State, and Tabindex Attributes

| Role | Attributes | Element | Usage |
| --- | --- | --- | --- |
| `none` |  | `svg` | The use of the `none` role on the SVG element ensures assistive technologies do not interpret the SVG element as an image or some other role. |
| `radiogroup` |  | `div` | Identifies the `div` element as a container for a group of `radio` buttons. Is not focusable because focus is managed using a roving tabindex strategy as described below. |
|  | `aria-labelledby="ID_REFERENCE"` | `div` | Refers to the element that contains the label of the radio group. |
| `radio` |  | `g` | Identifies the `g` element as an ARIA `radio` button. |
|  | `aria-label="name"` | `g` | Defines an accessible name that identifies the number of stars associated with the radio button (e.g. "one star", two stars", ..). |
|  | `tabindex="-1"` | `g` | Makes the element focusable but not part of the page `Tab` sequence. Applied to all radio buttons contained in the radio group except for one that is included in the page `Tab` sequence. This approach to managing focus is described in the practice for [Managing Focus Within Components Using a Roving tabindex](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_roving_tabindex). |
|  | `tabindex="0"` | `g` | Makes the radio button focusable and includes it in the page `Tab` sequence. Set on only one radio in the radio group. On page load, is set on the first radio button in the radio group. Moves with focus inside the radio group so the most recently focused radio button is included in the page `Tab` sequence. This approach to managing focus is described in the practice for [Managing Focus Within Components Using a Roving tabindex](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_roving_tabindex). |
|  | `aria-checked="false"` | `g` | Identifies `radio` buttons which are not checked. CSS attribute selectors (e.g. `[aria-checked="false"]`) are used to synchronize the visual states with the value of the `aria-checked` attribute. The CSS `::before` pseudo-element is used to indicate visual state of unchecked radio buttons to support high contrast settings in operating systems and browsers. |
|  | `aria-checked="true"` | `g` | Identifies the `radio` button which is checked. CSS attribute selectors (e.g. `[aria-checked="true"]`) are used to synchronize the visual states with the value of the `aria-checked` attribute. The CSS `::before` pseudo-element is used to indicate visual state of checked radio buttons to support high contrast settings in operating systems and browsers. |

#### JavaScript and CSS Source Code

- CSS: [radio-rating.css](https://www.w3.org/WAI/ARIA/apg/patterns/radio/css/radio-rating.css)
- JavaScript: [radio-rating.js](https://www.w3.org/WAI/ARIA/apg/patterns/radio/js/radio-rating.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/radio/examples/radio/ -->

### Radio Group Example Using Roving tabindex

#### About This Example

This example implements the features of the [Radio Group Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/radio-group-pattern.html) for two radio groups -- one for choosing a pizza crust and another for choosing a delivery method. This implementation uses a roving tabindex for managing focus within the radio group.

Similar examples include:

- [Radio Group Example Using aria-activedescendant](https://www.w3.org/WAI/ARIA/apg/patterns/radio/radio-activedescendant.html): Radio button group that uses `aria-activedescendant` for managing keyboard focus.
- [Rating Radio Group Example](https://www.w3.org/WAI/ARIA/apg/patterns/radio/radio-rating.html): Radio group that provides input for a five-star rating scale.

#### Example

##### Pizza Crust

Regular crust

Deep dish

Thin crust

##### Pizza Delivery

Pickup

Home Delivery

Dine in

#### Accessibility Features

- Uses CSS attribute selectors for synchronizing `aria-checked` state with the visual state indicator.
- Uses CSS `:hover` and `:focus` pseudo-classes for styling visual keyboard focus and hover.
  - The focus indicator encompasses both the radio button and label, making it easier to perceive which option is being chosen.
  - Hover changes background of both the radio button and label, making it easier to perceive that clicking either the label or button will activate the radio button.
  - The cursor is changed to a pointer when hovering over the radio button to help people with visual impairments identify it as an interactive element.
- Because transparent borders are visible on some systems with high contrast enabled, only the focused element has a visible border. When focusable elements are not focused, they have a 0-width border and additional padding equal in width to the border that is used to indicate focus.
- To ensure the inline SVG radio button graphics in the CSS file have sufficient contrast with the background when high contrast settings change the color of text content, CSS `forced-color-adjust` is set to `auto` on the `svg` graphics. This causes the colors of the `stroke` and `fill` of the circle elements to be overridden by the high contrast color setting. To make the background of the `circle` elements match the high contrast background color, the `fill-opacity` attribute of the outer `circle` is set to zero and the `stroke-opacity` attribute of the inner `circle` is set to zero. If `forced-color-adjust` were not used to override the colors specified for the `stroke` and `fill` properties, those colors would remain the same in high contrast mode, which could lead to insufficient contrast between the radio circle elements and the background or even make them invisible if their color matched the high contrast mode background. 
 Note: The explicit setting of `forced-color-adjust` is necessary because some browsers do not use `auto` as the default value for SVG graphics.

#### Keyboard Support

| Key | Function |
| --- | --- |
| `Tab` | Moves focus to the checked `radio` button in the `radiogroup`. If a `radio` button is not checked, focus moves to the first `radio` button in the group. |
| `Space` | If the `radio` button with focus is not checked, changes the state to `checked`. Otherwise, does nothing. Note: The state where a radio is not checked only occurs on page load. |
| `Down arrow` `Right arrow` | Moves focus to and checks the next `radio` button in the group. If focus is on the last `radio` button, moves focus to the first `radio` button. The state of the previously checked radio button is changed to unchecked. |
| `Up arrow` `Left arrow` | Moves focus to and checks the previous `radio` button in the group. If focus is on the first `radio` button, moves focus to and checks the last `radio` button. The state of the previously checked radio button is changed to unchecked. |

#### Role, Property, State, and Tabindex Attributes

| Role | Attributes | Element | Usage |
| --- | --- | --- | --- |
| `radiogroup` |  | `div` | Identifies the `div` element as a container for a group of `radio` buttons. Is not focusable because focus is managed using a roving tabindex strategy as described below. |
|  | `aria-labelledby="[IDREF]"` | `div` | Refers to the element that contains the label of the radio group. |
| `radio` |  | `div` | Identifies the `div` element as an ARIA `radio` button. The accessible name is computed from the child text content of the `div` element. |
|  | `tabindex="-1"` | `div` | Makes the element focusable but not part of the page `Tab` sequence. Applied to all radio buttons contained in the radio group except for one that is included in the page `Tab` sequence. This approach to managing focus is described in the practice for [Managing Focus Within Components Using a Roving tabindex](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_roving_tabindex). |
|  | `tabindex="0"` | `div` | Makes the radio button focusable and includes it in the page `Tab` sequence. Set on only one radio in the radio group. On page load, is set on the first radio button in the radio group. Moves with focus inside the radio group so the most recently focused radio button is included in the page `Tab` sequence. This approach to managing focus is described in the practice for [Managing Focus Within Components Using a Roving tabindex](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_roving_tabindex). |
|  | `aria-checked="false"` | `div` | Identifies `radio` buttons which are not checked. CSS attribute selectors (e.g. `[aria-checked="false"]`) are used to synchronize the visual states with the value of the `aria-checked` attribute. The CSS `::before` pseudo-element is used to indicate visual state of unchecked radio buttons to support high contrast settings in operating systems and browsers. |
|  | `aria-checked="true"` | `div` | Identifies the `radio` button which is checked. CSS attribute selectors (e.g. `[aria-checked="true"]`) are used to synchronize the visual states with the value of the `aria-checked` attribute. The CSS `::before` pseudo-element is used to indicate visual state of checked radio buttons to support high contrast settings in operating systems and browsers. |

#### Assistive Technology Support

[Learn how to interpret and use assistive technology support data](https://www.w3.org/WAI/ARIA/about/at-support-tables/at-support-tables.html)

#### JavaScript and CSS Source Code

- CSS: [radio.css](https://www.w3.org/WAI/ARIA/apg/patterns/radio/css/radio.css)
- JavaScript: [radio.js](https://www.w3.org/WAI/ARIA/apg/patterns/radio/js/radio.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```
