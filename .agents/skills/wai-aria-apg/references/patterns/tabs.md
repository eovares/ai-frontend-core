<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/tabs/ -->

# Tabs Pattern

## About This Pattern

Tabs are a set of layered sections of content, known as tab panels, that display one panel of content at a time. Each tab panel has an associated tab element, that when activated, displays the panel. The list of tab elements is arranged along one edge of the currently displayed panel, most commonly the top edge.

Terms used to describe this design pattern include:

- **Tabs or Tabbed Interface**
  A set of tab elements and their associated tab panels.
- **Tab List**
  A set of tab elements contained in a [tablist](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/#tablist) element.
- **[tab](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/#tab)**
  An element in the tab list that serves as a label for one of the tab panels and can be activated to display that panel.
- **[tabpanel](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/#tabpanel)**
  The element that contains the content associated with a tab.

When a tabbed interface is initialized, one tab panel is displayed and its associated tab is styled to indicate that it is active. When the user activates one of the other tab elements, the previously displayed tab panel is hidden, the tab panel associated with the activated tab becomes visible, and the tab is considered "active".

## Examples

- [Tabs With Automatic Activation](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/examples/tabs-automatic.html): A tabs widget where tabs are automatically activated and their panel is displayed when they receive focus.
- [Tabs With Manual Activation](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/examples/tabs-manual.html): A tabs widget where users activate a tab and display its panel by pressing `Space` or `Enter`.

## Keyboard Interaction

For the tab list:

- `Tab`:
  - When focus moves into the tab list, places focus on the active `tab` element.
  - When the tab list contains the focus, moves focus to the next element in the page tab sequence outside the tablist, which is the tabpanel unless the first element containing meaningful content inside the tabpanel is focusable.
- When focus is on a tab element in a horizontal tab list:
  - `Left Arrow`: moves focus to the previous tab. If focus is on the first tab, moves focus to the last tab. Optionally, activates the newly focused tab (See note below).
  - `Right Arrow`: Moves focus to the next tab. If focus is on the last tab element, moves focus to the first tab. Optionally, activates the newly focused tab (See note below).
- When focus is on a tab in a tablist with either horizontal or vertical orientation:
  - `Space or Enter`: Activates the tab if it was not activated automatically on focus.
  - `Home` (Optional): Moves focus to the first tab. Optionally, activates the newly focused tab (See note below).
  - `End` (Optional): Moves focus to the last tab. Optionally, activates the newly focused tab (See note below).
  - `Shift` + `F10`: If the tab has an associated popup menu, opens the menu.
  - `Delete` (Optional): If deletion is allowed, deletes (closes) the current tab element and its associated tab panel, sets focus on the tab following the tab that was closed, and optionally activates the newly focused tab. If there is not a tab that followed the tab that was deleted, e.g., the deleted tab was the right-most tab in a left-to-right horizontal tab list, sets focus on and optionally activates the tab that preceded the deleted tab. If the application allows all tabs to be deleted, and the user deletes the last remaining tab in the tab list, the application moves focus to another element that provides a logical work flow. As an alternative to `Delete`, or in addition to supporting `Delete`, the delete function is available in a context menu.

### Note

1. It is recommended that tabs activate automatically when they receive focus as long as their associated tab panels are displayed without noticeable latency. This typically requires tab panel content to be preloaded. Otherwise, automatic activation slows focus movement, which significantly hampers users' ability to navigate efficiently across the tab list. For additional guidance, see [Deciding When to Make Selection Automatically Follow Focus](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/keyboard-interface-practice.html#kbd_selection_follows_focus).
2. When a tab list has its [aria-orientation](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/#aria-orientation) set to `vertical`:
  1. `Down Arrow` performs as `Right Arrow` is described above.
  2. `Up Arrow` performs as `Left Arrow` is described above.
3. If the tab list is horizontal, it does not listen for `Down Arrow` or `Up Arrow` so those keys can provide their normal browser scrolling functions even when focus is inside the tab list.
4. When the tabpanel does not contain any focusable elements or the first element with content is not focusable, the tabpanel should set `tabindex="0"` to include it in the tab sequence of the page.

## WAI-ARIA Roles, States, and Properties

- The element that serves as the container for the set of tabs has role [tablist](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/#tablist).
- Each element that serves as a tab has role [tab](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/#tab) and is contained within the element with role `tablist`.
- Each element that contains the content panel for a `tab` has role [tabpanel](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/#tabpanel).
- If the tab list has a visible label, the element with role `tablist` has [aria-labelledby](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/#aria-labelledby) set to a value that refers to the labelling element. Otherwise, the `tablist` element has a label provided by [aria-label](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/#aria-label).
- Each element with role `tab` has the property [aria-controls](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/#aria-controls) referring to its associated `tabpanel` element.
- The active `tab` element has the state [aria-selected](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/#aria-selected) set to `true` and all other `tab` elements have it set to `false`.
- Each element with role `tabpanel` has the property [aria-labelledby](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/#aria-labelledby) referring to its associated `tab` element.
- If a `tab` element has a popup menu, it has the property [aria-haspopup](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/#aria-haspopup) set to either `menu` or `true`.
- If the `tablist` element is vertically oriented, it has the property [aria-orientation](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/#aria-orientation) set to `vertical`. The default value of `aria-orientation` for a `tablist` element is `horizontal`.

---

## Pattern Examples

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/tabs/examples/tabs-actions/ -->

### Experimental Example of Tabs with Action Buttons

#### About This Experimental Example

This is an experimental implementation of the [draft specification of the aria-actions attribute](https://pr-preview.s3.amazonaws.com/w3c/aria/pull/1805.html#aria-actions). The `aria-actions` property enables an element to reference another interactive element that can be activated to perform an action on the referencing element. In this example, each tab element references a menu button that opens a menu of actions that apply to the referencing tab. The relationship provided by `aria-actions` enables an assistive technology to both communicate the availability of the action button and provide a command for activating the button while focus is on the tab.

The below example demonstrates a tabs widget that implements the [Tabs Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/tabs-pattern.html). In this example, a panel is displayed when users activate its tab with either `Space`, `Enter`, or a mouse click. So, for keyboard users, activating a tab requires two steps: 1) focus the tab, and 2) activate the tab. This two-step process is referred to as manual activation. Manual activation of tabs is recommended unless panels can be displayed instantly, i.e., all the panel content is present in the DOM. For additional guidance, see [Deciding When to Make Selection Automatically Follow Focus](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_selection_follows_focus).

This example also demonstrates how to provide buttons that provide contextual actions for the tab. Each tab has an associated context actions menu button. The menu button is referenced by `aria-actions`, which enables it to be activated by an assistive technology user while focus is on the tab.

Similar examples include:

- [Example of Tabs with Manual Activation](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/tabs-manual.html): A tabs widget where users activate a tab and display its panel by pressing `Space` or `Enter`.
- [Example of Tabs with Automatic Activation](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/tabs-automatic.html): A tabs widget where tabs are automatically activated and their panel is displayed when they receive focus.

#### Experimental Example

##### Interesting Sharks

Nurse shark

- Move tab forward
- Move tab backward
- Copy tab contents to clipboard
- Close tab

Basking shark

- Move tab forward
- Move tab backward
- Copy tab contents to clipboard
- Close tab

Whale shark

- Move tab forward
- Move tab backward
- Copy tab contents to clipboard
- Close tab

Goblin shark

- Move tab forward
- Move tab backward
- Copy tab contents to clipboard
- Close tab

The [nurse shark](https://en.wikipedia.org/wiki/Nurse_shark) (Ginglymostoma cirratum) is an elasmobranch fish in the family Ginglymostomatidae. The conservation status of the nurse shark is globally assessed as Vulnerable in the IUCN List of Threatened Species. They are considered to be a species of least concern in the United States and in The Bahamas, but considered to be near threatened in the western Atlantic Ocean because of their vulnerable status in South America and reported threats throughout many areas of Central America and the Caribbean. They are directly targeted in some fisheries and considered by-catch in others.

The [basking shark](https://en.wikipedia.org/wiki/Basking_shark) (Cetorhinus maximus) is the second-largest living shark and fish, after the whale shark. It is one of three plankton-eating shark species, along with the whale shark and megamouth shark. Typically, basking sharks reach 7.9 m (26 ft) in length. It is usually greyish-brown, with mottled skin, with the inside of the mouth being white in colour. The caudal fin has a strong lateral keel and a crescent shape. Other common names include bone shark, elephant shark, sailfish, and sunfish. In Orkney, it is called hoe-mother (contracted homer), meaning "the mother of the picked dogfish".

The [whale shark](https://en.wikipedia.org/wiki/Whale_shark) (Rhincodon typus) is a slow-moving, filter-feeding carpet shark and the largest known extant fish species. The largest confirmed individual had a length of 18.8 m (61.7 ft). The whale shark holds many records for size in the animal kingdom, most notably being by far the most massive living non-cetacean animal. It is the sole member of the genus Rhincodon and the only extant member of the family Rhincodontidae, which belongs to the subclass Elasmobranchii in the class Chondrichthyes. Before 1984 it was classified as Rhiniodon into Rhinodontidae.

The [goblin shark](https://en.wikipedia.org/wiki/Goblin_shark) (Mitsukurina owstoni) is a rare species of deep-sea shark. Sometimes called a "living fossil", it is the only extant representative of the family Mitsukurinidae, a lineage some 125 million years old. This pink-skinned animal has a distinctive profile with an elongated, flat snout, and highly protrusible jaws containing prominent nail-like teeth. It is usually between 3 and 4 m (10 and 13 ft) long when mature, though it can grow considerably larger such as one captured in 2000 that is thought to have measured 6 m (20 ft). Goblin sharks are benthopelagic creatures that inhabit upper continental slopes, submarine canyons, and seamounts throughout the world at depths greater than 100 m (330 ft), with adults found deeper than juveniles. Some researchers believe that these sharks could also dive to depths of up to 1,300 m (4,270 ft), for short periods of time.

#### Accessibility Features

- To ensure people who rely on browser or operating system high contrast settings can both distinguish the active (selected) tab from other tabs and perceive keyboard focus:
  - The active tab has a 2 pixel border on its left and right sides and a 4 pixel border on top, while the names of inactive tabs have 1 pixel borders. The active tab is also 4 pixels higher than the inactive tabs.
  - The focus ring is drawn with a CSS border on a child `span` element of the tab element. This focus span is separated from the tab border by 2 pixels of space to ensure focus and selection are separately perceivable. Note that when a tab element is focused, the outline of the tab element itself is set to 0 so that only one focus ring is displayed.
  - Because transparent borders are visible on some systems when high contrast settings are enabled, only the focused `span` element has a visible border. When `span` elements are not indicating focus, they have a 0-width border and additional padding equal in width to the border that is used to indicate focus.
- Note that since the first element in every `tabpanel` is a focusable element (i.e., a link), the `tabpanel` is **not** included in the page `Tab` sequence. To make it easy for screen reader users to navigate from a tab to the beginning of content in the active `tabpanel`, it is recommended that all `tabpanel` elements in a tab set are focusable if there are any panels in the set that contain content where the first element in the panel is not focusable.
- To ensure the tab content remains visible when the screen is magnified, the width of the tabs and tab panels are defined using a percentage of the screen width. As the page is magnified the height of the tab increases and the tab content re-flows to the new dimensions of the tab.

#### Keyboard Support

##### Tabs

| Key | Function |
| --- | --- |
| `Tab` | When focus moves into the `tablist`, moves focus to the active `tab`. When focus is on a `tab`, moves focus to its associated menu `button`. When focus is on a menu `button` associated with a `tab`: If the current focus precedes the active `tab` (is to the left in left-to-right layouts), moves focus to the active `tab`. Otherwise, moves focus to the first `a` element in the active `tabpanel`. |
| `Shift` + `Tab` | When focus moves from the active tab panel content into the `tablist`, moves focus to the menu `button` associated with the active `tab`. When focus is on a menu `button` associated with a `tab`, moves focus to the associated `tab`. When focus is on a `tab`: If the current focus follows the active `tab` (is to the right in left-to-right layouts), moves focus to the menu `button` associated with the active `tab`. Otherwise, moves focus to the first focusable element preceding the `tablist`. |
| `Enter` `Space` | When a tab has focus, activates the tab, causing its associated panel to be displayed. |
| `Right Arrow` | When a `tab` or its associated menu button have focus: Moves focus to the next `tab`. If focus is on the last `tab`, moves focus to the first `tab`. |
| `Left Arrow` | When a `tab` or its associated menu button have focus: Moves focus to the previous `tab`. If focus is on the first `tab`, moves focus to the last `tab`. |
| `Home` | When a `tab` has focus, moves focus to the first `tab`. |
| `End` | When a `tab` has focus, moves focus to the last `tab`. |

##### Menu Button

Keyboard support for each `tab`’s associated menu button is documented in [Menu Button Pattern](https://www.w3.org/WAI/ARIA/apg/menu-button/examples/menu-button-actions.html#kbd_label).

#### Role, Property, State, and Tabindex Attributes

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `tablist` |  | `div` | Indicates that the element serves as a container for a set of tabs. |
|  | `aria-labelledby="ID_REFERENCE"` | `div` | Provides a label that describes the purpose of the set of tabs. |
| `tab` |  | `button` | Indicates the element serves as a tab control. Provides a title for its associated `tabpanel`. |
|  | `aria-selected="true"` | `button` | Indicates the tab control is activated and its associated panel is displayed. Set when a user activates a tab. Does not change when focus moves in the `tablist`. |
|  | `aria-selected="false"` | `button` | Indicates the tab control is not active and its associated panel is **NOT** displayed. Set for all tab elements in the tab set except the active tab; the one associated with the currently displayed panel. |
|  | `tabindex="-1"` | `button` | Removes the element from the page `Tab` sequence. Set when a tab is not selected so that only the selected (active) tab is in the page `Tab` sequence. Since an HTML `button` element is used for the tab, it is not necessary to set `tabindex="0"` on the selected (active) tab element. This approach to managing focus is described in the section on [Managing Focus Within Components Using a Roving tabindex](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_roving_tabindex). |
|  | `aria-controls="ID_REFERENCE"` | `button` | Refers to the `tabpanel` element associated with the tab. |
|  | `aria-actions="ID_REFERENCE"` | `button` | Refers to the context actions menu `button` element associated with the tab. |
| `tabpanel` |  | `div` | Indicates the element serves as a container for tab panel content. Is hidden unless its associated `tab` control is activated. |
|  | `aria-labelledby="ID_REFERENCE"` | `div` | Refers to the `tab` element that controls the panel. Provides an accessible name for the tab panel. |

#### JavaScript and CSS Source Code

- CSS: [tabs-actions.css](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/css/tabs-actions.css)
- JavaScript: [tabs-actions.js](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/js/tabs-actions.js)
- JavaScript: [menu-button-actions.js](https://www.w3.org/WAI/ARIA/apg/menu-button/examples/js/menu-button-actions.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/tabs/examples/tabs-automatic/ -->

### Example of Tabs with Automatic Activation

#### About This Example

This example section demonstrates a tabs widget that implements the [Tabs Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/tabs-pattern.html). In this example, a tab is automatically activated and its associated panel is displayed when the tab receives focus. It is recommended that authors consider implementing automatic activation of tabs **only in** circumstances where panels can be displayed instantly, i.e., all panel content is present in the DOM. For additional guidance, see [Deciding When to Make Selection Automatically Follow Focus](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_selection_follows_focus).

Similar examples include:

- [Example of Tabs with Manual Activation](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/tabs-manual.html): A tabs widget where users activate a tab and display its panel by pressing `Space` or `Enter`.

#### Example

##### Danish Composers

Maria Ahlefeldt Carl Andersen Ida da Fonseca Peter Müller

Maria Theresia Ahlefeldt (16 January 1755 – 20 December 1810) was a Danish, (originally German), composer. She is known as the first female composer in Denmark. Maria Theresia composed music for several ballets, operas, and plays of the royal theatre. She was given good critic as a composer and described as a “virkelig Tonekunstnerinde” ('a True Artist of Music').

Carl Joachim Andersen (29 April 1847 – 7 May 1909) was a Danish flutist, conductor and composer born in Copenhagen, son of the flutist Christian Joachim Andersen. Both as a virtuoso and as composer of flute music, he is considered one of the best of his time. He was considered to be a tough leader and teacher and demanded as such a lot from his orchestras but through that style he reached a high level.

Ida Henriette da Fonseca (July 27, 1802 – July 6, 1858) was a Danish opera singer and composer. Ida Henriette da Fonseca was the daughter of Abraham da Fonseca (1776–1849) and Marie Sofie Kiærskou (1784–1863). She and her sister Emilie da Fonseca were students of Giuseppe Siboni, choir master of the Opera in Copenhagen. She was given a place at the royal Opera alongside her sister the same year she debuted in 1827.

Peter Erasmus Lange-Müller (1 December 1850 – 26 February 1926) was a Danish composer and pianist. His compositional style was influenced by Danish folk music and by the work of Robert Schumann; Johannes Brahms; and his Danish countrymen, including J.P.E. Hartmann.

#### Accessibility Features

- To make it easy for screen reader users to navigate from a tab to the beginning of content in the active `tabpanel`, the `tabpanel` element has `tabindex="0"` to include the panel in the page `Tab` sequence. It is recommended that all `tabpanel` elements in a tab set are focusable if there are any panels in the set that contain content where the first element in the panel is not focusable.
- To ensure people who rely on browser or operating system high contrast settings can both distinguish the active (selected) tab from other tabs and perceive keyboard focus:
  - The active tab has a 2 pixel border on its left and right sides and a 4 pixel border on top, while the names of inactive tabs have 1 pixel borders. The active tab is also 4 pixels higher than the inactive tabs.
  - The focus ring is drawn with a CSS border on a child `span` element of the tab element. This focus span is separated from the tab border by 2 pixels of space to ensure focus and selection are separately perceivable. Note that when a tab element is focused, the outline of the tab element itself is set to 0 so that only one focus ring is displayed.
  - Because transparent borders are visible on some systems when high contrast settings are enabled, only the focused `span` element has a visible border. When `span` elements are not indicating focus, they have a 0-width border and additional padding equal in width to the border that is used to indicate focus.
- To ensure the tab content remains visible when the screen is magnified, the width of the tabs and tab panels are defined using a percentage of the screen width. As the page is magnified the height of the tab increases and the tab content re-flows to the new dimensions of the tab.

#### Keyboard Support

| Key | Function |
| --- | --- |
| `Tab` | When focus moves into the tab list, places focus on the active `tab` element . When the tab list contains the focus, moves focus to the next element in the tab sequence, which is the `tabpanel` element. |
| `Right Arrow` | Moves focus to the next tab. If focus is on the last tab, moves focus to the first tab. Activates the newly focused tab. |
| `Left Arrow` | Moves focus to the previous tab. If focus is on the first tab, moves focus to the last tab. Activates the newly focused tab. |
| `Home` | Moves focus to the first tab and activates it. |
| `End` | Moves focus to the last tab and activates it. |

#### Role, Property, State, and Tabindex Attributes

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `tablist` |  | `div` | Indicates that the element serves as a container for a set of tabs. |
|  | `aria-labelledby="ID_REFERENCE"` | `div` | Provides a label that describes the purpose of the set of tabs. |
| `tab` |  | `button` | Indicates the element serves as a tab control. When focused, it is automatically activated, causing its associated `tabpanel` to be displayed. Provides a label for its associated `tabpanel`. |
|  | `aria-selected="true"` | `button` | Indicates the tab is selected and its associated tabpanel is displayed. Set when a tab receives focus. |
|  | `aria-selected="false"` | `button` | Indicates the tab is not selected and its associated tabpanel is **NOT** displayed. Set for all tab elements in the tab set except the tab that is selected. |
|  | `tabindex="-1"` | `button` | Removes the element from the page `Tab` sequence. Set when a tab is not selected so that only the selected tab is in the page `Tab` sequence. Since an HTML `button` element is used for the tab, it is not necessary to set `tabindex="0"` on the selected (active) tab element. This approach to managing focus is described in the section on [Managing Focus Within Components Using a Roving tabindex](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_roving_tabindex). |
|  | `aria-controls="ID_REFERENCE"` | `button` | Refers to the element with `role=tabpanel` associated with the tab. |
| `tabpanel` |  | `div` | Indicates the element serves as a container for tab panel content. Is hidden unless its associated `tab` control is activated. |
|  | `aria-labelledby="ID_REFERENCE"` | `div` | Refers to the `tab` element that controls the panel. Provides an accessible name for the tab panel. |
|  | `tabindex="0"` | `div` | Puts the tabpanel in the page `Tab` sequence. Facilitates navigation to panel content for assistive technology users. Focusable tabpanel elements are recommended if any panels in a set contain content where the first element in the panel is not focusable. |

#### JavaScript and CSS Source Code

- CSS: [tabs.css](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/css/tabs.css)
- JavaScript: [tabs-automatic.js](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/js/tabs-automatic.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/tabs/examples/tabs-manual/ -->

### Example of Tabs with Manual Activation

#### About This Example

The below example section demonstrates a tabs widget that implements the [Tabs Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/tabs-pattern.html). In this example, a panel is displayed when users activate its tab with either `Space`, `Enter`, or a mouse click. So, for keyboard users, activating a tab requires two steps: 1) focus the tab, and 2) activate the tab. This two-step process is referred to as manual activation. Manual activation of tabs is recommended unless panels can be displayed instantly, i.e., all the panel content is present in the DOM. For additional guidance, see [Deciding When to Make Selection Automatically Follow Focus](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_selection_follows_focus).

Similar examples include:

- [Example of Tabs with Automatic Activation](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/tabs-automatic.html): A tabs widget where tabs are automatically activated and their panel is displayed when they receive focus.

#### Example

##### Danish Composers

Maria Ahlefeldt Carl Andersen Ida da Fonseca Peter Müller

[Maria Theresia Ahlefeldt](https://en.wikipedia.org/wiki/Maria_Theresia_Ahlefeldt) (16 January 1755 – 20 December 1810) was a Danish, (originally German), composer. She is known as the first female composer in Denmark. Maria Theresia composed music for several ballets, operas, and plays of the royal theatre. She was given good critic as a composer and described as a “virkelig Tonekunstnerinde” ('a True Artist of Music').

[Carl Joachim Andersen](https://en.wikipedia.org/wiki/Joachim_Andersen_(composer)) (29 April 1847 – 7 May 1909) was a Danish flutist, conductor and composer born in Copenhagen, son of the flutist Christian Joachim Andersen. Both as a virtuoso and as composer of flute music, he is considered one of the best of his time. He was considered to be a tough leader and teacher and demanded as such a lot from his orchestras but through that style he reached a high level.

[Ida Henriette da Fonseca](https://en.wikipedia.org/wiki/Ida_Henriette_da_Fonseca) (July 27, 1802 – July 6, 1858) was a Danish opera singer and composer. Ida Henriette da Fonseca was the daughter of Abraham da Fonseca (1776–1849) and Marie Sofie Kiærskou (1784–1863). She and her sister Emilie da Fonseca were students of Giuseppe Siboni, choir master of the Opera in Copenhagen. She was given a place at the royal Opera alongside her sister the same year she debuted in 1827.

[Peter Erasmus Lange-Müller](https://en.wikipedia.org/wiki/Peter_Lange-M%C3%BCller) (1 December 1850 – 26 February 1926) was a Danish composer and pianist. His compositional style was influenced by Danish folk music and by the work of Robert Schumann; Johannes Brahms; and his Danish countrymen, including J.P.E. Hartmann.

#### Accessibility Features

- To ensure people who rely on browser or operating system high contrast settings can both distinguish the active (selected) tab from other tabs and perceive keyboard focus:
  - The active tab has a 2 pixel border on its left and right sides and a 4 pixel border on top, while the names of inactive tabs have 1 pixel borders. The active tab is also 4 pixels higher than the inactive tabs.
  - The focus ring is drawn with a CSS border on a child `span` element of the tab element. This focus span is separated from the tab border by 2 pixels of space to ensure focus and selection are separately perceivable. Note that when a tab element is focused, the outline of the tab element itself is set to 0 so that only one focus ring is displayed.
  - Because transparent borders are visible on some systems when high contrast settings are enabled, only the focused `span` element has a visible border. When `span` elements are not indicating focus, they have a 0-width border and additional padding equal in width to the border that is used to indicate focus.
- Note that since the first element in every `tabpanel` is a focusable element (i.e., a link), the `tabpanel` is **not** included in the page `Tab` sequence. To make it easy for screen reader users to navigate from a tab to the beginning of content in the active `tabpanel`, it is recommended that all `tabpanel` elements in a tab set are focusable if there are any panels in the set that contain content where the first element in the panel is not focusable.
- To ensure the tab content remains visible when the screen is magnified, the width of the tabs and tab panels are defined using a percentage of the screen width. As the page is magnified the height of the tab increases and the tab content re-flows to the new dimensions of the tab.

#### Keyboard Support

| Key | Function |
| --- | --- |
| `Tab` | When focus moves into the tab list, places focus on the active `tab` element. When the tab list contains the focus, moves focus to the next element in the tab sequence, which is the `a` element in `tabpanel`. |
| `Enter` `Space` | When a tab has focus, activates the tab, causing its associated panel to be displayed. |
| `Right Arrow` | When a tab has focus: Moves focus to the next tab. If focus is on the last tab, moves focus to the first tab. |
| `Left Arrow` | When a tab has focus: Moves focus to the previous tab. If focus is on the first tab, moves focus to the last tab. |
| `Home` | When a tab has focus, moves focus to the first tab. |
| `End` | When a tab has focus, moves focus to the last tab. |

#### Role, Property, State, and Tabindex Attributes

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `tablist` |  | `div` | Indicates that the element serves as a container for a set of tabs. |
|  | `aria-labelledby="ID_REFERENCE"` | `div` | Provides a label that describes the purpose of the set of tabs. |
| `tab` |  | `button` | Indicates the element serves as a tab control. Provides a title for its associated `tabpanel`. |
|  | `aria-selected="true"` | `button` | Indicates the tab control is activated and its associated panel is displayed. Set when a user activates a tab. Does not change when focus moves in the `tablist`. |
|  | `aria-selected="false"` | `button` | Indicates the tab control is not active and its associated panel is **NOT** displayed. Set for all tab elements in the tab set except the active tab; the one associated with the currently displayed panel. |
|  | `tabindex="-1"` | `button` | Removes the element from the page `Tab` sequence. Set when a tab is not selected so that only the selected (active) tab is in the page `Tab` sequence. Since an HTML `button` element is used for the tab, it is not necessary to set `tabindex="0"` on the selected (active) tab element. This approach to managing focus is described in the section on [Managing Focus Within Components Using a Roving tabindex](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_roving_tabindex). |
|  | `aria-controls="ID_REFERENCE"` | `button` | Refers to the `tabpanel` element associated with the tab. |
| `tabpanel` |  | `div` | Indicates the element serves as a container for tab panel content. Is hidden unless its associated `tab` control is activated. |
|  | `aria-labelledby="ID_REFERENCE"` | `div` | Refers to the `tab` element that controls the panel. Provides an accessible name for the tab panel. |

#### Assistive Technology Support

[Learn how to interpret and use assistive technology support data](https://www.w3.org/WAI/ARIA/about/at-support-tables/at-support-tables.html)

#### JavaScript and CSS Source Code

- CSS: [tabs.css](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/css/tabs.css)
- JavaScript: [tabs-manual.js](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/js/tabs-manual.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```
