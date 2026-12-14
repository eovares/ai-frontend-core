<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/listbox/ -->

# Listbox Pattern

## About This Pattern

A [listbox](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/#listbox) widget presents a list of options and allows a user to select one or more of them. A listbox that allows a single option to be chosen is a single-select listbox; one that allows multiple options to be selected is a multi-select listbox.

When screen readers present a listbox, they may render the name, state, and position of each option in the list. The name of an option is a string calculated by the browser, typically from the content of the option element. As a flat string, the name does not contain any semantic information. Thus, if an option contains a semantic element, such as a heading, screen reader users will not have access to the semantics. In addition, the interaction model conveyed by the listbox role to assistive technologies does not support interacting with elements inside of an option. Because of these traits of the listbox widget, it does not provide an accessible way to present a list of interactive elements, such as links, buttons, or checkboxes. To present a list of interactive elements, see the [Grid Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/grid/grid-pattern.html).

Avoiding very long option names facilitates understandability and perceivability for screen reader users. The entire name of an option is spoken as a single unit of speech when the option is read. When too much information is spoken as the result of a single key press, it is difficult to understand. Long names inhibit perception by increasing the impact of interrupted speech because users typically have to re-read the entire option. And, if the user does not understand what is spoken, reading the name by character, word, or phrase may be a difficult operation for many screen reader users in the context of a listbox widget.

Sets of options where each option name starts with the same word or phrase can also significantly degrade usability for keyboard and screen reader users. Scrolling through the list to find a specific option becomes inordinately time consuming for a screen reader user who must listen to that word or phrase repeated before hearing what is unique about each option. For example, if a listbox for choosing a city were to contain options where each city name were preceded by a country name, and if many cities were listed for each country, a screen reader user would have to listen to the country name before hearing each city name. In such a scenario, it would be better to have 2 list boxes, one for country and one for city.

## Examples

- [Scrollable Listbox Example](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/examples/listbox-scrollable.html): Single-select listbox that scrolls to reveal more options, similar to HTML `select` with `size` attribute greater than one.
- [Example Listboxes with Rearrangeable Options](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/examples/listbox-rearrangeable.html): Examples of both single-select and multi-select listboxes with accompanying toolbars where options can be added, moved, and removed.
- [Listbox Example with Grouped Options](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/examples/listbox-grouped.html): Single-select listbox with grouped options, similar to an HTML `select` with `optgroup` children.

## Keyboard Interaction

For a vertically oriented listbox:

- When a single-select listbox receives focus:
  - If none of the options are selected before the listbox receives focus, the first option receives focus. Optionally, the first option may be automatically selected.
  - If an option is selected before the listbox receives focus, focus is set on the selected option.
- When a multi-select listbox receives focus:
  - If none of the options are selected before the listbox receives focus, focus is set on the first option and there is no automatic change in the selection state.
  - If one or more options are selected before the listbox receives focus, focus is set on the first option in the list that is selected.
- `Down Arrow`: Moves focus to the next option. Optionally, in a single-select listbox, selection may also move with focus.
- `Up Arrow`: Moves focus to the previous option. Optionally, in a single-select listbox, selection may also move with focus.
- `Home` (Optional): Moves focus to first option. Optionally, in a single-select listbox, selection may also move with focus. Supporting this key is strongly recommended for lists with more than five options.
- `End` (Optional): Moves focus to last option. Optionally, in a single-select listbox, selection may also move with focus. Supporting this key is strongly recommended for lists with more than five options.
- Type-ahead is recommended for all listboxes, especially those with more than seven options:
  - Type a character: focus moves to the next item with a name that starts with the typed character.
  - Type multiple characters in rapid succession: focus moves to the next item with a name that starts with the string of characters typed.
- **Multiple Selection**: Authors may implement either of two interaction models to support multiple selection: a recommended model that does not require the user to hold a modifier key, such as `Shift` or `Control`, while navigating the list or an alternative model that does require modifier keys to be held while navigating in order to avoid losing selection states.
  - Recommended selection model -- holding modifier keys is not necessary:
    - `Space`: changes the selection state of the focused option.
    - `Shift` + `Down Arrow` (Optional): Moves focus to and toggles the selected state of the next option.
    - `Shift` + `Up Arrow` (Optional): Moves focus to and toggles the selected state of the previous option.
    - `Shift` + `Space` (Optional): Selects contiguous items from the most recently selected item to the focused item.
    - `Control` + `Shift` + `Home` (Optional): Selects the focused option and all options up to the first option. Optionally, moves focus to the first option.
    - `Control` + `Shift` + `End` (Optional): Selects the focused option and all options down to the last option. Optionally, moves focus to the last option.
    - `Control` + `A` (Optional): Selects all options in the list. Optionally, if all options are selected, it may also unselect all options.
  - Alternative selection model -- moving focus without holding a `Shift` or `Control` modifier unselects all selected options except the focused option:
    - `Shift` + `Down Arrow`: Moves focus to and toggles the selection state of the next option.
    - `Shift` + `Up Arrow`: Moves focus to and toggles the selection state of the previous option.
    - `Control` + `Down Arrow`: Moves focus to the next option without changing its selection state.
    - `Control` + `Up Arrow`: Moves focus to the previous option without changing its selection state.
    - `Control` + `Space` Changes the selection state of the focused option.
    - `Shift` + `Space` (Optional): Selects contiguous items from the most recently selected item to the focused item.
    - `Control` + `Shift` + `Home` (Optional): Selects the focused option and all options up to the first option. Optionally, moves focus to the first option.
    - `Control` + `Shift` + `End` (Optional): Selects the focused option and all options down to the last option. Optionally, moves focus to the last option.
    - `Control` + `A` (Optional): Selects all options in the list. Optionally, if all options are selected, it may also unselect all options.

### Note

1. DOM focus (the active element) is functionally distinct from the selected state. For more details, see [this description of differences between focus and selection](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/keyboard-interface-practice.html#kbd_focus_vs_selection).
2. The `listbox` role supports the [aria-activedescendant](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/#aria-activedescendant) property, which provides an alternative to moving DOM focus among `option` elements when implementing keyboard navigation. For details, see [Managing Focus in Composites Using aria-activedescendant](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/keyboard-interface-practice.html#kbd_focus_activedescendant).
3. In a single-select listbox, moving focus may optionally unselect the previously selected option and select the newly focused option. This model of selection is known as "selection follows focus". Having selection follow focus can be very helpful in some circumstances and can severely degrade accessibility in others. For additional guidance, see [Deciding When to Make Selection Automatically Follow Focus](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/keyboard-interface-practice.html#kbd_selection_follows_focus).
4. If selecting or unselecting all options is an important function, implementing separate controls for these actions, such as buttons for "Select All" and "Unselect All", significantly improves accessibility.
5. If the options in a listbox are arranged horizontally:
  1. `Down Arrow` performs as `Right Arrow` is described above, and vice versa.
  2. `Up Arrow` performs as `Left Arrow` is described above, and vice versa.

## WAI-ARIA Roles, States, and Properties

- An element that contains or owns all the listbox options has role [listbox](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/#listbox).
- Each option in the listbox has role [option](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/#option) and is contained in or owned by either:
  - The element with role `listbox`.
  - An element with role [group](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/#group) that is contained in or owned by the element with role `listbox`.
- Options contained in a `group` are referred to as grouped options and form what is called an option group. If a listbox contains grouped options, then:
  - All option groups contain at least one option.
  - Each option group has an accessible name provided via [aria-label](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/#aria-label) or [aria-labelledby](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/#aria-labelledby).
- If the element with role `listbox` is not part of another widget, such as a combobox, then it has either a visible label referenced by [aria-labelledby](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/#aria-labelledby) or a value specified for [aria-label](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/#aria-label).
- If the listbox supports selection of more than one option, the element with role `listbox` has [aria-multiselectable](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/#aria-multiselectable) set to `true`. Otherwise, `aria-multiselectable` is either set to `false` or the default value of `false` is implied.
- The selection state of each selectable option is indicated with either [aria-selected](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/#aria-selected) or [aria-checked](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/#aria-checked):
  - If the selection state is indicated with `aria-selected`, then `aria-checked` is not specified for any options. Alternatively, if the selection state is indicated with `aria-checked`, then `aria-selected` is not specified for any options. See notes below regarding considerations for which property to use and for details of the unusual conditions that might allow for both properties in the same listbox.
  - If any options are selected, each selected option has either [aria-selected](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/#aria-selected) or [aria-checked](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/#aria-checked) set to `true`. No more than one option is selected at a time if the element with role `listbox` does *not* have [aria-multiselectable](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/#aria-multiselectable) set to `true`.
  - All options that are selectable but not selected have either [aria-selected](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/#aria-selected) or [aria-checked](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/#aria-checked) set to `false`.
  - Note that except in listboxes where selection follows focus, the selected state is distinct from focus. For more details, see [this description of differences between focus and selection](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/keyboard-interface-practice.html#kbd_focus_vs_selection) and [Deciding When to Make Selection Automatically Follow Focus](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/keyboard-interface-practice.html#kbd_selection_follows_focus).
- If the complete set of available options is not present in the DOM due to dynamic loading as the user scrolls, their [aria-setsize](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/#aria-setsize) and [aria-posinset](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/#aria-posinset) attributes are set appropriately.
- If options are arranged horizontally, the element with role `listbox` has [aria-orientation](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/#aria-orientation) set to `horizontal`. The default value of `aria-orientation` for `listbox` is `vertical`.

### Note

1. Some factors to consider when choosing whether to indicate selection with `aria-selected` or `aria-checked` are:
  - Some design systems use `aria-selected` for single-select widgets and `aria-checked` for multi-select widgets. In the absence of factors that would make an alternative convention more appropriate, this is a recommended convention.
  - The language of instructions and the appearance of the interface might suggest one attribute is more appropriate than the other. For instance, do instructions say to select items? Or, is the visual indicator of selection a check mark?
  - It is important to adopt a consistent convention for selection models across a site or app.
2. Conditions that would permit a listbox to include both `aria-selected` and `aria-checked` are extremely rare. It is strongly recommended to avoid designing a listbox widget that would have the need for more than one type of state. If both states were to be used within a listbox, all the following conditions need to be satisfied:
  - The meaning and purpose of `aria-selected` is different from the meaning and purpose of `aria-checked` in the user interface.
  - The user interface makes the meaning and purpose of each state apparent.
  - The user interface provides a separate method for controlling each state.
3. If [aria-owns](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/#aria-owns) is set on the listbox element to include elements that are not DOM children of the container, those elements will appear in the reading order in the sequence they are referenced and after any items that are DOM children. Scripts that manage focus need to ensure the visual focus order matches this assistive technology reading order.

---

## Pattern Examples

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/listbox/examples/listbox-actions/ -->

### Experimental Example of Scrollable Listbox with Actions on Options

#### About This Experimental Example

This is an experimental implementation of the [draft specification of the aria-actions attribute](https://pr-preview.s3.amazonaws.com/w3c/aria/pull/1805.html#aria-actions). The `aria-actions` property enables an element to reference one or more interactive elements that can be activated to perform an action on the referencing element. In this example, each `option` element in the `listbox` references several buttons that perform actions on the `option`. The relationship provided by `aria-actions` enables an assistive technology to both communicate the availability of the action button and provide a command for activating the button while focus is on the tab.

The following example implementation of the [Listbox Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/listbox-pattern.html) demonstrates a scrollable single-select listbox widget. This widget is functionally similar to an HTML `select` input where the `size` attribute has a value greater than one.

This example also demonstrates how to provide buttons that provide contextual actions for each item in the list. Each `option` has an associated set of four actions that enable users to move an option up or down, favorite it, or remove it from the list. The contextual actions are provided by buttons that appear on hover or focus. The buttons are referenced by `aria-actions` specified on the `option` element, which enables them to be discovered and activated by an assistive technology user while focus is on the `option`.

Similar examples include:

- [Scrollable Listbox Example](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/listbox-scrollable.html): Single-select listbox that scrolls to reveal more options, similar to HTML `select` with `size` attribute greater than one.
- [Example Listboxes with Rearrangeable Options](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/listbox-rearrangeable.html): Examples of both single-select and multi-select listboxes with accompanying toolbars where options can be added, moved, and removed.
- [Listbox Example with Grouped Options](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/listbox-grouped.html): Single-select listbox with grouped options, similar to an HTML `select` with `optgroup` children.

#### Experimental Example

Plan your bucket list: Select an item to view or edit its details. Use the action buttons to mark your favorites and reorder or delete items.

Bucket List:

- Complete an Iron Man
- Climb Everest
- Learn archery
- Train a guide dog
- Build an airplane

##### Details:

Iron Man content goes here.Climbing Mount Everest content goes here.Archery content goes here.Gide dog training content goes here.Airplane Building content goes here.

#### Accessibility Features

- Because this listbox implementation is scrollable and manages which option is focused by [using aria-activedescendant](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_focus_activedescendant), the JavaScript must ensure the focused option is visible. So, when a keyboard or pointer event changes the option referenced by `aria-activedescendant`, if the referenced option is not fully visible, the JavaScript scrolls the listbox to position the option in view.
- To enhance perceivability when operating the listbox, visual keyboard focus and hover are styled using the CSS `:hover` and `:focus` pseudo-classes:
  - To help people with visual impairments identify the listbox as an interactive element, the cursor is changed to a pointer when hovering over the list.
  - To make it easier to distinguish the selected listbox option from other options, selection creates a 2 pixel border above and below the option.

#### Keyboard Support

The example listbox on this page implements the following keyboard interface. Other variations and options for the keyboard interface are described in the [Keyboard Interaction section of the Listbox Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/listbox-pattern.html#keyboard_interaction).

**NOTE:** When visual focus is on an option in this listbox implementation, DOM focus remains on the listbox element and the value of `aria-activedescendant` on the listbox refers to the descendant option that is visually indicated as focused. Where the following descriptions of keyboard commands mention focus, they are referring to the visual focus indicator, not DOM focus. For more information about this focus management technique, see [Managing Focus in Composites Using aria-activedescendant](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_focus_activedescendant).

| Key | Function |
| --- | --- |
| `Tab` | Moves focus into and out of the listbox. |
| `Enter` `Space` | Selects the option and updates the read-only edit field that displays the content associated with the option. |
| `Down Arrow` | Moves focus to the next option. If the last option has focus, does nothing. |
| `Up Arrow` | Moves focus to the previous option. If the first option has focus, does nothing. |
| `Right Arrow` | If an option has focus, moves focus to the first action button. If an action button has focus, moves focus to the next action button for the current option. If the last action button has focus, does nothing. |
| `Left Arrow` | If any action button except for the first action button has focus, moves focus to the previous action button for the current option. If the first action button has focus, moves focus to the current option. If an option has focus, does nothing. |
| `Home` | Moves focus to the first option. |
| `End` | Moves focus to the last option. |
| Printable Characters | Type a character: focus moves to the next item with a name that starts with the typed character. Type multiple characters in rapid succession: focus moves to the next item with a name that starts with the string of characters typed. |

#### Role, Property, State, and Tabindex Attributes

The example listbox on this page implements the following ARIA roles, states, and properties. Information about other ways of applying ARIA roles, states, and properties is available in the [Roles, States, and Properties section of the Listbox Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/listbox-pattern.html#roles_states_properties).

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `listbox` |  | `ul` | Identifies the focusable element that has listbox behaviors and contains the listbox options. |
|  | `aria-labelledby="ID_REF"` | `ul` | Refers to the element containing the listbox label. |
|  | `tabindex="0"` | `ul` | Includes the listbox in the page tab sequence. |
|  | `aria-activedescendant="ID_REF"` | `ul` | When an option in the listbox is visually indicated as having keyboard focus, refers to that option. Enables assistive technologies to know which element the application regards as focused while DOM focus remains on the listbox element. When navigation keys, such as `Down Arrow`, are pressed, the JavaScript changes the value. For more information about this focus management technique, see [Managing Focus in Composites Using aria-activedescendant](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_focus_activedescendant). |
| `option` |  | `li` | Identifies each selectable element containing the name of an option. |
|  | `aria-selected="true"` | `li` | Indicates that the option is selected. Applied to the element with role option that is visually styled as selected. |
|  | `aria-actions=""` | `li` | Indicates to assistive technologies that the option will have actions available on focus or hover, enabling the assistive technology to focus the element to gain access to the actions. Applied to elements with role option when they are not referenced by `aria-activedescendant`. |
|  | `aria-actions="ID_REFS"` | `li` | Specifies the ID attributes of the action buttons that are associated with the option. Applied to the element with role option that is referenced by `aria-activedescendant`. |
|  | `aria-hidden="true"` | `span` | Removes the character entity used for the check mark icon from the accessibility tree to prevent it from being included in the accessible name of the option. |

#### JavaScript and CSS Source Code

- CSS: [listbox.css](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/css/listbox.css), [listbox-actions.css](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/css/listbox-actions.css)
- JavaScript: [listbox-actions.js](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/js/listbox-actions.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/listbox/examples/listbox-collapsible/ -->

### (Deprecated) Collapsible Dropdown Listbox Example

#### About This Example

##### Deprecation Warning

This pattern has been deprecated, and will be removed in a future version of the ARIA Authoring Practices. The [select-only combobox](https://www.w3.org/WAI/ARIA/apg/combobox/examples/combobox-select-only.html) should be used as an alternative to this pattern.

The following example implementation of the [Listbox Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/listbox-pattern.html) demonstrates a collapsible single-select listbox widget that is functionally similar to an HTML `select` input with the attribute `size="1"`. The widget consists of a button that triggers the display of a listbox. In its default state, the widget is collapsed (the listbox is not visible) and the button label shows the currently selected option from the listbox. When the button is activated, the listbox is displayed and the current option is focused and selected.

Similar examples include:

- [Select-Only Combobox](https://www.w3.org/WAI/ARIA/apg/combobox/examples/combobox-select-only.html): A single-select combobox with no text input that is functionally similar to an HTML `select` element.
- [Scrollable Listbox Example](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/listbox-scrollable.html): Single-select listbox that scrolls to reveal more options, similar to HTML `select` with `size` attribute greater than one.
- [Example Listboxes with Rearrangeable Options](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/listbox-rearrangeable.html): Examples of both single-select and multi-select listboxes with accompanying toolbars where options can be added, moved, and removed.
- [Listbox Example with Grouped Options](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/listbox-grouped.html): Single-select listbox with grouped options, similar to an HTML `select` with `optgroup` children.

#### Example

Choose your favorite transuranic element (actinide or transactinide).

Choose an element:

Neptunium

- None
- Neptunium
- Plutonium
- Americium
- Curium
- Berkelium
- Californium
- Einsteinium
- Fermium
- Mendelevium
- Nobelium
- Lawrencium
- Rutherfordium
- Dubnium
- Seaborgium
- Bohrium
- Hassium
- Meitnerium
- Darmstadtium
- Roentgenium
- Copernicium
- Nihonium
- Flerovium
- Moscovium
- Livermorium
- Tennessine
- Oganesson

#### Accessibility Features

- Because this listbox implementation is scrollable and manages which option is focused by [using aria-activedescendant](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_focus_activedescendant), the JavaScript must ensure the focused option is visible. So, when a keyboard or pointer event changes the option referenced by `aria-activedescendant`, if the referenced option is not fully visible, the JavaScript scrolls the listbox to position the option in view.
- To enhance perceivability when operating the listbox, visual keyboard focus and hover are styled using the CSS `:hover` and `:focus` pseudo-classes:
  - To help people with visual impairments identify the listbox as an interactive element, the cursor is changed to a pointer when hovering over the list.
  - To make it easier to distinguish the selected listbox option from other options, selection creates a 2 pixel border above and below the option.

#### Keyboard Support

The example listbox on this page implements the following keyboard interface. Other variations and options for the keyboard interface are described in the [Keyboard Interaction section of the Listbox Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/listbox-pattern.html#keyboard_interaction).

**NOTE:** When visual focus is on an option in this listbox implementation, DOM focus remains on the listbox element and the value of `aria-activedescendant` on the listbox refers to the descendant option that is visually indicated as focused. Where the following descriptions of keyboard commands mention focus, they are referring to the visual focus indicator, not DOM focus. For more information about this focus management technique, see [Managing Focus in Composites Using aria-activedescendant](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_focus_activedescendant).

| Key | Function |
| --- | --- |
| `Tab` | Moves focus into and out of the listbox. If the listbox is expanded, selects the focused option, collapses the listbox, and moves focus out of the listbox. |
| `Enter` | If the focus is on the button, expands the listbox and places focus on the currently selected option in the list. If focus is in the listbox , collapses the listbox and keeps the currently selected option as the button label. |
| `Escape` | If the listbox is displayed, collapses the listbox and moves focus to the button. |
| `Down Arrow` | Moves focus to and selects the next option. If the listbox is collapsed, also expands the list. |
| `Up Arrow` | Moves focus to and selects the previous option. If the listbox is collapsed, also expands the list. |
| `Home` | If the listbox is displayed, moves focus to and selects the first option. |
| `End` | If the listbox is displayed, moves focus to and selects the last option. |
| Printable Characters | Type a character: focus moves to the next item with a name that starts with the typed character. Type multiple characters in rapid succession: focus moves to the next item with a name that starts with the string of characters typed. |

#### Role, Property, State, and Tabindex Attributes

The example listbox on this page implements the following ARIA roles, states, and properties. Information about other ways of applying ARIA roles, states, and properties is available in the [Roles, States, and Properties section of the Listbox Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/listbox-pattern.html#roles_states_properties).

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
|  | `aria-labelledby="ID_REF1 ID_REF2"` | `button` | References the two elements whose labels are concatenated by the browser to label the button. The first element is a span containing text Choose an element: . The second element is the button itself; the button text is set to the name of the currently chosen element. |
|  | `aria-haspopup="listbox"` | `button` | Indicates that activating the button displays a listbox. |
|  | `aria-expanded="true"` | `button` | Set by the JavaScript when the listbox is displayed. Otherwise, is not present. |
| `listbox` |  | `ul` | Identifies the focusable element that has listbox behaviors and contains the listbox options. |
|  | `aria-labelledby="ID_REF"` | `ul` | Refers to the element containing the listbox label. |
|  | `tabindex="-1"` | `ul` | Makes the listbox focusable. The JavaScript sets focus on the listbox when it is displayed. |
|  | `aria-activedescendant="ID_REF"` | `ul` | When an option in the listbox is visually indicated as having keyboard focus, refers to that option. Enables assistive technologies to know which element the application regards as focused while DOM focus remains on the listbox element. When navigation keys, such as `Down Arrow`, are pressed, the JavaScript changes the value. For more information about this focus management technique, see [Managing Focus in Composites Using aria-activedescendant](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_focus_activedescendant). |
| `option` |  | `li` | Identifies each selectable element containing the name of an option. |
|  | `aria-selected="true"` | `li` | Indicates that the option is selected. Applied to the element with role option that is visually styled as selected. The option with this attribute is always the same as the option that is referenced by aria-activedescendant because it is a single-select listbox where selection follows focus. |

#### JavaScript and CSS Source Code

- CSS: [listbox.css](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/css/listbox.css)
- JavaScript: [listbox.js](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/js/listbox.js), [listbox-collapsible.js](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/js/listbox-collapsible.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/listbox/examples/listbox-grouped/ -->

### Listbox Example with Grouped Options

#### About This Example

The following example implementation of the [Listbox Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/listbox-pattern.html) demonstrates a single-select listbox widget with grouped options. This widget is functionally similar to an HTML `select` element with `size` greater than 1 and options grouped into categories with labeled `optgroup` elements.

Similar examples include:

- [Scrollable Listbox Example](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/listbox-scrollable.html): Single-select listbox that scrolls to reveal more options, similar to HTML `select` with `size` attribute greater than one.
- [Example Listboxes with Rearrangeable Options](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/listbox-rearrangeable.html): Examples of both single-select and multi-select listboxes with accompanying toolbars where options can be added, moved, and removed.

#### Example

Choose your animal sidekick

- Land
- Cat
- Dog
- Tiger
- Reindeer
- Raccoon

- Water
- Dolphin
- Flounder
- Eel

- Air
- Falcon
- Winged Horse
- Owl

#### Accessibility Features

- Because this listbox implementation is scrollable and manages which option is focused by [using aria-activedescendant](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_focus_activedescendant), the JavaScript must ensure the focused option is visible. So, when a keyboard or pointer event changes the option referenced by `aria-activedescendant`, if the referenced option is not fully visible, the JavaScript scrolls the listbox to position the option in view.
- To enhance perceivability when operating the listbox, visual keyboard focus and hover are styled using the CSS `:hover` and `:focus` pseudo-classes:
  - To help people with visual impairments identify the listbox as an interactive element, the cursor is changed to a pointer when hovering over the list.
  - To make it easier to distinguish the selected listbox option from other options, selection creates a 2 pixel border above and below the option.

#### Keyboard Support

The example listbox on this page implements the following keyboard interface. Other variations and options for the keyboard interface are described in the [Keyboard Interaction section of the Listbox Pattern.](https://www.w3.org/WAI/ARIA/apg/patterns/listbox-pattern.html#keyboard_interaction)

**NOTE:** When visual focus is on an option in this listbox implementation, DOM focus remains on the listbox element and the value of `aria-activedescendant` on the listbox refers to the descendant option that is visually indicated as focused. Where the following descriptions of keyboard commands mention focus, they are referring to the visual focus indicator, not DOM focus. For more information about this focus management technique, see [Managing Focus in Composites Using aria-activedescendant](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_focus_activedescendant).

| Key | Function |
| --- | --- |
| `Tab` | Moves focus into and out of the listbox. |
| `Down Arrow` | Moves focus to and selects the next option. |
| `Up Arrow` | Moves focus to and selects the previous option. |
| `Home` | Moves focus to and selects the first option. |
| `End` | Moves focus to and selects the last option. |
| Printable Characters | Type a character: focus moves to the next item with a name that starts with the typed character. Type multiple characters in rapid succession: focus moves to the next item with a name that starts with the string of characters typed. |

#### Role, Property, State, and Tabindex Attributes

The example listboxes on this page implement the following ARIA roles, states, and properties. Information about other ways of applying ARIA roles, states, and properties is available in the [Roles, States, and Properties section of the Listbox Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/listbox-pattern.html#roles_states_properties).

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `listbox` |  | `div` | Identifies the focusable element that has listbox behaviors and contains the listbox options. |
|  | `aria-labelledby="ID_REF"` | `div` | Refers to the element containing the listbox label. |
|  | `tabindex="0"` | `div` | Includes the listbox in the page tab sequence. |
|  | `aria-activedescendant="ID_REF"` | `div` | When an option in the listbox is visually indicated as having keyboard focus, refers to that option. Enables assistive technologies to know which element the application regards as focused while DOM focus remains on the listbox element. When navigation keys, such as `Down Arrow`, are pressed, the JavaScript changes the value. For more information about this focus management technique, see [Managing Focus in Composites Using aria-activedescendant](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_focus_activedescendant). |
| `group` |  | `ul` | Identifies a group of related options |
|  | `aria-labelledby="ID_REF"` | `ul` | Refers to the element containing the option group label. |
| `option` |  | `li` | Identifies each selectable element containing the name of an option. |
|  | `aria-selected="true"` | `li` | Indicates that the option is selected. Applied to the element with role option that is visually styled as selected. The option with this attribute is always the same as the option that is referenced by aria-activedescendant because it is a single-select listbox where selection follows focus. |
|  | `aria-hidden="true"` | `span` | Removes the character entity used for the check mark icon from the accessibility tree to prevent it from being included in the accessible name of the option. |

#### JavaScript and CSS Source Code

- CSS: [listbox.css](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/css/listbox.css)
- JavaScript: [listbox.js](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/js/listbox.js), [listbox-scrollable.js](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/js/listbox-scrollable.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/listbox/examples/listbox-rearrangeable/ -->

### Example Listboxes with Rearrangeable Options

#### About This Example

The following two example implementations of the [Listbox Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/listbox-pattern.html) demonstrate differences between single-select and multi-select functionality. In both examples, users can use action buttons to move options from one list to another. In the first implementation, users can choose a single option and then activate an action button while in the second example, they may select multiple options before activating an action button.

Similar examples include:

- [Scrollable Listbox Example](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/listbox-scrollable.html): Single-select listbox that scrolls to reveal more options, similar to HTML `select` with `size` attribute greater than one.
- [Listbox Example with Grouped Options](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/listbox-grouped.html): Single-select listbox with grouped options, similar to an HTML `select` with `optgroup` children.

#### Examples

##### Example 1: Single-Select Listbox

Rank features important to you when choosing where to live. If a feature is unimportant, move it to the unimportant features list.

Important Features:

- Proximity of public K-12 schools
- Proximity of child-friendly parks
- Proximity of grocery shopping
- Proximity of fast food
- Proximity of fine dining
- Neighborhood walkability
- Availability of public transit
- Proximity of hospital and medical services
- Level of traffic noise
- Access to major highways

Up Down Not Important

Unimportant Features:

Important

Last change:

##### Example 2: Multi-Select Listbox

Choose upgrades for your transport capsule.

Available upgrades:

- Leather seats
- Front seat warmers
- Rear bucket seats
- Rear seat warmers
- Front sun roof
- Rear sun roof
- Cloaking capability
- Food synthesizer
- Advanced waste recycling system
- Turbo vertical take-off capability

Add

Upgrades you have chosen:

Remove

Last change:

#### Accessibility Features

- Keyboard shortcuts for action buttons:
  - Action buttons have the following shortcuts:
    - "Up": `Alt` + `Up Arrow`
    - "Down": `Alt` + `Down Arrow`
    - "Add": `Enter`
    - "Not Important", "Important", and "Remove": `Delete`
  - Availability of the shortcuts is communicated to assistive technologies via the `aria-keyshortcuts` property on the button elements.
  - Each shortcut is only captured when focus is in a context where it is relevant. For example, `Enter` performs an add only when focus is in the available options list, and `Delete` performs a remove only when focus is in the chosen options list.
  - Using a shortcut key intentionally places focus to optimize both screen reader and keyboard usability. For example, pressing `Alt` + `Up Arrow` in the "Important Features" list keeps focus on the option that is moved up, enabling all keyboard users to easily perform consecutive move operations for an option and screen reader users to hear the position of an option after it is moved. Similarly, pressing `Enter` in the available options list leaves focus in the available options list. If the option that had focus before the add operation is no longer present in the list, focus lands on the first of the subsequent options that is still present.
- In example 1, since there are four action buttons, a toolbar widget is used to group all the action buttons into a single tab stop.
- Live regions provide confirmation of completed actions.
- Because this listbox implementation is scrollable and manages which option is focused by [using aria-activedescendant](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_focus_activedescendant), the JavaScript must ensure the focused option is visible. So, when a keyboard or pointer event changes the option referenced by `aria-activedescendant`, if the referenced option is not fully visible, the JavaScript scrolls the listbox to position the option in view.
- To enhance perceivability when operating the listbox, visual keyboard focus and hover are styled using the CSS `:hover` and `:focus` pseudo-classes:
  - To help people with visual impairments identify the listbox as an interactive element, the cursor is changed to a pointer when hovering over the list.
  - To make it easier to distinguish the selected listbox option from other options, selection creates a 2 pixel border above and below the option.

#### Keyboard Support

The example listboxes on this page implement the following keyboard interface. Other variations and options for the keyboard interface are described in the [Keyboard Interaction section of the Listbox Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/listbox-pattern.html#keyboard_interaction).

**NOTE:** When visual focus is on an option in these implementations of listbox, DOM focus remains on the listbox element and the value of `aria-activedescendant` on the listbox refers to the descendant option that is visually indicated as focused. Where the following descriptions of keyboard commands mention focus, they are referring to the visual focus indicator, not DOM focus. For more information about this focus management technique, see [Managing Focus in Composites Using aria-activedescendant](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_focus_activedescendant).

| Key | Function |
| --- | --- |
| `Tab` | Moves focus into and out of the listbox. When the listbox receives focus, if none of the options are selected, the first option receives focus. Otherwise, the first selected option receives focus. |
| `Down Arrow` | Moves focus to the next option. In the example 1 single-select listboxes, also selects the focused option. |
| `Up Arrow` | Moves focus to the previous option. In the example 1 single-select listboxes, also selects the focused option. |
| `Home` | Moves focus to the first option. In the example 1 single-select listboxes, also selects the focused option. |
| `End` | Moves focus to the last option. In the example 1 single-select listboxes, also selects the focused option. |
| Printable Characters | Type a character: focus moves to the next item with a name that starts with the typed character. Type multiple characters in rapid succession: focus moves to the next item with a name that starts with the string of characters typed. |

##### Multiple selection keys supported in example 2

**NOTE:** The selection behavior demonstrated differs from the behavior provided by browsers for native HTML `<select multiple>` elements. The HTML select element behavior is to alter selection with unmodified up/down arrow keys, requiring the use of modifier keys to select multiple options. This example demonstrates the multiple selection interaction model recommended in the [Keyboard Interaction section of the Listbox Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/listbox-pattern.html#keyboard_interaction), which does not require the use of modifier keys.

| Key | Function |
| --- | --- |
| `Space` | changes the selection state of the focused option . |
| `Shift` + `Down Arrow` | Moves focus to and selects the next option. |
| `Shift` + `Up Arrow` | Moves focus to and selects the previous option. |
| `Control` + `Shift` + `Home` | Selects from the focused option to the beginning of the list. |
| `Control` + `Shift` + `End` | Selects from the focused option to the end of the list. |
| `Control` + `A` (All Platforms) `Command-A` (macOS) | Selects all options in the list. If all options are selected, unselects all options. |

#### Role, Property, State, and Tabindex Attributes

The example listboxes on this page implement the following ARIA roles, states, and properties. Information about other ways of applying ARIA roles, states, and properties is available in the [Roles, States, and Properties section of the Listbox Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/listbox-pattern.html#roles_states_properties).

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `listbox` |  | `ul` | Identifies the focusable element that has listbox behaviors and contains the listbox options. |
|  | `aria-labelledby="ID_REF"` | `ul` | Applied to the element with the listbox role, it refers to the span containing its label. |
|  | `tabindex="0"` | `ul` | Applied to the element with the listbox role, it puts the listbox in the tab sequence. |
|  | `aria-multiselectable="true"` | `ul` | **Used only in example 2.** Applied to the element with the listbox role, tells assistive technologies that the list supports multiple selection. The default value is false so it is not specified in example 1. |
|  | `aria-activedescendant="ID_REF"` | `ul` | When an option in the listbox is visually indicated as having keyboard focus, refers to that option. Enables assistive technologies to know which element the application regards as focused while DOM focus remains on the listbox element. When navigation keys, such as `Down Arrow`, are pressed, the JavaScript changes the value. When the listbox is empty, `aria-activedescendant=""`. For more information about this focus management technique, see [Managing Focus in Composites Using aria-activedescendant](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_focus_activedescendant). |
| `option` |  | `li` | Identifies each selectable element containing the name of an option. |
|  | `aria-selected="true"` | `li` | Applied to elements with role option that are visually styled as selected to inform assistive technologies that the options are selected. In example 1, the option with this attribute is always the same as the option that is referenced by aria-activedescendant because it is a single-select listbox where selection follows focus. In example 2, more than one option may be selected so the user can move focus among options without effecting which options have this attribute. Note that in example 2, the focus style and selection styles are distinctly different and independent. |
|  | `aria-selected="false"` | `li` | **Used only in example 2.** Applied to elements with role option that are **not** visually styled as selected to inform assistive technologies that the options are selectable but not selected. In example 1, this is unnecessary because the selection moves every time the focus moves. |
|  | `aria-hidden="true"` | `span` | Removes the character entities used for the check mark, left arrow and right arrow from the accessibility tree to prevent them from being included in the accessible name of an option or button. |

#### JavaScript and CSS Source Code

- CSS: [listbox.css](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/css/listbox.css)
- JavaScript: [listbox.js](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/js/listbox.js), [toolbar.js](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/js/toolbar.js), [listbox-rearrangeable.js](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/js/listbox-rearrangeable.js)

#### HTML Source Code

##### Example 1: Single-Select Listbox

To copy the following HTML code, please open it in CodePen.

```

```

##### Example 2: Multi-Select Listbox

To copy the following HTML code, please open it in CodePen.

```

```

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/listbox/examples/listbox-scrollable/ -->

### Scrollable Listbox Example

#### About This Example

The following example implementation of the [Listbox Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/listbox-pattern.html) demonstrates a scrollable single-select listbox widget. This widget is functionally similar to an HTML `select` input where the `size` attribute has a value greater than one.

Similar examples include:

- [Example Listboxes with Rearrangeable Options](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/listbox-rearrangeable.html): Examples of both single-select and multi-select listboxes with accompanying toolbars where options can be added, moved, and removed.
- [Listbox Example with Grouped Options](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/listbox-grouped.html): Single-select listbox with grouped options, similar to an HTML `select` with `optgroup` children.

#### Example

Choose your favorite transuranic element (actinide or transactinide).

Transuranium elements:

- None
- Neptunium
- Plutonium
- Americium
- Curium
- Berkelium
- Californium
- Einsteinium
- Fermium
- Mendelevium
- Nobelium
- Lawrencium
- Rutherfordium
- Dubnium
- Seaborgium
- Bohrium
- Hassium
- Meitnerium
- Darmstadtium
- Roentgenium
- Copernicium
- Nihonium
- Flerovium
- Moscovium
- Livermorium
- Tennessine
- Oganesson

#### Accessibility Features

- Because this listbox implementation is scrollable and manages which option is focused by [using aria-activedescendant](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_focus_activedescendant), the JavaScript must ensure the focused option is visible. So, when a keyboard or pointer event changes the option referenced by `aria-activedescendant`, if the referenced option is not fully visible, the JavaScript scrolls the listbox to position the option in view.
- To enhance perceivability when operating the listbox, visual keyboard focus and hover are styled using the CSS `:hover` and `:focus` pseudo-classes:
  - To help people with visual impairments identify the listbox as an interactive element, the cursor is changed to a pointer when hovering over the list.
  - To make it easier to distinguish the selected listbox option from other options, selection creates a 2 pixel border above and below the option.

#### Keyboard Support

The example listbox on this page implements the following keyboard interface. Other variations and options for the keyboard interface are described in the [Keyboard Interaction section of the Listbox Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/listbox-pattern.html#keyboard_interaction).

**NOTE:** When visual focus is on an option in this listbox implementation, DOM focus remains on the listbox element and the value of `aria-activedescendant` on the listbox refers to the descendant option that is visually indicated as focused. Where the following descriptions of keyboard commands mention focus, they are referring to the visual focus indicator, not DOM focus. For more information about this focus management technique, see [Managing Focus in Composites Using aria-activedescendant](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_focus_activedescendant).

| Key | Function |
| --- | --- |
| `Tab` | Moves focus into and out of the listbox. |
| `Down Arrow` | Moves focus to and selects the next option. |
| `Up Arrow` | Moves focus to and selects the previous option. |
| `Home` | Moves focus to and selects the first option. |
| `End` | Moves focus to and selects the last option. |
| Printable Characters | Type a character: focus moves to the next item with a name that starts with the typed character. Type multiple characters in rapid succession: focus moves to the next item with a name that starts with the string of characters typed. |

#### Role, Property, State, and Tabindex Attributes

The example listbox on this page implements the following ARIA roles, states, and properties. Information about other ways of applying ARIA roles, states, and properties is available in the [Roles, States, and Properties section of the Listbox Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/listbox-pattern.html#roles_states_properties).

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `listbox` |  | `ul` | Identifies the focusable element that has listbox behaviors and contains the listbox options. |
|  | `aria-labelledby="ID_REF"` | `ul` | Refers to the element containing the listbox label. |
|  | `tabindex="0"` | `ul` | Includes the listbox in the page tab sequence. |
|  | `aria-activedescendant="ID_REF"` | `ul` | When an option in the listbox is visually indicated as having keyboard focus, refers to that option. Enables assistive technologies to know which element the application regards as focused while DOM focus remains on the listbox element. When navigation keys, such as `Down Arrow`, are pressed, the JavaScript changes the value. For more information about this focus management technique, see [Managing Focus in Composites Using aria-activedescendant](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_focus_activedescendant). |
| `option` |  | `li` | Identifies each selectable element containing the name of an option. |
|  | `aria-selected="true"` | `li` | Indicates that the option is selected. Applied to the element with role option that is visually styled as selected. The option with this attribute is always the same as the option that is referenced by aria-activedescendant because it is a single-select listbox where selection follows focus. |
|  | `aria-hidden="true"` | `span` | Removes the character entity used for the check mark icon from the accessibility tree to prevent it from being included in the accessible name of the option. |

#### JavaScript and CSS Source Code

- CSS: [listbox.css](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/css/listbox.css)
- JavaScript: [listbox.js](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/js/listbox.js), [listbox-scrollable.js](https://www.w3.org/WAI/ARIA/apg/patterns/listbox/js/listbox-scrollable.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```
