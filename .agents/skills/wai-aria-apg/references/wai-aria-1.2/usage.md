## 4. Using WAI-ARIA

Complex web applications become inaccessible when [assistive technologies](https://www.w3.org/TR/wai-aria-1.2/#dfn-assistive-technology) cannot determine the [semantics](https://www.w3.org/TR/wai-aria-1.2/#dfn-semantics) behind portions of a document or when the user is unable to effectively navigate to all parts of it in a usable way (see [WAI-ARIA Authoring Practices](https://www.w3.org/WAI/ARIA/apg/)). WAI-ARIA divides the semantics into [roles](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) (the type defining a user interface element) and [states](https://www.w3.org/TR/wai-aria-1.2/#dfn-state) and [properties](https://www.w3.org/TR/wai-aria-1.2/#dfn-property) supported by the roles.

Authors need to associate [elements](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) in the document to a WAI-ARIA role and the appropriate states and properties (aria-* [attributes](https://www.w3.org/TR/wai-aria-1.2/#dfn-attribute)) during its life-cycle, unless the elements already have the appropriate [implicit WAI-ARIA semantics](https://www.w3.org/TR/wai-aria-1.2/#implicit_semantics) for states and properties. In these instances the equivalent host language states and properties take precedence to avoid a conflict while the role attribute will take precedence over the implicit role of the host language element.

### 4.1 WAI-ARIA Roles

A WAI-ARIA [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) is set on an [element](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) using a `role` [attribute](https://www.w3.org/TR/wai-aria-1.2/#dfn-attribute), similar to the `role` attribute defined in [Role Attribute](https://www.w3.org/TR/role-attribute/) [[ROLE-ATTRIBUTE](https://www.w3.org/TR/wai-aria-1.2/#bib-role-attribute)].

```
<li role="menuitem">Open file…</li>
```

The definition of each role in the model provides the following information :

- an informative description of the role;
- hierarchical information about related roles (e.g., a [`searchbox`](https://www.w3.org/TR/wai-aria-1.2/#searchbox) is a type of [`textbox`](https://www.w3.org/TR/wai-aria-1.2/#textbox));
- context of the role (e.g., a [`listitem`](https://www.w3.org/TR/wai-aria-1.2/#listitem) is contained inside a [`list`](https://www.w3.org/TR/wai-aria-1.2/#list));
- references to related concepts in other specifications;
- supported [states](https://www.w3.org/TR/wai-aria-1.2/#dfn-state) and [properties](https://www.w3.org/TR/wai-aria-1.2/#dfn-property) for each role (e.g., a [`checkbox`](https://www.w3.org/TR/wai-aria-1.2/#checkbox) supports being checked via [`aria-checked`](https://www.w3.org/TR/wai-aria-1.2/#aria-checked)).

Attaching a role gives [assistive technologies](https://www.w3.org/TR/wai-aria-1.2/#dfn-assistive-technology) information about how to handle each element. When WAI-ARIA roles override host language semantics, there are no changes in the DOM, only in the [accessibility tree](https://www.w3.org/TR/wai-aria-1.2/#dfn-accessibility-tree).

User agents *MUST* use the first token in the sequence of tokens in the `role` [attribute](https://www.w3.org/TR/wai-aria-1.2/#dfn-attribute) value that matches the name of any non-abstract WAI-ARIA [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role). The following steps will correctly identify the applicable WAI-ARIA role:

1. Use the rules of the host language to detect that an element has a role attribute and to identify the attribute value string for it.
2. Separate the attribute value string for that attribute into a sequence of whitespace-free substrings by separating on whitespace.
3. Compare the substrings to all the names of the non-abstract WAI-ARIA roles. Case-sensitivity of the comparison inherits from the case-sensitivity of the host language.
4. Use the first such substring in textual order that matches the name of a non-abstract WAI-ARIA role.

### 4.2 WAI-ARIA States and Properties

WAI-ARIA provides a collection of accessibility [states](https://www.w3.org/TR/wai-aria-1.2/#dfn-state) and [properties](https://www.w3.org/TR/wai-aria-1.2/#dfn-property) which are used to support platform [accessibility APIs](https://www.w3.org/TR/wai-aria-1.2/#dfn-accessibility-api) on various operating system platforms. [Assistive technologies](https://www.w3.org/TR/wai-aria-1.2/#dfn-assistive-technology) may access this information through an exposed [user agent](https://www.w3.org/TR/wai-aria-1.2/#dfn-user-agent) DOM or through a mapping to the platform accessibility API. When combined with [roles](https://www.w3.org/TR/wai-aria-1.2/#dfn-role), the user agent can supply the assistive technologies with user interface information to convey to the user at any time. Changes in states or properties will result in a notification to assistive technologies, which could alert the user that a change has occurred.

In the following example, a list item (`html:li`) has been used to create a checkable menu item, and JavaScript [events](https://www.w3.org/TR/wai-aria-1.2/#dfn-event) will capture mouse and keyboard events to toggle the value of [`aria-checked`](https://www.w3.org/TR/wai-aria-1.2/#aria-checked). A role is used to make the behavior of this simple [widget](https://www.w3.org/TR/wai-aria-1.2/#dfn-widget) known to the user agent. [Attributes](https://www.w3.org/TR/wai-aria-1.2/#dfn-attribute) that change with user actions (such as [`aria-checked`](https://www.w3.org/TR/wai-aria-1.2/#aria-checked)) are defined in the [states and properties](https://www.w3.org/TR/wai-aria-1.2/#states_and_properties) section.

```
<li role="menuitemcheckbox" aria-checked="true">Sort by Last Modified</li>
```

Some accessibility states, called *[managed states](https://www.w3.org/TR/wai-aria-1.2/#dfn-managed-state)*, are controlled by the user agent. Examples of managed state include keyboard focus and selection. Managed states often have corresponding CSS pseudo-classes (such as `:focus` and `::selection`) to define style changes. In contrast, the states in this specification are typically controlled by the author and are called *unmanaged states.* Some states are managed by the user agent, such as [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.2/#aria-posinset) and [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.2/#aria-setsize), but the author can override them if the DOM is incomplete and would cause the user agent calculation to be incorrect. User agents map both managed and unmanaged states to the platform accessibility APIs.

Most modern user agents support [CSS attribute selectors](https://www.w3.org/TR/css3-selectors/#attribute-selectors) ([[CSS3-SELECTORS](https://www.w3.org/TR/wai-aria-1.2/#bib-css3-selectors)]), and can allow the author to create UI changes based on WAI-ARIA attribute information, reducing the amount of scripts necessary to achieve equivalent functionality. In the following example, a CSS selector is used to determine whether or not the text is bold and an image of a check mark is shown, based on the value of the [`aria-checked`](https://www.w3.org/TR/wai-aria-1.2/#aria-checked) attribute.

```
[aria-checked="true"] { font-weight: bold; }
[aria-checked="true"]::before { background-image: url(checked.gif); }
```

If CSS is not used to toggle the visual representation of the check mark, the author could include additional markup and scripts to manage an image that represents whether or not the [`menuitemcheckbox`](https://www.w3.org/TR/wai-aria-1.2/#menuitemcheckbox) is checked.

```
<li role="menuitemcheckbox" aria-checked="true">
  <img src="checked.gif" role="presentation" alt="">
  <!-- note: additional scripts required to toggle image source -->
  Sort by Last Modified
</li>
```

### 4.3 Managing Focus and Supporting Keyboard Navigation

When using standard HTML interactive elements and simple WAI-ARIA [widgets](https://www.w3.org/TR/wai-aria-1.2/#dfn-widget), application developers can manipulate the tab order or associate keyboard shortcuts with elements in the document.

WAI-ARIA includes a number of "managing container" widgets, also known as "composite" widgets. When appropriate, the container is responsible for tracking the last descendant that was active (the default is usually the first item in the container). It is essential that a container maintain a usable and consistent strategy when focus leaves a container and is then later refocused. While there may be exceptions, it is recommended that when a previously focused container is refocused, the active descendant be the same element as the active descendant when the container was last focused. Exceptions include cases where the contents of a container widget have changed, and widgets like a menubar where the user expects to always return to the first item when focus leaves the menu bar. For example, if the second item of a tree group was the active descendant when the user tabbed out of the tree group, then the second item of the tree group remains the active descendant when the tree group gets focus again. The user may also activate the container by clicking on one of the descendants within it. When the container or its active descendant has focus, the user may navigate through the container by pressing additional keys, such as the arrow keys, to change the currently active descendant. Any additional press of the main navigation key (generally the `TAB` key) will move out of the container to the next widget.

Usable keyboard navigation in a rich internet application is different from the tabbing paradigm among interactive elements, such as links and form controls, in a static document. In rich internet applications, the user tabs to significantly complex [widgets](https://www.w3.org/TR/wai-aria-1.2/#dfn-widget), such as a menu or spreadsheet, and uses the arrow keys to navigate within the widget. The changes that WAI-ARIA introduces to keyboard navigation make this enhanced accessibility possible. In WAI-ARIA, any element can be keyboard focusable. In addition to host language mechanisms such as `tabindex`, [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) provides another mechanism for keyboard operation. Most other aspects of WAI-ARIA widget development depend on keyboard navigation functioning properly.

When implementing [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) as described below, the user agent keeps the DOM focus on the container element or on an input element that controls the container element. However, the user agent communicates [desktop focus events](https://www.w3.org/TR/wai-aria-1.2/#dfn-desktop-focus) and states to the assistive technology as if the element referenced by [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) has focus. User agents are not expected to validate that the active descendant is a descendant of the container element. It is the responsibility of the user agent to ensure that keyboard events are processed at the [element](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) that has DOM focus. Any keyboard events directed at the active descendant bubble up to the DOM element with focus for processing.

#### 4.3.1 Information for Authors

If the author removes the element with focus, the author *SHOULD* move focus to a logical element. Similarly, authors *SHOULD* not scroll the element with focus off screen unless the user performed a scrolling action.

Authors *SHOULD* ensure that all interactive [elements](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) are focusable and that all parts of composite widgets are either focusable or have a documented alternative method to achieve their function.

Authors *MUST* manage focus on the following container roles:

- [`grid`](https://www.w3.org/TR/wai-aria-1.2/#grid)
- [`listbox`](https://www.w3.org/TR/wai-aria-1.2/#listbox)
- [`menu`](https://www.w3.org/TR/wai-aria-1.2/#menu)
- [`menubar`](https://www.w3.org/TR/wai-aria-1.2/#menubar)
- [`radiogroup`](https://www.w3.org/TR/wai-aria-1.2/#radiogroup)
- [`tree`](https://www.w3.org/TR/wai-aria-1.2/#tree)
- [`treegrid`](https://www.w3.org/TR/wai-aria-1.2/#treegrid)
- [`tablist`](https://www.w3.org/TR/wai-aria-1.2/#tablist)

User agents that support WAI-ARIA expand the usage of host language mechanisms such as `tabindex`, `focus`, and `blur` to allow them on all [elements](https://www.w3.org/TR/wai-aria-1.2/#dfn-element). Where the host language supports it, authors *MAY* add any element such as a `div`, `span`, or `img` to the default tab order by setting `tabindex="0"`. In addition, any item with `tabindex` equal to a negative integer is focusable via script or a mouse click, but is not part of the default tab order. This is supported in both [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] and [[SVG2](https://www.w3.org/TR/wai-aria-1.2/#bib-svg2)].

Authors *MAY* use [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) to inform [assistive technologies](https://www.w3.org/TR/wai-aria-1.2/#dfn-assistive-technology) which descendant of a [`widget`](https://www.w3.org/TR/wai-aria-1.2/#widget) element is treated as having keyboard focus in the user interface if the role of the widget element supports `aria-activedescendant`. This is often a more convenient way of providing keyboard navigation within widgets, such as a [`listbox`](https://www.w3.org/TR/wai-aria-1.2/#listbox), where the widget occupies only one stop in the page `Tab` sequence and other keys, typically arrow keys, are used to focus elements inside the widget.

Typically, the author will use host language [semantics](https://www.w3.org/TR/wai-aria-1.2/#dfn-semantics) to put the widget in the `Tab` sequence (e.g., `tabindex="0"` in HTML) and `aria-activedescendant` to point to the ID of the currently active descendant. The author, not the user agent, is responsible for styling the currently active descendant to show it has keyboard focus. The author cannot use `:focus` to style the currently active descendant since the actual focus is on the container.

More information on managing focus can be found in the [Developing a Keyboard Interface](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/) section of the WAI-ARIA Authoring Practices.

#### 4.3.2 Information for User Agents

The user agent *MUST* do the following to implement [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant):

1. Implement the host language method for keyboard navigation so that widgets that support `aria-activedescendant` may be included in the tab order.
2. For platforms that expose [desktop focus](https://www.w3.org/TR/wai-aria-1.2/#dfn-desktop-focus) or [accessibility API](https://www.w3.org/TR/wai-aria-1.2/#dfn-accessibility-api) focus separately from DOM focus, do not expose the focused state in the accessibility API for any element when it has DOM focus and also has [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) which points to a valid [ID reference](https://www.w3.org/TR/wai-aria-1.2/#valuetype_idref).
3. When the [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) attribute changes on an element that currently has DOM focus, remove the focused state from the previously focused object and fire an accessibility API [desktop focus event](https://www.w3.org/TR/wai-aria-1.2/#dfn-desktop-focus) on the new element referenced by `aria-activedescendant`. If [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) is cleared or does not point to an element in the current document, fire a desktop focus event for the [object](https://www.w3.org/TR/wai-aria-1.2/#dfn-object) that had the attribute change.
4. Apply the following accessibility API states to any element with an ID attribute that can be referenced by an element with both an [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) attribute and has DOM focus. There are two ways an element can be referenced by [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant). One way is when it is [owned](https://www.w3.org/TR/wai-aria-1.2/#dfn-owned-element) by an element with [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) and the other is when it is [owned](https://www.w3.org/TR/wai-aria-1.2/#dfn-owned-element) by an element that is controlled by an element with role of [`combobox`](https://www.w3.org/TR/wai-aria-1.2/#combobox), [`textbox`](https://www.w3.org/TR/wai-aria-1.2/#textbox) or [`searchbox`](https://www.w3.org/TR/wai-aria-1.2/#searchbox) with an [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) attribute:
  1. Focusable, if the element also has a WAI-ARIA [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role). The element needs to be focusable because it could be referenced by the [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) attribute. Native elements that have no [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) attribute do not need to be checked; their native semantics determine the focusable state.
  2. Focused, whenever the element is the target of the [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) attribute and the element with the [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) attribute has DOM focus.

When an assistive technology uses its platform's accessibility API to request a change of focus, user agents *MUST* do the following:

1. Remove the platform's focused state from the previously focused object.
2. Set the DOM focus:
  1. If the [element](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) can take DOM focus, the [user agent](https://www.w3.org/TR/wai-aria-1.2/#dfn-user-agent) *MUST* set the DOM focus to it.
  2. Otherwise, if the current element has an ID and the ID is referenced by the [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) attribute of an element that is focusable, the user agent *MUST* set DOM focus to the element that has the [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) attribute. NoteAn element with an ID can be referenced when it is [owned](https://www.w3.org/TR/wai-aria-1.2/#dfn-owned-element) by a container element that has the [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) attribute or by a container element that is controlled by an element that has the [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) attribute (e.g. see [`combobox`](https://www.w3.org/TR/wai-aria-1.2/#combobox)). Otherwise the [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) attribute reference indicates an author error. NoteThe inability to set DOM focus to the containing element indicates an author error.
  3. Otherwise, the user agent *MAY* attempt to set DOM focus to the child element itself.
3. If the current element has an ID and is [owned](https://www.w3.org/TR/wai-aria-1.2/#dfn-owned-element) by either a container element with both an `aria-activedescendant` attribute and has DOM focus, or by a container element that is controlled by an element with both an [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) attribute and has DOM focus, the user agent *MUST* set the accessibility API focused state and fire an accessibility API focus [event](https://www.w3.org/TR/wai-aria-1.2/#dfn-event) on the element identified by the value of `aria-activedescendant`.
