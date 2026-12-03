## 7. Accessibility Tree

The [accessibility tree](https://www.w3.org/TR/wai-aria-1.2/#dfn-accessibility-tree) and the DOM tree are parallel structures. The [accessibility tree](https://www.w3.org/TR/wai-aria-1.2/#dfn-accessibility-tree) includes the user interface objects of the [user agent](https://www.w3.org/TR/wai-aria-1.2/#dfn-user-agent) and the objects of the document. [Accessible objects](https://www.w3.org/TR/wai-aria-1.2/#dfn-accessible-object) are created in the accessibility tree for every DOM element that should be exposed to an [assistive technology](https://www.w3.org/TR/wai-aria-1.2/#dfn-assistive-technology), either because it may fire an accessibility [event](https://www.w3.org/TR/wai-aria-1.2/#dfn-event) or because it has a [property](https://www.w3.org/TR/wai-aria-1.2/#dfn-property), [relationship](https://www.w3.org/TR/wai-aria-1.2/#dfn-relationship) or feature which needs to be exposed.

### 7.1 Excluding Elements from the Accessibility Tree

The following [elements](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) are not exposed via the [accessibility API](https://www.w3.org/TR/wai-aria-1.2/#dfn-accessibility-api) and user agents *MUST NOT* include them in the [accessibility tree](https://www.w3.org/TR/wai-aria-1.2/#dfn-accessibility-tree):

- Elements, including their descendent elements, that have host language semantics specifying that the element is not displayed, such as CSS `display:none`, `visibility:hidden`, or the HTML `hidden` attribute.
- Elements with [`none`](https://www.w3.org/TR/wai-aria-1.2/#none) or [`presentation`](https://www.w3.org/TR/wai-aria-1.2/#presentation) as the first role in the role attribute. However, their exclusion is conditional. In addition, the element's descendants and text content are generally included. These exceptions and conditions are documented in the [presentation (role)](https://www.w3.org/TR/wai-aria-1.2/#presentation) section.

If not already excluded from the accessibility tree per the above rules, user agents *SHOULD NOT* include the following elements in the accessibility tree:

- Elements, including their descendants, that have [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) set to `true`. In other words, `aria-hidden="true"` on a parent overrides `aria-hidden="false"` on descendants.
- Any descendants of elements that have the characteristic "[Children Presentational: True](https://www.w3.org/TR/wai-aria-1.2/#childrenArePresentational)" unless the descendant is not allowed to be presentational because it meets one of the conditions for exception described in [Presentational Roles Conflict Resolution](https://www.w3.org/TR/wai-aria-1.2/#conflict_resolution_presentation_none). However, the text content of any excluded descendants is included. Elements with the following roles have the characteristic "Children Presentational: True":
  - [`button`](https://www.w3.org/TR/wai-aria-1.2/#button)
  - [`checkbox`](https://www.w3.org/TR/wai-aria-1.2/#checkbox)
  - [`img`](https://www.w3.org/TR/wai-aria-1.2/#img)
  - [`menuitemcheckbox`](https://www.w3.org/TR/wai-aria-1.2/#menuitemcheckbox)
  - [`menuitemradio`](https://www.w3.org/TR/wai-aria-1.2/#menuitemradio)
  - [`meter`](https://www.w3.org/TR/wai-aria-1.2/#meter)
  - [`option`](https://www.w3.org/TR/wai-aria-1.2/#option)
  - [`progressbar`](https://www.w3.org/TR/wai-aria-1.2/#progressbar)
  - [`radio`](https://www.w3.org/TR/wai-aria-1.2/#radio)
  - [`scrollbar`](https://www.w3.org/TR/wai-aria-1.2/#scrollbar)
  - [`separator`](https://www.w3.org/TR/wai-aria-1.2/#separator)
  - [`slider`](https://www.w3.org/TR/wai-aria-1.2/#slider)
  - [`switch`](https://www.w3.org/TR/wai-aria-1.2/#switch)
  - [`tab`](https://www.w3.org/TR/wai-aria-1.2/#tab)

### 7.2 Including Elements in the Accessibility Tree

If not excluded from or marked as hidden in the accessibility tree per the rules above in [Excluding Elements in the Accessibility Tree](https://www.w3.org/TR/wai-aria-1.2/#tree_exclusion), user agents *MUST* provide an [accessible object](https://www.w3.org/TR/wai-aria-1.2/#dfn-accessible-object) in the [accessibility tree](https://www.w3.org/TR/wai-aria-1.2/#dfn-accessibility-tree) for DOM [elements](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) that meet any of the following criteria:

- Elements that are not [hidden](https://www.w3.org/TR/wai-aria-1.2/#dfn-hidden) and may fire an [accessibility API](https://www.w3.org/TR/wai-aria-1.2/#dfn-accessibility-api) [event](https://www.w3.org/TR/wai-aria-1.2/#dfn-event), including:
  - Elements that are currently focused, even if the element or one of its ancestor elements has its [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) attribute set to `true`.
  - Elements that are a valid target of an [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) attribute.
- Elements that have an explicit role or a global WAI-ARIA attribute and do not have [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) set to `true`. (See [Excluding Elements in the Accessibility Tree](https://www.w3.org/TR/wai-aria-1.2/#tree_exclusion) for additional guidance on [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden).)
- Elements that are not [hidden](https://www.w3.org/TR/wai-aria-1.2/#dfn-hidden) and have an ID that is referenced by another element via a WAI-ARIA property. NoteText equivalents for hidden referenced objects may still be used in the [name and description computation](https://www.w3.org/TR/accname-1.2/#mapping_additional_nd) even when not included in the accessibility tree.
