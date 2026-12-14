<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/grid/ -->

# Grid (Interactive Tabular Data and Layout Containers) Pattern

## About This Pattern

A [grid](https://www.w3.org/WAI/ARIA/apg/patterns/grid/#grid) widget is a container that enables users to navigate the information or interactive elements it contains using directional navigation keys, such as arrow keys, `Home`, and `End`. As a generic container widget that offers flexible keyboard navigation, it can serve a wide variety of needs. It can be used for purposes as simple as grouping a collection of checkboxes or navigation links or as complex as creating a full-featured spreadsheet application. While the words "row" and "column" are used in the names of WAI-ARIA attributes and by assistive technologies when describing and presenting the logical structure of elements with the `grid` role, using the `grid` role on an element does not necessarily imply that its visual presentation is tabular.

When presenting content that is tabular, consider the following factors when choosing between implementing this `grid` pattern or the [table](https://www.w3.org/WAI/ARIA/apg/patterns/table/table-pattern.html) pattern.

- A `grid` is a composite widget so it:
  - Always contains multiple focusable elements.
  - Only one of the focusable elements contained by the grid is included in the page tab sequence.
  - Requires the author to provide code that [manages focus movement inside it](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/keyboard-interface-practice.html#kbd_general_within).
- All focusable elements contained in a table are included in the page tab sequence.

Uses of the `grid` pattern broadly fall into two categories: presenting tabular information (data grids) and grouping other widgets (layout grids). Even though both data grids and layout grids employ the same ARIA roles, states, and properties, differences in their content and purpose surface factors that are important to consider in keyboard interaction design. To address these factors, the following two sections describe separate keyboard interaction patterns for data and layout grids.

## Examples

- [Layout Grid Examples](https://www.w3.org/WAI/ARIA/apg/patterns/grid/examples/layout-grids.html): Three example implementations of grids that are used to lay out widgets, including a collection of navigation links, a message recipients list, and a set of search results.
- [Data Grid Examples](https://www.w3.org/WAI/ARIA/apg/patterns/grid/examples/data-grids.html): Three example implementations of grid that include features relevant to presenting tabular information, such as content editing, sort, and column hiding.
- [Advanced Data Grid Example](https://www.w3.org/WAI/ARIA/apg/patterns/grid/examples/advanced-data-grid.html): Example of a grid with behaviors and features similar to a typical spreadsheet, including cell and row selection.

## Data Grids For Presenting Tabular Information

A `grid` can be used to present tabular information that has column titles, row titles, or both. The `grid` pattern is particularly useful if the tabular information is editable or interactive. For example, when data elements are links to more information, rather than presenting them in a static table and including the links in the tab sequence, implementing the `grid` pattern provides users with intuitive and efficient keyboard navigation of the grid contents as well as a shorter tab sequence for the page. A `grid` may also offer functions, such as cell content editing, selection, cut, copy, and paste.

In a grid, every cell contains a focusable element or is itself focusable, regardless of whether the cell content is editable or interactive. There is one exception: if column or row header cells do not provide functions, such as sort or filter, they do not need to be focusable. One reason it is important for all cells to be able to receive or contain keyboard focus is that screen readers will typically be in their application reading mode, rather than their document reading mode, when users are interacting with the grid. While in application mode, a screen reader user hears only focusable elements and content that labels focusable elements. So, screen reader users may unknowingly overlook elements contained in a grid that are either not focusable or not used to label a column or row.

### Keyboard Interaction For Data Grids

The following keys provide grid navigation by moving focus among cells of the grid. Implementations of grid make these key commands available when an element in the grid has received focus, e.g., after a user has moved focus to the grid with `Tab`.

- `Right Arrow`: Moves focus one cell to the right. If focus is on the right-most cell in the row, focus does not move.
- `Left Arrow`: Moves focus one cell to the left. If focus is on the left-most cell in the row, focus does not move.
- `Down Arrow`: Moves focus one cell down. If focus is on the bottom cell in the column, focus does not move.
- `Up Arrow`: Moves focus one cell up. If focus is on the top cell in the column, focus does not move.
- `Page Down`: Moves focus down an author-determined number of rows, typically scrolling so the bottom row in the currently visible set of rows becomes one of the first visible rows. If focus is in the last row of the grid, focus does not move.
- `Page Up`: Moves focus up an author-determined number of rows, typically scrolling so the top row in the currently visible set of rows becomes one of the last visible rows. If focus is in the first row of the grid, focus does not move.
- `Home`: moves focus to the first cell in the row that contains focus.
- `End`: moves focus to the last cell in the row that contains focus.
- `Control` + `Home`: moves focus to the first cell in the first row.
- `Control` + `End`: moves focus to the last cell in the last row.

#### Note

- When the above grid navigation keys move focus, whether the focus is set on an element inside the cell or the grid cell depends on cell content. See [Whether to Focus on a Cell or an Element Inside It](https://www.w3.org/WAI/ARIA/apg/patterns/grid/#gridNav_focus).
- While navigation keys, such as arrow keys, are moving focus from cell to cell, they are not available to do something like operate a combobox or move an editing caret inside of a cell. If this functionality is needed, see [Editing and Navigating Inside a Cell](https://www.w3.org/WAI/ARIA/apg/patterns/grid/#gridNav_inside).
- If navigation functions can dynamically add more rows or columns to the DOM, key events that move focus to the beginning or end of the grid, such as `Control` + `End`, may move focus to the last row in the DOM rather than the last available row in the back-end data.

If a grid supports selection of cells, rows, or columns, the following keys are commonly used for these functions.

- `Control` + `Space`: selects the column that contains the focus.
- `Shift` + `Space`: Selects the row that contains the focus. If the grid includes a column with checkboxes for selecting rows, this key can serve as a shortcut for checking the box when focus is not on the checkbox.
- `Control` + `A`: Selects all cells.
- `Shift` + `Right Arrow`: Extends selection one cell to the right.
- `Shift` + `Left Arrow`: Extends selection one cell to the left.
- `Shift` + `Down Arrow`: Extends selection one cell down.
- `Shift` + `Up Arrow`: Extends selection one cell up.

##### Note

See [Key Assignment Conventions for Common Functions](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/keyboard-interface-practice.html#kbd_common_conventions) for cut, copy, and paste key assignments.

## Layout Grids for Grouping Widgets

The `grid` pattern can be used to group a set of interactive elements, such as links, buttons, or checkboxes. Since only one element in the entire grid is included in the tab sequence, grouping with a grid can dramatically reduce the number of tab stops on a page. This is especially valuable if scrolling through a list of elements dynamically loads more of those elements from a large data set, such as in a continuous list of suggested products on a shopping site. If elements in a list like this were in the tab sequence, keyboard users are effectively trapped in the list. If any elements in the group also have associated elements that appear on hover, the `grid` pattern is also useful for providing keyboard access to those contextual elements of the user interface.

Unlike grids used to present data, A `grid` used for layout does not necessarily have header cells for labelling rows or columns and might contain only a single row or a single column. Even if it has multiple rows and columns, it may present a single, logically homogenous set of elements. For example, a list of recipients for a message may be a grid where each cell contains a link that represents a recipient. The grid may initially have a single row but then wrap into multiple rows as recipients are added. In such circumstances, grid navigation keys may also wrap so the user can read the list from beginning to end by pressing either `Right Arrow` or `Down Arrow`. While This type of focus movement wrapping can be very helpful in a layout grid, it would be disorienting if used in a data grid, especially for users of assistive technologies.

Because arrow keys are used to move focus inside of a `grid`, a `grid` is both easier to build and use if the components it contains do not require the arrow keys to operate. If a cell contains an element like a [listbox](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/listbox-pattern.html), then an extra key command to focus and activate the listbox is needed as well as a command for restoring the grid navigation functionality. Approaches to supporting this need are described in the section on [Editing and Navigating Inside a Cell](https://www.w3.org/WAI/ARIA/apg/patterns/grid/#gridNav_inside).

### Keyboard Interaction For Layout Grids

The following keys provide grid navigation by moving focus among cells of the grid. Implementations of grid make these key commands available when an element in the grid has received focus, e.g., after a user has moved focus to the grid with `Tab`.

- `Right Arrow`: Moves focus one cell to the right. Optionally, if focus is on the right-most cell in the row, focus may move to the first cell in the following row. If focus is on the last cell in the grid, focus does not move.
- `Left Arrow`: Moves focus one cell to the left. Optionally, if focus is on the left-most cell in the row, focus may move to the last cell in the previous row. If focus is on the first cell in the grid, focus does not move.
- `Down Arrow`: Moves focus one cell down. Optionally, if focus is on the bottom cell in the column, focus may move to the top cell in the following column. If focus is on the last cell in the grid, focus does not move.
- `Up Arrow`: Moves focus one cell up. Optionally, if focus is on the top cell in the column, focus may move to the bottom cell in the previous column. If focus is on the first cell in the grid, focus does not move.
- `Page Down` (Optional): Moves focus down an author-determined number of rows, typically scrolling so the bottom row in the currently visible set of rows becomes one of the first visible rows. If focus is in the last row of the grid, focus does not move.
- `Page Up` (Optional): Moves focus up an author-determined number of rows, typically scrolling so the top row in the currently visible set of rows becomes one of the last visible rows. If focus is in the first row of the grid, focus does not move.
- `Home`: moves focus to the first cell in the row that contains focus. Optionally, if the grid has a single column or fewer than three cells per row, focus may instead move to the first cell in the grid.
- `End`: moves focus to the last cell in the row that contains focus. Optionally, if the grid has a single column or fewer than three cells per row, focus may instead move to the last cell in the grid.
- `Control` + `Home` (optional): moves focus to the first cell in the first row.
- `Control` + `End` (Optional): moves focus to the last cell in the last row.

#### Note

- When the above grid navigation keys move focus, whether the focus is set on an element inside the cell or the grid cell depends on cell content. See [Whether to Focus on a Cell or an Element Inside It](https://www.w3.org/WAI/ARIA/apg/patterns/grid/#gridNav_focus).
- While navigation keys, such as arrow keys, are moving focus from cell to cell, they are not available to do something like operate a combobox or move an editing caret inside of a cell. If this functionality is needed, see [Editing and Navigating Inside a Cell](https://www.w3.org/WAI/ARIA/apg/patterns/grid/#gridNav_inside).
- If navigation functions can dynamically add more rows or columns to the DOM, key events that move focus to the beginning or end of the grid, such as `control` + `End`, may move focus to the last row in the DOM rather than the last available row in the back-end data.

It would be unusual for a layout grid to provide functions that require cell selection. If it did, though, the following keys are commonly used for these functions.

- `Control` + `Space`: selects the column that contains the focus.
- `Shift` + `Space`: Selects the row that contains the focus. If the grid includes a column with checkboxes for selecting rows, this key can serve as a shortcut for checking the box when focus is not on the checkbox.
- `Control` + `A`: Selects all cells.
- `Shift` + `Right Arrow`: Extends selection one cell to the right.
- `Shift` + `Left Arrow`: Extends selection one cell to the left.
- `Shift` + `Down Arrow`: Extends selection one cell down.
- `Shift` + `Up Arrow`: Extends selection one cell up.

#### Note

See [Key Assignment Conventions for Common Functions](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/keyboard-interface-practice.html#kbd_common_conventions) for cut, copy, and paste key assignments.

## Keyboard Interaction - Setting Focus and Navigating Inside Cells

This section describes two important aspects of keyboard interaction design shared by both data and layout grid patterns:

1. Choosing whether a cell or an element inside a cell receives focus in response to grid navigation key events.
2. Enabling grid navigation keys to be used to interact with elements inside of a cell.

### Whether to Focus on a Cell Or an Element Inside It

For assistive technology users, the quality of experience when navigating a grid heavily depends on both what a cell contains and on where keyboard focus is set. For example, if a cell contains a button and a grid navigation key places focus on the cell instead of the button, screen readers announce the button label but do not tell users a button is present.

There are two optimal cell design and focus behavior combinations:

1. A cell contains one widget whose operation does not require arrow keys and grid navigation keys set focus on that widget. Examples of such widgets include link, button, menubutton, toggle button, radio button (not radio group), switch, and checkbox.
2. A cell contains text or a single graphic and grid navigation keys set focus on the cell.

While any combination of widgets, text, and graphics may be included in a single cell, grids that do not follow one of these two cell design and focus movement patterns add complexity for authors or users or both. The reference implementations included in the example section below demonstrate some strategies for making other cell designs as accessible as possible, but the most widely accessible experiences are likely to come by applying the above two patterns.

### Editing and Navigating Inside a Cell

While navigation keys, such as arrow keys, are moving focus from cell to cell, they are not available to perform actions like operate a combobox or move an editing caret inside of a cell. The user may need keys that are used for grid navigation to operate elements inside a cell if a cell contains:

1. Editable content.
2. Multiple widgets.
3. A widget that utilizes arrow keys in its interaction model, such as a radio group or slider.

Following are common keyboard conventions for disabling and restoring grid navigation functions.

- `Enter`: Disables grid navigation and:
  - If the cell contains editable content, places focus in an input field, such as a [textbox](https://www.w3.org/WAI/ARIA/apg/patterns/grid/#textbox). If the input is a single-line text field, a subsequent press of `Enter` may either restore grid navigation functions or move focus to an input field in a neighboring cell.
  - If the cell contains one or more widgets, places focus on the first widget.
- `F2`:
  - If the cell contains editable content, places focus in an input field, such as a [textbox](https://www.w3.org/WAI/ARIA/apg/patterns/grid/#textbox). A subsequent press of `F2` restores grid navigation functions.
  - If the cell contains one or more widgets, places focus on the first widget. A subsequent press of `F2` restores grid navigation functions.
- Alphanumeric keys: If the cell contains editable content, places focus in an input field, such as a [textbox](https://www.w3.org/WAI/ARIA/apg/patterns/grid/#textbox).

When grid navigation is disabled, conventional changes to navigation behaviors include:

- `Escape`: restores grid navigation. If content was being edited, it may also undo edits.
- `Right Arrow` or `Down Arrow`: If the cell contains multiple widgets, moves focus to the next widget inside the cell, optionally wrapping to the first widget if focus is on the last widget. Otherwise, passes the key event to the focused widget.
- `Left Arrow` or `Up Arrow`: If the cell contains multiple widgets, moves focus to the previous widget inside the cell, optionally wrapping to the last widget if focus is on the first widget. Otherwise, passes the key event to the focused widget.
- `Tab`: moves focus to the next widget in the grid. Optionally, the focus movement may wrap inside a single cell or within the grid itself.
- `Shift` + `Tab`: moves focus to the previous widget in the grid. Optionally, the focus movement may wrap inside a single cell or within the grid itself.

## WAI-ARIA Roles, States, and Properties

- The grid container has role [grid](https://www.w3.org/WAI/ARIA/apg/patterns/grid/#grid).
- Each row container has role [row](https://www.w3.org/WAI/ARIA/apg/patterns/grid/#row) and is either a DOM descendant of or owned by the `grid` element or an element with role [rowgroup](https://www.w3.org/WAI/ARIA/apg/patterns/grid/#rowgroup).
- Each cell is either a DOM descendant of or owned by a `row` element and has one of the following roles:
  - [columnheader](https://www.w3.org/WAI/ARIA/apg/patterns/grid/#columnheader) if the cell contains a title or header information for the column.
  - [rowheader](https://www.w3.org/WAI/ARIA/apg/patterns/grid/#rowheader) if the cell contains title or header information for the row.
  - [gridcell](https://www.w3.org/WAI/ARIA/apg/patterns/grid/#gridcell) if the cell does not contain column or row header information.
- If there is an element in the user interface that serves as a label for the grid, [aria-labelledby](https://www.w3.org/WAI/ARIA/apg/patterns/grid/#aria-labelledby) is set on the grid element with a value that refers to the labelling element. Otherwise, a label is specified for the grid element using [aria-label](https://www.w3.org/WAI/ARIA/apg/patterns/grid/#aria-label).
- If the grid has a caption or description, [aria-describedby](https://www.w3.org/WAI/ARIA/apg/patterns/grid/#aria-describedby) is set on the grid element with a value referring to the element containing the description.
- If the grid provides sort functions, [aria-sort](https://www.w3.org/WAI/ARIA/apg/patterns/grid/#aria-sort) is set to an appropriate value on the header cell element for the sorted column or row as described in the [Grid and Table Properties Practice](https://www.w3.org/WAI/ARIA/apg/practices/grid-and-table-properties/grid-and-table-properties-practice.html#gridAndTableProperties_sort).
- If the grid supports selection, when a cell or row is selected, the selected element has [aria-selected](https://www.w3.org/WAI/ARIA/apg/patterns/grid/#aria-selected) set `true`. If the grid supports column selection and a column is selected, all cells in the column have `aria-selected` set to `true`.
- If the grid provides content editing functionality and contains cells that may have edit capabilities disabled in certain conditions, [aria-readonly](https://www.w3.org/WAI/ARIA/apg/patterns/grid/#aria-readonly) may be set `true` on cells where editing is disabled. If edit functions are disabled for all cells, `aria-readonly` may be set `true` on the grid element. Grids that do not provide editing functions do not include the `aria-readonly` attribute on any of their elements.
- If there are conditions where some rows or columns are hidden or not present in the DOM, e.g., data is dynamically loaded when scrolling or the grid provides functions for hiding rows or columns, the following properties are applied as described in the [Grid and Table Properties Practice](https://www.w3.org/WAI/ARIA/apg/practices/grid-and-table-properties/grid-and-table-properties-practice.html).
  - [aria-colcount](https://www.w3.org/WAI/ARIA/apg/patterns/grid/#aria-colcount) or [aria-rowcount](https://www.w3.org/WAI/ARIA/apg/patterns/grid/#aria-rowcount) is set to the total number of columns or rows, respectively.
  - [aria-colindex](https://www.w3.org/WAI/ARIA/apg/patterns/grid/#aria-colindex) or [aria-rowindex](https://www.w3.org/WAI/ARIA/apg/patterns/grid/#aria-rowindex) is set to the position of a cell within a row or column, respectively.
- If the grid includes cells that span multiple rows or multiple columns, and if the `grid` role is NOT applied to an HTML `table` element, then [aria-rowspan](https://www.w3.org/WAI/ARIA/apg/patterns/grid/#aria-rowspan) or [aria-colspan](https://www.w3.org/WAI/ARIA/apg/patterns/grid/#aria-colspan) is applied as described in the [Grid and Table Properties Practice](https://www.w3.org/WAI/ARIA/apg/practices/grid-and-table-properties/grid-and-table-properties-practice.html#gridAndTableProperties_spans).

### Note

- If the element with the `grid` role is an HTML `table` element, then it is not necessary to use ARIA roles for rows and cells because the HTML elements have implied ARIA semantics. For example, an HTML `<TR>` has an implied ARIA role of `row`. A `grid` built from an HTML `table` that includes cells that span multiple rows or columns must use HTML `rowspan` and `colspan` and must not use `aria-rowspan` or `aria-colspan`.
- If rows or cells are included in a grid via [aria-owns](https://www.w3.org/WAI/ARIA/apg/patterns/grid/#aria-owns), they will be presented to assistive technologies after the DOM descendants of the `grid` element unless the DOM descendants are also included in the `aria-owns` attribute.

---

## Pattern Examples

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/grid/examples/advanced-data-grid/ -->

### Advanced Data Grid

#### About This Example

This example has not yet been developed. Development is described in [issue 155.](https://github.com/w3c/aria-practices/issues/155)

This implementation of the [Grid Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/grid-pattern.html) demonstrates how to implement a grid that has functionality similar to a spreadsheet.

Similar examples include:

- [Data Grid Examples](https://www.w3.org/WAI/ARIA/apg/patterns/grid/data-grids.html): Three example implementations of grid that include features relevant to presenting tabular information, such as content editing, sort, and column hiding.
- [Layout Grid Examples](https://www.w3.org/WAI/ARIA/apg/patterns/grid/layout-grids.html): Three example implementations of grids that are used to lay out widgets, including a collection of navigation links, a message recipients list, and a set of search results.

#### Example

This is the place where the reader will experience the functioning example.

The HTML in this section along with the javascript and CSS it uses demonstrate the design pattern.

#### Accessibility Features

Please replace this content with a list of accessibility features demonstrated in this implementation, such as:

1. ARIA roles
2. property and state information
3. Event handlers
4. `tabindex` values

#### Keyboard Support

- `KEY_NAME`: function
- `KEY_NAME`: function

#### Role, Property, State, and Tabindex Attributes

| Attribute | Applied to Element | Usage |
| --- | --- | --- |
| `role="ROLE_NAME"` | `HTML_ELEMENT` | Brief explanation of usage, purpose, benefit, and/or guidance that is relevant to this specific implementation. |
| `aria-labelledby="ID_REF"` | `HTML_ELEMENT` | Brief explanation of usage, purpose, benefit, and/or guidance that is relevant to this specific implementation. |
| And so on ... covering all relevant attributes | ... | ... |

#### JavaScript and CSS Source Code

- CSS:
- JavaScript:

#### HTML Source Code

```

```

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/grid/examples/data-grids/ -->

### Data Grid Examples

#### About This Example

Following are three example implementations of the [Grid Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/grid-pattern.html) that demonstrate the keyboard interactions and ARIA features that enable accessible, interactive presentation of tabular information. Each of the following three grids presents a set of financial transactions. The first is a simple grid with minimum ARIA markup and keyboard support. The second and third implementations add advanced features, such as content editing, sort, scroll, and show/hide.

Similar examples include:

- [Layout Grid Examples](https://www.w3.org/WAI/ARIA/apg/patterns/grid/layout-grids.html): Three example implementations of grids that are used to lay out widgets, including a collection of navigation links, a message recipients list, and a set of search results.
- [Advanced Data Grid Example](https://www.w3.org/WAI/ARIA/apg/patterns/grid/advanced-data-grid.html): Example of a grid with behaviors and features similar to a typical spreadsheet, including cell and row selection.

#### Examples

##### Example 1: Minimal Data Grid

###### Transactions January 1 through January 6

| Date | Type | Description | Amount | Balance |
| --- | --- | --- | --- | --- |
| 01-Jan-16 | Deposit | [Cash Deposit](https://www.w3.org/WAI/ARIA/apg/patterns/grid/examples/data-grids/#) | $1,000,000.00 | $1,000,000.00 |
| 02-Jan-16 | Debit | [Down Town Grocery](https://www.w3.org/WAI/ARIA/apg/patterns/grid/examples/data-grids/#) | $250.00 | $999,750.00 |
| 03-Jan-16 | Debit | [Hot Coffee](https://www.w3.org/WAI/ARIA/apg/patterns/grid/examples/data-grids/#) | $9.00 | $999,741.00 |
| 04-Jan-16 | Debit | [The Filling Station](https://www.w3.org/WAI/ARIA/apg/patterns/grid/examples/data-grids/#) | $88.00 | $999,653.00 |
| 05-Jan-16 | Debit | [Tinker's Hardware](https://www.w3.org/WAI/ARIA/apg/patterns/grid/examples/data-grids/#) | $3,421.00 | $996,232.00 |
| 06-Jan-16 | Debit | [Cutey's Salon](https://www.w3.org/WAI/ARIA/apg/patterns/grid/examples/data-grids/#) | $700.00 | $995,532.00 |

###### Notes

1. Data cells can be focused using standard navigation keys, including directional arrows, `Home`, `End`, `Control` + `Home`, and `Control` + `End`.
2. The `Page Down` and `Page Up` keys are not supported since such scroll-like functions are not useful with so few rows.
3. The links can be activated with the keyboard when focused.
4. Since the header cells do not provide any functionality, they are not focusable. Screen reader users are still aware of their presence because row and column headers are announced by screen readers during navigation. And, they are also navigable when using a screen reader's reading or browsing mode.

##### Example 2: Sortable Data Grid With Editable Cells

###### Transactions January 1 through January 7

| Date | Type | Description | Category | Amount | Balance |
| --- | --- | --- | --- | --- | --- |
| 01-Jan-16 | Deposit | Cash Deposit | Income Income Groceries Dining Out Auto Household Beauty | $1,000,000.00 | $1,000,000.00 |
| 02-Jan-16 | Debit | Down Town Grocery | Groceries Income Groceries Dining Out Auto Household Beauty | $250.00 | $999,750.00 |
| 03-Jan-16 | Debit | Hot Coffee | Dining Out Income Groceries Dining Out Auto Household Beauty | $9.00 | $999,741.00 |
| 04-Jan-16 | Debit | The Filling Station | Auto Income Groceries Dining Out Auto Household Beauty | $88.00 | $999,653.00 |
| 05-Jan-16 | Debit | Tinker's Hardware | Household Income Groceries Dining Out Auto Household Beauty | $3,421.00 | $996,232.00 |
| 06-Jan-16 | Debit | Cutey's Salon | Beauty Income Groceries Dining Out Auto Household Beauty | $700.00 | $995,532.00 |
| 07-Jan-16 | Debit | My Chocolate Shop | Dining Out Income Groceries Dining Out Auto Household Beauty | $41.00 | $995,491.00 |

###### Notes

1. The navigation keys and functions are the same as example 1 except that the column headers are focusable because the date and amount columns provide sort functionality.
2. A description may be edited by activating the cell.
3. A category may be changed by using the category popup menu.

##### Example 3: Scrollable Data Grid With Column Hiding

###### Transactions for January 1 through January 15

Hide Type and Category

| Date | Type | Description | Category | Amount | Balance |
| --- | --- | --- | --- | --- | --- |
| 01-Jan-16 | Deposit | [Cash Deposit](https://www.w3.org/WAI/ARIA/apg/patterns/grid/examples/data-grids/#) | Income | $1,000,000.00 | $1,000,000.00 |
| 02-Jan-16 | Debit | [Down Town Grocery](https://www.w3.org/WAI/ARIA/apg/patterns/grid/examples/data-grids/#) | Groceries | $250.00 | $999,750.00 |
| 03-Jan-16 | Debit | [Hot Coffee](https://www.w3.org/WAI/ARIA/apg/patterns/grid/examples/data-grids/#) | Dining Out | $9.00 | $999,741.00 |
| 04-Jan-16 | Debit | [The Filling Station](https://www.w3.org/WAI/ARIA/apg/patterns/grid/examples/data-grids/#) | Auto | $88.00 | $999,653.00 |
| 05-Jan-16 | Debit | [Tinker's Hardware](https://www.w3.org/WAI/ARIA/apg/patterns/grid/examples/data-grids/#) | Household | $3,421.00 | $996,232.00 |
| 06-Jan-16 | Debit | [Cutey's Salon](https://www.w3.org/WAI/ARIA/apg/patterns/grid/examples/data-grids/#) | Beauty | $700.00 | $995,532.00 |
| 07-Jan-16 | Debit | [My Chocolate Shop](https://www.w3.org/WAI/ARIA/apg/patterns/grid/examples/data-grids/#) | Dining Out | $41.00 | $995,491.00 |
| 08-Jan-16 | Debit | [Who's Cook'n](https://www.w3.org/WAI/ARIA/apg/patterns/grid/examples/data-grids/#) | Dining Out | $150.00 | $995,341.00 |
| 09-Jan-16 | Debit | [Dmuddy Paws](https://www.w3.org/WAI/ARIA/apg/patterns/grid/examples/data-grids/#) | Pet | $100.00 | $995,241.00 |
| 10-Jan-16 | Debit | [West End Bikes](https://www.w3.org/WAI/ARIA/apg/patterns/grid/examples/data-grids/#) | Recreation | $6,420.00 | $988,821.00 |
| 11-Jan-16 | Debit | [Pay More Cars](https://www.w3.org/WAI/ARIA/apg/patterns/grid/examples/data-grids/#) | Auto | $431,323.00 | $557,498.00 |
| 12-Jan-16 | Debit | [The Interior Shop](https://www.w3.org/WAI/ARIA/apg/patterns/grid/examples/data-grids/#) | Household | $142,334.00 | $415,164.00 |
| 13-Jan-16 | Debit | [Adventure Guys](https://www.w3.org/WAI/ARIA/apg/patterns/grid/examples/data-grids/#) | Recreation | $88,424.00 | $326,740.00 |
| 14-Jan-16 | Debit | [Hungry Folks Place](https://www.w3.org/WAI/ARIA/apg/patterns/grid/examples/data-grids/#) | Dining Out | $313.00 | $326,427.00 |
| 15-Jan-16 | Debit | [Horse Play](https://www.w3.org/WAI/ARIA/apg/patterns/grid/examples/data-grids/#) | Recreation | $2,421.00 | $324,006.00 |

###### Notes

1. In addition to the navigation keys supported in examples 1 and 2, `Page Down` and `Page Up` scroll the grid.
2. As navigating up or down scrolls the visible set of rows, the `aria-rowindex` value of the row containing the focus informs the screen reader of the number of that row within the total set of rows.
3. Activating the "Hide Type and Category" button hides the type and category columns.
4. The `aria-colindex` value on a cell informs screen readers of the position of that cell within the row. When one or more columns are hidden, screen reader users can be aware of the hidden columns because those column numbers are not present as users navigate across a row.

#### Keyboard Support

| key | Function |
| --- | --- |
| `Right Arrow` | Moves focus one cell to the right. If focus is on the right-most cell in the row, focus does not move. |
| `Left Arrow` | Moves focus one cell to the left. If focus is on the left-most cell in the row, focus does not move. |
| `Down Arrow` | Moves focus one cell down. If focus is on the bottom cell in the column, focus does not move. |
| `Up Arrow` | Moves focus one cell Up. If focus is on the top cell in the column, focus does not move. |
| `Page Down` | In example 3, moves focus down five rows, scrolling so the bottom row in the currently visible set of rows becomes the first visible row. If focus is in the last row, focus does not move. |
| `Page Up` | In example 3, moves focus up 5 rows, scrolling so the top row in the currently visible set of rows becomes the last visible row. If focus is in the first row of the grid, focus does not move. |
| `Home` | moves focus to the first cell in the row that contains focus. |
| `End` | moves focus to the last cell in the row that contains focus. |
| `Control` + `Home` | moves focus to the first cell in the first row. |
| `Control` + `End` | moves focus to the last cell in the last row. |

#### Role, Property, State, and Tabindex Attributes

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `grid` |  | `table` | Identifies the element that serves as the grid widget container. The grid element is not focusable because it implements the practice described in the section on [Managing Focus Within Components Using a Roving tabindex](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_roving_tabindex). Since the `grid` role is applied to a `table` element, the `row` , `rowheader`, `colheader`, and `gridcell` roles do not need to be specified because they are implied by `tr`, `th`, and `td` tags. |
|  | `aria-labelledby="ID_REF"` | `table` | Refers to the heading element that labels the grid. |
|  | `aria-rowcount="16"` | `table` | In example 3, specified because a total of 16 rows are available, but fewer than 16 rows are visible. In this case, to demonstrate this feature, some rows are hidden using `display:none`, which excludes them from the browser's accessibility tree. a more common scenario for using `aria-rowcount` is when not all data is loaded into the DOM at one time. |
|  | `aria-colcount="6"` | `table` | In example 3, specified because a total of 6 columns are available, but when columns are hidden, fewer than 6 columns are visible. Similar to how `aria-rowcount` overrides the browser calculation of the total number of rows, the browser uses this value for the total number of columns so it can report the correct number when columns are hidden. |
|  | `aria-rowindex="INDEX_VALUE"` | `tr` | Used in example 3 because not all rows are present in the accessibility tree. Overrides the browser calculation of the row number. Has a value from 1 to 16. Note that it is 1-based, not 0-based. |
|  | `aria-sort="ascending"` | `th` | In example 2, applied when a column is sorted in ascending order. |
|  | `aria-sort="descending"` | `th` | In example 2, applied when a column is sorted in descending order. |
|  | `aria-sort="none"` | `th` | In example 2, applied when a column is sortable but not sorted. |
|  | `aria-colindex="INDEX_VALUE"` | `th` and `td` | Used in example 3 because when the column hiding feature is used, not all columns are present in the accessibility tree. Overrides the browser calculation of the column number. Has a value from 1 to 6. Note that it is 1-based, not 0-based. |

#### JavaScript and CSS Source Code

- CSS:
  - [dataGrids.css](https://www.w3.org/WAI/ARIA/apg/patterns/grid/css/dataGrids.css)
  - [menuButton.css](https://www.w3.org/WAI/ARIA/apg/patterns/grid/css/menuButton.css)
- JavaScript:
  - [dataGrid.js](https://www.w3.org/WAI/ARIA/apg/patterns/grid/js/dataGrid.js)
  - [dataGrids.js](https://www.w3.org/WAI/ARIA/apg/patterns/grid/js/dataGrids.js)
  - [menuButton.js](https://www.w3.org/WAI/ARIA/apg/patterns/grid/js/menuButton.js)
  - [utils.js](https://www.w3.org/WAI/ARIA/shared/js/utils.js)

#### HTML Source Code

##### Example 1: Minimal Data Grid

To copy the following HTML code, please open it in CodePen.

```

```

##### Example 2: Sortable Data Grid With Editable Cells

To copy the following HTML code, please open it in CodePen.

```

```

##### Example 3: Scrollable Data Grid With Column Hiding

To copy the following HTML code, please open it in CodePen.

```

```

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/grid/examples/layout-grids/ -->

### Layout Grid Examples

#### About This Example

The following examples demonstrate how the [Grid Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/grid-pattern.html) can be used to group a collection of interactive widgets into a single tab stop. In these examples, each widget, such as a link or button, is in a separate cell of the grid, and the user can navigate between them with the arrow keys. While navigating with the arrow keys, widgets receive keyboard focus and can be activated with `Space` or `Enter`.

In addition to streamlining keyboard interfaces, these grids also convey logical grouping and semantic relationships for the elements they contain. For people who can see the screen, these groupings and relationships are visually communicated with layout and other elements of the visual design. And, by navigating the logical structure that a grid widget provides, screen reader users are also able to easily perceive the same semantic relationships.

The distinguishing feature of `grid` that enables it to be used for grouping other widgets is that its cells are containers that preserve the semantics of their descendant elements. That is, grid cells do not override or suppress the semantics of the elements they contain. Thus, a link contained inside of a grid cell is presented to a screen reader as a link. By contrast, a link inside of a menu is presented as a menuitem, and a link inside of a listbox is presented as an option.

Similar examples include:

- [Data Grid Examples](https://www.w3.org/WAI/ARIA/apg/patterns/grid/data-grids.html): Three example implementations of grid that include features relevant to presenting tabular information, such as content editing, sort, and column hiding.
- [Advanced Data Grid Example](https://www.w3.org/WAI/ARIA/apg/patterns/grid/advanced-data-grid.html): Example of a grid with behaviors and features similar to a typical spreadsheet, including cell and row selection.

#### Examples

##### Example 1: Simple List of Links

This example presents a list of links titled "Related Documents" in a grid.

###### Related Documents

[ARIA 1.1 Specification](http://www.w3.org/TR/wai-aria-1.1/)[Core Accessibility API Mappings 1.1](https://www.w3.org/TR/core-aam-1.1/)[WAI-ARIA Overview](https://www.w3.org/WAI/intro/aria.php)[WCAG Overview](https://www.w3.org/WAI/intro/wcag)[HTML Specification](https://html.spec.whatwg.org/)[SVG 2 Specification](https://www.w3.org/TR/SVG2/)

Move keyboard focus inside a grid with arrow keys.

[Image: Arrow keypad]

This focus ring means arrow key navigation is available. Press arrow keys to move inside the component. Press Tab to jump to the next component. As a reminder, an arrow keypad graphic also appears in the lower left corner of the page.

Components that support arrow keys often enable additional keys that make navigation easier, such as Home, End, Ctrl-Home, Ctrl-End, Page Up, and Page Down.

Close Tutorial

###### Notes

1. This grid includes three features to enhance perception of the availability of arrow key navigation:
  1. The focus indicator changes to a dotted blue box.
  2. When screen size is sufficiently large, A graphic of an arrow keypad appears in the page gutter on the bottom left.
  3. The first time a user moves focus into the grid with `Tab`, a NUX (new user experience helper) appears in the page tab sequence immediately following the grid. The NUX explains the meaning of the focus indicator and keypad graphic, and it remains visible until the user closes it.
2. This grid is useful in a responsive design. It dynamically adjusts the number of cells per row based on screen size. As the grid structure changes, the arrow key behavior adjusts accordingly.
3. Since all of the links are part of a single logical group, repeatedly pressing either `Down Arrow` or `Right Arrow` will move focus through all links in different sequences that depend on the visual arrangement.
4. The `Left Arrow` and `Up Arrow` keys reverse `Right Arrow` and `Down Arrow` focus movement, respectively.
5. The `Home` and `End` keys will move focus to the first and last links, respectively.
6. The `Page Down` and `Page Up` keys are not supported since scrolling or row skipping functions are not needed with so few rows.
7. The links can be activated with the keyboard when focused.

##### Example 2: Pill List For a List of Message Recipients

Add recipients by typing a string in the "New Recipient Name" field and pressing `Enter` or activating the "Add" button. See how this grid behaves as the number of elements increases.

Send To:

[Recipient Name 1](https://www.w3.org/WAI/ARIA/apg/patterns/grid/examples/layout-grids/#) X

[Recipient Name 2](https://www.w3.org/WAI/ARIA/apg/patterns/grid/examples/layout-grids/#) X

Add

Last change to recipient list:

###### Notes

1. This grid demonstrates that logical rows do not have to be vertically stacked.
  1. Each logical row has two cells: one containing a recipient name link and one containing the remove icon for that recipient.
  2. There are multiple logical rows arranged in a line across the screen.
  3. As the number of recipients grows, new elements wrap to additional lines as needed.
  4. `Down Arrow` and `Up Arrow` move to the next and previous logical row.
  5. So for example, `Down Arrow` can move focus from recipient to recipient or from remove icon to remove icon.
2. Like in example 1, `Right Arrow` can move focus to every element from beginning to end and vice versa with the `Left Arrow`.
3. Pressing `Enter` when focus is in the add recipient input will activate the "Add" button.
4. When recipients are added or removed, an off-screen live region informs screen reader users of the result of the action so they do not have to move focus to confirm that the action was completed.

##### Example 3: Scrollable Search Results

This example demonstrates how a grid can make moving through an infinitely large data set as easy and efficient for keyboard users as it is for mouse users. It presents a hypothetical set of search results for W3C resources about WAI-ARIA.

###### Search Results for "W3C WAI-ARIA"

Showing results 1 to 5 of 19

###### [WAI-ARIA Overview Web Accessibility Initiative W3C](https://www.w3.org/WAI/intro/aria)

World Wide Web ConsortiumWAI-ARIA, the Accessible Rich Internet Applications Suite, defines a way to make Web content and Web applications more accessible to people with disabilities.

###### [ARIA States and Properties - W3C](https://www.w3.org/TR/wai-aria-1.0/states_and_properties)

World Wide Web ConsortiumIn this document, states and properties are both treated as aria-prefixed markup attributes. However, they are maintained conceptually distinct to clarify subtle ...

###### [Accessible Rich Internet Applications (WAI-ARIA) 1.0 - W3C](https://www.w3.org/TR/wai-aria/)

World Wide Web ConsortiumMar 20, 2014 - This is the WAI-ARIA 1.0 W3C Recommendation from the Protocols & Formats Working Group of the Web Accessibility Initiative. The Working ...

###### [Accessible Rich Internet Applications (ARIA) Working Group - W3C](https://www.w3.org/WAI/ARIA/)

World Wide Web ConsortiumThe mission of the Accessible Rich Internet Applications Working Group (ARIA WG) is to develop technologies that enhance accessibility of web content for ...

###### [Accessible Rich Internet Applications (WAI-ARIA) 1.1 - W3C](https://www.w3.org/TR/wai-aria-1.1/)

World Wide Web ConsortiumJul 21, 2016 - This version of ARIA 1.1 changes the aria-kbdshortcuts property to aria-keyshortcuts , expands roles that can be used in comboboxes, adds a ...

###### [The Roles Model | Accessible Rich Internet Applications (WAI-ARIA) 1.0](https://www.w3.org/TR/wai-aria-1.0/roles)

World Wide Web ConsortiumThis section defines the WAI-ARIA role taxonomy and describes the characteristics and properties of all roles. A formal RDF / OWL representation of all the ...

###### [WAI-ARIA Authoring Practices 1.1 - W3C](https://www.w3.org/TR/wai-aria-practices-1.1/)

World Wide Web ConsortiumMar 17, 2016 - The WAI-ARIA Authoring Practices Guide is intended to provide an understanding of how to use WAI-ARIA to create an accessible Rich Internet ...

###### [ARIA in HTML - W3C](https://www.w3.org/TR/html-aria/)

World Wide Web ConsortiumOct 5, 2016 - ARIA in HTML is a [ HTML51 ] specification module. Any HTML features, conformance requirements, or terms that this specification module ...

###### [ARIA in HTML](https://www.w3.org/TR/html-aria/)

World Wide Web ConsortiumJul 24, 2015 - Setting an ARIA role and/or aria-* attribute that matches the default implicit ARIA semantics is unnecessary and is NOT RECOMMENDED as ...

###### [Accessible Rich Internet Applications (ARIA) Overview](https://www.w3.org/WAI/standards-guidelines/aria/)

World Wide Web ConsortiumHere are answers to some frequently asked questions (FAQ) about WAI-ARIA, the Accessible Rich Internet Applications Suite. When we add significant ...

###### [WAI-ARIA 1.0 User Agent Implementation Guide - W3C](https://www.w3.org/TR/wai-aria-implementation/)

World Wide Web ConsortiumWAI-ARIA enables rich Internet applications to have the same accessibility features as desktop GUI applications by adding metadata to markup technologies ...

###### [ARIA - HTML5 - W3C on GitHub](https://w3c.github.io/html-reference/aria/aria.html)

World Wide Web ConsortiumAlertdialog #. aria.alertdialog = role="" alertdialog "" intermixed with an optional aria-expanded element. Application #. aria.application = role="" application ...

###### [WAI-ARIA 1.0 Authoring Practices - W3C](https://www.w3.org/WAI/PF/aria-practices/)

World Wide Web ConsortiumAbstract. This document provided readers with an understanding of how to use WAI-ARIA [ ARIA ] to create accessible rich internet applications. It described ...

###### [Notes on Using ARIA in HTML - W3C](https://www.w3.org/TR/aria-in-html/)

World Wide Web ConsortiumMay 21, 2015 - This document demonstrates how to use WAI-ARIA in [ HTML51 ], which especially helps with dynamic content and advanced user interface ...

###### [Accessible Rich Internet Applications (WAI-ARIA) Current Status - W3C](https://www.w3.org/standards/techs/aria)

World Wide Web ConsortiumAccessible Rich Internet Applications (WAI-ARIA) 1.0. Accessibility of Web content to people with disabilities requires semantic information about widgets, ...

###### [Accessible Rich Internet Applications (WAI-ARIA) 1.0 - W3C](https://www.w3.org/WAI/PF/aria/)

World Wide Web ConsortiumFeb 3, 2014 - This version: http://www.w3.org/WAI/PF/aria/; Previous editors' draft: ... This document is part of the WAI-ARIA suite described in the WAI-ARIA ...

###### [Introduction | Accessible Rich Internet Applications (WAI-ARIA) 1.0](https://www.w3.org/TR/wai-aria-1.0/introduction)

World Wide Web ConsortiumWAI-ARIA is a technical specification that provides a framework to improve the accessibility and interoperability of web content and applications. This document ...

###### [Using WAI-ARIA | Accessible Rich Internet Applications (WAI-ARIA) 1.0](https://www.w3.org/TR/wai-aria-1.0/usage)

World Wide Web ConsortiumWAI-ARIA divides the semantics into roles (the type defining a user interface element) and states and properties supported by the roles. Authors need to ...

###### [Using ARIA landmarks to identify regions of a page - WCAG WG - W3C](https://www.w3.org/TR/WCAG20-TECHS/aria#ARIA11)

World Wide Web ConsortiumJan 3, 2014 - NVDA 2 supports all landmarks except it will not support navigation to “application”; Window Eyes as of V.7 does not support ARIA landmarks.

PreviousNext

###### Notes

1. This example shows how a logical row can span multiple physical rows. All three cells for each result are in a row, and that row occupies multiple visual rows on the screen.
2. In addition to the navigation keys supported in examples 1 and 2, `Page Down` and `Page Up` scroll the grid.
3. As navigating up or down scrolls the visible set of rows, the `aria-rowindex` value of the row containing focus informs assistive technologies of the number of that row within the total set of rows.

#### Other Features

This implementation of grid allows the following focus movement behaviors to be declared in the HTML.

- **Whether to focus a cell or an element inside it when the cell is clicked or a navigation key is pressed:**
  The section of the grid pattern on [Setting Focus and Navigating Inside Cells](https://www.w3.org/WAI/ARIA/apg/patterns/grid-pattern.html#gridNav) describes how to design the focus placement strategy.
- **Whether focus can wrap from the last column to the first column in the next row or from the first column to the last column in the previous row when `Right Arrow` and `Left Arrow` are pressed:**
  This wrapping is expected in all grids except for those presenting tabular, i.e., spreadsheet-like, data. The [data grid examples](https://www.w3.org/WAI/ARIA/apg/patterns/grid/data-grids.html) demonstrate grids where focus movement does not wrap at the ends of rows.
- **Whether focus can wrap to the first row in the next column or the last row in the previous column when `Down Arrow` and `Up Arrow` are pressed:**
  The only condition where this wrapping is appropriate is when every cell in the grid belongs to a single logical set. In other words, if presentation of all elements in a single row is logically equivalent to presenting the same elements in an arbitrary number of rows and columns, then it is appropriate for `Down Arrow` and `Up Arrow` to behave as if all cells are in a single column. For instance, in example 1, all cells contain a navigation link. That set of six links could be presented in a single row, a single column, or divided into two rows of three or three rows of two; all these presentations would be logically equivalent. Conversely, in example 3, each logical row contains three cells, and it would be bizarre for the focus to move from the last search result link to the organization cell of the first search result when `Down Arrow` is pressed.

The example JavaScript allows the desired focus placement and wrapping behavior to be declared in the HTML content as follows.

1. If a cell has `tabindex="-1"`, focus is placed on the cell. Otherwise, it is placed on a focusable element inside the cell.
2. To determine whether arrow key events should wrap focus movement, the example JavaScript looks for the following custom data attributes:
  1. `data-wrap-cols="true"`: When this custom data attribute is on the grid, `Right Arrow` and `Left Arrow` move focus from column to column even across row boundaries to the column (cell) in the next or previous row. Setting it `false` will disable this type of wrapping.
  2. `data-wrap-rows="true"`: When this custom data attribute is on the grid, `Down Arrow` and `Up Arrow` move focus from row to row even across column boundaries to the row (cell) in the next or previous column. Setting it `false` will disable this type of wrapping.

#### Keyboard Support

**NOTE:** The following table describes keyboard commands that move focus among grid cells. In the examples on this page, some cells contain a single focusable widget, and if a cell contains a widget, the cell is not focusable; the widget receives focus instead of the cell. So, when a description says a command moves focus to a cell, the command may either focus the cell or a widget inside the cell.

| Key | Function |
| --- | --- |
| `Right Arrow` | Moves focus one cell to the right. When focus is on the right-most cell in the row, focus moves to the first cell in the following row. If focus is on the last cell in the grid, focus does not move. |
| `Left Arrow` | Moves focus one cell to the left. When focus is on the left-most cell in the row, focus moves to the last cell in the previous row. If focus is on the first cell in the grid, focus does not move. |
| `Down Arrow` | Moves focus to the next logical row. In examples 2 and 3, if focus is in the last logical row, focus does not move. In example 1, since there is only one logical row and since all elements are logically equivalent, focus moves to the next cell but does not move if it is in the last cell of the grid. |
| `Up Arrow` | Moves focus to the previous logical row. In examples 2 and 3, if focus is in the first logical row, focus does not move. In example 1, since there is only one logical row and since all elements are logically equivalent, focus moves to the previous cell but does not move if it is in the first cell of the grid. |
| `Page Down` (Example 3) | Moves focus down five rows, scrolling so the bottom row in the currently visible set of rows becomes the first visible row. If focus is in the last row, focus does not move. |
| `Page Up` (Example 3) | Moves focus up 5 rows, scrolling so the top row in the currently visible set of rows becomes the last visible row. If focus is in the first row, focus does not move. |
| `Home` | Moves focus to the first cell in the row that contains focus. |
| `End` | Moves focus to the last cell in the row that contains focus. |
| `Control` + `Home` | Moves focus to the first cell in the first row. |
| `Control` + `End` | Moves focus to the last cell in the last row. |

#### Role, Property, State, and Tabindex Attributes

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `grid` |  | `div` | Identifies the element containing the grid widget. The grid element is not focusable because it implements the practice described in the section on [Managing Focus Within Components Using a Roving tabindex](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_roving_tabindex). |
|  | `aria-labelledby="ID_REF"` | `div` | Refers to the element that labels the grid. |
|  | `aria-rowcount="19"` | `div` | Specified in example 3 because the total number of rows available is 19, but fewer than 19 rows are visible to assistive technologies. To demonstrate this feature, some rows are hidden using `display:none`, which excludes them from the browser's accessibility tree. More commonly, `aria-rowcount` is used when not all data is loaded into the DOM at one time. |
| `row` |  | `div` | Identifies the element containing all the cells for a row. In these examples, the rows are not physical; they are logical groups of cells: In example 2, each recipient and its remove icon make a logical row, but on a physical row, there may be multiple recipients. In example 3, each search result is a logical row, but that logical row occupies multiple physical rows on the screen. |
|  | `aria-rowindex="INDEX_VALUE"` | `div` | Used in example 3 because not all rows are present in the accessibility tree. Overrides browser calculation of row number provided to assistive technologies. Has a value from 1 to 19 that is dynamically inserted by the JavaScript. **Note:** it is 1-based, not 0-based. |
| `gridcell` |  | `span, div` | Identifies the element containing the content for a single cell. |
|  | `tabindex="-1"` | `span, div` | Makes the cell focusable and excludes it from the page `Tab` sequence. Applied to all cells that do not contain an interactive widget that consumes arrow keys, such as a link or button. Changed dynamically to `0` by the JavaScript when the cell is to be included in the page `Tab` sequence. At any given time, only one of the cells or widgets within the grid is in the page `Tab` sequence. This approach to managing focus is described in the section on [Managing Focus Within Components Using a Roving tabindex](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_roving_tabindex). |
|  | `tabindex="-1"` | Widgets inside cells | Makes the widget, e.g., link or button, focusable and excludes it from the page `Tab` sequence. Clicks and keyboard commands that move focus inside the grid can focus widgets if the containing cell is not focusable. Changed dynamically to `0` by the JavaScript when the widget is to be included in the page `Tab` sequence. At any given time, only one of the cells or widgets within the grid is in the page `Tab` sequence. This approach to managing focus is described in the section on [Managing Focus Within Components Using a Roving tabindex](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_roving_tabindex). |
|  | `tabindex="0"` | span, div, or if present, widget inside cell | Makes the element focusable and includes it in the page `Tab` sequence. Set dynamically by the JavaScript when the element is to be included in the page `Tab` sequence. At any given time, only one element within the grid is in the page `Tab` sequence. This approach to managing focus is described in the section on [Managing Focus Within Components Using a Roving tabindex](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_roving_tabindex). |

#### JavaScript and CSS Source Code

- CSS:
  - [layoutGrids.css](https://www.w3.org/WAI/ARIA/apg/patterns/grid/css/layoutGrids.css)
- JavaScript:
  - [layoutGrids.js](https://www.w3.org/WAI/ARIA/apg/patterns/grid/js/layoutGrids.js)
  - [dataGrid.js](https://www.w3.org/WAI/ARIA/apg/patterns/grid/js/dataGrid.js)
  - [utils.js](https://www.w3.org/WAI/ARIA/shared/js/utils.js)

#### HTML Source Code

##### Example 1: Simple List of Links

To copy the following HTML code, please open it in CodePen.

```

```

##### Example 2: Pill List For Components Like a List of Message Recipients

To copy the following HTML code, please open it in CodePen.

```

```

##### Example 3: Scrollable Search Results

To copy the following HTML code, please open it in CodePen.

```

```
