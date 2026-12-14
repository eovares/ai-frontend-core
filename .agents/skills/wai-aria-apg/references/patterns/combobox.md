<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/combobox/ -->

# Combobox Pattern

## About This Pattern

A [combobox](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/#combobox) is an input widget that has an associated popup. The popup enables users to choose a value for the input from a collection. The popup may be a [listbox](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/listbox-pattern.html), [grid](https://www.w3.org/WAI/ARIA/apg/patterns/grid/grid-pattern.html), [tree](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/treeview-pattern.html), or [dialog.](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/dialog-modal-pattern.html)

In some implementations, the popup presents allowed values, while in other implementations, the popup presents suggested values. Many implementations also include a third optional element -- a graphical Open button adjacent to the combobox, which indicates availability of the popup. Activating the Open button displays the popup if suggestions are available.

The combobox pattern supports several optional behaviors. The one that most shapes interaction is text input. Some comboboxes allow users to type and edit text in the combobox and others do not. If a combobox does not support text input, it is referred to as select-only, meaning the only way users can set its value is by selecting a value in the popup. For example, in some browsers, an HTML `select` element with `size="1"` is presented to assistive technologies as a combobox. Alternatively, if a combobox supports text input, it is referred to as editable. An editable combobox may either allow users to input any arbitrary value, or it may restrict its value to a discrete set of allowed values, in which case typing input serves to filter suggestions presented in the popup.

The popup is hidden by default, i.e., the default state is collapsed. The conditions that trigger expansion -- display of the popup --are specific to each implementation. Some possible conditions that trigger expansion include:

- It is displayed when the `Down Arrow` key is pressed or the Open button is activated. Optionally, if the combobox is editable and contains a string that does not match an allowed value, expansion does not occur.
- It is displayed when the combobox receives focus even if the combobox is editable and empty.
- If the combobox is editable, the popup is displayed only if a certain number of characters are typed in the combobox and those characters match some portion of one of the suggested values.

Combobox widgets are useful for acquiring user input in either of two scenarios:

1. The value must be one of a predefined set of allowed values, e.g., a location field must contain a valid location name. Note that the listbox and menu button patterns are also useful in this scenario; differences between combobox and alternative patterns are described below.
2. An arbitrary value is allowed, but it is advantageous to suggest possible values to users. For example, a search field may suggest similar or previous searches to save the user time.

The nature of possible values presented by a popup and the way they are presented is called the autocomplete behavior. Comboboxes can have one of four forms of autocomplete:

1. **No autocomplete:** The combobox is editable, and when the popup is triggered, the suggested values it contains are the same regardless of the characters typed in the combobox. For example, the popup suggests a set of recently entered values, and the suggestions do not change as the user types.
2. **List autocomplete with manual selection:** When the popup is triggered, it presents suggested values. If the combobox is editable, the suggested values complete or logically correspond to the characters typed in the combobox. The character string the user has typed will become the value of the combobox unless the user selects a value in the popup.
3. **List autocomplete with automatic selection:** The combobox is editable, and when the popup is triggered, it presents suggested values that complete or logically correspond to the characters typed in the combobox, and the first suggestion is automatically highlighted as selected. The automatically selected suggestion becomes the value of the combobox when the combobox loses focus unless the user chooses a different suggestion or changes the character string in the combobox.
4. **List with inline autocomplete:** This is the same as list with automatic selection with one additional feature. The portion of the selected suggestion that has not been typed by the user, a completion string, appears inline after the input cursor in the combobox. The inline completion string is visually highlighted and has a selected state.

If a combobox is editable and has any form of list autocomplete, the popup may appear and disappear as the user types. For example, if the user types a two character string that triggers five suggestions to be displayed but then types a third character that forms a string that does not have any matching suggestions, the popup may close and, if present, the inline completion string disappears.

Two other widgets that are also visually compact and enable users to make a single choice from a set of discrete choices are [listbox](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/listbox-pattern.html) and [menu button](https://www.w3.org/WAI/ARIA/apg/patterns/menu-button/menu-button-pattern.html). One feature that distinguishes combobox from both listbox and menu button is that the user's choice can be presented as a value in an editable field, which gives users the ability to select some or all of the value for copying to the clipboard. Comboboxes and menu buttons can be implemented so users can explore the set of allowed choices without losing a previously made choice. That is, users can navigate the set of available choices in a combobox popup or menu and then press `escape`, which closes the popup or menu without changing previous input. In contrast, navigating among options in a single-select listbox immediately changes its value, and `Escape` does not provide an undo mechanism. Comboboxes and listboxes can be marked as required with `aria-required="true"`, and they have an accessible name that is distinct from their value. Thus, when assistive technology users focus either a combobox or listbox in its default state, they can perceive both a name and value for the widget. However, a menu button cannot be marked required, and while it has an accessible name, it does not have a value so is not suitable for conveying the user's choice in its collapsed state.

## Examples

- [Select-Only Combobox](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/examples/combobox-select-only.html): A single-select combobox with no text input that is functionally similar to an HTML `select` element.
- [Editable Combobox with Both List and Inline Autocomplete](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/examples/combobox-autocomplete-both.html): An editable combobox that demonstrates the autocomplete behavior known as list with inline autocomplete.
- [Editable Combobox with List Autocomplete](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/examples/combobox-autocomplete-list.html): An editable combobox that demonstrates the autocomplete behavior known as list with manual selection.
- [Editable Combobox Without Autocomplete](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/examples/combobox-autocomplete-none.html): An editable combobox that demonstrates the behavior associated with `aria-autocomplete=none`.
- [Editable Combobox with Grid Popup](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/examples/grid-combo.html): An editable combobox that presents suggestions in a grid, enabling users to navigate descriptive information about each suggestion.
- [Date Picker Combobox](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/examples/combobox-datepicker.html): An editable date input combobox that opens a dialog containing a calendar grid and buttons for navigating by month and year.

## Keyboard Interaction

- `Tab`: The combobox is in the page `Tab` sequence.
- Note: The popup indicator icon or button (if present), the popup, and the popup descendants are excluded from the page `Tab` sequence.

### Combobox Keyboard Interaction

When focus is in the combobox:

- `Down Arrow`: If the popup is available, moves focus into the popup:
  - If the autocomplete behavior automatically selected a suggestion before `Down Arrow` was pressed, focus is placed on the suggestion following the automatically selected suggestion.
  - Otherwise, places focus on the first focusable element in the popup.
- `Up Arrow` (Optional): If the popup is available, places focus on the last focusable element in the popup.
- `Escape`: Dismisses the popup if it is visible. Optionally, if the popup is hidden before `Escape` is pressed, clears the combobox.
- `Enter`: If the combobox is editable and an autocomplete suggestion is selected in the popup, accepts the suggestion either by placing the input cursor at the end of the accepted value in the combobox or by performing a default action on the value. For example, in a messaging application, the default action may be to add the accepted value to a list of message recipients and then clear the combobox so the user can add another recipient.
- Printable Characters:
  - If the combobox is editable, type characters in the combobox. Note that some implementations may regard certain characters as invalid and prevent their input.
  - If the combobox is not editable, optionally moves focus to a value that starts with the typed characters.
- If the combobox is editable, it supports standard single line text editing keys appropriate for the device platform (see note below).
- `Alt` + `Down Arrow` (Optional): If the popup is available but not displayed, displays the popup without moving focus.
- `Alt` + `Up Arrow` (Optional): If the popup is displayed:
  - If the popup contains focus, returns focus to the combobox.
  - Closes the popup.

#### Note

Standard single line text editing keys appropriate for the device platform:

1. include keys for input, cursor movement, selection, and text manipulation.
2. Standard key assignments for editing functions depend on the device operating system.
3. The most robust approach for providing text editing functions is to rely on browsers, which supply them for HTML inputs with type text and for elements with the `contenteditable` HTML attribute.
4. **IMPORTANT:** Ensure JavaScript does not interfere with browser-provided text editing functions by capturing key events for the keys used to perform them.

### Listbox Popup Keyboard Interaction

When focus is in a listbox popup:

- `Enter`: Accepts the focused option in the listbox by closing the popup, placing the accepted value in the combobox, and if the combobox is editable, placing the input cursor at the end of the value.
- `Escape`: Closes the popup and returns focus to the combobox. Optionally, if the combobox is editable, clears the contents of the combobox.
- `Down Arrow`: Moves focus to and selects the next option. If focus is on the last option, either returns focus to the combobox or does nothing.
- `Up Arrow`: Moves focus to and selects the previous option. If focus is on the first option, either returns focus to the combobox or does nothing.
- `Right Arrow`: If the combobox is editable, returns focus to the combobox without closing the popup and moves the input cursor one character to the right. If the input cursor is on the right-most character, the cursor does not move.
- `Left Arrow`: If the combobox is editable, returns focus to the combobox without closing the popup and moves the input cursor one character to the left. If the input cursor is on the left-most character, the cursor does not move.
- `Home` (Optional): Either moves focus to and selects the first option or, if the combobox is editable, returns focus to the combobox and places the cursor on the first character.
- `End` (Optional): Either moves focus to the last option or, if the combobox is editable, returns focus to the combobox and places the cursor after the last character.
- Any printable character:
  - If the combobox is editable, returns the focus to the combobox without closing the popup and types the character.
  - Otherwise, moves focus to the next option with a name that starts with the characters typed.
- `Backspace` (Optional): If the combobox is editable, returns focus to the combobox and deletes the character prior to the cursor.
- `Delete` (Optional): If the combobox is editable, returns focus to the combobox, removes the selected state if a suggestion was selected, and removes the inline autocomplete string if present.

#### Note

1. DOM Focus is maintained on the combobox and the assistive technology focus is moved within the listbox using `aria-activedescendant` as described in [Managing Focus in Composites Using aria-activedescendant](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/keyboard-interface-practice.html#kbd_focus_activedescendant).
2. Selection follows focus in the listbox; the listbox allows only one suggested value to be selected at a time for the combobox value.

### Grid Popup Keyboard Interaction

In a grid popup, each suggested value may be represented by either a single cell or an entire row. See notes below for how this aspect of grid design effects the keyboard interaction design and the way that selection moves in response to focus movements.

- `Enter`: Accepts the currently selected suggested value by closing the popup, placing the selected value in the combobox, and if the combobox is editable, placing the input cursor at the end of the value.
- `Escape`: Closes the popup and returns focus to the combobox. Optionally, if the combobox is editable, clears the contents of the combobox.
- `Right Arrow`: Moves focus one cell to the right. Optionally, if focus is on the right-most cell in the row, focus may move to the first cell in the following row. If focus is on the last cell in the grid, either does nothing or returns focus to the combobox.
- `Left Arrow`: Moves focus one cell to the left. Optionally, if focus is on the left-most cell in the row, focus may move to the last cell in the previous row. If focus is on the first cell in the grid, either does nothing or returns focus to the combobox.
- `Down Arrow`: Moves focus one cell down. If focus is in the last row of the grid, either does nothing or returns focus to the combobox.
- `Up Arrow`: Moves focus one cell up. If focus is in the first row of the grid, either does nothing or returns focus to the combobox.
- `Page Down` (Optional): Moves focus down an author-determined number of rows, typically scrolling so the bottom row in the currently visible set of rows becomes one of the first visible rows. If focus is in the last row of the grid, focus does not move.
- `Page Up` (Optional): Moves focus up an author-determined number of rows, typically scrolling so the top row in the currently visible set of rows becomes one of the last visible rows. If focus is in the first row of the grid, focus does not move.
- `Home` (Optional): **Either:**
  - Moves focus to the first cell in the row that contains focus. Or, if the grid has fewer than three cells per row or multiple suggested values per row, focus may move to the first cell in the grid.
  - If the combobox is editable, returns focus to the combobox and places the cursor on the first character.
- `End` (Optional): **Either:**
  - Moves focus to the last cell in the row that contains focus. Or, if the grid has fewer than three cells per row or multiple suggested values per row, focus may move to the last cell in the grid.
  - If the combobox is editable, returns focus to the combobox and places the cursor after the last character.
- `Control` + `Home` (optional): moves focus to the first row.
- `Control` + `End` (Optional): moves focus to the last row.
- Any printable character: If the combobox is editable, returns the focus to the combobox without closing the popup and types the character.
- `Backspace` (Optional): If the combobox is editable, returns focus to the combobox and deletes the character prior to the cursor.
- `Delete` (Optional): If the combobox is editable, returns focus to the combobox, removes the selected state if a suggestion was selected, and removes the inline autocomplete string if present.

#### Note

1. DOM Focus is maintained on the combobox and the assistive technology focus is moved within the grid using `aria-activedescendant` as described in [Managing Focus in Composites Using aria-activedescendant](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/keyboard-interface-practice.html#kbd_focus_activedescendant).
2. The grid allows only one suggested value to be selected at a time for the combobox value.
3. In a grid popup, each suggested value may be represented by either a single cell or an entire row. This aspect of design effects focus and selection movement:
  1. If every cell contains a different suggested value:
    - Selection follows focus so that the cell containing focus is selected.
    - Horizontal arrow key navigation typically wraps from one row to another.
    - Vertical arrow key navigation typically wraps from one column to another.
  2. If all cells in a row contain information about the same suggested value:
    - Either the row containing focus is selected or a cell containing a suggested value is selected when any cell in the same row contains focus.
    - Horizontal key navigation may wrap from one row to another.
    - Vertical arrow key navigation **does not** wrap from one column to another.

### Tree Popup Keyboard Interaction

In some implementations of tree popups, some or all parent nodes may serve as suggestion category labels so may not be selectable values. See notes below for how this aspect of the design effects the way selection moves in response to focus movements.

When focus is in a vertically oriented tree popup:

- `Enter`: Accepts the currently selected suggested value by closing the popup, placing the selected value in the combobox, and if the combobox is editable, placing the input cursor at the end of the value.
- `Escape`: Closes the popup and returns focus to the combobox. Optionally, clears the contents of the combobox.
- `Right arrow`:
  - When focus is on a closed node, opens the node; focus and selection do not move.
  - When focus is on a open node, moves focus to the first child node and selects it if it is selectable.
  - When focus is on an end node, does nothing.
- `Left arrow`:
  - When focus is on an open node, closes the node.
  - When focus is on a child node that is also either an end node or a closed node, moves focus to its parent node and selects it if it is selectable.
  - When focus is on a root node that is also either an end node or a closed node, does nothing.
- `Down Arrow`: Moves focus to the next node that is focusable without opening or closing a node and selects it if it is selectable.
- `Up Arrow`: Moves focus to the previous node that is focusable without opening or closing a node and selects it if it is selectable.
- `Home`: Moves focus to the first focusable node in the tree without opening or closing a node and selects it if it is selectable.
- `End`: Moves focus to the last focusable node in the tree without opening or closing a node and selects it if it is selectable.
- Any printable character:
  - If the combobox is editable, returns the focus to the combobox without closing the popup and types the character.
  - Otherwise, moves focus to the next suggested value with a name that starts with the characters typed.

#### Note

1. DOM Focus is maintained on the combobox and the assistive technology focus is moved within the tree using `aria-activedescendant` as described in [Managing Focus in Composites Using aria-activedescendant](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/keyboard-interface-practice.html#kbd_focus_activedescendant).
2. The tree allows only one suggested value to be selected at a time for the combobox value.
3. In a tree popup, some or all parent nodes may not be selectable values; they may serve as category labels for suggested values. If focus moves to a node that is not a selectable value, either:
  - The previously selected node, if any, remains selected until focus moves to a node that is selectable.
  - There is no selected value.
  - In either case, focus is visually distinct from selection so users can readily see if a value is selected or not.
4. If nodes in the tree are arranged horizontally ([aria-orientation](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/#aria-orientation) is set to `horizontal`):
  1. `Down Arrow` performs as `Right Arrow` is described above, and vice versa.
  2. `Up Arrow` performs as `Left Arrow` is described above, and vice versa.

### Dialog Popup Keyboard Interaction

When focus is in a dialog popup:

- There are two ways to close the popup and return focus to the combobox:
  1. Perform an action in the dialog, such as activate a button, that specifies a value for the combobox.
  2. Cancel out of the dialog, e.g., press `Escape` or activate the cancel button in the dialog. Canceling either returns focus to the text box without changing the combobox value or returns focus to the combobox and clears the combobox.
- The dialog implements the keyboard interaction defined in the [modal dialog pattern.](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/dialog-modal-pattern.html)

#### Note

Unlike other combobox popups, dialogs do not support `aria-activedescendant` so DOM focus moves into the dialog from the combobox.

## WAI-ARIA Roles, States, and Properties

- The element that serves as an input and displays the combobox value has role [combobox](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/#combobox).
- The combobox element has [aria-controls](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/#aria-controls) set to a value that refers to the element that serves as the popup. Note that `aria-controls` only needs to be set when the popup is visible. However, it is valid to reference an element that is not visible.
- The popup is an element that has role [listbox](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/#listbox), [tree](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/#tree), [grid](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/#grid), or [dialog](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/#dialog).
- If the popup has a role other than `listbox`, the element with role `combobox` has [aria-haspopup](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/#aria-haspopup) set to a value that corresponds to the popup type. That is, `aria-haspopup` is set to `grid`, `tree`, or `dialog`. Note that elements with role `combobox` have an implicit `aria-haspopup` value of `listbox`.
- When the combobox popup is not visible, the element with role `combobox` has [aria-expanded](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/#aria-expanded) set to `false`. When the popup element is visible, `aria-expanded` is set to `true`. Note that elements with role `combobox` have a default value for `aria-expanded` of `false`.
- When a combobox receives focus, DOM focus is placed on the combobox element.
- When a descendant of a listbox, grid, or tree popup is focused, DOM focus remains on the combobox and the combobox has [aria-activedescendant](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/#aria-activedescendant) set to a value that refers to the focused element within the popup.
- For a combobox that controls a listbox, grid, or tree popup, when a suggested value is visually indicated as the currently selected value, the `option`, `gridcell`, `row`, or `treeitem` containing that value has [aria-selected](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/#aria-selected) set to `true`.
- If the combobox has a visible label and the combobox element is an HTML element that can be labelled using the HTML `label` element (e.g., the `input` element), it is labeled using the `label` element. Otherwise, if it has a visible label, the combobox element has [aria-labelledby](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/#aria-labelledby) set to a value that refers to the labelling element. Otherwise, the combobox element has a label provided by [aria-label](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/#aria-label).
- The combobox element has [aria-autocomplete](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/#aria-autocomplete) set to a value that corresponds to its autocomplete behavior:
  - `none`: When the popup is displayed, the suggested values it contains are the same regardless of the characters typed in the combobox.
  - `list`: When the popup is triggered, it presents suggested values. If the combobox is editable, the values complete or logically correspond to the characters typed in the combobox.
  - `both`: When the popup is triggered, it presents suggested values that complete or logically correspond to the characters typed in the combobox. In addition, the portion of the selected suggestion that has not been typed by the user, known as the completion string, appears inline after the input cursor in the combobox. The inline completion string is visually highlighted and has a selected state.

### Note

1. In ARIA 1.0, the combobox referenced its popup with [aria-owns](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/#aria-owns) instead of [aria-controls](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/#aria-controls). While user agents might support comboboxes with [aria-owns](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/#aria-owns) for backwards compatibility with legacy content, it is strongly recommended that authors use [aria-controls](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/#aria-controls).
2. When referring to the roles, states, and properties documentation for the below list of patterns used for popups, keep in mind that a combobox is a single-select widget where selection follows focus in the popup.
3. The roles, states, and properties for popup elements are defined in their respective design patterns:
  - [Listbox Roles, States, and Properties](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/listbox-pattern.html#roles_states_properties)
  - [Grid Roles, States, and Properties](https://www.w3.org/WAI/ARIA/apg/patterns/grid/grid-pattern.html#roles_states_properties)
  - [Tree Roles, States, and Properties](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/treeview-pattern.html#roles_states_properties)
  - [Dialog Roles, States, and Properties](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/dialog-modal-pattern.html#roles_states_properties)

---

## Pattern Examples

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/combobox/examples/combobox-autocomplete-both/ -->

### Editable Combobox With Both List and Inline Autocomplete Example

#### About This Example

The below combobox for choosing the name of a US state or territory demonstrates the [Combobox Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/combobox-pattern.html). The design pattern describes four types of autocomplete behavior. This example illustrates the autocomplete behavior referred to in the pattern as list with inline completion. If the user types one or more characters in the edit box and the typed characters match the beginning of the name of one or more states or territories, a listbox popup appears containing the matching names, and the first match is automatically selected. In addition, the portion of the selected suggestion that has not been typed by the user, a completion string, appears inline after the input cursor in the textbox. The automatically selected suggestion becomes the value of the textbox when the combobox loses focus unless the user chooses a different suggestion or changes the character string in the textbox. Note that this implementation enables users to input the name of a state or territory, but it does not prevent input of any other arbitrary value.

Similar examples include:

- [Select-Only Combobox](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/combobox-select-only.html): A single-select combobox with no text input that is functionally similar to an HTML `select` element.
- [Editable Combobox with List Autocomplete](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/combobox-autocomplete-list.html): An editable combobox that demonstrates the autocomplete behavior known as list with manual selection.
- [Editable Combobox Without Autocomplete](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/combobox-autocomplete-none.html): An editable combobox that demonstrates the behavior associated with `aria-autocomplete=none`.
- [Editable Combobox with Grid Popup](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/grid-combo.html): An editable combobox that presents suggestions in a grid, enabling users to navigate descriptive information about each suggestion.
- [Date Picker Combobox](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/combobox-datepicker.html): An editable date input combobox that opens a dialog containing a calendar grid and buttons for navigating by month and year.

#### Example

State

- Alabama
- Alaska
- American Samoa
- Arizona
- Arkansas
- California
- Colorado
- Connecticut
- Delaware
- District of Columbia
- Florida
- Georgia
- Guam
- Hawaii
- Idaho
- Illinois
- Indiana
- Iowa
- Kansas
- Kentucky
- Louisiana
- Maine
- Maryland
- Massachusetts
- Michigan
- Minnesota
- Mississippi
- Missouri
- Montana
- Nebraska
- Nevada
- New Hampshire
- New Jersey
- New Mexico
- New York
- North Carolina
- North Dakota
- Northern Marianas Islands
- Ohio
- Oklahoma
- Oregon
- Pennsylvania
- Puerto Rico
- Rhode Island
- South Carolina
- South Dakota
- Tennessee
- Texas
- Utah
- Vermont
- Virginia
- Virgin Islands
- Washington
- West Virginia
- Wisconsin
- Wyoming

#### Accessibility Features

- Browsers do not manage visibility of elements referenced by aria-activedescendant like they do for elements with focus. When a keyboard event changes the active option in the listbox, the JavaScript scrolls the option referenced by aria-activedescendant into view. Managing aria-activedescendant visibility is essential to accessibility for people who use a browser's zoom feature to increase the size of content.
- To enhance perceivability when operating the combobox, visual keyboard focus and hover are styled using the CSS `:hover` pseudo-class, and `focus` and `blur` event handlers:
  - To make it easier to perceive when the combobox receives focus, focus creates a 2 pixel focus ring around both the `input` and `button` elements with 2 pixels of space between the focus ring and the combobox.
  - To make it easier to perceive that either the input or button can be clicked to open the listbox, hover causes the same styling as focus.
  - To help people with visual impairments identify the combobox as an interactive element, the cursor is changed to a pointer when hovering over the combobox or list.
  - To make it easier to distinguish the selected listbox option from other options, selection creates a 2 pixel border above and below the option.
  - Note: Because transparent borders are visible on some systems with operating system high contrast settings enabled, transparency cannot be used to create a visual difference between the element that is focused and other elements. Instead of using transparency, the focused element has a thicker border and less padding. When an element receives focus, its border changes from zero to two pixels and padding is reduced by two pixels. When an element loses focus, its border changes from two pixels to two and padding is increased by two pixels.
- To ensure the inline SVG graphic used for the arrow in the open button has sufficient contrast with the background when high contrast settings change the color of text content, CSS `forced-color-adjust` is set to `auto` on the `svg` element and and the `fill` attribute of the `polygon` element is set to `currentcolor`. This causes the colors of the `fill` of the polygon elements to be overridden by the high contrast color setting. If `forced-color-adjust` were not used to override the colors specified for the `fill` property, the color would remain the same in high contrast mode, which could lead to insufficient contrast between the arrow and the background or even make it invisible if the color matched the high contrast mode background. 
 Note: The explicit setting of `forced-color-adjust` is necessary because some browsers do not use `auto` as the default value for SVG graphics.

#### Keyboard Support

The example combobox on this page implements the following keyboard interface. Other variations and options for the keyboard interface are described in the [Keyboard Interaction section of the Combobox Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/combobox-pattern.html#keyboard_interaction).

##### Textbox

| Key | Function |
| --- | --- |
| `Down Arrow` | If the listbox is displayed and a suggestion is selected, moves visual focus to the next suggested value. If the textbox is empty and the listbox is not displayed, opens the listbox and moves visual focus to the first option. In both cases DOM focus remains on the textbox. |
| `Alt` + `Down Arrow` | Opens the listbox without moving focus or changing selection. |
| `Up Arrow` | If the listbox is displayed and a suggestion is selected, moves visual focus to the last suggested value. If the textbox is empty, first opens the listbox if it is not already displayed and then moves visual focus to the last option. In both cases DOM focus remains on the textbox. |
| `Enter` | Sets the textbox value to the content of the selected option. Closes the listbox. |
| `Escape` | If the listbox is displayed, closes it. If the listbox is not displayed, clears the textbox. |
| Standard single line text editing keys | Keys used for cursor movement and text manipulation, such as `Delete` and `Shift` + `Right Arrow`. An HTML `input` with `type="text"` is used for the textbox so the browser will provide platform-specific editing keys. |

##### Listbox Popup

**NOTE:** When visual focus is in the listbox, DOM focus remains on the textbox and the value of `aria-activedescendant` on the textbox is set to a value that refers to the listbox option that is visually indicated as focused. Where the following descriptions of keyboard commands mention focus, they are referring to the visual focus indicator. For more information about this focus management technique, see [Managing Focus in Composites Using aria-activedescendant](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_focus_activedescendant).

| Key | Function |
| --- | --- |
| `Enter` | Sets the textbox value to the content of the focused option in the listbox. Closes the listbox. Sets visual focus on the textbox. |
| `Escape` | Closes the listbox. Sets visual focus on the textbox. |
| `Down Arrow` | Moves visual focus to the next option. If visual focus is on the last option, moves visual focus to the first option. Note: This wrapping behavior is useful when `Home` and `End` move the editing cursor as described below. |
| `Up Arrow` | Moves visual focus to the previous option. If visual focus is on the first option, moves visual focus to the last option. Note: This wrapping behavior is useful when `Home` and `End` move the editing cursor as described below. |
| `Right Arrow` | Moves visual focus to the textbox and moves the editing cursor one character to the right. |
| `Left Arrow` | Moves visual focus to the textbox and moves the editing cursor one character to the left. |
| `Home` | Moves visual focus to the textbox and places the editing cursor at the beginning of the field. |
| `End` | Moves visual focus to the textbox and places the editing cursor at the end of the field. |
| Printable Characters | Moves visual focus to the textbox. Types the character in the textbox. Options in the listbox are filtered based on characters in the textbox. |

##### Button

The button has been removed from the tab sequence of the page, but is still important to assistive technologies for mobile devices that use touch events to open the list of options.

#### Role, Property, State, and Tabindex Attributes

The example combobox on this page implements the following ARIA roles, states, and properties. Information about other ways of applying ARIA roles, states, and properties is available in the [Roles, States, and Properties section of the Combobox Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/combobox-pattern.html#roles_states_properties).

##### Textbox

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `combobox` |  | `input[type="text"]` | Identifies the input as a combobox. |
|  | `aria-autocomplete="both"` | `input[type="text"]` | Indicates that the autocomplete behavior of the text input is to both show an inline completion string and suggest a list of possible values in a popup where the suggestions are related to the string that is present in the textbox. |
|  | `aria-controls="ID_REF"` | `input[type="text"]` | Identifies the element that serves as the popup. |
|  | `aria-expanded="false"` | `input[type="text"]` | Indicates that the popup element **is not** displayed. |
|  | `aria-expanded="true"` | `input[type="text"]` | Indicates that the popup element **is** displayed. |
|  | `id="string"` | `input[type="text"]` | Referenced by `for` attribute of `label` element to provide an accessible name. Recommended naming method for HTML input elements because clicking label focuses input. |
|  | `aria-activedescendant="ID_REF"` | `input[type="text"]` | When an option in the listbox is visually indicated as having keyboard focus, refers to that option. When navigation keys, such as `Down Arrow`, are pressed, the JavaScript changes the value. Enables assistive technologies to know which element the application regards as focused while DOM focus remains on the `input` element. For more information about this focus management technique, see [Managing Focus in Composites Using aria-activedescendant](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_focus_activedescendant). |

##### Listbox Popup

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `listbox` |  | `ul` | Identifies the `ul` element as a `listbox`. |
|  | `aria-label="States"` | `ul` | Provides a label for the `listbox`. |
| `option` |  | `li` | Identifies the element as a `listbox` `option`. The text content of the element provides the accessible name of the `option`. |
|  | `aria-selected="true"` | `li` | Specified on an option in the listbox when it is visually highlighted as selected. Occurs when an option in the list is referenced by `aria-activedescendant` and when focus is in the textbox and the first option is automatically selected. |

##### Button

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
|  | `tabindex="-1"` | `button` | Removes the button from the tab sequence of the page because its function is redundant with the keyboard operation of the combobox. |
|  | `aria-label="States"` | `button` | Provides a label for the `button`. |
|  | `aria-controls="ID_REF"` | `button` | Identifies the element that serves as the popup. |
|  | `aria-expanded="false"` | `button` | Indicates that the popup element **is not** displayed. |
|  | `aria-expanded="true"` | `button` | Indicates that the popup element **is** displayed. |

#### JavaScript and CSS Source Code

- CSS: [combobox-autocomplete.css](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/css/combobox-autocomplete.css)
- JavaScript: [combobox-autocomplete.js](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/js/combobox-autocomplete.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/combobox/examples/combobox-autocomplete-list/ -->

### Editable Combobox With List Autocomplete Example

#### About This Example

The below combobox for choosing the name of a US state or territory demonstrates the [Combobox Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/combobox-pattern.html). The design pattern describes four types of autocomplete behavior. This example illustrates the autocomplete behavior known as list autocomplete with manual selection. If the user types one or more characters in the edit box and the typed characters match the beginning of the name of one or more states or territories, a listbox popup appears containing the matching names. When the listbox appears, a suggested name is not automatically selected. Thus, after typing, if the user tabs or clicks out of the combobox without choosing a value from the listbox, the typed string becomes the value of the combobox. Note that this implementation enables users to input the name of a state or territory, but it does not prevent input of any other arbitrary value.

Similar examples include:

- [Select-Only Combobox](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/combobox-select-only.html): A single-select combobox with no text input that is functionally similar to an HTML `select` element.
- [Editable Combobox with Both List and Inline Autocomplete](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/combobox-autocomplete-both.html): An editable combobox that demonstrates the autocomplete behavior known as list with inline autocomplete.
- [Editable Combobox Without Autocomplete](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/combobox-autocomplete-none.html): An editable combobox that demonstrates the behavior associated with `aria-autocomplete=none`.
- [Editable Combobox with Grid Popup](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/grid-combo.html): An editable combobox that presents suggestions in a grid, enabling users to navigate descriptive information about each suggestion.
- [Date Picker Combobox](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/combobox-datepicker.html): An editable date input combobox that opens a dialog containing a calendar grid and buttons for navigating by month and year.

#### Example

State

- Alabama
- Alaska
- American Samoa
- Arizona
- Arkansas
- California
- Colorado
- Connecticut
- Delaware
- District of Columbia
- Florida
- Georgia
- Guam
- Hawaii
- Idaho
- Illinois
- Indiana
- Iowa
- Kansas
- Kentucky
- Louisiana
- Maine
- Maryland
- Massachusetts
- Michigan
- Minnesota
- Mississippi
- Missouri
- Montana
- Nebraska
- Nevada
- New Hampshire
- New Jersey
- New Mexico
- New York
- North Carolina
- North Dakota
- Northern Marianas Islands
- Ohio
- Oklahoma
- Oregon
- Pennsylvania
- Puerto Rico
- Rhode Island
- South Carolina
- South Dakota
- Tennessee
- Texas
- Utah
- Vermont
- Virginia
- Virgin Islands
- Washington
- West Virginia
- Wisconsin
- Wyoming

#### Accessibility Features

- Browsers do not manage visibility of elements referenced by aria-activedescendant like they do for elements with focus. When a keyboard event changes the active option in the listbox, the JavaScript scrolls the option referenced by aria-activedescendant into view. Managing aria-activedescendant visibility is essential to accessibility for people who use a browser's zoom feature to increase the size of content.
- To enhance perceivability when operating the combobox, visual keyboard focus and hover are styled using the CSS `:hover` pseudo-class, and `focus` and `blur` event handlers:
  - To make it easier to perceive when the combobox receives focus, focus creates a 2 pixel focus ring around both the `input` and `button` elements with 2 pixels of space between the focus ring and the combobox.
  - To make it easier to perceive that either the input or button can be clicked to open the listbox, hover causes the same styling as focus.
  - To help people with visual impairments identify the combobox as an interactive element, the cursor is changed to a pointer when hovering over the combobox or list.
  - To make it easier to distinguish the selected listbox option from other options, selection creates a 2 pixel border above and below the option.
  - Note: Because transparent borders are visible on some systems with operating system high contrast settings enabled, transparency cannot be used to create a visual difference between the element that is focused and other elements. Instead of using transparency, the focused element has a thicker border and less padding. When an element receives focus, its border changes from zero to two pixels and padding is reduced by two pixels. When an element loses focus, its border changes from two pixels to zero and padding is increased by two pixels.
- To ensure the inline SVG graphic used for the arrow in the open button has sufficient contrast with the background when high contrast settings change the color of text content, CSS `forced-color-adjust` is set to `auto` on the `svg` element and and the `fill` attribute of the `polygon` element is set to `currentcolor`. This causes the colors of the `fill` of the polygon elements to be overridden by the high contrast color setting. If `forced-color-adjust` were not used to override the colors specified for the `fill` property, the color would remain the same in high contrast mode, which could lead to insufficient contrast between the arrow and the background or even make it invisible if the color matched the high contrast mode background. 
 Note: The explicit setting of `forced-color-adjust` is necessary because some browsers do not use `auto` as the default value for SVG graphics.

#### Keyboard Support

The example combobox on this page implements the following keyboard interface. Other variations and options for the keyboard interface are described in the [Keyboard Interaction section of the Combobox Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/combobox-pattern.html#keyboard_interaction).

##### Textbox

| Key | Function |
| --- | --- |
| `Down Arrow` | If the textbox is not empty and the listbox is displayed, moves visual focus to the first suggested value. If the textbox is empty and the listbox is not displayed, opens the listbox and moves visual focus to the first option. In both cases DOM focus remains on the textbox. |
| `Alt` + `Down Arrow` | Opens the listbox without moving focus or changing selection. |
| `Up Arrow` | If the textbox is not empty and the listbox is displayed, moves visual focus to the last suggested value. If the textbox is empty, first opens the listbox if it is not already displayed and then moves visual focus to the last option. In both cases DOM focus remains on the textbox. |
| `Enter` | Closes the listbox if it is displayed. |
| `Escape` | If the listbox is displayed, closes it. If the listbox is not displayed, clears the textbox. |
| Standard single line text editing keys | Keys used for cursor movement and text manipulation, such as `Delete` and `Shift` + `Right Arrow`. An HTML `input` with `type="text"` is used for the textbox so the browser will provide platform-specific editing keys. |

##### Listbox Popup

**NOTE:** When visual focus is in the listbox, DOM focus remains on the textbox and the value of `aria-activedescendant` on the textbox is set to a value that refers to the listbox option that is visually indicated as focused. Where the following descriptions of keyboard commands mention focus, they are referring to the visual focus indicator. For more information about this focus management technique, see [Managing Focus in Composites Using aria-activedescendant](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_focus_activedescendant).

| Key | Function |
| --- | --- |
| `Enter` | Sets the textbox value to the content of the focused option in the listbox. Closes the listbox. Sets visual focus on the textbox. |
| `Escape` | Closes the listbox. Sets visual focus on the textbox. |
| `Down Arrow` | Moves visual focus to the next option. If visual focus is on the last option, moves visual focus to the first option. Note: This wrapping behavior is useful when `Home` and `End` move the editing cursor as described below. |
| `Up Arrow` | Moves visual focus to the previous option. If visual focus is on the first option, moves visual focus to the last option. Note: This wrapping behavior is useful when `Home` and `End` move the editing cursor as described below. |
| `Right Arrow` | Moves visual focus to the textbox and moves the editing cursor one character to the right. |
| `Left Arrow` | Moves visual focus to the textbox and moves the editing cursor one character to the left. |
| `Home` | Moves visual focus to the textbox and places the editing cursor at the beginning of the field. |
| `End` | Moves visual focus to the textbox and places the editing cursor at the end of the field. |
| Printable Characters | Moves visual focus to the textbox. Types the character in the textbox. Options in the listbox are filtered based on characters in the textbox. |

##### Button

The button has been removed from the tab sequence of the page, but is still important to assistive technologies for mobile devices that use touch events to open the list of options.

#### Role, Property, State, and Tabindex Attributes

The example combobox on this page implements the following ARIA roles, states, and properties. Information about other ways of applying ARIA roles, states, and properties is available in the [Roles, States, and Properties section of the Combobox Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/combobox-pattern.html#roles_states_properties).

##### Textbox

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `combobox` |  | `input[type="text"]` | Identifies the input as a combobox. |
|  | `aria-autocomplete="list"` | `input[type="text"]` | Indicates that the autocomplete behavior of the text input is to suggest a list of possible values in a popup and that the suggestions are related to the string that is present in the textbox. |
|  | `aria-controls="ID_REF"` | `input[type="text"]` | Identifies the element that serves as the popup. |
|  | `aria-expanded="false"` | `input[type="text"]` | Indicates that the popup element **is not** displayed. |
|  | `aria-expanded="true"` | `input[type="text"]` | Indicates that the popup element **is** displayed. |
|  | `id="string"` | `input[type="text"]` | Referenced by `for` attribute of `label` element to provide an accessible name. Recommended naming method for HTML input elements because clicking label focuses input. |
|  | `aria-activedescendant="ID_REF"` | `input[type="text"]` | When an option in the listbox is visually indicated as having keyboard focus, refers to that option. When navigation keys, such as `Down Arrow`, are pressed, the JavaScript changes the value. Enables assistive technologies to know which element the application regards as focused while DOM focus remains on the `input` element. For more information about this focus management technique, see [Managing Focus in Composites Using aria-activedescendant](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_focus_activedescendant). |

##### Listbox Popup

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `listbox` |  | `ul` | Identifies the `ul` element as a `listbox`. |
|  | `aria-label="States"` | `ul` | Provides a label for the `listbox`. |
| `option` |  | `li` | Identifies the element as a `listbox` `option`. The text content of the element provides the accessible name of the `option`. |
|  | `aria-selected="true"` | `li` | Specified on an option in the listbox when it is visually highlighted as selected. Occurs only when an option in the list is referenced by `aria-activedescendant`. |

##### Button

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
|  | `tabindex="-1"` | `button` | Removes the button from the tab sequence of the page because its function is redundant with the keyboard operation of the combobox. |
|  | `aria-label="States"` | `button` | Provides a label for the `button`. |
|  | `aria-controls="ID_REF"` | `button` | Identifies the element that serves as the popup. |
|  | `aria-expanded="false"` | `button` | Indicates that the popup element **is not** displayed. |
|  | `aria-expanded="true"` | `button` | Indicates that the popup element **is** displayed. |

#### JavaScript and CSS Source Code

- CSS: [combobox-autocomplete.css](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/css/combobox-autocomplete.css)
- JavaScript: [combobox-autocomplete.js](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/js/combobox-autocomplete.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/combobox/examples/combobox-autocomplete-none/ -->

### Editable Combobox without Autocomplete Example

#### About This Example

The below combobox that enables users to choose a term from a hypothetical list of previously searched terms demonstrates the [Combobox Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/combobox-pattern.html). The design pattern describes four types of autocomplete behavior. This example illustrates the autocomplete behavior known as no autocomplete. The terms that appear in the listbox popup are not related to the string that is present in the textbox. In this implementation, the listbox popup is not automatically triggered when the textbox receives focus; the list is opened when the user types a character into the textbox or through an explicit open command.

Similar examples include:

- [Select-Only Combobox](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/combobox-select-only.html): A single-select combobox with no text input that is functionally similar to an HTML `select` element.
- [Editable Combobox with Both List and Inline Autocomplete](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/combobox-autocomplete-both.html): An editable combobox that demonstrates the autocomplete behavior known as list with inline autocomplete.
- [Editable Combobox with List Autocomplete](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/combobox-autocomplete-list.html): An editable combobox that demonstrates the autocomplete behavior known as list with manual selection.
- [Editable Combobox with Grid Popup](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/grid-combo.html): An editable combobox that presents suggestions in a grid, enabling users to navigate descriptive information about each suggestion.
- [Date Picker Combobox](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/combobox-datepicker.html): An editable date input combobox that opens a dialog containing a calendar grid and buttons for navigating by month and year.

#### Example

Search

- weather
- salsa recipes
- cheap flights to NY
- dictionary
- baseball scores
- hotels in NY
- mortgage calculator
- restaurants near me
- free games
- gas prices
- classical music

#### Accessibility Features

- Browsers do not manage visibility of elements referenced by aria-activedescendant like they do for elements with focus. When a keyboard event changes the active option in the listbox, the JavaScript scrolls the option referenced by aria-activedescendant into view. Managing aria-activedescendant visibility is essential to accessibility for people who use a browser's zoom feature to increase the size of content.
- To enhance perceivability when operating the combobox, visual keyboard focus and hover are styled using the CSS `:hover` pseudo-class, and `focus` and `blur` event handlers:
  - To make it easier to perceive when the combobox receives focus, focus creates a 2 pixel focus ring around both the `input` and `button` elements with 2 pixels of space between the focus ring and the combobox.
  - To make it easier to perceive that either the input or button can be clicked to open the listbox, hover causes the same styling as focus.
  - To help people with visual impairments identify the combobox as an interactive element, the cursor is changed to a pointer when hovering over the combobox or list.
  - To make it easier to distinguish the selected listbox option from other options, selection creates a 2 pixel border above and below the option.
  - Note: Because transparent borders are visible on some systems with operating system high contrast settings enabled, transparency cannot be used to create a visual difference between the element that is focused and other elements. Instead of using transparency, the focused element has a thicker border and less padding. When an element receives focus, its border changes from zero to two pixels and padding is reduced by two pixels. When an element loses focus, its border changes from two pixels to two and padding is increased by two pixels.
- To ensure the inline SVG graphic used for the arrow in the open button has sufficient contrast with the background when high contrast settings change the color of text content, CSS `forced-color-adjust` is set to `auto` on the `svg` element and and the `fill` attribute of the `polygon` element is set to `currentcolor`. This causes the colors of the `fill` of the polygon elements to be overridden by the high contrast color setting. If `forced-color-adjust` were not used to override the colors specified for the `fill` property, the color would remain the same in high contrast mode, which could lead to insufficient contrast between the arrow and the background or even make it invisible if the color matched the high contrast mode background. 
 Note: The explicit setting of `forced-color-adjust` is necessary because some browsers do not use `auto` as the default value for SVG graphics.

#### Keyboard Support

The example combobox on this page implements the following keyboard interface. Other variations and options for the keyboard interface are described in the [Keyboard Interaction section of the Combobox Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/combobox-pattern.html#keyboard_interaction).

##### Textbox

| Key | Function |
| --- | --- |
| `Down Arrow` | First opens the listbox if it is not already displayed and then moves visual focus to the first option. DOM focus remains on the textbox. |
| `Alt` + `Down Arrow` | Opens the listbox without moving focus or changing selection. |
| `Up Arrow` | First opens the listbox if it is not already displayed and then moves visual focus to the last option. DOM focus remains on the textbox. |
| `Enter` | Closes the listbox if it is displayed. |
| Standard single line text editing keys | Keys used for cursor movement and text manipulation, such as `Delete` and `Shift` + `Right Arrow`. An HTML `input` with `type="text"` is used for the textbox so the browser will provide platform-specific editing keys. |

##### Listbox Popup

**NOTE:** When visual focus is in the listbox, DOM focus remains on the textbox and the value of `aria-activedescendant` on the textbox is set to a value that refers to the listbox option that is visually indicated as focused. Where the following descriptions of keyboard commands mention focus, they are referring to the visual focus indicator. For more information about this focus management technique, see [Managing Focus in Composites Using aria-activedescendant](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_focus_activedescendant).

| Key | Function |
| --- | --- |
| `Enter` | Sets the textbox value to the content of the focused option in the listbox. Closes the listbox. Sets visual focus on the textbox. |
| `Escape` | Closes the listbox. Sets visual focus on the textbox. |
| `Down Arrow` | Moves visual focus to the next option. If visual focus is on the last option, moves visual focus to the first option. Note: This wrapping behavior is useful when `Home` and `End` move the editing cursor as described below. |
| `Up Arrow` | Moves visual focus to the previous option. If visual focus is on the first option, moves visual focus to the last option. Note: This wrapping behavior is useful when `Home` and `End` move the editing cursor as described below. |
| `Right Arrow` | Moves visual focus to the textbox and moves the editing cursor one character to the right. |
| `Left Arrow` | Moves visual focus to the textbox and moves the editing cursor one character to the left. |
| `Home` | Moves visual focus to the textbox and places the editing cursor at the beginning of the field. |
| `End` | Moves visual focus to the textbox and places the editing cursor at the end of the field. |
| Printable Characters | Moves visual focus to the textbox. Types the character in the textbox. Options in the listbox are *not* filtered based on the characters in the textbox. |

##### Button

The button has been removed from the tab sequence of the page, but is still important to assistive technologies for mobile devices that use touch events to open the list of options.

#### Role, Property, State, and Tabindex Attributes

The example combobox on this page implements the following ARIA roles, states, and properties. Information about other ways of applying ARIA roles, states, and properties is available in the [Roles, States, and Properties section of the Combobox Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/combobox-pattern.html#roles_states_properties).

##### Textbox

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `combobox` |  | `input[type="text"]` | Identifies the input as a combobox. |
|  | `aria-autocomplete="none"` | `input[type="text"]` | Indicates that the suggestions in the combobox popup are not values that complete the current textbox input. |
|  | `aria-controls="ID_REF"` | `input[type="text"]` | Identifies the element that serves as the popup. |
|  | `aria-expanded="false"` | `input[type="text"]` | Indicates that the popup element **is not** displayed. |
|  | `aria-expanded="true"` | `input[type="text"]` | Indicates that the popup element **is** displayed. |
|  | `id="string"` | `input[type="text"]` | Referenced by `for` attribute of `label` element to provide an accessible name. Recommended naming method for HTML input elements because clicking label focuses input. |
|  | `aria-activedescendant="ID_REF"` | `input[type="text"]` | When an option in the listbox is visually indicated as having keyboard focus, refers to that option. When navigation keys, such as `Down Arrow`, are pressed, the JavaScript changes the value. Enables assistive technologies to know which element the application regards as focused while DOM focus remains on the `input` element. For more information about this focus management technique, see [Managing Focus in Composites Using aria-activedescendant](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_focus_activedescendant). |

##### Listbox Popup

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `listbox` |  | `ul` | Identifies the `ul` element as a `listbox`. |
|  | `aria-label="Previous Searches"` | `ul` | Provides a label for the `listbox`. |
| `option` |  | `li` | Identifies the element as a `listbox` `option`. The text content of the element provides the accessible name of the `option`. |
|  | `aria-selected="true"` | `li` | Specified on an option in the listbox when it is visually highlighted as selected. Occurs only when an option in the list is referenced by `aria-activedescendant`. |

##### Button

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
|  | `tabindex="-1"` | `button` | Removes the button from the tab sequence of the page, since it's keyboard function is redundant with the keyboard operation of the textbox to open the listbox. |
|  | `aria-label="Previous Searches"` | `button` | Provides a label for the `button`. |
|  | `aria-controls="ID_REF"` | `button` | Identifies the element that serves as the popup. |
|  | `aria-expanded="false"` | `button` | Indicates that the popup element **is not** displayed. |
|  | `aria-expanded="true"` | `button` | Indicates that the popup element **is** displayed. |

#### JavaScript and CSS Source Code

- CSS: [combobox-autocomplete.css](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/css/combobox-autocomplete.css)
- JavaScript: [combobox-autocomplete.js](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/js/combobox-autocomplete.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/combobox/examples/combobox-datepicker/ -->

### Date Picker Combobox Example

#### About This Example

The below date picker demonstrates an implementation of the [Combobox Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/combobox-pattern.html) that opens a dialog. The date picker dialog is opened by activating the choose date button or by moving keyboard focus to the combobox and pressing `Down Arrow` or `Alt` + `Down Arrow`. The dialog contains an implementation of the [grid pattern](https://www.w3.org/WAI/ARIA/apg/grid/grid-pattern.html) for displaying a calendar and enabling selection of a date. Additional buttons in the dialog are available for changing the month and year shown in the grid.

Similar examples include:

- [Date Picker Dialog example](https://www.w3.org/WAI/ARIA/apg/dialog-modal/examples/datepicker-dialog.html): Demonstrates a dialog containing a calendar grid for choosing a date.
- [Select-Only Combobox](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/combobox-select-only.html): A single-select combobox with no text input that is functionally similar to an HTML `select` element.
- [Editable Combobox with Both List and Inline Autocomplete](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/combobox-autocomplete-both.html): An editable combobox that demonstrates the autocomplete behavior known as "list with inline autocomplete".
- [Editable Combobox with List Autocomplete](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/combobox-autocomplete-list.html): An editable combobox that demonstrates the autocomplete behavior known as "list with manual selection".
- [Editable Combobox Without Autocomplete](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/combobox-autocomplete-none.html): An editable combobox that demonstrates the behavior associated with `aria-autocomplete=none`.
- [Editable Combobox with Grid Popup](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/grid-combo.html): An editable combobox that presents suggestions in a grid, enabling users to navigate descriptive information about each suggestion.

#### Example

Date

(date format: mm/dd/yyyy)

#### December 2020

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

- The description of the date format is associated with the combobox via `aria-describedby`, making it available to assistive technologies as an accessible description.
- While the down arrow icon is excluded from the `Tab` sequence as specified in the `combobox` design pattern, it is made accessible to assistive technologies as the Choose Date button. This enables assistive technology users who might not have a keyboard, e.g., someone using a touch-based screen reader, to open the date picker dialog.
- In the dialog, shortcut keys are assigned to the additional buttons for changing the month and year displayed in the calendar.
- Keyboard help is displayed at the bottom of the dialog. A live region is used to announce it to screen reader users when focus moves into the grid.
- The calendar heading displaying the month and year is marked up as a live region so screen reader users get feedback from the buttons and keyboard commands that change the month and year.
- To facilitate compact visual design in the calendar, the day names in the column headers are abbreviated to two characters. However, this makes it more difficult for screen reader users to understand the day names. So, full day names are provided to assistive technologies in the HTML `abbr` attribute on the column headers, enabling screen readers to announce the full names when users navigate the grid.
- Focus and hover styling of the controls support operating system high contrast settings via the CSS border property:
  - When a button or date cell receives focus a border is added.
  - When hovering over a button or date cell with a pointing device a border is added.
  - By default, buttons and date cells do not have a border; padding provides a placeholder space for focus and hover styling.

#### Keyboard Support

##### Combobox

| Key | Function |
| --- | --- |
| `Down Arrow`, `ALT` + `Down Arrow` | Open the date picker dialog. If the combobox contains a valid date, moves focus to that date in the calendar grid. Otherwise, moves focus to current date, i.e., today's date. |

##### Date Picker Dialog

| Key | Function |
| --- | --- |
| `ESC` | Closes the dialog and moves focus to the combobox. |
| `TAB` | Moves focus to next element in the dialog `Tab` sequence. Note that, as specified in the [Grid Pattern](https://www.w3.org/WAI/ARIA/apg/grid/grid-pattern.html), only one element in the calendar grid is in the `Tab` sequence. If focus is on the last button (i.e., "OK"), moves focus to the first button (i.e. "Previous Year"). |
| `Shift` + `TAB` | Moves focus to previous element in the dialog `Tab` sequence. Note that, as specified in the [Grid Pattern](https://www.w3.org/WAI/ARIA/apg/grid/grid-pattern.html), only one element in the calendar grid is in the `Tab` sequence. If focus is on the first button (i.e., "Previous Year"), moves focus to the last button (i.e. "OK"). |

##### Date Picker Dialog: Calendar Buttons

| Key | Function |
| --- | --- |
| `Space`, `Enter` | Change the month and/or year displayed in the calendar grid. |

##### Date Picker Dialog: Date Grid

| Key | Function |
| --- | --- |
| `Space` | Selects the date. Updates the value of the `combobox` with the selected date. |
| `Enter` | Selects the date. Updates the value of the `combobox` with the selected date. Closes the dialog and moves focus to the `combobox`. |
| `Up Arrow` | Moves focus to the same day of the previous week. |
| `Down Arrow` | Moves focus to the same day of the next week. |
| `Right Arrow` | Moves focus to the next day. |
| `Left Arrow` | Moves focus to the previous day. |
| `Home` | Moves focus to the first day (e.g. Sunday) of the current week. |
| `End` | Moves focus to the last day (e.g. Saturday) of the current week. |
| `PageUp` | Changes the grid of dates to the previous month. Moves focus to the day of the month that has the same number. If that day does not exist, moves focus to the last day of the month. |
| `Shift`+ `PageUp` | Changes the grid of dates to the same month in the previous year. Moves focus to the day of the month that has the same number. If that day does not exist, moves focus to the last day of the month. |
| `PageDown` | Changes the grid of dates to the next month. Moves focus to the day of the month that has the same number. If that day does not exist, moves focus to the last day of the month. |
| `Shift`+ `PageDown` | Changes the grid of dates to the same month in the next year. Moves focus to the day of the month that has the same number. If that day does not exist, moves focus to the last day of the month. |

##### Date Picker Dialog: OK and Cancel Buttons

| Key | Function |
| --- | --- |
| `Space`, `Enter` | Activates the button: "Cancel": Closes the dialog, moves focus to combobox, does not update combobox value. "OK": Closes the dialog, moves focus to combobox, updates date in combobox. |

#### Role, Property, State, and Tabindex Attributes

##### Combobox

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `combobox` |  | `input` | Identifies the `input` element as a combobox. |
|  | `aria-haspopup="dialog"` | `input` | Indicates that the combobox opens a dialog. |
|  | `aria-expanded="false"` | `input` | Indicates that the combobox is collapsed, i.e., the "Choose Date" dialog is not displayed. |
|  | `aria-expanded="true"` | `input` | Indicates that the combobox is expanded, i.e., the "Choose Date" dialog is open. |
|  | `aria-autocomplete="none"` | `input` | Indicates the combobox does not support autocomplete. |
|  | `aria-controls="IDREF"` | `input` | Identifies the element controlled by the combobox. |
|  | `aria-describedby="IDREF"` | `input` | Identifies the element that provides an accessible description for the combobox, enabling assistive technologies to associate the date format description with the input. |

##### Choose Date Button

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
|  | `tabindex="-1"` | `button` | Excludes the button (i.e., the down arrow icon) from the `Tab` sequence as specified by the combobox design pattern. |
|  | `aria-label="string"` | `button` | Defines the accessible name as "Choose Date", which matches the title of the dialog opened by activating the button. |

##### Date Picker Dialog

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `dialog` |  | `div` | Identifies the element as a dialog. |
|  | `aria-modal="true"` | `div` | Indicates the dialog is modal. |
|  | `aria-label="Choose Date"` | `div` | Defines the accessible name for the dialog. |
|  | `aria-live="polite"` | `h2` | Indicates that screen readers should automatically announce the element containing the currently displayed month and year when they change. The `polite` value indicates that other announcements should not be interrupted. |
|  | `aria-live="polite"` | `div` | Indicates the element that displays information about keyboard commands for navigating the grid should be automatically announced by screen readers. The script slightly delays display of the information, so screen readers are more likely to announce it after announcing focus change events. The `polite` value indicates that other announcements should not be interrupted. |

##### Date Picker Dialog: Calendar Navigation Buttons

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
|  | `aria-label="String"` | `button` | Defines the accessible name of the button (e.g. "Next Year"). |

##### Date Picker Dialog: Date Grid

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `grid` |  | `table` | Identifies the `table` element as a `grid` widget. Since the `grid` role is applied to a `table` element, the `row`, `columnheader`, and `gridcell` roles do not need to be specified because they are implied by `tr`, `th`, and `td` tags. |
|  | `aria-labelledby="IDREF"` | `table` | Identifies the element that provides the accessible name for the `grid`, which is the `h2` that shows the month and year of the dates displayed in the grid. |
|  | `tabindex="0"` | `td` | Makes the gridcell focusable and includes it in the dialog `Tab` sequence. Set dynamically by the JavaScript when the element is to be included in the dialog `Tab` sequence. At any given time, only one gridcell within the grid is in the dialog `Tab` sequence. This approach to managing focus is described in the section on [Managing Focus Within Components Using a Roving tabindex](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_roving_tabindex). |
|  | `tabindex="-1"` | `td` | Makes the gridcell focusable and excludes it from the dialog `Tab` sequence. Changed dynamically to `0` by the JavaScript when the gridcell is to be included in the dialog `Tab` sequence. At any given time, only one gridcell within the grid is in the dialog `Tab` sequence. This approach to managing focus is described in the section on [Managing Focus Within Components Using a Roving tabindex](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_roving_tabindex). |
|  | `aria-selected="true"` | `td` | Indicates the cell is selected. Set on the gridcell representing the current value of the combobox; no other gridcells have `aria-selected` specified. |

**Note:** Since the names of the days of the week in the column headers are abbreviated to two characters, they may be difficult to understand when announced by a screen reader. An alternative column header name can be provided to screen readers by applying the `abbr` attribute to the `th` elements. So, each `th` element includes an `abbr` attribute containing the full spelling of the name of the day for that column.

#### JavaScript and CSS Source Code

- CSS: [combobox-datepicker.css](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/css/combobox-datepicker.css)
- JavaScript: [combobox-datepicker.js](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/js/combobox-datepicker.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/combobox/examples/combobox-select-only/ -->

### Select-Only Combobox Example

#### About This Example

The following example implementation of the [Combobox Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/combobox-pattern.html) demonstrates a single-select combobox widget that is functionally similar to an HTML `select` element. Unlike the editable combobox examples, this select-only combobox is not made with an `<input>` element, and it does not accept freeform user input. However, like an HTML `<select>`, users can type characters to select matching options.

Similar examples include:

- [Editable Combobox with Both List and Inline Autocomplete](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/combobox-autocomplete-both.html): An editable combobox that demonstrates the autocomplete behavior known as list with inline autocomplete.
- [Editable Combobox with List Autocomplete](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/combobox-autocomplete-list.html): An editable combobox that demonstrates the autocomplete behavior known as list with manual selection.
- [Editable Combobox Without Autocomplete](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/combobox-autocomplete-none.html): An editable combobox that demonstrates the behavior associated with `aria-autocomplete=none`.
- [Editable Combobox with Grid Popup](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/grid-combo.html): An editable combobox that presents suggestions in a grid, enabling users to navigate descriptive information about each suggestion.
- [Date Picker Combobox](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/combobox-datepicker.html): An editable date input combobox that opens a dialog containing a calendar grid and buttons for navigating by month and year.

#### Example

Favorite Fruit

#### Accessibility Features

While the functionality and user experience of this example are nearly equivalent to an HTML `select` element with the attribute `size="1"`, the following differences in behavior are implemented to improve both accessibility and general usability.

1. If the combobox is collapsed and the user types printable characters, the listbox is displayed and receives accessibility focus via `aria-activedescendant`. This enables users to perceive the presence of the options, and enables assistive technology users to comprehend the size of the list of options.
2. Navigating the list of options does not set the value of the input. This gives screen reader users, who need to navigate among the options to perceive them, the ability to explore options without losing the current value of the input. The value is set when users press `Space`, `Enter`, or `Tab`, or when focus moves out of the combobox. The current value is retained if the listbox is closed with `Escape` or if the user collapses the list by clicking the input.
3. Browsers do not manage visibility of elements referenced by `aria-activedescendant` like they do for elements with focus. When a keyboard event changes the active option in the listbox, the JavaScript scrolls the option referenced by `aria-activedescendant` into view. Managing `aria-activedescendant` visibility is essential to accessibility for people who use a browser's zoom feature to increase the size of content.

#### Keyboard Support

The example combobox on this page implements the following keyboard interface. Other variations and options for the keyboard interface are described in the [Keyboard Interaction section of the combobox pattern.](https://www.w3.org/WAI/ARIA/apg/patterns/combobox-pattern.html#keyboard_interaction)

##### Closed Combobox

| Key | Function |
| --- | --- |
| `Down Arrow` | Opens the listbox if it is not already displayed without moving focus or changing selection. DOM focus remains on the combobox. |
| `Alt` + `Down Arrow` | Opens the listbox without moving focus or changing selection. |
| `Up Arrow` | First opens the listbox if it is not already displayed and then moves visual focus to the first option. DOM focus remains on the combobox. |
| `Enter` | Opens the listbox without moving focus or changing selection. |
| `Space` | Opens the listbox without moving focus or changing selection. |
| `Home` | Opens the listbox and moves visual focus to the first option. |
| `End` | Opens the listbox and moves visual focus to the last option. |
| Printable Characters | First opens the listbox if it is not already displayed and then moves visual focus to the first option that matches the typed character. If multiple keys are typed in quick succession, visual focus moves to the first option that matches the full string. If the same character is typed in succession, visual focus cycles among the options starting with that character. |

##### Listbox Popup

**NOTE:** When visual focus is in the listbox, DOM focus remains on the combobox and the value of `aria-activedescendant` on the combobox is set to a value that refers to the listbox option that is visually indicated as focused. Where the following descriptions of keyboard commands mention focus, they are referring to the visual focus indicator. For more information about this focus management technique, see [Managing Focus in Composites Using aria-activedescendant](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_focus_activedescendant).

| Key | Function |
| --- | --- |
| `Enter` | Sets the value to the content of the focused option in the listbox. Closes the listbox. Sets visual focus on the combobox. |
| `Space` | Sets the value to the content of the focused option in the listbox. Closes the listbox. Sets visual focus on the combobox. |
| `Tab` | Sets the value to the content of the focused option in the listbox. Closes the listbox. Performs the default action, moving focus to the next focusable element. Note: the native `<select>` element closes the listbox but does not move focus on tab. This pattern matches the behavior of the other comboboxes rather than the native element in this case. |
| `Escape` | Closes the listbox. Sets visual focus on the combobox. |
| `Down Arrow` | Moves visual focus to the next option. If visual focus is on the last option, visual focus does not move. |
| `Up Arrow` | Moves visual focus to the previous option. If visual focus is on the first option, visual focus does not move. |
| `Alt` + `Up Arrow` | Sets the value to the content of the focused option in the listbox. Closes the listbox. Sets visual focus on the combobox. |
| `Home` | Moves visual focus to the first option. |
| `End` | Moves visual focus to the last option. |
| `PageUp` | Jumps visual focus up 10 options (or to first option). |
| `PageDown` | Jumps visual focus down 10 options (or to last option). |
| Printable Characters | First opens the listbox if it is not already displayed and then moves visual focus to the first option that matches the typed character. If multiple keys are typed in quick succession, visual focus moves to the first option that matches the full string. If the same character is typed in succession, visual focus cycles among the options starting with that character. |

#### Role, Property, State, and Tabindex Attributes

The example combobox on this page implements the following ARIA roles, states, and properties. Information about other ways of applying ARIA roles, states, and properties is available in the [Roles, States, and Properties section of the Combobox Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/combobox-pattern.html#roles_states_properties).

##### Combobox

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `combobox` |  | `div` | Identifies the input as a combobox. |
|  | `aria-labelledby="#IDREF"` | `div` | Identifies the element that labels the combobox. |
|  | `aria-controls="#IDREF"` | `div` | Identifies the element that serves as the popup. |
|  | `aria-expanded="false"` | `div` | Indicates that the popup element **is not** displayed. |
|  | `aria-expanded="true"` | `div` | Indicates that the popup element **is** displayed. |
|  | `aria-activedescendant="IDREF"` | `div` | When an option in the listbox is visually indicated as having keyboard focus, refers to that option. When navigation keys, such as `Down Arrow`, are pressed, the JavaScript changes the value. Enables assistive technologies to know which element the application regards as focused while DOM focus remains on the `input` element. For more information about this focus management technique, see [Managing Focus in Composites Using aria-activedescendant](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_focus_activedescendant). |

##### Listbox Popup

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `listbox` |  | `div` | Identifies the element as a `listbox`. |
| `option` |  | `div` | Identifies the element as a `listbox` `option`. The text content of the element provides the accessible name of the `option`. |
|  | `aria-selected="true"` | `li` | Specified on an option in the listbox when it is visually highlighted as selected. Occurs only when an option in the list is referenced by `aria-activedescendant`. |

#### JavaScript and CSS Source Code

- CSS: [select-only.css](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/css/select-only.css)
- JavaScript: [select-only.js](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/js/select-only.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/combobox/examples/grid-combo/ -->

### Editable Combobox with Grid Popup Example

#### About This Example

The following example combobox implements the [combobox pattern](https://www.w3.org/WAI/ARIA/apg/patterns/combobox-pattern.html) using a grid for the suggested values popup.

In this example, users can specify the name of a fruit or vegetable by either typing a value in the box or choosing from the set of values presented in a grid popup. The popup becomes available after the textbox contains a character that matches the beginning of the name of one of the items in the set of value suggestions. Users may type any value in the textbox; this implementation does not limit input to values that are in the set of value suggestions.

The grid that presents suggested values has two columns. Each row of the grid represents one suggestion; column one contains the name of the fruit or vegetable and column two identifies whether it is a fruit or vegetable.

Similar examples include:

- [Select-Only Combobox](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/combobox-select-only.html): A single-select combobox with no text input that is functionally similar to an HTML `select` element.
- [Editable Combobox with Both List and Inline Autocomplete](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/combobox-autocomplete-both.html): An editable combobox that demonstrates the autocomplete behavior known as list with inline autocomplete.
- [Editable Combobox with List Autocomplete](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/combobox-autocomplete-list.html): An editable combobox that demonstrates the autocomplete behavior known as list with manual selection.
- [Editable Combobox Without Autocomplete](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/combobox-autocomplete-none.html): An editable combobox that demonstrates the behavior associated with `aria-autocomplete=none`.
- [Date Picker Combobox](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/combobox-datepicker.html): An editable date input combobox that opens a dialog containing a calendar grid and buttons for navigating by month and year.

#### Example

Fruits and vegetables

#### Accessibility Features

Browsers do not manage visibility of elements referenced by `aria-activedescendant` like they do for elements with focus. When a keyboard event changes the active option in the listbox, the JavaScript scrolls the option referenced by `aria-activedescendant` into view. Managing `aria-activedescendant` visibility is essential to accessibility for people who use a browser's zoom feature to increase the size of content.

#### Keyboard Support

The example combobox on this page implements the following keyboard interface. Other variations and options for the keyboard interface are described in the [Keyboard Interaction section of the combobox pattern.](https://www.w3.org/WAI/ARIA/apg/patterns/combobox-pattern.html#keyboard_interaction)

##### Textbox

| Key | Function |
| --- | --- |
| `Down Arrow` | If the grid is displayed, moves focus to the first suggested value. |
| `Up Arrow` | If the grid is displayed, moves focus to the last suggested value. |
| `Escape` | If the grid is displayed, closes it. If the grid is not displayed, clears the textbox. |
| Standard single line text editing keys | Keys used for cursor movement and text manipulation, such as `Delete` and `Shift` + `Right Arrow`. An HTML `input` with `type=text` is used for the textbox so the browser will provide platform-specific editing keys. |

##### Grid Popup

**NOTE:** When visual focus is in the grid, DOM focus remains on the textbox and the value of `aria-activedescendant` on the textbox is set to a value that refers to an element in the grid that is visually indicated as focused. Where the following descriptions of keyboard commands mention focus, they are referring to the visual focus indicator. For more information about this focus management technique, see [Managing Focus in Composites Using aria-activedescendant](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_focus_activedescendant).

| Key | Function |
| --- | --- |
| `Enter` | Sets the textbox value to the content of the first cell in the row containing focus. Closes the grid popup. Sets focus on the textbox. |
| `Escape` | Closes the grid. Sets visual focus on the textbox. |
| `Down Arrow` | Moves focus to the next row. If focus is in the last row, moves focus to the first row. Note: This wrapping behavior is useful when `Home` and `End` move the editing cursor as described below. |
| `Up Arrow` | Moves focus to the previous row. If focus is in the first row, moves focus to the last row. Note: This wrapping behavior is useful when `Home` and `End` move the editing cursor as described below. |
| `Right Arrow` | Moves focus to the next cell. If focus is in the last cell in a row, moves focus to the first cell in the next row. If focus is in the last cell in the last row, moves focus to the first cell in the first row. |
| `Left Arrow` | Moves focus to the previous cell. If focus is in the first cell in a row, moves focus to the last cell in the previous row. If focus is in the first cell in the first row, moves focus to the last cell in the last row. |
| `Home` | Moves focus to the textbox and places the editing cursor at the beginning of the field. |
| `End` | Moves focus to the textbox and places the editing cursor at the end of the field. |
| Printable Characters | Moves focus to the textbox. Types the character in the textbox. |

#### Role, Property, State, and Tabindex Attributes

The example comboboxes on this page implement the following ARIA roles, states, and properties. Information about other ways of applying ARIA roles, states, and properties is available in the [Roles, States, and Properties section of the combobox pattern.](https://www.w3.org/WAI/ARIA/apg/patterns/combobox-pattern.html#roles_states_properties)

##### Textbox

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `combobox` |  | `input[type="text"]` | Identifies the element as a combobox. |
|  | `aria-haspopup="grid"` | `input[type="text"]` | Indicates that the combobox can popup a `grid` to suggest values. |
|  | `aria-expanded="false"` | `input[type="text"]` | Indicates that the popup element **is not** displayed. |
|  | `aria-expanded="true"` | `input[type="text"]` | Indicates that the popup element **is** displayed. |
|  | `id="string"` | `input[type="text"]` | Referenced by `for` attribute of `label` element to provide an accessible name. Recommended naming method for HTML input elements because clicking label focuses input. |
|  | `aria-autocomplete="list"` | `input[type="text"]` | Indicates that the autocomplete behavior of the input is to suggest a list of possible values in a popup. |
|  | `aria-controls="IDREF"` | `input[type="text"]` | Identifies the popup element that lists suggested values. |
|  | `aria-activedescendant="IDREF"` | `input[type="text"]` | When a cell in the grid is visually indicated as having keyboard focus, refers to that cell. When navigation keys, such as `Down Arrow`, are pressed, the JavaScript changes the value. Enables assistive technologies to know which element the application regards as focused while DOM focus remains on the `input` element. For more information about this focus management technique, see [Managing Focus in Composites Using aria-activedescendant](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_focus_activedescendant). |

##### Grid Popup

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `grid` |  | `div` | Identifies the element as a `grid`. |
|  | `aria-labelledby="IDREF"` | `div` | Provides a label for the `grid` element controlled by the combobox. |
| `row` |  | `div` | Identifies the element containing all the cells for a row. |
|  | `aria-selected="true"` | `div` | Specified on a cell when the row containing the cell is visually indicated as selected. Occurs only when a cell in the grid is referenced by `aria-activedescendant`. |
| `gridcell` |  | `div` | Identifies the element containing the content for a single cell. |

#### JavaScript and CSS Source Code

- CSS: [grid-combo.css](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/css/grid-combo.css)
- JavaScript: [grid-combo.js](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/js/grid-combo.js), [grid-combo-example.js](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/js/grid-combo-example.js), [utils.js](https://www.w3.org/WAI/ARIA/shared/js/utils.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```
