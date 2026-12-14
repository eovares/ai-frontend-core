<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/treeview/ -->

# Tree View Pattern

## About This Pattern

A tree view widget presents a hierarchical list. Any item in the hierarchy may have child items, and items that have children may be expanded or collapsed to show or hide the children. For example, in a file system navigator that uses a tree view to display folders and files, an item representing a folder can be expanded to reveal the contents of the folder, which may be files, folders, or both.

When using a keyboard to navigate a tree, a visual keyboard indicator informs the user which item is focused. If the tree allows the user to choose just one item for an action, then it is known as a single-select tree. In some implementations of single-select tree, the focused item also has a selected state; this is known as selection follows focus. However, in multi-select trees, which enable the user to select more than one item for an action, the selected state is always independent of the focus. For example, in a typical file system navigator, the user can move focus to select any number of files for an action, such as copy or move. It is important that the visual design distinguish between items that are selected and the item that has focus. For more details, see [this description of differences between focus and selection](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/keyboard-interface-practice.html#kbd_focus_vs_selection) and [Deciding When to Make Selection Automatically Follow Focus](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/keyboard-interface-practice.html#kbd_selection_follows_focus).

## Examples

- [File Directory Treeview Example Using Computed Properties](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/examples/treeview-1a.html): A file selector tree that demonstrates browser support for automatically computing `aria-level`, `aria-posinset` and `aria-setsize` based on DOM structure.
- [File Directory Treeview Example Using Declared Properties](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/examples/treeview-1b.html): A file selector tree that demonstrates how to explicitly define values for `aria-level`, `aria-posinset` and `aria-setsize`.
- [Navigation Treeview Example](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/examples/treeview-navigation.html): A tree that provides navigation to a set of web pages and demonstrates browser support for automatically computing `aria-level`, `aria-posinset` and `aria-setsize` based on DOM structure.

## Terms

Terms for describing tree views include:

- **Node**
  An item in a tree.
- **Root Node**
  Node at the base of the tree; it may have one or more child nodes but does not have a parent node.
- **Child Node**
  Node that has a parent; any node that is not a root node is a child node.
- **End Node**
  Node that does not have any child nodes; an end node may be either a root node or a child node.
- **Parent Node**
  Node with one or more child nodes. It can be open (expanded) or closed (collapsed).
- **Open Node**
  Parent node that is expanded so its child nodes are visible.
- **Closed Node**
  Parent node that is collapsed so the child nodes are not visible.

## Keyboard Interaction

For a vertically oriented tree:

- When a single-select tree receives focus:
  - If none of the nodes are selected before the tree receives focus, focus is set on the first node.
  - If a node is selected before the tree receives focus, focus is set on the selected node.
- When a multi-select tree receives focus:
  - If none of the nodes are selected before the tree receives focus, focus is set on the first node.
  - If one or more nodes are selected before the tree receives focus, focus is set on the first selected node.
- `Right arrow`:
  - When focus is on a closed node, opens the node; focus does not move.
  - When focus is on a open node, moves focus to the first child node.
  - When focus is on an end node, does nothing.
- `Left arrow`:
  - When focus is on an open node, closes the node.
  - When focus is on a child node that is also either an end node or a closed node, moves focus to its parent node.
  - When focus is on a root node that is also either an end node or a closed node, does nothing.
- `Down Arrow`: Moves focus to the next node that is focusable without opening or closing a node.
- `Up Arrow`: Moves focus to the previous node that is focusable without opening or closing a node.
- `Home`: Moves focus to the first node in the tree without opening or closing a node.
- `End`: Moves focus to the last node in the tree that is focusable without opening a node.
- `Enter`: activates a node, i.e., performs its default action. For parent nodes, one possible default action is to open or close the node. In single-select trees where selection does not follow focus (see note below), the default action is typically to select the focused node.
- Type-ahead is recommended for all trees, especially for trees with more than 7 root nodes:
  - Type a character: focus moves to the next node with a name that starts with the typed character.
  - Type multiple characters in rapid succession: focus moves to the next node with a name that starts with the string of characters typed.
- `*` (Optional): Expands all siblings that are at the same level as the current node.
- **Selection in multi-select trees:** Authors may implement either of two interaction models to support multiple selection: a recommended model that does not require the user to hold a modifier key, such as `Shift` or `Control`, while navigating the list or an alternative model that does require modifier keys to be held while navigating in order to avoid losing selection states.
  - Recommended selection model -- holding a modifier key while moving focus is not necessary:
    - `Space`: Toggles the selection state of the focused node.
    - `Shift` + `Down Arrow` (Optional): Moves focus to and toggles the selection state of the next node.
    - `Shift` + `Up Arrow` (Optional): Moves focus to and toggles the selection state of the previous node.
    - `Shift` + `Space` (Optional): Selects contiguous nodes from the most recently selected node to the current node.
    - `Control` + `Shift` + `Home` (Optional): Selects the node with focus and all nodes up to the first node. Optionally, moves focus to the first node.
    - `Control` + `Shift` + `End` (Optional): Selects the node with focus and all nodes down to the last node. Optionally, moves focus to the last node.
    - `Control` + `A` (Optional): Selects all nodes in the tree. Optionally, if all nodes are selected, it can also unselect all nodes.
  - Alternative selection model -- Moving focus without holding the `Shift` or `Control` modifier unselects all selected nodes except for the focused node:
    - `Shift` + `Down Arrow`: Moves focus to and toggles the selection state of the next node.
    - `Shift` + `Up Arrow`: Moves focus to and toggles the selection state of the previous node.
    - `Control` + `Down Arrow`: Without changing the selection state, moves focus to the next node.
    - `Control` + `Up Arrow`: Without changing the selection state, moves focus to the previous node.
    - `Control` + `Space`: Toggles the selection state of the focused node.
    - `Shift` + `Space` (Optional): Selects contiguous nodes from the most recently selected node to the current node.
    - `Control` + `Shift` + `Home` (Optional): Selects the node with focus and all nodes up to the first node. Optionally, moves focus to the first node.
    - `Control` + `Shift` + `End` (Optional): Selects the node with focus and all nodes down to the last node. Optionally, moves focus to the last node.
    - `Control` + `A` (Optional): Selects all nodes in the tree. Optionally, if all nodes are selected, it can also unselect all nodes.

### Note

1. DOM focus (the active element) is functionally distinct from the selected state. For more details, see [this description of differences between focus and selection](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/keyboard-interface-practice.html#kbd_focus_vs_selection).
2. The `tree` role supports the [aria-activedescendant](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/#aria-activedescendant) property, which provides an alternative to moving DOM focus among `treeitem` elements when implementing keyboard navigation. For details, see [Managing Focus in Composites Using aria-activedescendant](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/keyboard-interface-practice.html#kbd_focus_activedescendant).
3. In a single-select tree, moving focus may optionally unselect the previously selected node and select the newly focused node. This model of selection is known as "selection follows focus". Having selection follow focus can be very helpful in some circumstances and can severely degrade accessibility in others. For additional guidance, see [Deciding When to Make Selection Automatically Follow Focus](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/keyboard-interface-practice.html#kbd_selection_follows_focus).
4. If selecting or unselecting all nodes is an important function, implementing separate controls for these actions, such as buttons for "Select All" and "Unselect All", significantly improves accessibility.
5. If the nodes in a tree are arranged horizontally:
  1. `Down Arrow` performs as `Right Arrow` is described above, and vice versa.
  2. `Up Arrow` performs as `Left Arrow` is described above, and vice versa.

## WAI-ARIA Roles, States, and Properties

- All tree nodes are contained in or owned by an element with role [tree](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/#tree).
- Each element serving as a tree node has role [treeitem](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/#treeitem).
- Each root node is contained in the element with role `tree` or referenced by an [aria-owns](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/#aria-owns) property set on the `tree` element.
- Each parent node contains or owns an element with role [group](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/#group).
- Each child node is contained in or owned by an element with role [group](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/#group) that is contained in or owned by the node that serves as the parent of that child.
- Each element with role `treeitem` that serves as a parent node has [aria-expanded](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/#aria-expanded) set to `false` when the node is in a closed state and set to `true` when the node is in an open state. End nodes do not have the `aria-expanded` attribute because, if they were to have it, they would be incorrectly described to assistive technologies as parent nodes.
- If the tree supports selection of more than one node, the element with role `tree` has [aria-multiselectable](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/#aria-multiselectable) set to `true`. Otherwise, `aria-multiselectable` is either set to `false` or the default value of `false` is implied.
- The selection state of each selectable node is indicated with either [aria-selected](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/#aria-selected) or [aria-checked](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/#aria-checked):
  - If the selection state is indicated with `aria-selected`, then `aria-checked` is not specified for any nodes. Alternatively, if the selection state is indicated with `aria-checked`, then `aria-selected` is not specified for any nodes. See notes below regarding considerations for which property to use and for details of the unusual conditions that might allow for both properties in the same tree.
  - If any nodes are selected, each selected node has either [aria-selected](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/#aria-selected) or [aria-checked](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/#aria-checked) set to `true`. No more than one node is selected at a time if the element with role `tree` does *not* have [aria-multiselectable](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/#aria-multiselectable) set to `true`.
  - All nodes that are selectable but not selected have either [aria-selected](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/#aria-selected) or [aria-checked](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/#aria-checked) set to `false`.
  - If the tree contains nodes that are not selectable, neither [aria-selected](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/#aria-selected) nor [aria-checked](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/#aria-checked) is present on those nodes.
  - Note that except in trees where selection follows focus, the selected state is distinct from focus. For more details, see [this description of differences between focus and selection](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/keyboard-interface-practice.html#kbd_focus_vs_selection) and [Deciding When to Make Selection Automatically Follow Focus](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/keyboard-interface-practice.html#kbd_selection_follows_focus).
- The element with role `tree` has either a visible label referenced by [aria-labelledby](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/#aria-labelledby) or a value specified for [aria-label](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/#aria-label).
- If the complete set of available nodes is not present in the DOM due to dynamic loading as the user moves focus in or scrolls the tree, each node has [aria-level](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/#aria-level), [aria-setsize](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/#aria-setsize), and [aria-posinset](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/#aria-posinset) specified.
- If the `tree` element is horizontally oriented, it has [aria-orientation](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/#aria-orientation) set to `horizontal`. The default value of `aria-orientation` for a tree is `vertical`.

### Note

1. Some factors to consider when choosing whether to indicate selection with `aria-selected` or `aria-checked` are:
  - Some design systems use `aria-selected` for single-select widgets and `aria-checked` for multi-select widgets. In the absence of factors that would make an alternative convention more appropriate, this is a recommended convention.
  - The language of instructions and the appearance of the interface might suggest one attribute is more appropriate than the other. For instance, do instructions say to select items? Or, is the visual indicator of selection a check mark?
  - It is important to adopt a consistent convention for selection models across a site or app.
2. Conditions that would permit a tree to include both `aria-selected` and `aria-checked` are extremely rare. It is strongly recommended to avoid designing a tree widget that would have the need for more than one type of state. If both states were to be used within a tree, all the following conditions need to be satisfied:
  - The meaning and purpose of `aria-selected` is different from the meaning and purpose of `aria-checked` in the user interface.
  - The user interface makes the meaning and purpose of each state apparent.
  - The user interface provides a separate method for controlling each state.
3. If [aria-owns](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/#aria-owns) is set on the tree container to include elements that are not DOM children of the container, those elements will appear in the reading order in the sequence they are referenced and after any items that are DOM children. Scripts that manage focus need to ensure the visual focus order matches this assistive technology reading order.

---

## Pattern Examples

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/treeview/examples/treeview-1a/ -->

### File Directory Treeview Example Using Computed Properties

#### About This Example

The following example implementation of the [Tree View Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/treeview-pattern.html) simulates a widget for selecting a file or folder from within a hierarchical file system for viewing in a file viewer. In the My Documents tree, each parent node represents a folder and each end node represents a file. Activating a node selects the node and puts the name of the folder or file in the read-only edit field that represents the file viewer.

This example relies on the browser to compute values for `aria-setsize`, `aria-posinset`, and `aria-level`. The ARIA specification for these properties states that browsers can, but are not required to, compute their values. So, some browser and assistive technology combinations may not compute or report correct position and level information if it is not explicitly declared. If testing reveals gaps in support for these properties, override automatic computation by explicitly declaring their values as demonstrated in the example of a [File Directory Treeview using *declared* properties.](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/treeview-1b.html)

Similar examples include:

- [File Directory Treeview using *declared* properties](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/treeview-1b.html)
- [Navigation Treeview Example](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/treeview-navigation.html)

#### Example

##### My Documents

- Projects
  - project-1.docx
  - project-2.docx
  - Project 3
    - project-3A.docx
    - project-3B.docx
    - project-3C.docx
  - project-4.docx
  - Project 5
    - project-5A.docx
    - project-5B.docx
    - project-5C.docx
    - project-5D.docx
    - project-5E.docx
    - project-5F.docx
- Reports
  - report-1
    - report-1A.docx
    - report-1B.docx
    - report-1C.docx
  - report-2
    - report-2A.docx
    - report-2B.docx
    - report-2C.docx
    - report-2D.docx
  - report-3
    - report-3A.docx
    - report-3B.docx
    - report-3C.docx
    - report-3D.docx
- Letters
  - letter-1
    - letter-1A.docx
    - letter-1B.docx
    - letter-1C.docx
  - letter-2
    - letter-2A.docx
    - letter-2B.docx
    - letter-2C.docx
    - letter-2D.docx
  - letter-3
    - letter-3A.docx
    - letter-3B.docx
    - letter-3C.docx
    - letter-3D.docx

File or Folder Selected:

#### Accessibility Features

To make the focus indicator easier to see, nodes in the tree have custom focus and hover styling created using CSS focus and hover pseudo-classes.

#### Terms Used to Describe Trees

A tree item that can be expanded to reveal child items is called a parent node. It is a closed node when the children are hidden and an open node when it is expanded. An end node does not have any children. For a complete list of terms and definitions, see the [Treeview Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/treeview-pattern.html#terms).

#### Keyboard Support

Note that in this example, selection and focus are distinct; moving focus does not change which node is selected. Because selection does not follow focus, keyboard and screen reader users can navigate and explore the tree without changing the content of the file viewer. To learn more about this aspect of the design, see [Deciding When to Make Selection Automatically Follow Focus](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_selection_follows_focus).

| Key | Function |
| --- | --- |
| `Enter` | Performs the default action, which is to select the node, causing the name of the node to appear in the File or Folder Selected textbox. |
| `Space` | Performs the default action, which is to select the node, causing the name of the node to appear in the File or Folder Selected textbox. |
| `Down arrow` | Moves focus to the next node that is focusable without opening or closing a node. If focus is on the last node, does nothing. |
| `Up arrow` | Moves focus to the previous node that is focusable without opening or closing a node. If focus is on the first node, does nothing. |
| `Right Arrow` | When focus is on a closed node, opens the node; focus does not move. When focus is on a open node, moves focus to the first child node. When focus is on an end node, does nothing. |
| `Left Arrow` | When focus is on an open node, closes the node. When focus is on a child node that is also either an end node or a closed node, moves focus to its parent node. When focus is on a root node that is also either an end node or a closed node, does nothing. |
| `Home` | Moves focus to first node without opening or closing a node. |
| `End` | Moves focus to the last node that can be focused without expanding any nodes that are closed. |
| `a-z, A-Z` | Focus moves to the next node with a name that starts with the typed character. Search wraps to first node if a matching name is not found among the nodes that follow the focused node. Search ignores nodes that are descendants of closed nodes. |
| `*` (asterisk) | Expands all closed sibling nodes that are at the same level as the focused node. Focus does not move. |

#### Role, Property, State, and Tabindex Attributes

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `tree` |  | `ul` | Identifies the `ul` element as a `tree` widget. The tree element is not focusable because it implements the practice described in [Managing Focus Within Components Using a Roving tabindex](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_roving_tabindex). |
|  | `aria-labelledby="ID_REFERENCE"` | `ul` | Refers to the heading element that contains the label that identifies the purpose of the `tree`. |
| `treeitem` |  | `li` | Identifies the element as a `treeitem`. |
|  | `tabindex="-1"` | `li` | Makes the `treeitem` element focusable without including it in the tab sequence of the page. All `treeitem` elements are focusable, but only one is included in the tab sequence. |
|  | `tabindex="0"` | `li` | Includes the `treeitem` element in the tab sequence. Only one `treeitem` in the `tree` has `tabindex="0"`. In this implementation, the first `treeitem` in the `tree` is included in the tab sequence when the page loads. When the user moves focus in the `tree`, the element included in the tab sequence changes to the element with focus as described in [Managing Focus Within Components Using a Roving tabindex](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_roving_tabindex). |
|  | `aria-expanded="false"` | `li` | Applied only to `treeitem` elements that are parent nodes, i.e., they contain a `ul` with the `group` role. Indicates the parent node is closed, i.e., the descendant elements are **not** visible. The visual indication of the collapsed state is synchronized by a CSS attribute selector. |
|  | `aria-expanded="true"` | `li` | Applied only to `treeitem` elements that are parent nodes, i.e., they contain a `ul` with the `group` role. Indicates the parent node is open, i.e., the descendant elements **are** visible. The visual indication of the expanded state is synchronized by a CSS attribute selector. |
|  | `aria-selected="false"` | `li` | Applied to `treeitem` elements. Indicates the file or folder for the item is not currently selected. |
|  | `aria-selected="true"` | `li` | Applied to `treeitem` elements. Indicates the file or folder for the item is currently selected. |
| `group` |  | `ul` | Identifies the `ul` element as a container of `treeitem` elements that form a branch of the tree. The group is contained in the element that serves as the parent `treeitem`. Browsers use the grouping to compute `aria-level`, `aria-setsize` and `aria-posinset` values for the nodes contained in the branch. The grouping also prevents browsers from including the content of the nodes in the group in the accessible name for the parent node. |

#### JavaScript and CSS Source Code

- CSS: [tree.css](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/css/tree.css)
- JavaScript: [tree.js](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/js/tree.js)
- JavaScript: [treeitem.js](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/js/treeitem.js)
- JavaScript: [treeitemClick.js](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/js/treeitemClick.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/treeview/examples/treeview-1b/ -->

### File Directory Treeview Example Using Declared Properties

#### About This Example

The following example implementation of the [Tree View Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/treeview-pattern.html) simulates a widget for selecting a file or folder from within a hierarchical file system for viewing in a file viewer. In the My Documents tree, each parent node represents a folder and each end node represents a file. Activating a node selects the node and puts the name of the folder or file in the read-only edit field that represents the file viewer.

The code in this example explicitly declares values for `aria-setsize`, `aria-posinset` and `aria-level`, which overrides browser computation of values for these properties. The ARIA specification for these properties states that browsers can, but are not required to, compute these values.

Similar examples include:

- [File Directory Treeview using *computed* properties](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/treeview-1a.html)
- [Navigation Treeview Example](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/treeview-navigation.html)

#### Example

##### My Documents

- Projects
  - project-1.docx
  - project-2.docx
  - project-3
    - project-3A.docx
    - project-3B.docx
    - project-3C.docx
  - project-4.docx
  - project-5
    - project-5A.docx
    - project-5B.docx
    - project-5C.docx
    - project-5D.docx
    - project-5E.docx
    - project-5F.docx
- Reports
  - report-1
    - report-1A.docx
    - report-1B.docx
    - report-1C.docx
  - report-2
    - report-2A.docx
    - report-2B.docx
    - report-2C.docx
    - report-2D.docx
  - report-3
    - report-3A.docx
    - report-3B.docx
    - report-3C.docx
    - report-3D.docx
- Letters
  - letter-1
    - letter-1A.docx
    - letter-1B.docx
    - letter-1C.docx
  - letter-2
    - letter-2A.docx
    - letter-2B.docx
    - letter-2C.docx
    - letter-2D.docx
  - letter-3
    - letter-3A.docx
    - letter-3B.docx
    - letter-3C.docx
    - letter-3D.docx

File or Folder Selected:

#### Accessibility Features

To make the focus indicator easier to see, nodes in the tree have custom focus and hover styling created using CSS focus and hover pseudo-classes.

#### Terms Used to Describe Trees

A tree item that can be expanded to reveal child items is called a parent node. It is a closed node when the children are hidden and an open node when it is expanded. An end node does not have any children. For a complete list of terms and definitions, see the [Tree View Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/treeview-pattern.html#terms).

#### Keyboard Support

Note that in this example, selection and focus are distinct; moving focus does not change which node is selected. Because selection does not follow focus, keyboard and screen reader users can navigate and explore the tree without changing the content of the file viewer. To learn more about this aspect of the design, read the guidance section about [Deciding When to Make Selection Automatically Follow Focus](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_selection_follows_focus).

| Key | Function |
| --- | --- |
| `Enter` | Performs the default action, which is to select the node, causing the name of the node to appear in the File or Folder Selected textbox. |
| `Space` | Performs the default action, which is to select the node, causing the name of the node to appear in the File or Folder Selected textbox. |
| `Down arrow` | Moves focus to the next node that is focusable without opening or closing a node. If focus is on the last node, does nothing. |
| `Up arrow` | Moves focus to the previous node that is focusable without opening or closing a node. If focus is on the first node, does nothing. |
| `Right Arrow` | When focus is on a closed node, opens the node; focus does not move. When focus is on a open node, moves focus to the first child node. When focus is on an end node, does nothing. |
| `Left Arrow` | When focus is on an open node, closes the node. When focus is on a child node that is also either an end node or a closed node, moves focus to its parent node. When focus is on a root node that is also either an end node or a closed node, does nothing. |
| `Home` | Moves focus to first node without opening or closing a node. |
| `End` | Moves focus to the last node that can be focused without expanding any nodes that are closed. |
| `a-z, A-Z` | Focus moves to the next node with a name that starts with the typed character. Search wraps to first node if a matching name is not found among the nodes that follow the focused node. Search ignores nodes that are descendants of closed nodes. |
| `*` (asterisk) | Expands all closed sibling nodes that are at the same level as the focused node. Focus does not move. |

#### Role, Property, State, and Tabindex Attributes

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `tree` |  | `ul` | Identifies the `ul` element as a `tree` widget. The tree element is not focusable because it implements the practice described in [Managing Focus Within Components Using a Roving tabindex](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_roving_tabindex). |
|  | `aria-labelledby="ID_REFERENCE"` | `ul` | Refers to the heading element that contains the label that identifies the purpose of the `tree`. |
| `treeitem` |  | `li` | Identifies the element as a `treeitem`. |
|  | `tabindex="-1"` | `li` | Makes the `treeitem` element focusable without including it in the tab sequence of the page. All `treeitem` elements are focusable, but only one is included in the tab sequence. |
|  | `tabindex="0"` | `li` | Includes the `treeitem` element in the tab sequence. Only one `treeitem` in the `tree` has `tabindex="0"`. In this implementation, the first `treeitem` in the `tree` is included in the tab sequence when the page loads. When the user moves focus in the `tree`, the element included in the tab sequence changes to the element with focus as described in [Managing Focus Within Components Using a Roving tabindex](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_roving_tabindex). |
|  | `aria-expanded="false"` | `li` | Applied only to `treeitem` elements that are parent nodes, i.e., they contain a `ul` with the `group` role. Indicates the parent node is closed, i.e., the descendant elements are **not** visible. The visual indication of the collapsed state is synchronized by a CSS attribute selector. |
|  | `aria-expanded="true"` | `li` | Applied only to `treeitem` elements that are parent nodes, i.e., they contain a `ul` with the `group` role. Indicates the parent node is open, i.e., the descendant elements **are** visible. The visual indication of the expanded state is synchronized by a CSS attribute selector. |
|  | `aria-selected="false"` | `li` | Applied to `treeitem` elements. Indicates the file or folder for the item is not currently selected. |
|  | `aria-selected="true"` | `li` | Applied to `treeitem` elements. Indicates the file or folder for the item is currently selected. |
|  | `aria-setsize="number"` | `li` | Defines the number of `treeitem` elements in the set of `treeitem` elements that are in the same branch and at the same level within the hierarchy. |
|  | `aria-posinset="number"` | `li` | Defines the position of the element within the set of other `treeitem` elements that are in the same branch and at the same level within the hierarchy. Counting is one-based, not zero-based. |
|  | `aria-level="number"` | `li` | Defines the level of the `treeitem` in the hierarchical tree structure. Counting is one-based. Root `treeitem` elements have `aria-level="1"`. |
| `group` |  | `ul` | Identifies the `ul` element as a container of `treeitem` elements that form a branch of the tree. The group is contained in the element that serves as the parent `treeitem`. Browsers use the grouping to compute `aria-level`, `aria-setsize` and `aria-posinset` values for the nodes contained in the branch if those properties are not specified explicitly in the code. The grouping also prevents browsers from including the content of the nodes in the group in the accessible name for the parent node. |

#### JavaScript and CSS Source Code

- CSS: [tree.css](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/css/tree.css)
- JavaScript: [tree.js](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/js/tree.js)
- JavaScript: [treeitem.js](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/js/treeitem.js)
- JavaScript: [treeitemClick.js](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/js/treeitemClick.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/treeview/examples/treeview-navigation/ -->

### Navigation Treeview Example

#### About This Example

##### Caution!

Before considering use of the [Tree View Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/treeview-pattern.html) for site navigation, it is important to understand:

- Correct implementation of the `tree` role requires implementation of complex functionality that is not needed for typical site navigation that is styled to look like a tree with expandable sections.
- A pattern more suited for typical site navigation with expandable groups of links is the [disclosure pattern.](https://www.w3.org/WAI/ARIA/apg/disclosure/disclosure-pattern.html)

The below example demonstrates how the [Tree View Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/treeview-pattern.html) can be used to build a navigation tree for a set of hierarchically organized web pages. It illustrates navigation of a mythical university web site that is comparable to the navigation illustrated in the [Example Disclosure Navigation Menu](https://www.w3.org/WAI/ARIA/apg/disclosure/examples/disclosure-navigation.html). As noted above, the disclosure pattern is better suited for most web sites because few sites need the additional keyboard functionality required to support the ARIA `tree` role.

This example relies on the browser to compute values for `aria-setsize`, `aria-posinset`, and `aria-level`. The ARIA specification for these properties states that browsers can, but are not required to, compute their values. So, some browser and assistive technology combinations may not compute or report correct position and level information if it is not explicitly declared. If testing reveals gaps in support for these properties, override automatic computation by explicitly declaring their values as demonstrated in the example of a [File Directory Treeview Example Using Declared Properties.](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/treeview-1b.html)

Similar examples include:

- [File Directory Treeview using *computed* properties](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/treeview-1a.html)
- [File Directory Treeview using *declared* properties](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/treeview-1b.html)

#### Example

Mythical University

Using a Tree widget pattern for navigation links

[Home](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/examples/treeview-navigation/#home) [About](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/examples/treeview-navigation/#about) [Overview](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/examples/treeview-navigation/#overview) [Administration](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/examples/treeview-navigation/#adminstration) [Facts](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/examples/treeview-navigation/#facts) [History](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/examples/treeview-navigation/#history) [Current Statistics](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/examples/treeview-navigation/#current-statistics) [Awards](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/examples/treeview-navigation/#awards) [Campus Tours](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/examples/treeview-navigation/#campus-tours) [For Prospective Students](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/examples/treeview-navigation/#for-prospective-students) [For Alumni](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/examples/treeview-navigation/#for-alumni) [For Visitors](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/examples/treeview-navigation/#for-visitors) [Admissions](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/examples/treeview-navigation/#admissions) [Apply](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/examples/treeview-navigation/#apply) [Tuition](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/examples/treeview-navigation/#tuition) [Undergraduate](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/examples/treeview-navigation/#undergraduate) [Graduate](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/examples/treeview-navigation/#graduate) [Professional Schools](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/examples/treeview-navigation/#professional-schools) [Sign Up](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/examples/treeview-navigation/#signup) [Visit](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/examples/treeview-navigation/#visit) [Photo Tour](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/examples/treeview-navigation/#photo-tour) [Connect](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/examples/treeview-navigation/#connect) [Academics](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/examples/treeview-navigation/#academics) [Colleges & Schools](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/examples/treeview-navigation/#colleges-and-schools) [Programs of Study](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/examples/treeview-navigation/#programs-of-study) [Honors Programs](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/examples/treeview-navigation/#honors-programs) [Online Courses](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/examples/treeview-navigation/#online-courses) [Course Explorer](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/examples/treeview-navigation/#course-explorer) [Register for Classes](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/examples/treeview-navigation/#register-for-classes) [Academic Calendar](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/examples/treeview-navigation/#academic-calendar) [Transcripts](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/examples/treeview-navigation/#tanscripts)

### Mythical University

Mythical University footer information

#### Accessibility Features

##### Focus Movement After Content Load

An important aspect of designing a navigation tree experience is the behavior of keyboard focus when an item in the tree is activated. If activating a tree item changes content on the page without triggering a browser page load, i.e., works like typical single-page apps, the focus position after the content load significantly affects efficiency for keyboard and assistive technology users. Accessible navigation trees typically implement one of the following two behaviors:

1. Activating a tree item moves focus to the beginning of the new content, ideally a level one heading with content that matches the name of the tree item that was activated. Focusing on the heading informs screen reader users that navigation is complete and confirms the destination. This behavior is appropriate when common or important use case scenarios assume users want to start interacting with the loaded content after activating the tree item. Note: Keyboard users will need to navigate back to the navigation tree to view other pages. To optimize keyboard efficiency, design a layout that logically locates the tree immediately before the content display area in the `Tab` sequence.
2. Activating an item in the tree keeps focus on the activated item in the tree. In this case, the movement of `aria-current` to the currently focused tree item informs screen reader users that navigation is complete and confirms the destination. This behavior is appropriate when common or important use case scenarios assume users are likely to need to peruse content from multiple nodes in the tree before deciding to interact with the loaded content. Note: screen reader users will need to navigate to the content to read it. In some cases, it might be possible to help screen reader users more quickly perceive the nature of the loaded content without navigating to it by referencing a portion of the content with an `aria-describedby` attribute on the tree item.

The example on this page illustrates the first technique of focusing the level one heading in the newly loaded content.

##### Assistive Technology Support Features

- Since the tree presents a site navigation system, it is wrapped in a navigation region implemented with a `nav` element that has an `aria-label` that matches the label on the tree.
- To ensure assistive technology users can identify and easily locate the tree item associated with the currently displayed page:
  - The `aria-current="page"` attribute is applied to the item in the tree associated with the currently displayed page.
  - The tree item with `aria-current` is also the only item with `tabindex="0"`. That is, when tabbing into the tree, focus always lands on the item representing the current page.
  - When focus leaves the tree, if the item representing the current page is in a branch that has been collapsed, that branch is expanded to ensure the current page item is both visible and exposed as active to assistive technologies.

##### Visual design and high contrast features

- To help communicate that the arrow keys are available for navigation within the tree, a border is added to the tree container when focus is within the tree.
- To support operating system high contrast settings:
  - Because transparent borders are visible on some systems with operating system high contrast settings enabled, transparency cannot be used to create a visual difference between the element that is focused and other elements. Instead of using transparency, the focused element has a thicker border and less padding. When an element receives focus, its border changes from 1 to 3 pixels and padding is reduced by 2 pixels. When an element loses focus, its border changes from 3 pixels to 1 and padding is increased by 2 pixels.
  - To ensure the arrow icons used to indicate the expanded or collapsed state have sufficient contrast with the background when high contrast settings invert colors, the CSS `currentcolor` value for the `fill` and `stroke` properties of the SVG `polygon` element is used to synchronize the color with text content. If specific colors are used to specify the `fill` and `stroke` properties, these colors will remain the same in high contrast mode, which could lead to insufficient contrast between the icon and the background or even make the icon invisible if its color matches the high contrast mode background.

#### Terms Used to Describe Trees

A tree item that can be expanded to reveal child items is called a parent node. It is a closed node when the children are hidden and an open node when it is expanded. An end node does not have any children. For a complete list of terms and definitions, see the [Tree View Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/treeview-pattern.html#terms).

#### Keyboard Support

| Key | Function |
| --- | --- |
| `Enter` or `Space` | Performs the default action (e.g. onclick event) for the focused node which is to activate the link, opening its target page. Moves focus to the `h1` element in the newly loaded content. Note: Moving focus is optional behavior. Please read the above accessibility feature sections for details. |
| `Down arrow` | Moves focus to the next node that is focusable without opening or closing a node. If focus is on the last node, does nothing. |
| `Up arrow` | Moves focus to the previous node that is focusable without opening or closing a node. If focus is on the first node, does nothing. |
| `Right Arrow` | When focus is on a closed node, opens the node; focus does not move. When focus is on a open node, moves focus to the first child node. When focus is on an end node, does nothing. |
| `Left Arrow` | When focus is on an open node, closes the node. When focus is on a child node that is also either an end node or a closed node, moves focus to its parent node. When focus is on a root node that is also either an end node or a closed node, does nothing. |
| `Home` | Moves focus to first node without opening or closing a node. |
| `End` | Moves focus to the last node that can be focused without expanding any nodes that are closed. |
| `a-z, A-Z` | Focus moves to the next node with a name that starts with the typed character. Search wraps to first node if a matching name is not found among the nodes that follow the focused node. Search ignores nodes that are descendants of closed nodes. |
| `*` (asterisk) | Expands all closed sibling nodes that are at the same level as the focused node. Focus does not move. |

#### Role, Property, State, and Tabindex Attributes

##### Landmarks

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `banner` |  | `header` | Identifies the common content found at the top of most pages in a website. In a real web page the `header` element would typically not need `role="banner"` attribute to define the landmark, but in this example the `header` element is not in the proper scope of the `body` element to identify is as a banner landmark, so it must be explicitly identified using the role attribute. |
| `navigation` |  | `nav` | Identifies the region containing the navigation tree. |
|  | `aria-label="navigation label"` | `nav` | The `aria-label` attribute provides an accessible name for the `navigation` landmark. |
| `region` |  | `section` | Identifies the main content region of the page in this example. In a real web page, this region would typically be identified with `main` landmark, but since the page containing this example already has a main landmark, this section is identified using the `region` landmark. |
|  | `aria-labelledby="IDREFs"` | `section` | The `aria-labelledby` attribute provides an accessible name for the `region` landmark by concatenating the website and page titles. |
| `contentinfo` | `role="contentinfo"` | `footer` | Identifies the common content found at the bottom of most pages in a website. In a real web page the `footer` element would typically not need `role="contentinfo"` attribute to define the landmark, but in this example the `footer` element is not in the proper scope of the `body` element to identify is as a contentinfo landmark, so it must be explicitly identified using the role attribute. |

##### Tree

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `tree` |  | `ul` | Identifies the `ul` element as a `tree` widget. The tree element is not focusable because it implements the practice described in [Managing Focus Within Components Using a Roving tabindex](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_roving_tabindex). |
|  | `aria-label="Mythical University"` | `ul` | Provides an accessible name for the `tree`. |
| `treeitem` |  | `a` | Identifies the element as a `treeitem`. |
|  | `tabindex="-1"` | `a` | Makes the element with the `treeitem` role focusable without including it in the tab sequence of the page. All `treeitem` elements are focusable, but only one is included in the tab sequence. |
|  | `tabindex="0"` | `a` | Includes the element with the `treeitem` role in the tab sequence. Only one `treeitem` in the `tree` has `tabindex="0"`. In this implementation `tabindex="0"` is always on the treeitem with `aria-current="page"`. |
|  | `aria-current="page"` | `a` | Applied to the `treeitem` that is the link to the currently displayed page. The visual indication of the `treeitem` with `aria-current` is a vertical bar to the left of the treeitem label. |
|  | `aria-expanded="false"` | `a` | Applied to `treeitem` elements that are parent nodes, i.e., they have `aria-owns` referencing a `ul` with role `group`. Indicates the parent node is closed, i.e., the descendant elements are **not** visible. The visual indication of the collapsed state is synchronized by a CSS attribute selector. |
|  | `aria-expanded="true"` | `a` | Applied to `treeitem` elements that are parent nodes, i.e., they have `aria-owns` referencing a `ul` with role `group`. Indicates the parent node is open, i.e., the descendant elements **are** visible. The visual indication of the expanded state is synchronized by a CSS attribute selector. |
|  | `aria-owns="IDREF"` | `a` | Refers to the element with role `group` that contains the set of child `treeitem` elements that belong to this parent `treeitem`. |
| `group` |  | `ul` | Identifies the `ul` element as a container of `treeitem` elements that form a branch of the tree. The group is owned by the element that serves as the parent `treeitem`. Browsers use the grouping to compute `aria-level`, `aria-setsize` and `aria-posinset` values for the nodes contained in the branch. |
| `none` |  | `li` | Hides the implicit `listitem` role of the `li` element from assistive technologies. A `listitem` is required to be contained by a `list`, but the containing element is no longer a `list`; it is a `tree` or a `group`. Removing the `listitem` semantic from the browser's accessibility tree eliminates the potential for confusing rendering by assistive technologies. |

#### JavaScript and CSS Source Code

- CSS: [treeview-navigation.css](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/css/treeview-navigation.css)
- JavaScript: [treeview-navigation.js](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/js/treeview-navigation.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```
