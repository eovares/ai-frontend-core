## 10. IDL Interface

Conforming user agents *MUST* implement the following IDL interface.

### 10.1 Interface Mixin *`ARIAMixin`*

```
WebIDLinterface mixin ARIAMixin {
	attribute DOMString? role;
	
	attribute DOMString? ariaAtomic;
	attribute DOMString? ariaAutoComplete;
	attribute DOMString? ariaBusy;
	attribute DOMString? ariaChecked;
	attribute DOMString? ariaColCount;
	attribute DOMString? ariaColIndex;
	
	attribute DOMString? ariaColSpan;
	
	attribute DOMString? ariaCurrent;
	
	
	
	attribute DOMString? ariaDisabled;
	
	attribute DOMString? ariaExpanded;
	
	attribute DOMString? ariaHasPopup;
	attribute DOMString? ariaHidden;
	attribute DOMString? ariaInvalid;
	attribute DOMString? ariaKeyShortcuts;
	attribute DOMString? ariaLabel;
	
	attribute DOMString? ariaLevel;
	attribute DOMString? ariaLive;
	attribute DOMString? ariaModal;
	attribute DOMString? ariaMultiLine;
	attribute DOMString? ariaMultiSelectable;
	attribute DOMString? ariaOrientation;
	
	attribute DOMString? ariaPlaceholder;
	attribute DOMString? ariaPosInSet;
	attribute DOMString? ariaPressed;
	attribute DOMString? ariaReadOnly;
	
	attribute DOMString? ariaRequired;
	attribute DOMString? ariaRoleDescription;
	attribute DOMString? ariaRowCount;
	attribute DOMString? ariaRowIndex;
	
	attribute DOMString? ariaRowSpan;
	attribute DOMString? ariaSelected;
	attribute DOMString? ariaSetSize;
	attribute DOMString? ariaSort;
	attribute DOMString? ariaValueMax;
	attribute DOMString? ariaValueMin;
	attribute DOMString? ariaValueNow;
	attribute DOMString? ariaValueText;
};
```

Interfaces that include `ARIAMixin` must provide the following algorithms:

- *`ARIAMixin` getter steps*, which take the host interface instance, IDL attribute name, and content attribute name, and must return a string value; and
- *`ARIAMixin` setter steps*, which take the host interface instance, IDL attribute name, content attribute name, and string value, and must return nothing.

For every IDL attribute `idlAttribute` defined in `ARIAMixin`, on getting, it must perform the following steps:

1. Let `contentAttribute` be the ARIA content attribute determined by looking up `idlAttribute` in the ARIA Attribute Correspondence table.
2. Return the result of running the [`ARIAMixin` getter steps](https://www.w3.org/TR/wai-aria-1.2/#dfn-ariamixin-getter-steps), given this, `idlAttribute`, and `contentAttribute`.

Similarly, on setting, it must perform the following steps:

1. Let `contentAttribute` be the ARIA content attribute determined by looking up `idlAttribute` in the ARIA Attribute Correspondence table.
2. Run the [`ARIAMixin` setter steps](https://www.w3.org/TR/wai-aria-1.2/#dfn-ariamixin-setter-steps), given this, `idlAttribute`, `contentAttribute`, and the given value.

Note

This very general framework is motivated by the desire for different host interfaces, such as `Element` and `ElementInternals`, to give these IDL attributes different behaviors. The alternative is requiring each host interface to duplicate the IDL attributes independently, so that they can specify independent behaviors, but that comes with a high risk of them getting out of sync.

### 10.2 ARIA Attribute Correspondence

The following table provides a correspondence between IDL attribute names and content attribute names, for use by `ARIAMixin`.

| IDL Attribute | Reflected ARIA Content Attribute |
| --- | --- |
| *`role`* | [role](https://www.w3.org/TR/wai-aria-1.2/#introroles) |
| *`ariaAtomic`* | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) |
| *`ariaAutoComplete`* | [`aria-autocomplete`](https://www.w3.org/TR/wai-aria-1.2/#aria-autocomplete) |
| *`ariaBusy`* | [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) |
| *`ariaChecked`* | [`aria-checked`](https://www.w3.org/TR/wai-aria-1.2/#aria-checked) |
| *`ariaColCount`* | [`aria-colcount`](https://www.w3.org/TR/wai-aria-1.2/#aria-colcount) |
| *`ariaColIndex`* | [`aria-colindex`](https://www.w3.org/TR/wai-aria-1.2/#aria-colindex) |
| *`ariaColSpan`* | [`aria-colspan`](https://www.w3.org/TR/wai-aria-1.2/#aria-colspan) |
| *`ariaCurrent`* | [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) |
| *`ariaDisabled`* | [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) |
| *`ariaExpanded`* | [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.2/#aria-expanded) |
| *`ariaHasPopup`* | [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) |
| *`ariaHidden`* | [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) |
| *`ariaInvalid`* | [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) |
| *`ariaKeyShortcuts`* | [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) |
| *`ariaLabel`* | [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) |
| *`ariaLevel`* | [`aria-level`](https://www.w3.org/TR/wai-aria-1.2/#aria-level) |
| *`ariaLive`* | [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) |
| *`ariaModal`* | [`aria-modal`](https://www.w3.org/TR/wai-aria-1.2/#aria-modal) |
| *`ariaMultiLine`* | [`aria-multiline`](https://www.w3.org/TR/wai-aria-1.2/#aria-multiline) |
| *`ariaMultiSelectable`* | [`aria-multiselectable`](https://www.w3.org/TR/wai-aria-1.2/#aria-multiselectable) |
| *`ariaOrientation`* | [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.2/#aria-orientation) |
| *`ariaPlaceholder`* | [`aria-placeholder`](https://www.w3.org/TR/wai-aria-1.2/#aria-placeholder) |
| *`ariaPosInSet`* | [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.2/#aria-posinset) |
| *`ariaPressed`* | [`aria-pressed`](https://www.w3.org/TR/wai-aria-1.2/#aria-pressed) |
| *`ariaReadOnly`* | [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.2/#aria-readonly) |
| *`ariaRequired`* | [`aria-required`](https://www.w3.org/TR/wai-aria-1.2/#aria-required) |
| *`ariaRoleDescription`* | [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| *`ariaRowCount`* | [`aria-rowcount`](https://www.w3.org/TR/wai-aria-1.2/#aria-rowcount) |
| *`ariaRowIndex`* | [`aria-rowindex`](https://www.w3.org/TR/wai-aria-1.2/#aria-rowindex) |
| *`ariaRowSpan`* | [`aria-rowspan`](https://www.w3.org/TR/wai-aria-1.2/#aria-rowspan) |
| *`ariaSelected`* | [`aria-selected`](https://www.w3.org/TR/wai-aria-1.2/#aria-selected) |
| *`ariaSetSize`* | [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.2/#aria-setsize) |
| *`ariaSort`* | [`aria-sort`](https://www.w3.org/TR/wai-aria-1.2/#aria-sort) |
| *`ariaValueMax`* | [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemax) |
| *`ariaValueMin`* | [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemin) |
| *`ariaValueNow`* | [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuenow) |
| *`ariaValueText`* | [`aria-valuetext`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuetext) |

Note

Note: Attributes [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) and [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) were deprecated in ARIA 1.1 and do not have corresponding IDL attributes.

#### 10.2.1 Disambiguation Pattern

*This section is non-normative.*

Though specification authors may make exceptions to this pattern, the following rules were used to disambiguate names and case of the IDL attributes listed above.

- Any attribute name referencing concepts that are combinations of two or more words (such as "described by") becomes a camel-cased IDL attribute capitalizing each word boundary. For example, [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) becomes `ariaDescribedBy` with both the D and B capitalized.
- Likewise, any attribute name referencing concepts that can be hyphenated (such as "multi-selectable") becomes a camel-cased IDL attribute capitalizing each hyphenation boundary. For example, the only valid spelling for "multi-selectable" is hyphenated, so [`aria-multiselectable`](https://www.w3.org/TR/wai-aria-1.2/#aria-multiselectable) becomes `ariaMultiSelectable` with both the M and S capitalized.
- When trusted dictionary sources list both hyphenated or non-hyphenated spellings (e.g. "multi-line" and "multiline" are both valid spellings) use the hyphenated version and apply the hyphenation rule above. For example, [`aria-multiline`](https://www.w3.org/TR/wai-aria-1.2/#aria-multiline) becomes `ariaMultiLine` with both the M and L capitalized.
- If all trusted dictionary sources list a single spelling of a compound word with no spaces or hyphens, only the first letter of the term is capitalized. For example, neither “place-holder” nor “place holder” are considered valid spellings of the term “placeholder,” so [`aria-placeholder`](https://www.w3.org/TR/wai-aria-1.2/#aria-placeholder) becomes `ariaPlaceholder` with only the P capitalized.
- There are currently no acronym-based ARIA attributes, but if future attributes include acronym usage, attempt to match existing DOM conventions (e.g. ID becomes Id).

#### 10.2.2 IDL Attribute Name Notes or Exceptions

*This section is non-normative.*

Any notes or exceptions for specific attribute names will be listed here.

- `ariaPosInSet`: The [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.2/#aria-posinset) attribute refers to an item's position in a set (two words: "in set") rather than the "inset" of an item from the beginning of the collection. Therefore the IDL attribute name is `ariaPosInSet` with the P, I, and second S capitalized, *not* `ariaPosInset`.

### 10.3 `ARIAMixin` Mixed in to `Element`

User agents *MUST* include `ARIAMixin` on `Element`:

```
WebIDLElement includes ARIAMixin;
```

For `Element`:

- The [`ARIAMixin` getter steps](https://www.w3.org/TR/wai-aria-1.2/#dfn-ariamixin-getter-steps) given `element`, `idlAttribute`, and `contentAttribute` are to return the result of the getter algorithm for `idlAttribute` [reflecting](https://html.spec.whatwg.org/multipage/common-dom-interfaces.html#reflect) `contentAttribute` on `element`.
- The [`ARIAMixin` setter steps](https://www.w3.org/TR/wai-aria-1.2/#dfn-ariamixin-setter-steps) given `element`, `idlAttribute`, `contentAttribute`, and `value` are to perform the setter algorithm for `idlAttribute` [reflecting](https://html.spec.whatwg.org/multipage/common-dom-interfaces.html#reflect) `contentAttribute` on `element`, given `value`.

Note

In practice, this means that, e.g., the `role` IDL on `Element` reflects the `role` content attribute; the `ariaValueMin` IDL attribute reflects the `aria-valuemin` content attribute; etc.

### 10.4 Example IDL Attribute Usage

*This section is non-normative.*

The primary purpose of ARIA IDL attribute reflection is to ease JavaScript-based manipulation of values. The following examples demonstrate its usage.

```
<div id="inaccessibleButton">
    <!-- Use semantic markup instead. This is just a retrofit example. -->
</div>
```

```
// Get a reference to the element.
let el = document.getElementById('inaccessibleButton');
el.tabIndex = 0; // Make it focusable.

// Set the role and label.
el.role = "button";
el.ariaLabel = "Edit";

// Get the role and label.
el.role; // Returns "button"
el.ariaLabel; // Returns "Edit"

// These are interchangeable with the more verbose setAttribute and getAttribute methods.
el.setAttribute("role", "button");
el.setAttribute("aria-label", "Edit");
el.getAttribute("role"); // Returns "button"
el.getAttribute("aria-label"); // Returns "Edit"

// Changes via either interface are reflected by the other.
el.setAttribute("aria-label", "Delete");
el.ariaLabel; // Returns "Delete"
el.ariaLabel = "Publish";
el.getAttribute("aria-label"); // Returns "Publish"
```
