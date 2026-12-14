<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/alertdialog/ -->

# Alert and Message Dialogs Pattern

## About This Pattern

An alert dialog is a [modal dialog](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/dialog-modal-pattern.html) that interrupts the user's workflow to communicate an important message and acquire a response. Examples include action confirmation prompts and error message confirmations. The [alertdialog](https://www.w3.org/WAI/ARIA/apg/patterns/alertdialog/#alertdialog) role enables assistive technologies and browsers to distinguish alert dialogs from other dialogs so they have the option of giving alert dialogs special treatment, such as playing a system alert sound.

## Example

[Alert Dialog Example](https://www.w3.org/WAI/ARIA/apg/patterns/alertdialog/examples/alertdialog.html): A confirmation prompt that demonstrates an alert dialog.

## Keyboard Interaction

See the keyboard interaction section for the [modal dialog pattern](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/dialog-modal-pattern.html).

## WAI-ARIA Roles, States, and Properties

- The element that contains all elements of the dialog, including the alert message and any dialog buttons, has role [alertdialog](https://www.w3.org/WAI/ARIA/apg/patterns/alertdialog/#alertdialog).
- The dialog container element has [aria-modal](https://www.w3.org/WAI/ARIA/apg/patterns/alertdialog/#aria-modal) set to `true`.
- The element with role `alertdialog` has either:
  - A value for [aria-labelledby](https://www.w3.org/WAI/ARIA/apg/patterns/alertdialog/#aria-labelledby) that refers to the element containing the title of the dialog if the dialog has a visible label.
  - A value for [aria-label](https://www.w3.org/WAI/ARIA/apg/patterns/alertdialog/#aria-label) if the dialog does not have a visible label.
- The element with role `alertdialog` has a value set for [aria-describedby](https://www.w3.org/WAI/ARIA/apg/patterns/alertdialog/#aria-describedby) that refers to the element containing the alert message.

### Note

- Because marking a dialog modal by setting [aria-modal](https://www.w3.org/WAI/ARIA/apg/patterns/alertdialog/#aria-modal) to `true` can prevent users of some assistive technologies from perceiving content outside the dialog, users of those technologies will experience severe negative ramifications if a dialog is marked modal but does not behave as a modal for other users. So, mark a dialog modal **only when both:**
  1. Application code prevents all users from interacting in any way with content outside of it.
  2. Visual styling obscures the content outside of it.
- The `aria-modal` property introduced by ARIA 1.1 replaces [aria-hidden](https://www.w3.org/WAI/ARIA/apg/patterns/alertdialog/#aria-hidden) for informing assistive technologies that content outside a dialog is inert. However, in legacy dialog implementations where `aria-hidden` is used to make content outside a dialog inert for assistive technology users, it is important that:
  1. `aria-hidden` is set to `true` on each element containing a portion of the inert layer.
  2. The dialog element is not a descendant of any element that has `aria-hidden` set to `true`.

---

## Pattern Examples

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/alertdialog/examples/alertdialog/ -->

### Alert Dialog Example

#### About This Example

The below example of a confirmation prompt demonstrates the [Alert Dialog Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/alertdialog-pattern.html). It also includes an example of the [Alert Pattern](https://www.w3.org/WAI/ARIA/apg/alert/alert-pattern.html) to make comparing the experiences provided by the two patterns easy.

To use this example:

- Activate the "discard" button to trigger a confirmation dialog that has the `alertdialog` role.
  - Activating the "yes" button in the confirmation dialog removes the contents of both the "Notes" text area and local storage of the notes.
  - Activating the "no" button or pressing `escape` closes the dialog.
  - The "discard" button is disabled if the notes text area does not contain any text.
- Activate the "save" button to trigger an alert when the contents of the "Notes" text area is saved to [local storage](https://html.spec.whatwg.org/multipage/webstorage.html#the-localstorage-attribute).
  - A successful save triggers a short alert to notify the user that the notes have been saved.
  - The "save" button is disabled if the user's local storage value is the same as the "Notes" field.
- Modify the "notes" text area as needed to enable and disable the discard and save functions.

Similar examples include:

- [Alert](https://www.w3.org/WAI/ARIA/apg/alert/examples/alert.html): a basic alert.
- [Modal Dialog Example](https://www.w3.org/WAI/ARIA/apg/dialog-modal/examples/dialog.html): An example demonstrating multiple layers of modal dialogs with both small and large amounts of content.
- [Date Picker Dialog example](https://www.w3.org/WAI/ARIA/apg/dialog-modal/examples/datepicker-dialog.html): Demonstrates a dialog containing a calendar grid for choosing a date.

#### Example

NotesThis is an example text box, which unsurprisingly contains text. The user is given the option to save this text - which triggers a basic alert - or to discard the text - which triggers an alert dialog that prompts the user for confirmation.

Save Discard

#### Confirmation

Are you sure you want to discard all of your notes?

NoYes

#### Accessibility Features

- The accessible name of the alert dialog is set to its heading ("Confirmation").
- The dialog's prompt ("Are you sure...?") is referenced via `aria-describedby` to ensure that the user is immediately aware of the prompt.
- Focus is automatically set to the first focusable element inside the dialog, which is the "No" `button`. This is the least destructive action, so focusing "No" helps prevent users from accidentally confirming the destructive "Discard" action, which cannot be undone.
- When the buttons are disabled, `aria-disabled` is used instead of the HTML `disabled` attribute so the buttons will remain in the page `Tab` sequence. This makes it easier for screen reader users to discover the buttons and discern how the interface works.

#### Keyboard Support

| Key | Function |
| --- | --- |
| `Tab` | Moves focus to next focusable element inside the dialog. When focus is on the last focusable element in the dialog, moves focus to the first focusable element in the dialog. |
| `Shift` + `Tab` | Moves focus to previous focusable element inside the dialog. When focus is on the first focusable element in the dialog, moves focus to the last focusable element in the dialog. |
| `Escape` | Closes the dialog. |
| `Command` + `S` | (Mac only) Save the contents of the notes `textarea` when focused. |
| `Control` + `S` | (Windows only) Save the contents of the notes `textarea` when focused. |

#### Role, Property, State, and Tabindex Attributes

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `alertdialog` |  | `div` | Identifies the element that serves as the alert dialog container. |
|  | `aria-labelledby="ID_REFERENCE"` | `div` | Gives the alert dialog an accessible name by referring to the element that provides the alert dialog title. |
|  | `aria-describedby="ID_REFERENCE"` | `div` | Gives the alert dialog an accessible description by referring to the alert dialog content that describes the primary message or purpose of the alert dialog. |
|  | `aria-modal="true"` | `div` | Tells assistive technologies that the windows underneath the current alert dialog are not available for interaction (inert). |
| `alert` |  | `div` | Identifies the element that serves as the alert notification. |
|  | `aria-disabled="true"` | `button` | Tells assistive technology users the button cannot be activated. |

##### Notes on `aria-modal` and `aria-hidden`

- The `aria-modal` property was introduced in ARIA 1.1. As a relatively new property, screen reader users may experience varying degrees of support for it.
- Applying the `aria-modal` property to the `dialog` element replaces the technique of using `aria-hidden` on the background for informing assistive technologies that content outside a dialog is inert.
- In legacy dialog implementations where `aria-hidden` is used to make content outside a dialog inert for assistive technology users, it is important that:
  - `aria-hidden` is set to `true` on each element containing a portion of the inert layer.
  - The dialog element is not a descendant of any element that has `aria-hidden` set to `true`.

#### JavaScript and CSS Source Code

- CSS: [alertdialog.css](https://www.w3.org/WAI/ARIA/apg/patterns/alertdialog/css/alertdialog.css)
- JavaScript: [alertdialog.js](https://www.w3.org/WAI/ARIA/apg/patterns/alertdialog/js/alertdialog.js), [utils.js](https://www.w3.org/WAI/ARIA/shared/js/utils.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```
