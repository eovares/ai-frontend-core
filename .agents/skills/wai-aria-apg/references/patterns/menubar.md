<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/menubar/ -->

# Menu and Menubar Pattern

## About This Pattern

A [menu](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/#menu) is a widget that offers a list of choices to the user, such as a set of actions or functions. Menu widgets behave like native operating system menus, such as the menus that pull down from the menubars commonly found at the top of many desktop application windows. A menu is usually opened, or made visible, by activating a [menu button](https://www.w3.org/WAI/ARIA/apg/patterns/menu-button/menu-button-pattern.html), choosing an item in a menu that opens a sub menu, or by invoking a command, such as `Shift` + `F10` in Windows, that opens a context specific menu. When a user activates a choice in a menu, the menu usually closes unless the choice opened a submenu.

A menu that is visually persistent is a [menubar](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/#menubar). A menubar is typically horizontal and is often used to create a menu bar similar to those found near the top of the window in many desktop applications, offering the user quick access to a consistent set of commands.

A common convention for indicating that a menu item launches a dialog box is to append "…" (ellipsis) to the menu item label, e.g., "Save as …".

## Examples

- [Editor Menubar Example](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/examples/menubar-editor.html): Demonstrates menu radios and menu checkboxes in submenus of a menubar that provides text formatting commands for a text field.
- [Navigation Menubar Example](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/examples/menubar-navigation.html): Demonstrates a menubar that provides site navigation.

## Keyboard Interaction

The following description of keyboard behaviors assumes:

1. A horizontal `menubar` containing several `menuitem`, `menuitemradio`, or `menuitemcheckbox` elements.
2. Some `menuitem` elements in the `menubar` have child submenus that contain vertically arranged items.
3. Some of the `menuitem` elements in the submenus have child submenus with items that are also vertically arranged.

When reading the following descriptions, also keep in mind that:

1. Focusable elements, which may have role `menuitem`, `menuitemradio`, or `menuitemcheckbox`, are referred to as items.
2. If a behavior applies to only certain types of items, e.g., `menuitem` elements, the specific role name is used.
3. Submenus, also known as popup menus, are elements with role `menu`.
4. Except where noted, menus opened from a menubutton behave the same as menus opened from a menubar.

When a `menu` opens, or when a `menubar` receives focus, keyboard focus is placed on the first item. Because `menubar` and `menu` elements are composite widgets as described in the practice for [Keyboard Navigation Inside Components](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/keyboard-interface-practice.html#kbd_general_within), `Tab` and `Shift` + `Tab` do not move focus among the items in the menu. Instead, the keyboard commands described in this section enable users to move focus among the elements in a `menubar` or `menu`.

- `Tab` and `Shift` + `Tab`:
  - Move focus into a `menubar`:
    - If focus is moving into the `menubar` for the first time, focus is set on the first `menuitem`.
    - If the `menubar` has previously contained focus, focus is optionally set on the `menuitem` that last had focus. Otherwise, it is set on the first `menuitem` that is not disabled.
  - When focus is on a `menuitem` in a `menu` or `menubar`, move focus out of the `menu` or `menubar`, and close all menus and submenus.
  - Note that `Tab` and `Shift` + `Tab` do not move focus into a `menu`. Unlike a `menubar`, a `menu` is not visually persistent, and authors are responsible for ensuring focus moves to an item inside of a `menu` when the `menu` opens.
- `Enter`:
  - When focus is on a `menuitem` that has a submenu, opens the submenu and places focus on its first item.
  - Otherwise, activates the item and closes the menu.
- `Space`:
  - (Optional): When focus is on a `menuitemcheckbox`, changes the state without closing the menu.
  - (Optional): When focus is on a `menuitemradio` that is not checked, without closing the menu, checks the focused `menuitemradio` and unchecks any other checked `menuitemradio` element in the same group.
  - (Optional): When focus is on a `menuitem` that has a submenu, opens the submenu and places focus on its first item.
  - (Optional): When focus is on a `menuitem` that does not have a submenu, activates the `menuitem` and closes the menu.
- `Down Arrow`:
  - When focus is on a `menuitem` in a `menubar`, and that `menuitem` has a submenu, opens the submenu and places focus on the first item in the submenu.
  - When focus is in a `menu`, moves focus to the next item, optionally wrapping from the last to the first.
- `Up Arrow`:
  - When focus is in a `menu`, moves focus to the previous item, optionally wrapping from the first to the last.
  - (Optional): When focus is on a `menuitem` in a `menubar`, and that `menuitem` has a submenu, opens the submenu and places focus on the last item in the submenu.
- `Right Arrow`:
  - When focus is in a `menubar`, moves focus to the next item, optionally wrapping from the last to the first.
  - When focus is in a `menu` and on a `menuitem` that has a submenu, opens the submenu and places focus on its first item.
  - When focus is in a `menu` and on an item that does not have a submenu, performs the following 3 actions: Note that if the `menubar` were not present, e.g., the menus were opened from a menubutton, `Right Arrow` would not do anything when focus is on an item that does not have a submenu.
    1. Closes the submenu and any parent menus.
    2. Moves focus to the next item in the `menubar`.
    3. If focus is now on a `menuitem` with a submenu, either: (Recommended) opens the submenu of that `menuitem` without moving focus into the submenu, or opens the submenu of that `menuitem` and places focus on the first item in the submenu.
- `Left Arrow`:
  - When focus is in a `menubar`, moves focus to the previous item, optionally wrapping from the first to the last.
  - When focus is in a submenu of an item in a `menu`, closes the submenu and returns focus to the parent `menuitem`.
  - When focus is in a submenu of an item in a `menubar`, performs the following 3 actions:
    1. Closes the submenu.
    2. Moves focus to the previous item in the `menubar`.
    3. If focus is now on a `menuitem` with a submenu, either: (Recommended) opens the submenu of that `menuitem` without moving focus into the submenu, or opens the submenu of that `menuitem` and places focus on the first item in the submenu.
- `Home`: If arrow key wrapping is not supported, moves focus to the first item in the current `menu` or `menubar`.
- `End`: If arrow key wrapping is not supported, moves focus to the last item in the current `menu` or `menubar`.
- Any key that corresponds to a printable character (Optional): Move focus to the next item in the current menu whose label begins with that printable character.
- `Escape`: Close the menu that contains focus and return focus to the element or context, e.g., menu button or parent `menuitem`, from which the menu was opened.

### Note

1. Disabled menu items are focusable but cannot be activated.
2. A [separator](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/#separator) in a menu is not focusable or interactive.
3. If a menu is opened or a menubar receives focus as a result of a context action, `Escape` or `Enter` may return focus to the invoking context. For example, a rich text editor may have a menubar that receives focus when a shortcut key, e.g., `alt` + `F10`, is pressed while editing. In this case, pressing `Escape` or activating a command from the menu may return focus to the editor.
4. Although it is recommended that authors avoid doing so, some implementations of navigation menubars may have `menuitem` elements that both perform a function and open a submenu. In such implementations, `Enter` and `Space` perform a navigation function, e.g., load new content, while `Down Arrow`, in a horizontal menubar, opens the submenu associated with that same `menuitem`.
5. When items in a `menubar` are arranged vertically and items in `menu` containers are arranged horizontally:
  1. `Down Arrow` performs as `Right Arrow` is described above, and vice versa.
  2. `Up Arrow` performs as `Left Arrow` is described above, and vice versa.

## WAI-ARIA Roles, States, and Properties

- A menu is a container of items that represent choices. The element serving as the menu has a role of either [menu](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/#menu) or [menubar](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/#menubar).
- The items contained in a menu are child elements of the containing menu or menubar and have any of the following roles:
  - [menuitem](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/#menuitem)
  - [menuitemcheckbox](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/#menuitemcheckbox)
  - [menuitemradio](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/#menuitemradio)
- If activating a [menuitem](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/#menuitem) opens a submenu, the menuitem is known as a parent menuitem. A submenu's `menu` element is:
  - Contained inside the same `menu` element as its parent `menuitem`.
  - Is the sibling element immediately following its parent `menuitem`.
- A parent menuitem has [aria-haspopup](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/#aria-haspopup) set to either `menu` or `true`.
- A parent menuitem has [aria-expanded](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/#aria-expanded) set to `false` when its child menu is not visible and set to `true` when the child menu is visible.
- One of the following approaches is used to enable scripts to move focus among items in a menu as described in the practice for [Keyboard Navigation Inside Components](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/keyboard-interface-practice.html#kbd_general_within):
  - The menu container has `tabindex` set to `-1` or `0` and [aria-activedescendant](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/#aria-activedescendant) set to the ID of the focused item.
  - Each item in the menu has `tabindex` set to `-1`, except in a menubar, where the first item has `tabindex` set to `0`.
- When a [menuitemcheckbox](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/#menuitemcheckbox) or [menuitemradio](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/#menuitemradio) is checked, [aria-checked](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/#aria-checked) is set to `true`.
- When a menu item is disabled, [aria-disabled](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/#aria-disabled) is set to `true`.
- Items in a menu may be divided into groups by placing an element with a role of [separator](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/#separator) between groups. For example, this technique should be used when a menu contains a set of [menuitemradio](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/#menuitemradio) items.
- All [separators](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/#separator) should have [aria-orientation](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/#aria-orientation) consistent with the separator's orientation.
- If a menubar has a visible label, the element with role `menubar` has [aria-labelledby](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/#aria-labelledby) set to a value that refers to the labelling element. Otherwise, the menubar element has a label provided by [aria-label](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/#aria-label).
- If a menubar is vertically oriented, it has [aria-orientation](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/#aria-orientation) set to `vertical`. The default value of `aria-orientation` for a menubar is `horizontal`.
- An element with role `menu` either has:
  - [aria-labelledby](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/#aria-labelledby) set to a value that refers to the menuitem or button that controls its display.
  - A label provided by [aria-label](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/#aria-label).
- If a menu is horizontally oriented, it has [aria-orientation](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/#aria-orientation) set to `horizontal`. The default value of `aria-orientation` for a menu is `vertical`.

### Note

If [aria-owns](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/#aria-owns) is set on the menu container to include elements that are not DOM children of the container, those elements will appear in the reading order in the sequence they are referenced and after any items that are DOM children. Scripts that manage focus need to ensure the visual focus order matches this assistive technology reading order.

---

## Pattern Examples

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/menubar/examples/menubar-editor/ -->

### Editor Menubar Example

#### About This Example

The following example demonstrates using the [Menubar Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/menu-and-menubar-pattern.html) to provide access to editing actions for a text area. Each item in the menubar identifies a category of text formatting actions that can be executed from its submenu. The submenus demonstrate `menuitemradio` and `menuitemcheckbox` elements.

Similar examples include:

- [Toolbar Example](https://www.w3.org/WAI/ARIA/apg/toolbar/examples/toolbar.html): A text formatting toolbar that uses roving tabindex to manage focus and contains several types of controls, including toggle buttons, radio buttons, a menu button, a spin button, a checkbox, and a link.
- [Navigation Menubar Example](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/menubar-navigation.html): A menubar that presents site navigation menus.

#### Example

- Font
  - Sans-serif
  - Serif
  - Monospace
  - Fantasy
- Style/Color
  - 
    - Bold
    - Italic
  - 
  - 
    - Black
    - Blue
    - Red
    - Green
  - 
  - 
    - None
    - Overline
    - Line-through
    - Underline
- Text Align
  - Left
  - Center
  - Right
  - Justify
- Size
  - Smaller
  - Larger
  - 
  - 
    - X-Small
    - Small
    - Medium
    - Large
    - X-Large

Four score and seven years ago our fathers brought forth on this continent a new nation, conceived in Liberty, and dedicated to the proposition that all men are created equal. Now we are engaged in a great civil war, testing whether that nation, or any nation, so conceived and so dedicated, can long endure. We are met on a great battle-field of that war. We have come to dedicate a portion of that field, as a final resting place for those who here gave their lives that that nation might live. It is altogether fitting and proper that we should do this. But, in a larger sense, we can not dedicate, we can not consecrate, we can not hallow, this ground. The brave men, living and dead, who struggled here, have consecrated it, far above our poor power to add or detract. The world will little note, nor long remember what we say here, but it can never forget what they did here. It is for us the living, rather, to be dedicated here to the unfinished work which they who fought here have thus far so nobly advanced. It is rather for us to be here dedicated to the great task remaining before us, that from these honored dead we take increased devotion to that cause for which they gave the last full measure of devotion, that we here highly resolve that these dead shall not have died in vain, that this nation, under God, shall have a new birth of freedom, and that government of the people, by the people, for the people, shall not perish from the earth.

[More information on Gettysburg Address](https://en.wikipedia.org/wiki/Gettysburg,_Pennsylvania)

#### Accessibility Features

- Disabled menu items are demonstrated in the font size menu. If the font is set to its smallest size, the Smaller menu item is disabled. Similarly, if the font is set to its largest size, the Larger menu item is disabled.
- Users of assistive technologies can identify the currently active format options because they are represented by menu item radio and menu item checkbox elements that have a checked state.
- To prevent the character entities that visually represent The down arrow and checked icons from being announced by screen readers, they are hidden from the accessible name computation with the `aria-hidden` attribute.
- To help communicate that the arrow keys are available for directional navigation within the menubar and its submenus, a border is added to the menubar container when focus is within the menubar.
- Like most desktop menubars, submenus open on mouse hover over a parent item in the menubar only if another submenu is already open. That is, if all submenus are closed, a click on a parent menu item is required to display a submenu. Minimizing automatic popups triggered by hover makes exploring with a screen magnifier easier.
- In general, moving focus in response to mouse hover is avoided in accessible widgets; it causes unexpected context changes for keyboard users. However, like desktop menubars, there are two conditions in this example menubar where focus moves in response to hover in order to help maintain context for users who use both keyboard and mouse:
  - After a parent menu item in the menubar has been activated and the user hovers over a different parent item in the menubar, focus will follow hover.
  - When a submenu is open and the user hovers over an item in the submenu, focus follows hover.
- To support operating system high contrast settings, focus is highlighted by adding and removing a border around the menu item with focus.

#### Keyboard Support

##### Menubar

| Key | Function |
| --- | --- |
| `Space` `Enter` | Opens submenu and moves focus to first item in the submenu. |
| `Escape` | If a submenu is open, closes it. Otherwise, does nothing. |
| `Right Arrow` | Moves focus to the next item in the menubar. If focus is on the last item, moves focus to the first item. |
| `Left Arrow` | Moves focus to the previous item in the menubar. If focus is on the first item, moves focus to the last item. |
| `Down Arrow` | Opens submenu and moves focus to first item in the submenu. |
| `Up Arrow` | Opens submenu and moves focus to last item in the submenu. |
| `Home` | Moves focus to first item in the menubar. |
| `End` | Moves focus to last item in the menubar. |
| `Character` | Moves focus to next item in the menubar having a name that starts with the typed character. If none of the items have a name starting with the typed character, focus does not move. |

##### Submenu

| Key | Function |
| --- | --- |
| `Space` | Activates menu item, causing its action to be executed. If the item is a checkbox or radio, toggles its state without closing the submenu. Otherwise, closes the submenu. |
| `Enter` | Activates menu item, causing its action to be executed, and closes the submenu. |
| `Escape` | Closes submenu. Moves focus to parent menubar item. |
| `Right Arrow` | Closes submenu. Moves focus to next item in the menubar. Opens submenu of newly focused menubar item, keeping focus on that parent menubar item. |
| `Left Arrow` | Closes submenu. Moves focus to previous item in the menubar. Opens submenu of newly focused menubar item, keeping focus on that parent menubar item. |
| `Down Arrow` | Moves focus to the next item in the submenu. If focus is on the last item, moves focus to the first item. |
| `Up Arrow` | Moves focus to previous item in the submenu. If focus is on the first item, moves focus to the last item. |
| `Home` | Moves focus to the first item in the submenu. |
| `End` | Moves focus to the last item in the submenu. |
| `Character` | Moves focus to the next item having a name that starts with the typed character. If none of the items have a name starting with the typed character, focus does not move. |

#### Role, Property, State, and Tabindex Attributes

##### Menubar

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `menubar` |  | `ul` | Identifies the element as a `menubar` container for a set of `menuitem` elements. The menubar element is not focusable because it implements the practice described in [Managing Focus Within Components Using a Roving tabindex](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_roving_tabindex). |
|  | `aria-label="string"` | `ul` | Defines an accessible name for the `menubar`. Helps assistive technology users understand the purpose of the menubar and distinguish it from any other menubars or similar elements on the page. |
| `menuitem` |  | `span` | Identifies the element as a menu item within the menubar. Accessible name comes from the text content. |
|  | `tabindex="-1"` | `span` | Makes the `menuitem` element keyboard focusable but **not** part of the `Tab` sequence of the page. |
|  | `tabindex="0"` | `span` | Makes the `menuitem` element keyboard focusable and part of the `tab` sequence of the page. Only one `menuitem` in the `menubar` has `tabindex="0"`. When the page loads, the first item in the menubar has `tabindex="0"`. Focus is managed using the practice for [Managing Focus Within Components Using a Roving tabindex](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_roving_tabindex). |
|  | `aria-haspopup="true"` | `span` | Indicates that the `menuitem` has a submenu. |
|  | `aria-expanded="true"` | `span` | Indicates the submenu is open. The visual appearance of the expanded state is synchronized with the `aria-expanded` value using CSS attribute selectors and hidden from screen readers with `aria-hidden="true"`. |
|  | `aria-expanded="false"` | `span` | Indicates the submenu is closed. The visual appearance of the expanded state is synchronized with the `aria-expanded` value using CSS attribute selectors and hidden from screen readers with `aria-hidden="true"`. |
|  | `aria-hidden="true"` | `span` | Removes the character entities used to represent the down arrow icons for parent menu items from the accessibility tree to prevent them from being included in the accessible name of the menu item. |

##### Submenu

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `menu` |  | `ul` | Identifies the element as a menu container for a set of menu items. The menu element is not focusable because it implements the practice described in the section on [Managing Focus Within Components Using a Roving tabindex](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_roving_tabindex). |
|  | `aria-label="string"` | `ul` | Defines an accessible name for the `menu`. |
| `menuitem` |  | `li` | Identifies the element as an item in the submenu. Accessible name comes from the text content. |
|  | `tabindex="-1"` | `li` | Makes the item focusable but **not** part of the page `tab` sequence. |
|  | `aria-disabled="false"` | `li` | Used on the font size "Smaller" and "Larger" options to indicate they are active. |
|  | `aria-disabled="true"` | `li` | Used on the font size "Smaller" and "Larger" options to indicate one of the options is **not** active because the largest or smallest font has been selected. |
| `menuitemcheckbox` |  | `li` | Identifies the element as a `menuitemcheckbox`. Accessible name comes from the text content. |
|  | `tabindex="-1"` | `li` | Makes the menuitemcheckbox focusable but **not** part of the page `tab` sequence. |
|  | `aria-checked="true"` | `li` | Indicates that the `menuitemcheckbox` is checked. The visual appearance of the selected state is synchronized with the `aria-checked` value using CSS attribute selectors and hidden from screen readers with `aria-hidden="true"`. |
|  | `aria-checked="false"` | `li` | Indicates that the `menuitemcheckbox` is **NOT** checked. The visual appearance of the selected state is synchronized with the `aria-checked` value using CSS attribute selectors and hidden from screen readers with `aria-hidden="true"`. |
|  | `aria-hidden="true"` | `span` | Removes the character entities that visually represent the checked state of `menuitemcheckbox` elements from the accessibility tree to prevent them from being included in the accessible name of the menu item. |
| `separator` |  | `li` | Identifies the element as a visual separator between groups of items within a menu, such as groups of `menuitemradio` or `menuitemcheckbox` elements. Is not focusable but may be perceivable by a screen reader user when using a reading cursor that does not depend on focus. |
| `group` |  | `ul` | Identifies the element as a container for a set of `menuitemradio` elements. Enables browsers to compute values of `aria-setsize` and `aria-posinset`. |
|  | `aria-label="string"` | `ul` | Provides an accessible name for the group of menu items. |
| `menuitemradio` |  | `li` | Identifies the element as a `menuitemradio` element. When all items in a submenu are members of the same radio group, the group is defined by the `menu` element; a `group` element is not necessary. Accessible name is computed from the text content. |
|  | `tabindex="-1"` | `li` | Makes the menuitemradio focusable but **not** part of the page `tab` sequence. |
|  | `aria-checked="true"` | `li` | Indicates the `menuitemradio` is checked. The visual appearance of the selected state is synchronized with the `aria-checked` value using CSS attribute selectors and hidden from screen readers with `aria-hidden="true"`. |
|  | `aria-checked="false"` | `li` | Indicates that the `menuitemradio` is **NOT** checked. The visual appearance of the selected state is synchronized with the `aria-checked` value using CSS attribute selectors and hidden from screen readers with `aria-hidden="true"`. |
|  | `aria-hidden="true"` | `span` | Removes the character entities that visually represent the checked state of `menuitemradio` elements from the accessibility tree to prevent them from being included in the accessible name of the menu item. |

##### Textarea

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
|  | `aria-label="string"` | `textarea` | Defines an accessible name for the `textarea`. |

#### JavaScript and CSS Source Code

- CSS: [menubar-editor.css](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/css/menubar-editor.css)
- JavaScript: [menubar-editor.js](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/js/menubar-editor.js)
- JavaScript: [style-manager.js](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/js/style-manager.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/menubar/examples/menubar-navigation/ -->

### Navigation Menubar Example

#### About This Example

##### Caution!

Before considering use of the [Menubar Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/menu-and-menubar-pattern.html) for site navigation, it is important to understand:

- The `menubar` pattern requires complex functionality that is unnecessary for typical site navigation that is styled to look like a menubar with expandable sections or fly outs.
- A pattern more suited for typical site navigation with expandable groups of links is the [Disclosure Pattern](https://www.w3.org/WAI/ARIA/apg/disclosure/disclosure-pattern.html). For an example, see [Example Disclosure Navigation Menu](https://www.w3.org/WAI/ARIA/apg/disclosure/examples/disclosure-navigation.html).

The following implementation of the [Menubar Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/menu-and-menubar-pattern.html) demonstrates how a menubar can provide navigation menus. The parent menu items in the menubar represent a section of a mythical university web site and open a submenu containing menu items that link to pages within that section. The navigation system it illustrates is comparable to the navigation illustrated in the [Example Disclosure Navigation Menu](https://www.w3.org/WAI/ARIA/apg/disclosure/examples/disclosure-navigation.html). As noted above, the disclosure pattern is better suited for most web sites because few sites need the additional keyboard functionality required to support the ARIA `menubar` and `menu` roles.

Similar examples include:

- [Editor Menubar Example](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/menubar-editor.html): Example of a menubar that presents text styling actions similar to an editor application.
- [Example Disclosure Navigation Menu](https://www.w3.org/WAI/ARIA/apg/disclosure/examples/disclosure-navigation.html): Navigation menus implemented as simple drop down lists of links that are shown and hidden using disclosure buttons.
- [Example Disclosure Navigation Menu with Top-Level Links](https://www.w3.org/WAI/ARIA/apg/disclosure/examples/disclosure-navigation-hybrid.html)

#### Example

Mythical University

Using a Menubar for navigation links

[Home](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/examples/menubar-navigation/#home) [About](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/examples/menubar-navigation/#about) [Overview](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/examples/menubar-navigation/#overview) [Administration](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/examples/menubar-navigation/#administration) [Facts](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/examples/menubar-navigation/#facts) [History](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/examples/menubar-navigation/#history) [Current Statistics](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/examples/menubar-navigation/#current-statistics) [Awards](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/examples/menubar-navigation/#awards) [Campus Tours](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/examples/menubar-navigation/#campus-tours) [For prospective students](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/examples/menubar-navigation/#for-prospective-students) [For alumni](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/examples/menubar-navigation/#for-alumni) [For visitors](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/examples/menubar-navigation/#for-visitors) [Admissions](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/examples/menubar-navigation/#admissions) [Apply](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/examples/menubar-navigation/#apply) [Tuition](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/examples/menubar-navigation/#tuition) [Undergraduate](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/examples/menubar-navigation/#undergraduate) [Graduate](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/examples/menubar-navigation/#graduate) [Professional Schools](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/examples/menubar-navigation/#professional-schools) [Sign Up](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/examples/menubar-navigation/#sign-up) [Visit](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/examples/menubar-navigation/#visit) [Photo Tour](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/examples/menubar-navigation/#photo-tour) [Connect](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/examples/menubar-navigation/#connect) [Academics](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/examples/menubar-navigation/#academics) [Colleges & Schools](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/examples/menubar-navigation/#colleges-and-schools) [Programs of Study](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/examples/menubar-navigation/#programs-of-study) [Honors Programs](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/examples/menubar-navigation/#honors-programs) [Online Courses](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/examples/menubar-navigation/#online-courses) [Course Explorer](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/examples/menubar-navigation/#course-explorer) [Register for Class](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/examples/menubar-navigation/#register-for-class) [Academic Calendar](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/examples/menubar-navigation/#academic-calendar) [Transcripts](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/examples/menubar-navigation/#tanscripts)

### Mythical University

Mythical University footer information

#### Accessibility Features

1. Menu items that trigger navigation move focus to the target page title:
  - An important aspect of designing a navigation menu experience is where keyboard focus moves when an item that triggers navigation is activated and the menu closes. If activating a menubar item changes content on the page without triggering a browser page load, i.e., works like typical single-page apps, the focus position after the content load significantly effects efficiency for keyboard and assistive technology users.
  - This example behaves like a single page app and activating a menu item that loads new content moves focus to the beginning of the new content, which is a level one heading with content that matches the name of the activated menu item. Focusing on the heading informs screen reader users that navigation is complete and confirms the destination.
  - To view other pages, keyboard users need to navigate back to the menubar . To optimize keyboard efficiency, this example locates the menubar immediately before the content display area in the Tab sequence.
2. To help communicate that the arrow keys are available for directional navigation within the menubar and its submenus, a border is added to the menubar container when focus is within the menubar.
3. To help users locate the menu item that loads the currently displayed page, visual indicators of the path to that menu item are added to the menu items in the path:
  - The parent menubar item in the path has an extra thick (4 pixel) bottom border.
  - If the current page menu item is nested within a deeper submenu, the parent submenu item in the path has an extra thick (4 pixel) left side border.
  - Finally, the menu item that loads the currently displayed page is styled with an extra thick border on the left side.
4. To support operating system high contrast settings:
  - Because transparent borders are visible on some systems with operating system high contrast settings enabled, transparency cannot be used to create a visual difference between the element that is focused and other elements. Instead of using transparency, the focused element has a thicker border and less padding. When an element receives focus, its border changes from 0 to 2 pixels and padding is reduced by 2 pixels. When an element loses focus, its border changes from 2 to 0 pixels and padding is increased by 2 pixels.
  - To ensure the arrow icons used to indicate the expanded or collapsed state have sufficient contrast with the background when high contrast settings invert colors, the CSS `currentcolor` value for the `fill` and `stroke` properties of the SVG `polygon` element is used to synchronize the color with text content. If specific colors are used to specify the `fill` and `stroke` properties, these colors will remain the same in high contrast mode, which could lead to insufficient contrast between the icon and the background or even make the icon invisible if its color matches the high contrast mode background.
5. Since the menubar presents a site navigation system, it is wrapped in a navigation region implemented with a `nav` element that has an `aria-label` that matches the label on the menubar.

#### Keyboard Support

##### Menubar

| Key | Function |
| --- | --- |
| `Space` `Enter` | If the item is a parent menu item, opens submenu and moves focus to first item in the submenu. Otherwise, activates the menu item, which loads new content and places focus on the heading that titles the content. |
| `Right Arrow` | Moves focus to the next item in the menubar. If focus is on the last item, moves focus to the first item. |
| `Left Arrow` | Moves focus to the previous item in the menubar. If focus is on the first item, moves focus to the last item. |
| `Down Arrow` | Opens submenu and moves focus to first item in the submenu. |
| `Up Arrow` | Opens submenu and moves focus to last item in the submenu. |
| `Home` | Moves focus to first item in the menubar. |
| `End` | Moves focus to last item in the menubar. |
| `Character` | Moves focus to next item in the menubar having a name that starts with the typed character. If none of the items have a name starting with the typed character, focus does not move. |

##### Submenu

| Key | Function |
| --- | --- |
| `Space` `Enter` | If the item is a parent menu item, opens submenu and moves focus to first item in the submenu. Otherwise, activates the menu item, which loads new content and places focus on the heading that titles the content. |
| `Escape` | Closes submenu. Moves focus to parent menubar item. |
| `Right Arrow` | If focus is on an item with a submenu, opens the submenu and places focus on the first item. If focus is on an item that does not have a submenu: Closes submenu. Moves focus to next item in the menubar. Opens submenu of newly focused menubar item, keeping focus on that parent menubar item. |
| `Left Arrow` | Closes submenu and moves focus to parent menu item. If parent menu item is in the menubar, also: moves focus to previous item in the menubar. Opens submenu of newly focused menubar item, keeping focus on that parent menubar item. |
| `Down Arrow` | Moves focus to the next item in the submenu. If focus is on the last item, moves focus to the first item. |
| `Up Arrow` | Moves focus to previous item in the submenu. If focus is on the first item, moves focus to the last item. |
| `Home` | Moves focus to the first item in the submenu. |
| `End` | Moves focus to the last item in the submenu. |
| `Character` | Moves focus to the next item having a name that starts with the typed character. If none of the items have a name starting with the typed character, focus does not move. |

#### Role, Property, State, and Tabindex Attributes

##### Landmarks

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `banner` |  | `header` | Identifies the top section of content that is common across pages in a web site. NOTE: The `banner` role declaration is only necessary because it is an example that is nested inside the content of this page. In an actual website, the header element would be a top level element, i.e., it would have the body as its scope. If the scope of the header element were body, browsers would automatically treat the header as an ARIA banner, so the header would not need `role="banner"`. |
| `navigation` |  | `nav` | Identifies the region containing the mythical university navigation. |
|  | `aria-label="Mythical University"` | `nav` | Provides an accessible name for the `navigation` landmark that describes the purpose of the navigation. |
| `region` |  | `section` | Identifies the main content region of the page depicted in the example. In an actual web page, this region would be identified by a `main` landmark, but since this page already has a main landmark, role `region` is used to avoid having two `main` landmarks on the page. |
|  | `aria-labelledby="idref"` | `section` | Provides the region with an accessible name from the `h1` element. |
| `contentinfo` |  | `footer` | Identifies the bottom section of content common across pages in a web site. NOTE: The `contentinfo` role declaration is only necessary because the footer is an example that is nested inside the content of this page. In an actual website, the footer element would be a top level element, i.e., it would have the body as its scope. If the scope of the footer element were body, browsers would automatically treat the footer as a ARIA `contentinfo` landmark, so the footer would not need `role="contentinfo"`. |

##### Menubar

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `menubar` |  | `ul` | Identifies the element as a `menubar` container for a set of `menuitem` elements. The menubar element is not focusable because it implements the practice described in the section on [Managing Focus Within Components Using a Roving tabindex](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_roving_tabindex). |
|  | `aria-label="string"` | `ul` | Defines an accessible name for the `menubar`. Helps assistive technology users understand the purpose of the menubar and distinguish it from any other menubars or similar elements on the page. |
| `menuitem` |  | `a` | Identifies the element as a menu item. The accessible name is calculated from the text content of the `a` element. |
|  | `tabindex="-1"` | `a` | Makes the `a` element keyboard focusable, but **not** part of the tab sequence. |
|  | `tabindex="0"` | `a` | Includes the element in the `Tab` sequence. Only one menubar item has `tabindex="0"`. On page load, the first menubar item has `tabindex="0"`. Focus is managed using the practice for [Managing Focus Within Components Using a Roving tabindex](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_roving_tabindex). |
|  | `aria-current="page"` | `a` | Identifies the link URL has the same URL as the web page. If the link URL is not the same, the attribute is removed. Menu items in the menubar in the path to the current page menu item are given a `title` attribute with the text content of "Contains current page link" to indicate to screen reader users the menu item contains the current page link. |
|  | `aria-haspopup="true"` | `a` | Indicates the menuitem has a submenu. |
|  | `aria-expanded="true"` | `a` | Indicates the submenu is open. |
|  | `aria-expanded="false"` | `a` | Indicates the submenu is closed. |
| `none` |  | `li` | Removes the implied `listitem` role of the `li` element. Necessary because the parent `ul` is serving as a `menu` so the `li` elements are not in their required list context. |

##### Submenu

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `menu` |  | `ul` | Identifies the element as a menu container for a set of menu items. |
|  | `aria-label="string"` | `ul` | Defines an accessible name for the `menu`. Helps assistive technology users understand the purpose of the menu and distinguish it from any other menu or similar elements (e.g. menubar) on the page. |
| `menuitem` |  | `a` | Identifies the element as a menu item. The accessible name is calculated from the text content of the `a` element. |
|  | `tabindex="-1"` | `a` | Keeps the `a` element focusable but removes it from the `Tab` sequence. |
|  | `aria-haspopup="true"` | `a` | Indicates the menu item has a submenu. |
|  | `aria-expanded="true"` | `a` | Indicates the submenu is open. |
|  | `aria-expanded="false"` | `a` | Indicates the submenu is closed. |
| `none` |  | `li` | Removes the implied `listitem` role of the `li` element. Necessary because the parent `ul` is serving as a `menu` so the `li` elements are not in their required list context. |

#### JavaScript and CSS Source Code

- CSS: [menubar-navigation.css](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/css/menubar-navigation.css)
- JavaScript: [menubar-navigation.js](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/js/menubar-navigation.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```
