<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/ -->

# Dialog (Modal) Pattern

## About This Pattern

A [dialog](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/#dialog) is a window overlaid on either the primary window or another dialog window. Windows under a modal dialog are inert. That is, users cannot interact with content outside an active dialog window. Inert content outside an active dialog is typically visually obscured or dimmed so it is difficult to discern, and in some implementations, attempts to interact with the inert content cause the dialog to close.

Like non-modal dialogs, modal dialogs contain their tab sequence. That is, `Tab` and `Shift` + `Tab` do not move focus outside the dialog. However, unlike most non-modal dialogs, modal dialogs do not provide means for moving keyboard focus outside the dialog window without closing the dialog.

The [alertdialog](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/#alertdialog) role is a special-case dialog role designed specifically for dialogs that divert users' attention to a brief, important message. Its usage is described in the [Alert Dialog Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/alertdialog/alertdialog-pattern.html).

## Examples

- [Modal Dialog Example](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/examples/dialog.html): Demonstrates multiple layers of modal dialogs with both small and large amounts of content.
- [Date Picker Dialog Example](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/examples/datepicker-dialog.html): Demonstrates a dialog containing a calendar grid for choosing a date.

## Keyboard Interaction

In the following description, the term tabbable element refers to any element with a `tabindex` value of zero or greater. Note that values greater than 0 are strongly discouraged.

- When a dialog opens, focus moves to an element inside the dialog. See notes below regarding initial focus placement.
- `Tab`:
  - Moves focus to the next tabbable element inside the dialog.
  - If focus is on the last tabbable element inside the dialog, moves focus to the first tabbable element inside the dialog.
- `Shift` + `Tab`:
  - Moves focus to the previous tabbable element inside the dialog.
  - If focus is on the first tabbable element inside the dialog, moves focus to the last tabbable element inside the dialog.
- `Escape`: Closes the dialog.

### Note

1. When a dialog opens, focus moves to an element contained in the dialog. Generally, focus is initially set on the first focusable element. However, the most appropriate focus placement will depend on the nature and size of the content. Examples include:
  - If the dialog content includes semantic structures, such as lists, tables, or multiple paragraphs, that need to be perceived in order to easily understand the content, i.e., if the content would be difficult to understand when announced as a single unbroken string, then it is advisable to add `tabindex="-1"` to a static element at the start of the content and initially focus that element. This makes it easier for assistive technology users to read the content by navigating the semantic structures. Additionally, it is advisable to omit applying `aria-describedby` to the dialog container in this scenario.
  - If content is large enough that focusing the first interactive element could cause the beginning of content to scroll out of view, it is advisable to add `tabindex="-1"` to a static element at the top of the dialog, such as the dialog title or first paragraph, and initially focus that element.
  - If a dialog contains the final step in a process that is not easily reversible, such as deleting data or completing a financial transaction, it may be advisable to set focus on the least destructive action, especially if undoing the action is difficult or impossible. The [Alert Dialog Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/alertdialog/alertdialog-pattern.html) is often employed in such circumstances.
  - If a dialog is limited to interactions that either provide additional information or continue processing, it may be advisable to set focus to the element that is likely to be most frequently used, such as an OK or Continue button.
2. When a dialog closes, focus returns to the element that invoked the dialog unless either:
  - The invoking element no longer exists. Then, focus is set on another element that provides logical work flow.
  - The work flow design includes the following conditions that can occasionally make focusing a different element a more logical choice: For example, a grid has an associated toolbar with a button for adding rows. The Add Rows button opens a dialog that prompts for the number of rows. After the dialog closes, focus is placed in the first cell of the first new row.
    1. It is very unlikely users need to immediately re-invoke the dialog.
    2. The task completed in the dialog is directly related to a subsequent step in the work flow.
3. It is strongly recommended that the tab sequence of all dialogs include a visible element with role `button` that closes the dialog, such as a close icon or cancel button.

## WAI-ARIA Roles, States, and Properties

- The element that serves as the dialog container has a role of [dialog](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/#dialog).
- All elements required to operate the dialog are descendants of the element that has role `dialog`.
- The dialog container element has [aria-modal](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/#aria-modal) set to `true`.
- The dialog has either:
  - A value set for the [aria-labelledby](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/#aria-labelledby) property that refers to a visible dialog title.
  - A label specified by [aria-label](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/#aria-label).
- Optionally, the [aria-describedby](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/#aria-describedby) property is set on the element with the `dialog` role to indicate which element or elements in the dialog contain content that describes the primary purpose or message of the dialog. Specifying descriptive elements enables screen readers to announce the description along with the dialog title and initially focused element when the dialog opens, which is typically helpful only when the descriptive content is simple and can easily be understood without structural information. It is advisable to omit specifying `aria-describedby` if the dialog content includes semantic structures, such as lists, tables, or multiple paragraphs, that need to be perceived in order to easily understand the content, i.e., if the content would be difficult to understand when announced as a single unbroken string.

### Note

- Because marking a dialog modal by setting [aria-modal](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/#aria-modal) to `true` can prevent users of some assistive technologies from perceiving content outside the dialog, users of those technologies will experience severe negative ramifications if a dialog is marked modal but does not behave as a modal for other users. So, mark a dialog modal **only when both:**
  1. Application code prevents all users from interacting in any way with content outside of it.
  2. Visual styling obscures the content outside of it.
- The `aria-modal` property introduced by ARIA 1.1 replaces [aria-hidden](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/#aria-hidden) for informing assistive technologies that content outside a dialog is inert. However, in legacy dialog implementations where `aria-hidden` is used to make content outside a dialog inert for assistive technology users, it is important that:
  1. `aria-hidden` is set to `true` on each element containing a portion of the inert layer.
  2. The dialog element is not a descendant of any element that has `aria-hidden` set to `true`.

---

## Pattern Examples

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/examples/datepicker-dialog/ -->

### Date Picker Dialog Example

#### About This Example

The example below includes a date input field and a button that opens a date picker that implements the [Dialog (Modal) Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal-pattern.html). The dialog contains a calendar that uses the [grid pattern](https://www.w3.org/WAI/ARIA/apg/grid/grid-pattern.html) to present buttons that enable the user to choose a day from the calendar. Choosing a date from the calendar closes the dialog and populates the date input field. When the dialog is opened, if the input field is empty, or does not contain a valid date, then the current date is focused in the calendar. Otherwise, the focus is placed on the day in the calendar that matches the value of the date input field.

Similar examples include:

- [Alert Dialog Example](https://www.w3.org/WAI/ARIA/apg/alertdialog/examples/alertdialog.html): A confirmation prompt that demonstrates an alert dialog.
- [Modal Dialog Example](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/dialog.html): An example demonstrating multiple layers of modal dialogs with both small and large amounts of content.
- [Date Picker Combobox](https://www.w3.org/WAI/ARIA/apg/combobox/examples/combobox-datepicker.html): An editable date input combobox that opens a dialog containing a calendar grid and buttons for navigating by month and year.

#### Example

Date

(date format: mm/dd/yyyy)

#### February 2020

| Su | Mo | Tu | We | Th | Fr | Sa |
| --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  | 1 |
| 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| 9 | 10 | 11 | 12 | 13 | 14 | 15 |
| 16 | 17 | 18 | 19 | 20 | 21 | 22 |
| 23 | 24 | 25 | 26 | 27 | 28 | 29 |
| 30 | 31 |  |  |  |  |  |

CancelOK

#### Accessibility Features

- The description of the date format is associated with the text input via `aria-describedby`, making it available to assistive technologies as an accessible description.
- After a date is chosen, the accessible name of the "Choose Date" button is changed to "Change Date, DATE_STRING" where DATE_STRING is the selected date. So, when the dialog closes and focus returns to the button, screen reader users hear confirmation of the selected date.
- In the dialog, shortcut keys are assigned to the additional buttons for changing the month and year displayed in the calendar.
- The calendar heading displaying the month and year is marked up as a live region so screen reader users get feedback from the buttons and keyboard commands that change the month and year.
- Keyboard help is displayed at the bottom of the dialog. A live region is used to announce it to screen reader users when focus moves into the calendar grid.
- To facilitate compact visual design in the calendar, the day names in the column headers are abbreviated to two characters. However, this makes it more difficult for screen reader users to understand the day names. So, full day names are provided to assistive technologies in the HTML `abbr` attribute on the column headers, enabling screen readers to announce the full names when users navigate the grid.
- High contrast support for focus and hover styling of the controls in the dialog box use the CSS border property:
  - When a button or date cell receives focus a border is added.
  - When hovering over a button or date cell with a pointing device a border is added.
  - By default buttons and date cells do not have a border, padding is used as a placeholder for the added border for focus and hover styling.

#### Keyboard Support

##### Choose Date Button

| Key | Function |
| --- | --- |
| `Space`, `Enter` | Open the date picker dialog. Move focus to selected date, i.e., the date displayed in the date input text field. If no date has been selected, places focus on the current date. |

##### Date Picker Dialog

| Key | Function |
| --- | --- |
| `ESC` | Closes the dialog and returns focus to the "Choose Date" button. |
| `Tab` | Moves focus to next element in the dialog `Tab` sequence. Note that, as specified in the [Grid Pattern](https://www.w3.org/WAI/ARIA/apg/grid/grid-pattern.html), only one button in the calendar grid is in the `Tab` sequence. If focus is on the last button (i.e., "OK"), moves focus to the first button (i.e. "Previous Year"). |
| `Shift` + `Tab` | Moves focus to previous element in the dialog `Tab` sequence. Note that, as specified in the [Grid Pattern](https://www.w3.org/WAI/ARIA/apg/grid/grid-pattern.html), only one button in the calendar grid is in the `Tab` sequence. If focus is on the first button (i.e., "Previous Year"), moves focus to the last button (i.e. "OK"). |

##### Date Picker Dialog: Month/Year Buttons

| Key | Function |
| --- | --- |
| `Space`, `Enter` | Change the month and/or year displayed in the calendar grid. |

##### Date Picker Dialog: Date Grid

| Key | Function |
| --- | --- |
| `Space`, `Enter` | Select the date, close the dialog, and move focus to the "Choose Date" button. Update the value of the "Date" input with the selected date. Update the accessible name of the "Choose Date" button to include the selected date. |
| `Up Arrow` | Moves focus to the same day of the previous week. |
| `Down Arrow` | Moves focus to the same day of the next week. |
| `Right Arrow` | Moves focus to the next day. |
| `Left Arrow` | Moves focus to the previous day. |
| `Home` | Moves focus to the first day (e.g Sunday) of the current week. |
| `End` | Moves focus to the last day (e.g. Saturday) of the current week. |
| `Page Up` | Changes the grid of dates to the previous month. Moves focus to the day of the month that has the same number. If that day does not exist, moves focus to the last day of the month. |
| `Shift` + `Page Up` | Changes the grid of dates to the same month in the previous year. Moves focus to the day of the month that has the same number. If that day does not exist, moves focus to the last day of the month. |
| `Page Down` | Changes the grid of dates to the next month. Moves focus to the day of the month that has the same number. If that day does not exist, moves focus to the last day of the month. |
| `Shift` + `Page Down` | Changes the grid of dates to the same month in the next year. Moves focus to the day of the month that has the same number. If that day does not exist, moves focus to the last day of the month. |

##### Date Picker Dialog: OK and Cancel Buttons

| Key | Function |
| --- | --- |
| `Space`, `Enter` | Activates the button: "Cancel": Closes the dialog, moves focus to "Choose Date" button, does not update date in date input. "OK": Closes the dialog, moves focus to "Choose Date" button, updates date in date input, updates accessible name of the "Choose Date" button to include the selected date. |

#### Role, Property, State, and Tabindex Attributes

##### Textbox

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
|  | `aria-describedby="ID_REFERENCE"` | `input` | Identifies the element that provides an accessible description for the textbox, enabling assistive technologies to associate the date format description with the input. |

##### Choose Date Button

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
|  | `aria-label="String"` | `button` | The initial value of accessible name is "Choose Date". When users select a date, the accessible name is changed to "Change Date, DATE_STRING" where DATE_STRING is the selected date. |

##### Date Picker Dialog

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `dialog` |  | `div` | Identifies the element as a dialog . |
|  | `aria-modal="true"` | `div` | Indicates the dialog is modal. |
|  | `aria-label="string"` | `div` | Defines the accessible name for the dialog. |
|  | `aria-live="polite"` | `h2` | When the month and/or year changes the content of the `h2` element is updated. Indicates the `h2` should be automatically announced by screen readers. |
|  | `aria-live="polite"` | `div` | Indicates the element that displays information about keyboard commands for navigating the grid should be automatically announced by screen readers. The script slightly delays display of the information, so screen readers are more likely to read it after information related to change of focus. |

##### Date Picker Dialog: Calendar Navigation Buttons

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
|  | `aria-label="String"` | `button` | Defines the accessible name of the button (e.g. "Next Year"). |

##### Date Picker Dialog: Date Grid

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `grid` |  | `table` | Identifies the `table` element as a `grid` widget. Since the `grid` role is applied to a `table` element, the `row`, `columnheader`, and `gridcell` roles do not need to be specified because they are implied by `tr`, `th`, and `td` tags. |
|  | `aria-labelledby="ID_REFERENCE"` | `table` | Identifies the element that provides the accessible name for the `grid`. |
|  | `tabindex="0"` | `td` | Makes the cell focusable and includes it in the dialog `Tab` sequence. Set dynamically by the JavaScript when the element is to be included in the dialog `Tab` sequence. At any given time, only one `gridcell` within the grid is in the dialog `Tab` sequence. This approach to managing focus is described in the section on [Managing Focus Within Components Using a Roving tabindex](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_roving_tabindex). |
|  | `tabindex="-1"` | `td` | Makes the cell focusable and excludes it from the dialog `Tab` sequence. Changed dynamically to `0` by the JavaScript when the cell is to be included in the dialog `Tab` sequence. At any given time, only one `gridcell` within the grid is in the dialog `Tab` sequence. This approach to managing focus is described in the section on [Managing Focus Within Components Using a Roving tabindex](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_roving_tabindex). |
|  | `aria-selected="true"` | `td` | Identifies the cell containing the currently selected date, i.e., the date value present in the date input. Only set on the cell containing the currently selected date; no other cells have `aria-selected` specified. |

**Note:** Since the names of the days of the week in the column headers are abbreviated to two characters, they may be difficult to understand when announced by a screen reader. An alternative column header name can be provided to screen readers by applying the `abbr` attribute to the `th` elements. So, each `th` element includes a `abbr` attribute containing the full spelling of the name of the day for that column.

#### JavaScript and CSS Source Code

- CSS: [datepicker-dialog.css](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/css/datepicker-dialog.css)
- JavaScript: [datepicker-dialog.js](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/js/datepicker-dialog.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/examples/dialog/ -->

### Modal Dialog Example

#### About This Example

Following is an example implementation of the [Dialog (Modal) Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal-pattern.html). The below Add Delivery Address button opens a modal dialog that contains two buttons that open other dialogs. The accessibility features section explains the rationale for initial focus placement and use of `aria-describedby` in each dialog.

Similar examples include:

- [Alert Dialog Example](https://www.w3.org/WAI/ARIA/apg/alertdialog/examples/alertdialog.html): A confirmation prompt that demonstrates an alert dialog.
- [Date Picker Dialog example](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/datepicker-dialog.html): Demonstrates a dialog containing a calendar grid for choosing a date.

#### Example

Add Delivery Address

### Add Delivery Address

Street:

City:

State:

Zip:

Special instructions:

For example, gate code or other information to help the driver find you

Verify AddressAddCancel

### Verification Result

This is just a demonstration. If it were a real application, it would provide a message telling whether the entered address is valid.

For demonstration purposes, this dialog has a lot of text. It demonstrates a scenario where:

- The first interactive element, the help link, is at the bottom of the dialog.
- If focus is placed on the first interactive element when the dialog opens, the validation message may not be visible.
- If the validation message is visible and the focus is on the help link, then the focus may not be visible.
- When the dialog opens, it is important that both:
  - The beginning of the text is visible so users do not have to scroll back to start reading.
  - The keyboard focus always remains visible.

There are several ways to resolve this issue:

- Place an interactive element at the top of the dialog, e.g., a button or link.
- Make a static element focusable, e.g., the dialog title or the first block of text.

Please *DO NOT* make the element with role dialog focusable!

- The larger a focusable element is, the more difficult it is to visually identify the location of focus, especially for users with a narrow field of view.
- The dialog has a visual border, so creating a clear visual indicator of focus when the entire dialog has focus is not very feasible.
- Screen readers read the label and content of focusable elements. The dialog contains its label and a lot of content! If a dialog like this one has focus, the actual focus is difficult to comprehend.

In this dialog, the first paragraph has `tabindex=-1`. The first paragraph is also contained inside the element that provides the dialog description, i.e., the element that is referenced by `aria-describedby`. With some screen readers, this may have one negative but relatively insignificant side effect when the dialog opens -- the first paragraph may be announced twice. Nonetheless, making the first paragraph focusable and setting the initial focus on it is the most broadly accessible option.

[link to help](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/examples/dialog/#)accepting an alternative formClose

### Address Added

The address you provided has been added to your list of delivery addresses. It is ready for immediate use. If you wish to remove it, you can do so from [your profile.](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/examples/dialog/#)

OK

### End of the Road!

You activated a fake link or button that goes nowhere! The link or button is present for demonstration purposes only.

Close

#### Accessibility Features

1. To make the content easier to read when displayed on small screens, the dialog fills 100% of the screen. Completely covering the background window also hides background movement that occurs on some mobile devices when scrolling content inside the dialog.
2. Focus and accessible descriptions are set based on the content of each dialog.
  1. Add Delivery Address dialog (id=dialog1):
    - Initial focus is set on the first input, which is the first focusable element.
    - The dialog does not need `aria-describedby` since there is no static text that describes it.
    - When the dialog closes as a result of the Cancel action, the user's point of regard is maintained by returning focus to the Add Delivery Address button.
    - When the dialog closes as a result of the Add action and the Address Added dialog replaces the Add Delivery Address dialog, the Add Delivery Address dialog passes a reference to the Add Delivery Address button to the Address Added dialog so that it can maintain the user's point of regard when it closes.
  2. Verification Result dialog (id=dialog2):
    - Initial focus is set on the first paragraph because the first interactive element is at the bottom, which is out of view due to the length of the text.
    - To support screen reader user awareness of the dialog text, the dialog text is wrapped in a `div` that is referenced by `aria-describedby`.
    - When the dialog closes, to maintain the user's point of regard, focus returns to the Verify Address button.
    - The text of this dialog describes design considerations for initial focus and accessible descriptions in dialogs with large amounts of text.
  3. Address Added dialog (id=dialog3):
    - Initial focus is set on the OK button, which is the last focusable element. This is for efficiency since most users will simply dismiss the dialog as soon as they have read the message. Users can press `Tab` to focus on the My Profile link.
    - The element containing the dialog message is referenced by `aria-describedby` to hint to screen readers that it should be announced when the dialog opens.
    - When the dialog closes, the user's point of regard is maintained by setting focus on the Add Delivery Address button.
  4. End of the Road! dialog (id=dialog4):
    - This dialog has only one focusable element, which receives focus when the dialog opens.
    - Like dialog3, `aria-describedby` is used to facilitate message announcement for screen reader users.
    - Like all other dialogs in this example except for the Address Added confirmation dialog, when it closes, the user's point of regard is maintained by returning focus to the element that triggered display of the dialog.

#### Keyboard Support

| Key | Function |
| --- | --- |
| `Tab` | Moves focus to next focusable element inside the dialog. When focus is on the last focusable element in the dialog, moves focus to the first focusable element in the dialog. |
| `Shift` + `Tab` | Moves focus to previous focusable element inside the dialog. When focus is on the first focusable element in the dialog, moves focus to the last focusable element in the dialog. |
| `Escape` | Closes the dialog. |

#### Role, Property, State, and Tabindex Attributes

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `dialog` |  | `div` | Identifies the element that serves as the dialog container. |
|  | `aria-labelledby=IDREF` | `div` | Gives the dialog an accessible name by referring to the element that provides the dialog title. |
|  | `aria-describedby=IDREF` | `div` | Gives the dialog an accessible description by referring to the dialog content that describes the primary message or purpose of the dialog. Used in three of the four dialogs included in the example. See the above accessibility features section for an explanation. |
|  | `aria-modal=true` | `div` | Tells assistive technologies that the windows underneath the current dialog are not available for interaction (inert). |

##### Notes on `aria-modal` and `aria-hidden`

1. The `aria-modal` property was introduced in ARIA 1.1. As a new property, screen reader users may experience varying degrees of support for it.
2. Applying the `aria-modal` property to the `dialog` element replaces the technique of using `aria-hidden` on the background for informing assistive technologies that content outside a dialog is inert.
3. In legacy dialog implementations where `aria-hidden` is used to make content outside a dialog inert for assistive technology users, it is important that:
  1. `aria-hidden` is set to `true` on each element containing a portion of the inert layer.
  2. The dialog element is not a descendant of any element that has `aria-hidden` set to `true`.

#### Assistive Technology Support

[Learn how to interpret and use assistive technology support data](https://www.w3.org/WAI/ARIA/about/at-support-tables/at-support-tables.html)

#### JavaScript and CSS Source Code

- CSS: [dialog.css](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/css/dialog.css)
- JavaScript: [dialog.js](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/js/dialog.js), [utils.js](https://www.w3.org/WAI/ARIA/shared/js/utils.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```
