<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/table/ -->

# Table Pattern

## About This Pattern

Like an HTML `table` element, a WAI-ARIA [table](https://www.w3.org/WAI/ARIA/apg/patterns/table/#table) is a static tabular structure containing one or more rows that each contain one or more cells; it is not an interactive widget. Thus, its cells are not focusable or selectable. The [grid pattern](https://www.w3.org/WAI/ARIA/apg/patterns/grid/grid-pattern.html) is used to make an interactive widget that has a tabular structure.

However, tables are often used to present a combination of information and interactive widgets. Since a table is not a widget, each widget contained in a table is a separate stop in the page tab sequence. If the number of widgets is large, replacing the table with a grid can dramatically reduce the length of the page tab sequence because a grid is a composite widget that can contain other widgets.

### Note

As with other WAI-ARIA roles that have a native host language equivalent, authors are strongly encouraged to use a native HTML `table` element whenever possible. This is especially important with role `table` because it is a new feature of WAI-ARIA 1.1. It is thus advisable to test implementations thoroughly with each browser and assistive technology combination that could be used by the target audience.

## Examples

- [Table Example](https://www.w3.org/WAI/ARIA/apg/patterns/table/examples/table.html): ARIA table made using HTML `div` and `span` elements.
- [Sortable Table Example](https://www.w3.org/WAI/ARIA/apg/patterns/table/examples/sortable-table.html): Basic HTML table that illustrates implementation of `aria-sort` in the headers of sortable columns.

## Keyboard Interaction

Not applicable.

## WAI-ARIA Roles, States, and Properties

- The table container has role [table](https://www.w3.org/WAI/ARIA/apg/patterns/table/#table).
- Each row container has role [row](https://www.w3.org/WAI/ARIA/apg/patterns/table/#row) and is either a DOM descendant of or owned by the `table` element or an element with role [rowgroup](https://www.w3.org/WAI/ARIA/apg/patterns/table/#rowgroup).
- Each cell is either a DOM descendant of or owned by a `row` element and has one of the following roles:
  - [columnheader](https://www.w3.org/WAI/ARIA/apg/patterns/table/#columnheader) if the cell contains a title or header information for the column.
  - [rowheader](https://www.w3.org/WAI/ARIA/apg/patterns/table/#rowheader) if the cell contains title or header information for the row.
  - [cell](https://www.w3.org/WAI/ARIA/apg/patterns/table/#cell) if the cell does not contain column or row header information.
- If there is an element in the user interface that serves as a label for the table, [aria-labelledby](https://www.w3.org/WAI/ARIA/apg/patterns/table/#aria-labelledby) is set on the table element with a value that refers to the labelling element. Otherwise, a label is specified for the table element using [aria-label](https://www.w3.org/WAI/ARIA/apg/patterns/table/#aria-label).
- If the table has a caption or description, [aria-describedby](https://www.w3.org/WAI/ARIA/apg/patterns/table/#aria-describedby) is set on the table element with a value referring to the element containing the description.
- If the table contains sortable columns or rows, [aria-sort](https://www.w3.org/WAI/ARIA/apg/patterns/table/#aria-sort) is set to an appropriate value on the header cell element for the sorted column or row as described in the [Grid and Table Properties Practice](https://www.w3.org/WAI/ARIA/apg/practices/grid-and-table-properties/grid-and-table-properties-practice.html#gridAndTableProperties_sort).
- If there are conditions where some rows or columns are hidden or not present in the DOM, e.g., there are widgets on the page for hiding rows or columns, the following properties are applied as described in the [Grid and Table Properties Practice](https://www.w3.org/WAI/ARIA/apg/practices/grid-and-table-properties/grid-and-table-properties-practice.html).
  - [aria-colcount](https://www.w3.org/WAI/ARIA/apg/patterns/table/#aria-colcount) or [aria-rowcount](https://www.w3.org/WAI/ARIA/apg/patterns/table/#aria-rowcount) is set to the total number of columns or rows, respectively.
  - [aria-colindex](https://www.w3.org/WAI/ARIA/apg/patterns/table/#aria-colindex) or [aria-rowindex](https://www.w3.org/WAI/ARIA/apg/patterns/table/#aria-rowindex) is set to the position of a cell within a row or column, respectively.
- If the table includes cells that span multiple rows or multiple columns, then [aria-rowspan](https://www.w3.org/WAI/ARIA/apg/patterns/table/#aria-rowspan) or [aria-colspan](https://www.w3.org/WAI/ARIA/apg/patterns/table/#aria-colspan) is applied as described in the [Grid and Table Properties Practice](https://www.w3.org/WAI/ARIA/apg/practices/grid-and-table-properties/grid-and-table-properties-practice.html#gridAndTableProperties_spans).

### Note

If rows or cells are included in a table via [aria-owns](https://www.w3.org/WAI/ARIA/apg/patterns/table/#aria-owns), they will be presented to assistive technologies after the DOM descendants of the `table` element unless the DOM descendants are also included in the `aria-owns` attribute.

---

## Pattern Examples

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/table/examples/sortable-table/ -->

### Sortable Table Example

#### About This Example

The example below illustrates an implementation of the [Table Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/table-pattern.html) for a table with sortable rows. The example uses HTML table markup for all elements of the table structure, e.g., cells, rows, column headers, and caption. The `aria-sort` attribute is set on the column header of the currently sorted column, and the header text of sortable columns is wrapped in a `button` element. One column, the Address column is not sortable.

Similar examples include:

- [Data Grid Examples](https://www.w3.org/WAI/ARIA/apg/grid/examples/data-grids.html): Three example implementations of grid that include features relevant to presenting tabular information, such as content editing, sort, and column hiding.
- [Table Example](https://www.w3.org/WAI/ARIA/apg/patterns/table/table.html): ARIA table made using HTML `div` and `span` elements.

#### Example Option

Display sort icon in headers of sortable columns that are not sorted

Adds a diamond shaped icon (e.g. ♢) to the header of each column that can be sorted but is not currently sorted. Some sortable tables add an icon to unsorted columns to help users distinguish sortable columns from columns that cannot be sorted. It is *important* that the shape of the unsorted icon differ in more than just color and size from the icons that indicate sort direction (e.g. '▼' and '▲') so people with visual impairments can easily distinguish them.

#### Example

| First Name | Last Name | Company | Address | Favorite Number |
| --- | --- | --- | --- | --- |
| Fred | Jackson | Canary, Inc. | 123 Broad St. | 56 |
| Sara | James | Cardinal, Inc. | 457 First St. | 7 |
| Ralph | Jefferson | Robin, Inc. | 456 Main St. | 513 |
| Nancy | Jensen | Eagle, Inc. | 2203 Logan Dr. | 3.5 |

#### Accessibility Features

- To help screen reader users understand the purpose of the buttons in the column headers, an off-screen description of the sort functionality of the buttons is appended to the caption text. The description is added to the caption instead of to each button to prevent repetitious verbosity that could interfere with understanding of the column titles.
- To enhance perceivability when operating the sort buttons, visual keyboard focus and hover are styled using CSS `:hover` and `:focus` pseudo-classes:
  - To make it easier to perceive when a button has focus, the focus indicator encompasses both the column label and sort direction icon.
  - The cursor is changed to a pointer when hovering over the button to help people identify it as an interactive element.
  - To make it easier to perceive that clicking either the column label or the sort direction icon will sort the table, hover styles the button and icon in the same way that focus does.
  - To make activating sort easier for people with visual and movement impairments who are using a pointing device, the click target is maximized not only by making both the column label and sort icon clickable but also by using CSS positioning and sizing to make the button fill the entire header cell area.
- To ensure the sorting direction icons have sufficient contrast with the background when high contrast settings invert colors, character entities (e.g. '▼' and '▲') are used to indicate the sorting direction.

#### Keyboard Support

Not applicable: The only interactive elements are HTML button elements, and all their keyboard functionality is provided by browsers.

#### Role, Property, State, and Tabindex Attributes

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
|  | `aria-sort="value"` | `th` | Set on the currently sorted column. When the sorted column is changed, the `aria-sort` attribute is removed and set on the newly sorted column. A value of "`ascending`" indicates the data cells in the column are sorted in ascending order. A value of "`descending`" indicates the data cells in the column are sorted in descending order. |
|  | `aria-hidden="true"` | `span` | Removes the character entities used for sort icons from the accessibility tree to prevent them from being included in the accessible name of the sort buttons. |

#### JavaScript and CSS Source Code

- CSS: [sortable-table.css](https://www.w3.org/WAI/ARIA/apg/patterns/table/css/sortable-table.css)
- JavaScript: [sortable-table.js](https://www.w3.org/WAI/ARIA/apg/patterns/table/js/sortable-table.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/table/examples/table/ -->

### Table Example

#### About This Example

The below example illustrates an implementation of the WAI-ARIA [Table Pattern.](https://www.w3.org/WAI/ARIA/apg/patterns/table-pattern.html) Note that when possible, using a native HTML `table` element is recommended.

Similar examples include:

- [Sortable Table Example](https://www.w3.org/WAI/ARIA/apg/patterns/table/sortable-table.html): Basic HTML table that illustrates implementation of `aria-sort` in the headers of sortable columns.
- [Data Grid Examples](https://www.w3.org/WAI/ARIA/apg/grid/examples/data-grids.html): Three example implementations of grid that include features relevant to presenting tabular information, such as content editing, sort, and column hiding.

#### Example

Students currently enrolled in WAI-ARIA 101 for the coming semester

First NameLast NameCompanyAddress

FredJacksonAcme, Inc.123 Broad St.

SaraJamesAcme, Inc.123 Broad St.

RalphJeffersonXYZ, Inc.456 Main St.

NancyJensenXYZ, Inc.456 Main St.

#### Keyboard Support

Not Applicable

#### Role, Property, State, and Tabindex Attributes

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `table` |  | `div` | Identifies the element containing the table structure. |
|  | `aria-label="Students"` | `div` | Provides an accessible name for the table. |
|  | `aria-describedby="IDREF"` | `div` | Refers to the element that serves as the caption for the table. |
| `rowgroup` |  | `div` | Identifies the elements that serve as containers for the table header and table body rows. Unlike HTML, WAI-ARIA does not include separate roles for the table header and table body row sets. |
| `row` |  | `div` | Identifies each element that contains the cells for a row. |
| `columnheader` |  | `span` | Identifies elements that serve as a cell containing a column label. |
| `cell` |  | `span` | Identifies elements containing content for a single cell. |

#### JavaScript and CSS Source Code

- CSS: [table.css](https://www.w3.org/WAI/ARIA/apg/patterns/table/css/table.css)
- JavaScript: Not applicable.

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```
