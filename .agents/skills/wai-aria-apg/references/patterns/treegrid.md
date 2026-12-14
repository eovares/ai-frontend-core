<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/treegrid/ -->

# Treegrid Pattern

## About This Pattern

A [treegrid](https://www.w3.org/WAI/ARIA/apg/patterns/treegrid/#treegrid) widget presents a hierarchical data grid consisting of tabular information that is editable or interactive. Any row in the hierarchy may have child rows, and rows with children may be expanded or collapsed to show or hide the children. For example, in a `treegrid` used to display messages and message responses for a e-mail discussion list, messages with responses would be in rows that can be expanded to reveal the response messages.

In a treegrid both rows and cells are focusable. Every row and cell contains a focusable element or is itself focusable, regardless of whether individual cell content is editable or interactive. There is one exception: if column header cells do not provide functions, such as sort or filter, they do not need to be focusable. One reason it is important for all cells to be able to receive or contain keyboard focus is that screen readers will typically be in their application reading mode, rather than their document reading mode, when users are interacting with the grid. While in application mode, a screen reader user hears only focusable elements and content that labels focusable elements. So, screen reader users may unknowingly overlook elements contained in a `treegrid` that are either not focusable or not used to label a column or row.

When using a keyboard to navigate a `treegrid`, a visual keyboard indicator informs users which row or cell is focused. If the `treegrid` allows users to choose just one item for an action, then it is known as a single-select `treegrid`, and the item with focus also has a selected state. However, in a multi-select `treegrid`, which enables users to select more than one row or cell for an action, the selected state is independent of the focus. For example, in a hierarchical e-mail discussion grid, users can move focus to select any number of rows for an action, such as delete or move. It is important that the visual design distinguish between items that are selected and the item that has focus. For more details, see [this description of differences between focus and selection](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/keyboard-interface-practice.html#kbd_focus_vs_selection).

## Example

[E-mail Inbox `treegrid` Example](https://www.w3.org/WAI/ARIA/apg/patterns/treegrid/examples/treegrid-1.html): A treegrid for navigating an e-mail inbox that demonstrates three keyboard navigation models -- rows first, cells first, and cells only.

## Keyboard Interaction

The following keys provide `treegrid` navigation by moving focus among rows and cells of the grid. Implementations of `treegrid` make these key commands available when an element in the grid has received focus, e.g., after a user has moved focus to the grid with `Tab`. Moving focus into the grid may result in the first cell or the first row being focused. Whether focus goes to a cell or the row depends on author preferences and whether row focus is supported, since some implementations of `treegrid` may not provide focus to rows.

- `Enter`: If cell-only focus is enabled and focus is on the first cell with the `aria-expanded` property, opens or closes the child rows.,Otherwise, performs the default action for the cell.
- `Tab`: If the row containing focus contains focusable elements (e.g., inputs, buttons, links, etc.), moves focus to the next input in the row. If focus is on the last focusable element in the row, moves focus out of the `treegrid` widget to the next focusable element.
- `Right Arrow`:
  - If focus is on a collapsed row, expands the row.
  - If focus is on an expanded row or is on a row that does not have child rows, moves focus to the first cell in the row.
  - If focus is on the right-most cell in a row, focus does not move.
  - If focus is on any other cell, moves focus one cell to the right.
- `Left Arrow`:
  - If focus is on an expanded row, collapses the row.
  - If focus is on a collapsed row or on a row that does not have child rows, focus does not move.
  - If focus is on the first cell in a row and row focus is supported, moves focus to the row.
  - If focus is on the first cell in a row and row focus is not supported, focus does not move.
  - If focus is on any other cell, moves focus one cell to the left.
- `Down Arrow`:
  - If focus is on a row, moves focus one row down. If focus is on the last row, focus does not move.
  - If focus is on a cell, moves focus one cell down. If focus is on the bottom cell in the column, focus does not move.
- `Up Arrow`:
  - If focus is on a row, moves focus one row up. If focus is on the first row, focus does not move.
  - If focus is on a cell, moves focus one cell up. If focus is on the top cell in the column, focus does not move.
- `Page Down`:
  - If focus is on a row, moves focus down an author-determined number of rows, typically scrolling so the bottom row in the currently visible set of rows becomes one of the first visible rows. If focus is in the last row, focus does not move.
  - If focus is on a cell, moves focus down an author-determined number of cells, typically scrolling so the bottom row in the currently visible set of rows becomes one of the first visible rows. If focus is in the last row, focus does not move.
- `Page Up`:
  - If focus is on a row, moves focus up an author-determined number of rows, typically scrolling so the top row in the currently visible set of rows becomes one of the last visible rows. If focus is in the first row, focus does not move.
  - If focus is on a cell, moves focus up an author-determined number of cells, typically scrolling so the top row in the currently visible set of rows becomes one of the last visible rows. If focus is in the first row, focus does not move.
- `Home`:
  - If focus is on a row, moves focus to the first row. If focus is in the first row, focus does not move.
  - If focus is on a cell, moves focus to the first cell in the row. If focus is in the first cell of the row, focus does not move.
- `End`:
  - If focus is on a row, moves focus to the last row. If focus is in the last row, focus does not move.
  - If focus is on a cell, moves focus to the last cell in the row. If focus is in the last cell of the row, focus does not move.
- `Control` + `Home`:
  - If focus is on a row, moves focus to the first row. If focus is in the first row, focus does not move.
  - If focus is on a cell, moves focus to the cell in the first row in the same column as the cell that had focus. If focus is in the first row, focus does not move.
- `Control` + `End`:
  - If focus is on a row, moves focus to the last row. If focus is in the last row, focus does not move.
  - If focus is on a cell, moves focus to the cell in the last row in the same column as the cell that had focus. If focus is in the last row, focus does not move.

### Note

- When the above `treegrid` navigation keys move focus, whether the focus is set on an element inside the cell or on the cell depends on cell content. See [Whether to Focus on a Cell or an Element Inside It](https://www.w3.org/WAI/ARIA/apg/patterns/grid/grid-pattern.html#gridNav_focus).
- While navigation keys, such as arrow keys, are moving focus from cell to cell, they are not available to do something like operate a combobox or move an editing caret inside of a cell. If this functionality is needed, see [Editing and Navigating Inside a Cell](https://www.w3.org/WAI/ARIA/apg/patterns/grid/grid-pattern.html#gridNav_inside).
- If navigation functions can dynamically add more rows or columns to the DOM, key events that move focus to the beginning or end of the grid, such as `control` + `End`, may move focus to the last row in the DOM rather than the last available row in the back-end data.

If a treegrid supports selection of cells, rows, or columns, the following keys are commonly used for these functions.

- `Control` + `Space`:
  - If focus is on a row, selects all cells.
  - If focus is on a cell, selects the column that contains the focus.
- `Shift` + `Space`:
  - If focus is on a row, selects the row.
  - If focus is on a cell, selects the row that contains the focus. If the treegrid includes a column with checkboxes for selecting rows, this key can serve as a shortcut for checking the box when focus is not on the checkbox.
- `Control` + `A`: Selects all cells.
- `Shift` + `Right Arrow`:
  - If focus is on a row, does not change selection.
  - if focus is on a cell, extends selection one cell to the right.
- `Shift` + `Left Arrow`:
  - If focus is on a row, does not change selection.
  - if focus is on a cell, extends selection one cell to the left.
- `Shift` + `Down Arrow`:
  - If focus is on a row, extends selection to all the cells in the next row.
  - If focus is on a cell, extends selection one cell down.
- `Shift` + `Up Arrow`:
  - If focus is on a row, extends selection to all the cells in the previous row.
  - If focus is on a cell, extends selection one cell up.

### Note

See [Key Assignment Conventions for Common Functions](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/keyboard-interface-practice.html#kbd_common_conventions) for cut, copy, and paste key assignments.

## WAI-ARIA Roles, States, and Properties

- The treegrid container has role [treegrid](https://www.w3.org/WAI/ARIA/apg/patterns/treegrid/#treegrid).
- Each row container has role [row](https://www.w3.org/WAI/ARIA/apg/patterns/treegrid/#row) and is either a DOM descendant of or owned by the `treegrid` element or an element with role [rowgroup](https://www.w3.org/WAI/ARIA/apg/patterns/treegrid/#rowgroup).
- Each cell is either a DOM descendant of or owned by a `row` element and has one of the following roles:
  - [columnheader](https://www.w3.org/WAI/ARIA/apg/patterns/treegrid/#columnheader) if the cell contains a title or header information for the column.
  - [rowheader](https://www.w3.org/WAI/ARIA/apg/patterns/treegrid/#rowheader) if the cell contains title or header information for the row.
  - [gridcell](https://www.w3.org/WAI/ARIA/apg/patterns/treegrid/#gridcell) if the cell does not contain column or row header information.
- A `row` that can be expanded or collapsed to show or hide a set of child rows is a parent row. Each parent `row` has the [aria-expanded](https://www.w3.org/WAI/ARIA/apg/patterns/treegrid/#aria-expanded) state set on either the `row` element or on a cell contained in the`row`. The `aria-expanded` state is set to `false` when the child rows are not displayed and set to `true` when the child rows are displayed. Rows that do not control display of child rows do not have the `aria-expanded` attribute because, if they were to have it, they would be incorrectly described to assistive technologies as parent rows.
- If the treegrid supports selection of more than one row or cell, it is a multi-select treegrid and the element with role `treegrid` has [aria-multiselectable](https://www.w3.org/WAI/ARIA/apg/patterns/treegrid/#aria-multiselectable) set to `true`. Otherwise, it is a single-select treegrid, and `aria-multiselectable` is either set to `false` or the default value of `false` is implied.
- If the treegrid is a single-select treegrid, [aria-selected](https://www.w3.org/WAI/ARIA/apg/patterns/treegrid/#aria-selected) is set to `true` on the selected row or cell, and it is not present on any other row or cell in the treegrid.
- if the treegrid is a multi-select treegrid:
  - All selected rows or cells have [aria-selected](https://www.w3.org/WAI/ARIA/apg/patterns/treegrid/#aria-selected) set to `true`.
  - All rows and cells that are not selected have [aria-selected](https://www.w3.org/WAI/ARIA/apg/patterns/treegrid/#aria-selected) set to `false`.
- If there is an element in the user interface that serves as a label for the treegrid, [aria-labelledby](https://www.w3.org/WAI/ARIA/apg/patterns/treegrid/#aria-labelledby) is set on the grid element with a value that refers to the labelling element. Otherwise, a label is specified for the grid element using [aria-label](https://www.w3.org/WAI/ARIA/apg/patterns/treegrid/#aria-label).
- If the treegrid has a caption or description, [aria-describedby](https://www.w3.org/WAI/ARIA/apg/patterns/treegrid/#aria-describedby) is set on the grid element with a value referring to the element containing the description.
- If the treegrid provides sort functions, [aria-sort](https://www.w3.org/WAI/ARIA/apg/patterns/treegrid/#aria-sort) is set to an appropriate value on the header cell element for the sorted column or row as described in the [Grid and Table Properties Practice](https://www.w3.org/WAI/ARIA/apg/practices/grid-and-table-properties/grid-and-table-properties-practice.html#gridAndTableProperties_sort).
- If the treegrid provides content editing functionality and contains cells that may have edit capabilities disabled in certain conditions, [aria-readonly](https://www.w3.org/WAI/ARIA/apg/patterns/treegrid/#aria-readonly) is set to `true` on cells where editing is disabled. If edit functions are disabled for all cells, instead of setting `aria-readonly` to `true` on every cell, `aria-readonly` may be set to `true` on the `treegrid` element. Treegrids that do not provide cell content editing functions do not include the `aria-readonly` attribute on any of their elements.
- If there are conditions where some rows or columns are hidden or not present in the DOM, e.g., data is dynamically loaded when scrolling or the treegrid provides functions for hiding rows or columns, the following properties are applied as described in the [Grid and Table Properties Practice](https://www.w3.org/WAI/ARIA/apg/practices/grid-and-table-properties/grid-and-table-properties-practice.html).
  - [aria-colcount](https://www.w3.org/WAI/ARIA/apg/patterns/treegrid/#aria-colcount) or [aria-rowcount](https://www.w3.org/WAI/ARIA/apg/patterns/treegrid/#aria-rowcount) is set to the total number of columns or rows, respectively.
  - [aria-colindex](https://www.w3.org/WAI/ARIA/apg/patterns/treegrid/#aria-colindex) or [aria-rowindex](https://www.w3.org/WAI/ARIA/apg/patterns/treegrid/#aria-rowindex) is set to the position of a cell within a row or column, respectively.
- If the treegrid includes cells that span multiple rows or multiple columns, and if the `treegrid` role is NOT applied to an HTML `table` element, then [aria-rowspan](https://www.w3.org/WAI/ARIA/apg/patterns/treegrid/#aria-rowspan) or [aria-colspan](https://www.w3.org/WAI/ARIA/apg/patterns/treegrid/#aria-colspan) is applied as described in the [Grid and Table Properties Practice](https://www.w3.org/WAI/ARIA/apg/practices/grid-and-table-properties/grid-and-table-properties-practice.html#gridAndTableProperties_spans).

### Note

- A `treegrid` built from an HTML `table` that includes cells that span multiple rows or columns must use HTML `rowspan` and `colspan` and must not use `aria-rowspan` or `aria-colspan`.
- If rows or cells are included in a treegrid via [aria-owns](https://www.w3.org/WAI/ARIA/apg/patterns/treegrid/#aria-owns), they will be presented to assistive technologies after the DOM descendants of the `treegrid` element unless the DOM descendants are also included in the `aria-owns` attribute.

---

## Pattern Examples

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/treegrid/examples/treegrid-1/ -->

### Treegrid Email Inbox Example

#### About This Example

The following example demonstrates how the [Treegrid Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/treegrid-pattern.html) can be used to make an interactive tree that enables users to both navigate the hierarchical structure of email conversations and also navigate elements that describe each email, such as subject and sender.

Similar examples include:

- [Data Grid Examples](https://www.w3.org/WAI/ARIA/apg/grid/examples/data-grids.html): Three example implementations of grid that include features relevant to presenting tabular information, such as content editing, sort, and column hiding.
- [File Directory Treeview using *computed* properties](https://www.w3.org/WAI/ARIA/apg/treeview/examples/treeview-1a.html)
- [File Directory Treeview using *declared* properties](https://www.w3.org/WAI/ARIA/apg/treeview/examples/treeview-1b.html)
- [Navigation Treeview Example](https://www.w3.org/WAI/ARIA/apg/treeview/examples/treeview-navigation.html)

#### Example Usage Options

This example demonstrates three different ways of implementing the keyboard navigation specified in the treegrid pattern. The following links change the behavior of the navigation keys:

- [Rows are focused first, but cells can be focused](https://www.w3.org/WAI/ARIA/apg/patterns/treegrid/treegrid-1.html?cell): 
 Useful when the desired experience is for the treegrid to act primarily like a tree where each row is treated like a node in a tree, but it is still possible for users to navigate across the cells in a row.
- [Cells are focused first, but rows can be focused](https://www.w3.org/WAI/ARIA/apg/patterns/treegrid/treegrid-1.html?cell=start): 
 Useful when the desired experience is for the treegrid to act primarily like a grid where arrow keys move among cells, but it is still possible for users to focus a row and then start navigating the structure like a tree.
- [Only cells can be focused](https://www.w3.org/WAI/ARIA/apg/patterns/treegrid/treegrid-1.html?cell=force): 
 Useful when the desired experience is that the treegrid act primarily like a grid and there is no need to focus complete rows.

Note: A row-only option is not provided. A treegrid where cells cannot be focused would be implemented as a [tree view](https://www.w3.org/WAI/ARIA/apg/treeview/treeview-pattern.html). A treeview that has columns in its visual presentation may be appropriate when all the following conditions are present:

- Columns are guaranteed to fit horizontally (no horizontal scrolling necessary).
- Columns are merely for attractive presentation; there is no need to navigate them individually.
- A screen reader user can easily understand the UI when all information in a row is announced as a single string without any separation.

#### Example

| Subject | Summary | Email |
| --- | --- | --- |
| Treegrids are awesome | Want to learn how to use them? | [aaron@thegoogle.rocks](mailto:aaron@thegoogle.rocks) |
| re: Treegrids are awesome | I agree with you, they are the shizzle | [joe@blahblahblah.blahblah](mailto:joe@blahblahblah.blahblah) |
| re: Treegrids are awesome | They are great for showing a lot of data, like a grid | [billy@dangerous.fish](mailto:billy@dangerous.fish) |
| re: Treegrids are awesome | Cool, we've been needing an example and documentation | [doris@rufflazydogs.sleep](mailto:doris@rufflazydogs.sleep) |
| re: Treegrids are awesome | I hear the Fancytree library is going to align with this example! | [someone@please-do-it.company](mailto:someone@please-do-it.company) |
| re: Treegrids are awesome | Sometimes they are more like trees, others are more like grids | [mari@beingpractical.com](mailto:mari@beingpractical.com) |
| re: Treegrids are awesome | Cool, when it's a tree, let's keep left/right to collapse/expand | [issie@imadeadcatsadly.wascute](mailto:issie@imadeadcatsadly.wascute) |
| re: Treegrids are awesome | I see, sometimes right arrow moves by column | [kitten@kittenseason.future](mailto:kitten@kittenseason.future) |

#### Keyboard Support

**NOTE:** The following table includes descriptions of how keyboard commands move focus among cells and rows in the treegrid implementation on this page. In the example on this page, some cells contain a single focusable widget, and if a cell contains a widget, the cell is not focusable; the widget receives focus instead of the cell. So, when a keyboard command description says a command moves focus to a cell, the command may either focus the cell or a widget inside the cell.

| Key | Function |
| --- | --- |
| `Right Arrow` | If a row is focused, and it is collapsed, expands the current row. If a row is focused, and it is expanded, focuses the first cell in the row. If a cell is focused, moves one cell to the right. If focus is on the right most cell, focus does not move. |
| `Left Arrow` | If a row is focused, and it is expanded, collapses the current row. If a row is focused, and it is collapsed, moves to the parent row (if there is one). If a cell in the first column is focused, focuses the row. If a cell in a different column is focused, moves focus one cell to the left. |
| `Down Arrow` | Moves focus one row or one cell down, depending on whether a row or cell is currently focused. If focus is on the bottom row, focus does not move. |
| `Up Arrow` | Moves focus one row or one cell up, depending on whether a row or cell is currently focused. If focus is on the top row, focus does not move. |
| `Tab` | Moves focus to the next interactive widget in the current row. If there are no more interactive widgets in the current row, moves focus out of the treegrid. |
| `Shift` + `Tab` | If a cell is focused, moves focus to the previous interactive widget in the current row. If a row is focused, moves focus out of the treegrid. |
| `Home` | If a row is focused, moves to the first row. If a cell is focused, moves focus to the first cell in the row containing focus. |
| `End` | If a row is focused, moves to the last row. If a cell is focused, moves focus to the last cell in the row containing focus. |
| `Control` + `Home` | If a row has focus, moves focus to the first row. If a cell has focus, moves focus to the cell in the first row in the same column as the cell that had focus. |
| `Control` + `End` | If a row has focus, moves focus to the last row. If a cell has focus, moves focus to the cell in the last row in the same column as the cell that had focus. |
| `Enter` | Performs default action associated with row or cell that has focus, e.g. opens message or navigate to link. If focus is on the cell with the expand/collapse button, and there is no other action, will toggle expansion of the current row. |

#### Role, Property, State, and Tabindex Attributes

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `treegrid` |  | `table` | Identifies the element as a `treegrid`. |
|  | `aria-label="Inbox"` | `table` | Provides an accessible name for the `treegrid`. |
| `row` |  | `tr` | Identifies the element as a `row`. The `row` role is not an implicit semantic for the `tr` element when in a `treegrid`. |
|  | `tabindex="-1"` | `tr` or `td` | Makes the element focusable without including it in the tab sequence of the page. All `row` and `gridcell` elements are focusable, but only one is included in the tab sequence. |
|  | `tabindex="0"` | `tr` or `td` | Includes the element in the tab sequence. Only one `row` or `gridcell` in the `treegrid` has `tabindex="0"`. In this implementation, the first `row` in the `treegrid` is included in the tab sequence when the page loads. When the user moves focus in the `treegrid`, the element included in the tab sequence changes to the element with focus as described in the practice for [Managing Focus Within Components Using a Roving tabindex](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_roving_tabindex). |
|  | `aria-expanded="false"` | `tr` or `td` | Applied only to parent row or first cell of parent row, i.e., next set of rows are responses to the message in this row Indicates the parent row is closed, i.e., the descendant rows are not visible. The visual indication of the collapsed state is synchronized by a CSS attribute selector. When the treegrid is configured to support focus on rows `aria-expanded` is on the `tr` elements, but when the treegrid is configured to support focus on cells only, `aria-expanded` is on the first `td` element contained in each row. |
|  | `aria-expanded="true"` | `tr` or `td` | Applied only to parent rows or the first cell in parent rows, i.e., next set of rows are responses to the message in this row Indicates the parent row is open, i.e., the descendant rows are visible. The visual indication of the open state is synchronized by a CSS attribute selector. When the treegrid is configured to support focus on rows `aria-expanded` is on the `tr` elements, but when the treegrid is configured to support focus on cells only, `aria-expanded` is on the first `td` element contained in each row. |
|  | `aria-level="number"` | `tr` | Defines the level of the row in the hierarchical treegrid structure. Counting is one-based. Root rows have aria-level=“1”. |
|  | `aria-setsize="number"` | `tr` | Defines the number of rows in the set of rows that are in the same branch and at the same level within the hierarchy. |
|  | `aria-posinset="number"` | `tr` | Defines the position of the row within the set of other rows that are in the same branch and at the same level within the hierarchy. Counting is one-based, not zero-based. |
| `gridcell` |  | `td` | Identifies the element as a `gridcell`. The `gridcell` role is not an implicit semantic for the `td` element when in a `treegrid`. |

**NOTE:** Due to an error in the ARIA 1.1 specification, the `aria-posinset` and `aria-setsize` properties are not supported on row elements. This is being corrected in ARIA 1.2. Consequently, when validating the HTML in this example, errors are generated.

#### JavaScript and CSS Source Code

- CSS: [treegrid-1.css](https://www.w3.org/WAI/ARIA/apg/patterns/treegrid/css/treegrid-1.css)
- JavaScript: [treegrid-1.js](https://www.w3.org/WAI/ARIA/apg/patterns/treegrid/js/treegrid-1.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```
