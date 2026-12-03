## 7. *Accessibility Tree*

The [accessibility tree](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-tree) and the DOM tree are parallel structures. The [accessibility tree](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-tree) includes the user interface objects of the [user agent](https://infra.spec.whatwg.org/#user-agent) and the objects of the document. [Accessible objects](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessible-object) are created in the accessibility tree for every DOM element that should be exposed to an [assistive technology](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology), either because it might fire an accessibility [event](https://www.w3.org/TR/wai-aria-1.3/#dfn-event) or because it has a [property](https://www.w3.org/TR/wai-aria-1.3/#dfn-property), [relationship](https://www.w3.org/TR/wai-aria-1.3/#dfn-relationship) or feature which needs to be exposed.

### 7.1 Excluding Elements from the Accessibility Tree

The following [elements](https://dom.spec.whatwg.org/#concept-element) are not exposed via the [accessibility API](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-api) and user agents *MUST NOT* include them in the [accessibility tree](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-tree):

- Elements, including their descendent elements, that have host language semantics specifying that the element is not displayed, such as CSS `display:none`, `visibility:hidden`, or the HTML `hidden` attribute.
- Elements with [`none`](https://www.w3.org/TR/wai-aria-1.3/#none) or [`presentation`](https://www.w3.org/TR/wai-aria-1.3/#presentation) as the first role in the role attribute. However, their exclusion is conditional. In addition, the element's descendants and text content are generally included. These exceptions and conditions are documented in the [none (role)](https://www.w3.org/TR/wai-aria-1.3/#none) section.

If not already excluded from the accessibility tree per the above rules, user agents *SHOULD NOT* include the following elements in the accessibility tree:

- Elements, including their descendants, that have [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) set to `true`. In other words, `aria-hidden="true"` on a parent overrides `aria-hidden="false"` on descendants.
- Any descendants of elements that have the characteristic "[Children Presentational: True](https://www.w3.org/TR/wai-aria-1.3/#childrenArePresentational)" unless the descendant is not allowed to be presentational because it meets one of the conditions for exception described in [Presentational Roles Conflict Resolution](https://www.w3.org/TR/wai-aria-1.3/#conflict_resolution_presentation_none). However, the text content of any excluded descendants is included. Elements with the following roles have the characteristic "Children Presentational: True":
  - [`button`](https://www.w3.org/TR/wai-aria-1.3/#button)
  - [`checkbox`](https://www.w3.org/TR/wai-aria-1.3/#checkbox)
  - [`img`](https://www.w3.org/TR/wai-aria-1.3/#img)
  - [`menuitemcheckbox`](https://www.w3.org/TR/wai-aria-1.3/#menuitemcheckbox)
  - [`menuitemradio`](https://www.w3.org/TR/wai-aria-1.3/#menuitemradio)
  - [`meter`](https://www.w3.org/TR/wai-aria-1.3/#meter)
  - [`option`](https://www.w3.org/TR/wai-aria-1.3/#option)
  - [`progressbar`](https://www.w3.org/TR/wai-aria-1.3/#progressbar)
  - [`radio`](https://www.w3.org/TR/wai-aria-1.3/#radio)
  - [`scrollbar`](https://www.w3.org/TR/wai-aria-1.3/#scrollbar)
  - [`separator`](https://www.w3.org/TR/wai-aria-1.3/#separator)
  - [`slider`](https://www.w3.org/TR/wai-aria-1.3/#slider)
  - [`switch`](https://www.w3.org/TR/wai-aria-1.3/#switch)
  - [`tab`](https://www.w3.org/TR/wai-aria-1.3/#tab)

### 7.2 Including Elements in the Accessibility Tree

If not excluded from the accessibility tree per the rules above in [Excluding Elements in the Accessibility Tree](https://www.w3.org/TR/wai-aria-1.3/#tree_exclusion), user agents *MUST* provide an [accessible object](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessible-object) in the [accessibility tree](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-tree) for DOM [elements](https://dom.spec.whatwg.org/#concept-element) that meet any of the following criteria:

- Elements that are not [hidden](https://www.w3.org/TR/wai-aria-1.3/#dfn-hidden) and can fire an [accessibility API](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-api) [event](https://www.w3.org/TR/wai-aria-1.3/#dfn-event), including:
  - Elements that are currently focused, even if the element or one of its ancestor elements has its [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) attribute set to `true`.
  - Elements that are a valid target of an [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.3/#aria-activedescendant) attribute.
- Elements that have an explicit role or a global WAI-ARIA attribute and do not have [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) set to `true`. (See [Excluding Elements in the Accessibility Tree](https://www.w3.org/TR/wai-aria-1.3/#tree_exclusion) for additional guidance on [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden).)
- Elements that are not [hidden](https://www.w3.org/TR/wai-aria-1.3/#dfn-hidden) and have an ID that is referenced by another element via a WAI-ARIA property. Note Text equivalents for [hidden](https://www.w3.org/TR/wai-aria-1.3/#dfn-hidden) referenced objects can still be used in the [name and description computation](https://www.w3.org/TR/accname-1.2/#mapping_additional_nd) even when not included in the accessibility tree.

### 7.3 Relationships in the Accessibility Tree

The following terms are used to describe relationships between DOM elements.

The *accessibility children* of a DOM element are all of the children of that element's corresponding [accessible object](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessible-object) in the [accessibility tree](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-tree). In terms of the DOM, that includes the following (with exclusions listed blow):

- The DOM children of the [element](https://dom.spec.whatwg.org/#concept-element).
- All DOM descendants of the [element](https://dom.spec.whatwg.org/#concept-element) with only elements of role [`generic`](https://www.w3.org/TR/wai-aria-1.3/#generic) or [`none`](https://www.w3.org/TR/wai-aria-1.3/#none) intervening.
- All DOM elements specified via an [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) relationship to the element.
- All DOM descendants of an element with role [`generic`](https://www.w3.org/TR/wai-aria-1.3/#generic) or [`none`](https://www.w3.org/TR/wai-aria-1.3/#none) specified via [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) with only elements of role [`generic`](https://www.w3.org/TR/wai-aria-1.3/#generic) or [`none`](https://www.w3.org/TR/wai-aria-1.3/#none) intervening.

And excludes the following:

- All DOM elements that have no corresponding [accessible object](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessible-object) because they have been [excluded from the accessibility tree](https://www.w3.org/TR/wai-aria-1.3/#tree_exclusion).
- All DOM elements whose corresponding [accessible object](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessible-object) have been reparented in the [accessibility tree](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-tree) via [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns).

In the following example, the [`list`](https://www.w3.org/TR/wai-aria-1.3/#list) element has four accessibility children:

```
<div role="list" aria-owns="child3 child4">
  <div role="listitem">Accessibility Child 1</div>
  <div>
    <div role="listitem">Accessibility Child 2</div>
  </div>
</div>
<div id="child3" role="listitem">Accessibility Child 3</div>
<div id="child4">
  <div role="listitem">Accessibility Child 4</div>
</div>
```

In the following example, the first [`list`](https://www.w3.org/TR/wai-aria-1.3/#list) element has no accessibility children, where as the second [`list`](https://www.w3.org/TR/wai-aria-1.3/#list) element has one accessibility child, specifically the [`listitem`](https://www.w3.org/TR/wai-aria-1.3/#listitem) with ID value "reparented".

```
<div role="list">
  <div role="listitem" aria-hidden="true">Excluded element</div>
  <div role="listitem" id="reparented">Reparented element</div>
</div>
<div role="list" aria-owns="reparented"></div>
```

The *accessibility descendants* of a DOM element are all DOM elements which correspond to descendants of the corresponding [accessible object](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessible-object) in the [accessibility tree](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-tree).

The *accessibility parent* of a DOM element is the parent of the corresponding [accessible object](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessible-object) in the [accessibility tree](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-tree). In terms of the DOM, the accessibility parent is one of the following:

- The DOM parent of the [element](https://dom.spec.whatwg.org/#concept-element).
- The DOM ancestor of the [element](https://dom.spec.whatwg.org/#concept-element) with only elements of role [`generic`](https://www.w3.org/TR/wai-aria-1.3/#generic) or [`none`](https://www.w3.org/TR/wai-aria-1.3/#none) intervening.
- A DOM element with [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) set to the DOM ID of the DOM element in question.
- A DOM element with [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) set to the DOM ID of an ancestor of the DOM element in question, with only elements of role [`generic`](https://www.w3.org/TR/wai-aria-1.3/#generic) or [`none`](https://www.w3.org/TR/wai-aria-1.3/#none) intervening.

The following four examples all contain a [`listitem`](https://www.w3.org/TR/wai-aria-1.3/#listitem) element with an accessibility parent of role [`list`](https://www.w3.org/TR/wai-aria-1.3/#list):

```
<div role="list">
  <div role="listitem">The "list" is my accessibility parent.</div>
</div>
```

```
<div role="list">
  <div>
    <div role="listitem">The "list" is my accessibility parent.</div>
  </div>
</div>
```

```
<div role="list" aria-owns="child"></div>
<div id="child" role="listitem">The "list" is my accessibility parent.</div>
```

```
<div role="list" aria-owns="child"></div>
<div id="child">
  <div role="listitem">The "list" is my accessibility parent.</div>
</div>
```
