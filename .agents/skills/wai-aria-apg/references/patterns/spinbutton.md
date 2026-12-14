<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/spinbutton/ -->

# Spinbutton Pattern

## About This Pattern

A spinbutton is an input widget that restricts its value to a set or range of discrete values. For example, in a widget that enables users to set an alarm, a spinbutton could allow users to select a number from 0 to 59 for the minute of an hour.

Spinbuttons often have three components, including a text field that displays the current value, an increase button, and a decrease button. The text field is usually the only focusable component because the increase and decrease functions are keyboard accessible via arrow keys. Typically, the text field also allows users to directly edit the value.

If the range is large, a spinbutton may support changing the value in both small and large steps. For instance, in the alarm example, the user may be able to move by 1 minute with `Up Arrow` and `Down Arrow` and by 10 minutes with `Page Up` and `Page Down`.

## Example

[Quantity Spin Button Example:](https://www.w3.org/WAI/ARIA/apg/patterns/spinbutton/examples/quantity-spinbutton.html) A set of three spin buttons to collect the quantities of adults, children, and animals for a hotel reservation.

## Keyboard Interaction

- `Up Arrow`: Increases the value.
- `Down Arrow`: Decreases the value.
- `Home`: If the spinbutton has a minimum value, sets the value to its minimum.
- `End`: If the spinbutton has a maximum value, sets the value to its maximum.
- `Page Up` (Optional): Increases the value by a larger step than `Up Arrow`.
- `Page Down` (Optional): Decreases the value by a larger step than `Down Arrow`.
- If the spinbutton text field allows directly editing the value, the following keys are supported:
  - Standard single line text editing keys appropriate for the device platform (see note below).
  - Printable Characters: Type characters in the textbox. Note that many implementations allow only certain characters as part of the value and prevent input of any other characters. For example, an hour-and-minute spinner would allow only integer values from 0 to 59, the colon ':', and the letters 'AM' and 'PM'. Any other character input does not change the contents of the text field nor the value of the spinbutton.

### Note

1. Focus remains on the text field during operation.
2. Standard single line text editing keys appropriate for the device platform:
  1. include keys for input, cursor movement, selection, and text manipulation.
  2. Standard key assignments for editing functions depend on the device operating system.
  3. The most robust approach for providing text editing functions is to rely on browsers, which supply them for HTML inputs with type text and for elements with the `contenteditable` HTML attribute.
  4. **IMPORTANT:** Be sure that JavaScript does not interfere with browser-provided text editing functions by capturing key events for the keys used to perform them.

## WAI-ARIA Roles, States, and Properties

- The focusable element serving as the spinbutton has role [spinbutton](https://www.w3.org/WAI/ARIA/apg/patterns/spinbutton/#spinbutton). This is typically an element that supports text input.
- The spinbutton element has the [aria-valuenow](https://www.w3.org/WAI/ARIA/apg/patterns/spinbutton/#aria-valuenow) property set to a decimal value representing the current value of the spinbutton.
- The spinbutton element has the [aria-valuemin](https://www.w3.org/WAI/ARIA/apg/patterns/spinbutton/#aria-valuemin) property set to a decimal value representing the minimum allowed value of the spinbutton if it has a known minimum value.
- The spinbutton element has the [aria-valuemax](https://www.w3.org/WAI/ARIA/apg/patterns/spinbutton/#aria-valuemax) property set to a decimal value representing the maximum allowed value of the spinbutton if it has a known maximum value.
- If the value of `aria-valuenow` is not user-friendly, e.g., the day of the week is represented by a number, the [aria-valuetext](https://www.w3.org/WAI/ARIA/apg/patterns/spinbutton/#aria-valuetext) property is set on the spinbutton element to a string that makes the spinbutton value understandable, e.g., "Monday".
- If the spinbutton has a visible label, it is referenced by [aria-labelledby](https://www.w3.org/WAI/ARIA/apg/patterns/spinbutton/#aria-labelledby) on the spinbutton element. Otherwise, the spinbutton element has a label provided by [aria-label](https://www.w3.org/WAI/ARIA/apg/patterns/spinbutton/#aria-label).
- The spinbutton element has [aria-invalid](https://www.w3.org/WAI/ARIA/apg/patterns/spinbutton/#aria-invalid) set to `true` if the value is outside the allowed range. Note that most implementations prevent input of invalid values, but in some scenarios, blocking all invalid input may not be practical.

---

## Pattern Examples

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/spinbutton/examples/datepicker-spinbuttons/ -->

### (Deprecated) Date Picker Spin Button Example

#### About This Example

##### Deprecation Warning

This pattern has been deprecated, and will be removed in a future version of the ARIA Authoring Practices. The [Quantity Spin Button](https://www.w3.org/WAI/ARIA/apg/spinbutton/examples/quantity-spinbutton.html) should be used as an alternative to this pattern.

The following example uses the [Spin Button Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/spinbutton-pattern.html) to implement a date picker. It includes three spin buttons: one for setting the day, a second for month, and a third for year.

Similar examples include:

- [Toolbar Example](https://www.w3.org/WAI/ARIA/apg/toolbar/examples/toolbar.html): A toolbar that contains a spin button for setting font size.
- [Date Picker Dialog Example](https://www.w3.org/WAI/ARIA/apg/dialog-modal/examples/datepicker-dialog.html): Demonstrates a dialog containing a calendar grid for choosing a date.

#### Example

Choose a Date

current value is Friday, June 30th, 2019

30

1

2

May

June

July

2018

2019

2020

#### Accessibility Features

- The three spin buttons are wrapped in a group to help assistive technology users understand that all three elements together represent a date. The accessible name for the group includes a hidden `div` that contains a date string that reflects the current values of the three spin buttons. This enables screen reader users to easily perceive the date represented by the three buttons without having to navigate to all three buttons and remember the value of each one; it is the screen reader user equivalent to seeing the date at a glance.
- The day spin button uses `aria-valuetext` to properly pronounce the day, e.g. first, second, third ...
- The month spin button uses `aria-valuetext` to properly pronounce the month instead of the numeric value, e.g. January, February, ...
- On hover, the up and down arrow images enlarge slightly, enlarging the effective target area for increasing or decreasing the spin button value.
- Focusing a spin button enlarges the increase and decrease buttons to make perceiving keyboard focus easier.
- The increase and decrease buttons are not contained within the `div` with role `spinbutton` so they can be separately focusable by users of touch screen readers. However, they are excluded from the page `Tab` sequence with `tabindex="-1"` because they are redundant with the arrow key support provided to keyboard users.

#### Keyboard Support

The spin buttons provide the following keyboard support described in the [Spin Button Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/spinbutton-pattern.html#keyboard_interaction).

| Key | Function |
| --- | --- |
| `Down Arrow` | Decreases value 1 step. When focus is on the Day spin button and the value is the first day of the month, changes value to the last day of the month. When focus is on the Month spin button and the value is January, changes value to December. |
| `Up Arrow` | Increases the value 1 step. When focus is on the Day spin button and the value is the last day of the month, changes value to the first day of the month. When focus is on the Month spin button and the value is December, changes value to January. |
| `Page Down` | Decreases the value 5 steps. When focus is on the Day spin button and the value is the fifth day of the month or less, changes value to the last day of the month. When focus is on the Month spin button and the value is the fifth month of the year or less, changes value to December. |
| `Page Up` | Increases the value 5 steps. When focus is on the Day spin button and the value is any of the last five days of the month, changes value to the first day of the month. When focus is on the Month spin button and the value is any of the last five months of the year, changes value to January. |
| `Home` | Decreases to minimum value. |
| `End` | Increases to maximum value. |

#### Role, Property, State, and Tabindex Attributes

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `group` |  | `div` | Identifies the `div` as a group. The group provides a means to inform assistive technology users that the three spin buttons are all related to the single purpose of choosing a date. |
|  | `aria-labelledby="IDREFs"` | `div` | Contains two IDs that reference the `div` elements that provide the accessible name for the group. One ID refers to the visible label Choose a Date. The second ID refers to a hidden `div` that contains a string specifying the current date represented by the values of the three spin buttons, which is updated by JavaScript as users change the values of the spin buttons. |
| `spinbutton` |  | `div` | Identifies the `div` element as a `spinbutton`. |
|  | `aria-label="NAME_STRING"` | `div` | Defines the accessible name for each spin button (e.g. day, month and year). |
|  | `aria-valuenow="NUMBER"` | `div` | Indicates the current numeric value of the spin button. Updated by JavaScript as users change the value of the spin button. |
|  | `aria-valuetext="DAY_NUMBER_STRING"` or `aria-valuetext="MONTH_STRING"` | `div` | For the Day spin button, provides screen reader users with a friendlier pronunciation of the number of the day of the month (i.e. first instead of one). For the Month spin button, provides screen reader users with a friendlier announcement of the month (i.e., January instead of one). |
|  | `aria-valuemin="NUMBER"` | `div` | Indicates the minimum allowed value for the spin button. |
|  | `aria-valuemax="NUMBER"` | `div` | Indicates the maximum allowed value for the spin button. For the Day spin button, this property is updated based on the value of the Month spin button. |
|  | `aria-hidden="true"` | `div.next` `div.previous` | For assistive technology users, hides the text showing the next and previous values that is displayed adjacent to the up and down arrow icons since it would otherwise add superfluous elements to the screen reader reading order that are likely to be more confusing than helpful. |
|  | `aria-label="NAME_STRING"` | `button` | Defines the accessible name for each increase and decrease button (Next Day, Previous Day, Next Month, Previous Month, Next year, and Previous Year). |
|  | `tabindex="-1"` | `button` | Removes the decrease and increase buttons from the page `Tab` sequence while keeping them focusable so they can be accessed with touch-based assistive technologies. |

#### JavaScript and CSS Source Code

- CSS: [datepicker-spinbuttons.css](https://www.w3.org/WAI/ARIA/apg/patterns/spinbutton/css/datepicker-spinbuttons.css)
- JavaScript:
  - [datepicker-spinbuttons.js](https://www.w3.org/WAI/ARIA/apg/patterns/spinbutton/js/datepicker-spinbuttons.js)
  - [spinbutton-date.js](https://www.w3.org/WAI/ARIA/apg/patterns/spinbutton/js/spinbutton-date.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/spinbutton/examples/quantity-spinbutton/ -->

### Quantity Spin Button Example

#### About This Example

The following example uses the [Spin Button Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/spinbutton-pattern.html) to implement three quantity inputs.

Similar examples include:

- [Toolbar Example](https://www.w3.org/WAI/ARIA/apg/toolbar/examples/toolbar.html): A toolbar that contains a spin button for setting font size.

#### Example

Guests Adults − + Must be between 1 and 8 1 to 8 Kids − + Must be between 0 and 8 0 to 8 Animals − + Must be between 0 and 12 0 to 12

#### Accessibility Features

- The element with role `spinbutton` allows text input, for users who prefer to enter a value directly.
- The spin button input and its adjacent buttons are visually presented as a single form field containing an editable value, an increment button, and a decrement button.
- When either the spin button input or its adjacent buttons have received focus, a single visual focus indicator encompasses all three, reinforcing the relationship between them.
- For users who have not set a preference for reduced motion, the focus indicator appears with subtle animation to draw attention.
- The increment and decrement buttons:
  - Are generously sized for ease of use.
  - Are adjacent to the spin button input so they can be accessed by users of touch-based and voice-based assistive technologies.
  - Are labeled with the `title` attribute, providing a human-friendly representation of the plus and minus characters for users of touch-based and voice-based assistive technologies. The `title` attribute also presents a tooltip on hover, clarifying the meaning of each button’s icon.
  - Announce the updated spin button value using one of these two techniques:
    - By calling the JavaScript [`ariaNotify(announcement)`](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaNotify) method. This technique is implemented as a progressive enhancement only after dynamically confirming that `ariaNotify` is supported by the user’s browser.
    - Otherwise, by injecting the updated value into an invisible live region. The live region empties its contents after 3 seconds to avoid leaving stale content in the document.
  - Are excluded from the page `Tab` sequence with `tabindex="-1"` because they are redundant with the arrow key support provided to keyboard users.
  - Can be activated with voice control by speaking a command such as Click add adult.
- When a spin button’s value is changed:
  - Its [`aria-valuenow` attribute](https://www.w3.org/WAI/ARIA/apg/patterns/spinbutton/examples/quantity-spinbutton/#aria-valuenow) is updated to reflect the new integer value.
- When forced colors are enabled, [system color keywords](https://www.w3.org/TR/css-color-4/#css-system-colors) are used to ensure visibility and sufficient contrast for the spin button’s content and interactive states.
- Each spin button’s minimum and maximum values are programmatically defined with `aria-valuemin` and `aria-valuemax`, enabling assistive technologies to convey that information to users in a predictable manner.
- The minimum and maximum values are also visually expressed with adjacent help text, but is purposefully *not* associated using `aria-describedby` since the same information is already programmatically defined.
- When a user inputs an invalid value:
  - The spin button is visually styled to indicate an error state.
  - `aria-invalid="true"` is added to the input to inform assistive technologies of the invalid state.
  - An error message is displayed and associated with the input using `aria-errormessage`.

#### Keyboard Support

The spin buttons provide the following keyboard support described in the [Spin Button Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/spinbutton-pattern.html#keyboard_interaction).

| Key | Function |
| --- | --- |
| `Down Arrow` | Decreases value by 1. |
| `Up Arrow` | Increases value by 1. |
| `Home` | Decreases to minimum value. |
| `End` | Increases to maximum value. |
| Standard single line text editing keys | Keys used for cursor movement and text manipulation, such as `Delete` and `Shift` + `Right Arrow`. An HTML `input` with `type="text"` is used for the spin button so the browser will provide platform-specific editing keys. |

#### Role, Property, State, and Tabindex Attributes

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `spinbutton` |  | `input[type="text"]` | Identifies the `input[type="text"]` element as a spin button. |
|  | `aria-valuenow="NUMBER"` | `input[type="text"]` | Indicates the current numeric value of the spin button. Updated by JavaScript as users change the value of the spin button. |
|  | `aria-valuemin="NUMBER"` | `input[type="text"]` | Indicates the minimum allowed value for the spin button. |
|  | `aria-valuemax="NUMBER"` | `input[type="text"]` | Indicates the maximum allowed value for the spin button. |
|  | `aria-invalid="true"` | `input[type="text"]` | Indicates that the current value is invalid. |
|  | `aria-errormessage="ID_REF"` | `input[type="text"]` | Identifies the element that provides an error message for the spin button. |
|  | `title="NAME_STRING"` | `button` | Defines the accessible name for each increment and decrement button (Remove adult, Add adult, Remove kid, Add kid, Remove animal, and Add animal). |
|  | `aria-controls="ID_REF"` | `button` | Identifies the element whose value will be modified when the button is activated. |
|  | `tabindex="-1"` | `button` | Removes the increment and decrement buttons from the page `Tab` sequence while keeping them focusable so they can be accessed with touch-based and voice-based assistive technologies. |
|  | `aria-disabled="true"` | `button` | Set when the minimum or maximum value has been reached to inform assistive technologies that the button has been disabled. |
|  | `aria-hidden="true"` | `span` | For assistive technology users, hides the visible minus and plus characters in the increment and decrement buttons since they are symbolic of the superior button labels provided by the `title` attribute. |
|  |  | `output` | An element with an implicit role of `status` and an implicit `aria-live` value of `polite`. Triggers a screen reader announcement of the `output` element’s updated content at the next graceful opportunity. When either the increment or decrement button is pressed, the current value of the spin button is injected into the `output` element. Its contents are emptied 2000 milliseconds after injection. |

#### JavaScript and CSS Source Code

- CSS: [quantity-spinbutton.css](https://www.w3.org/WAI/ARIA/apg/patterns/spinbutton/css/quantity-spinbutton.css)
- JavaScript:
  - [quantity-spinbutton.js](https://www.w3.org/WAI/ARIA/apg/patterns/spinbutton/js/quantity-spinbutton.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```
