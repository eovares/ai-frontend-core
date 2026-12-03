## 10. IDL Interfaces

Conforming user agents *MUST* implement the following IDL interfaces.

### 10.1 Interface Mixin *`ARIAMixin`*

```
WebIDLinterface mixin ARIAMixin {
	[CEReactions, Reflect] attribute DOMString? role;
	[CEReactions, Reflect="aria-activedescendant"] attribute Element? ariaActiveDescendantElement;
	[CEReactions, Reflect="aria-atomic"] attribute DOMString? ariaAtomic;
	[CEReactions, Reflect="aria-autocomplete"] attribute DOMString? ariaAutoComplete;
	[CEReactions, Reflect="aria-braillelabel"] attribute DOMString? ariaBrailleLabel;
	[CEReactions, Reflect="aria-brailleroledescription"] attribute DOMString? ariaBrailleRoleDescription;
	[CEReactions, Reflect="aria-busy"] attribute DOMString? ariaBusy;
	[CEReactions, Reflect="aria-checked"] attribute DOMString? ariaChecked;
	[CEReactions, Reflect="aria-colcount"] attribute DOMString? ariaColCount;
	[CEReactions, Reflect="aria-colindex"] attribute DOMString? ariaColIndex;
	[CEReactions, Reflect="aria-colindextext"] attribute DOMString? ariaColIndexText;
	[CEReactions, Reflect="aria-colspan"] attribute DOMString? ariaColSpan;
	[CEReactions, Reflect="aria-controls"] attribute FrozenArray<Element>? ariaControlsElements;
	[CEReactions, Reflect="aria-current"] attribute DOMString? ariaCurrent;
	[CEReactions, Reflect="aria-describedby"] attribute FrozenArray<Element>? ariaDescribedByElements;
	[CEReactions, Reflect="aria-description"] attribute DOMString? ariaDescription;
	[CEReactions, Reflect="aria-details"] attribute FrozenArray<Element>? ariaDetailsElements;
	[CEReactions, Reflect="aria-disabled"] attribute DOMString? ariaDisabled;
	[CEReactions, Reflect="aria-errormessage"] attribute FrozenArray<Element>? ariaErrorMessageElements;
	[CEReactions, Reflect="aria-expanded"] attribute DOMString? ariaExpanded;
	[CEReactions, Reflect="aria-flowto"] attribute FrozenArray<Element>? ariaFlowToElements;
	[CEReactions, Reflect="aria-haspopup"] attribute DOMString? ariaHasPopup;
	[CEReactions, Reflect="aria-hidden"] attribute DOMString? ariaHidden;
	[CEReactions, Reflect="aria-invalid"] attribute DOMString? ariaInvalid;
	[CEReactions, Reflect="aria-keyshortcuts"] attribute DOMString? ariaKeyShortcuts;
	[CEReactions, Reflect="aria-label"] attribute DOMString? ariaLabel;
	[CEReactions, Reflect="aria-labelledby"] attribute FrozenArray<Element>? ariaLabelledByElements;
	[CEReactions, Reflect="aria-level"] attribute DOMString? ariaLevel;
	[CEReactions, Reflect="aria-live"] attribute DOMString? ariaLive;
	[CEReactions, Reflect="aria-modal"] attribute DOMString? ariaModal;
	[CEReactions, Reflect="aria-multiline"] attribute DOMString? ariaMultiLine;
	[CEReactions, Reflect="aria-multiselectable"] attribute DOMString? ariaMultiSelectable;
	[CEReactions, Reflect="aria-orientation"] attribute DOMString? ariaOrientation;
	[CEReactions, Reflect="aria-owns"] attribute FrozenArray<Element>? ariaOwnsElements;
	[CEReactions, Reflect="aria-placeholder"] attribute DOMString? ariaPlaceholder;
	[CEReactions, Reflect="aria-posinset"] attribute DOMString? ariaPosInSet;
	[CEReactions, Reflect="aria-pressed"] attribute DOMString? ariaPressed;
	[CEReactions, Reflect="aria-readonly"] attribute DOMString? ariaReadOnly;
	[CEReactions, Reflect="aria-relevant"] attribute DOMString? ariaRelevant;
	[CEReactions, Reflect="aria-required"] attribute DOMString? ariaRequired;
	[CEReactions, Reflect="aria-roledescription"] attribute DOMString? ariaRoleDescription;
	[CEReactions, Reflect="aria-rowcount"] attribute DOMString? ariaRowCount;
	[CEReactions, Reflect="aria-rowindex"] attribute DOMString? ariaRowIndex;
	[CEReactions, Reflect="aria-rowindextext"] attribute DOMString? ariaRowIndexText;
	[CEReactions, Reflect="aria-rowspan"] attribute DOMString? ariaRowSpan;
	[CEReactions, Reflect="aria-selected"] attribute DOMString? ariaSelected;
	[CEReactions, Reflect="aria-setsize"] attribute DOMString? ariaSetSize;
	[CEReactions, Reflect="aria-sort"] attribute DOMString? ariaSort;
	[CEReactions, Reflect="aria-valuemax"] attribute DOMString? ariaValueMax;
	[CEReactions, Reflect="aria-valuemin"] attribute DOMString? ariaValueMin;
	[CEReactions, Reflect="aria-valuenow"] attribute DOMString? ariaValueNow;
	[CEReactions, Reflect="aria-valuetext"] attribute DOMString? ariaValueText;
   };
   Element includes ARIAMixin;
```

### 10.2 Interface Mixin *`ARIANotifyMixin`*

```
WebIDLenum AriaNotifyPriority { "normal", "high" };

dictionary AriaNotificationOptions {
  AriaNotifyPriority priority = "normal";
};
interface mixin ARIANotifyMixin {
  undefined ariaNotify(DOMString announcement, optional AriaNotificationOptions options = {});
};
Element includes ARIANotifyMixin;
Document includes ARIANotifyMixin;
```

The User Agent processing steps for the `ariaNotify(announcement, options)` method are:

1. If the document is not [allowed to use](https://html.spec.whatwg.org/multipage/iframe-embed-object.html#allowed-to-use) the feature identified by [`"aria-notify"`](https://www.w3.org/TR/wai-aria-1.3/#dfn-aria-notify) abort these steps.
2. Let `node` be `this`.
3. Let `priority` be `options`["`priority`"].
4. If `node` is [excluded from the accessibility tree](https://www.w3.org/TR/wai-aria-1.3/#tree_exclusion), then abort these steps.
5. Run the [aria notify steps](https://www.w3.org/TR/core-aam-1.2/#arianotify) given `node`, `announcement`, and `priority`.

#### 10.2.1 Permissions Policy Integration

This specification defines a [policy-controlled feature](https://www.w3.org/TR/permissions-policy-1/#policy-controlled-feature) identified by the string `"aria-notify"`. It has a [default allowlist](https://www.w3.org/TR/permissions-policy-1/#policy-controlled-feature-default-allowlist) of `"*"`.

Note

When disabled in a document, any notifications applied using `ariaNotify` within that document will not be sent.

### 10.3 ARIA Attribute Correspondence

The following table provides a correspondence between IDL attribute names and content attribute names, for use by `ARIAMixin`. It also lists their correspondence to value type for informative purposes.

| IDL Attribute | Reflected ARIA Content Attribute | Value type (non-normative) |
| --- | --- | --- |
| *`role`* | [role](https://www.w3.org/TR/wai-aria-1.3/#introroles) | [token list](https://www.w3.org/TR/wai-aria-1.3/#valuetype_token_list) |
| *`ariaActiveDescendantElement`* | [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.3/#aria-activedescendant) | [ID reference list](https://www.w3.org/TR/wai-aria-1.3/#valuetype_idref_list) |
| *`ariaAtomic`* | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) | [true/false](https://www.w3.org/TR/wai-aria-1.3/#valuetype_true-false) |
| *`ariaAutoComplete`* | [`aria-autocomplete`](https://www.w3.org/TR/wai-aria-1.3/#aria-autocomplete) | [token](https://www.w3.org/TR/wai-aria-1.3/#valuetype_token) |
| *`ariaBrailleLabel`* | [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) | [string](https://www.w3.org/TR/wai-aria-1.3/#valuetype_string) |
| *`ariaBrailleRoleDescription`* | [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) | [string](https://www.w3.org/TR/wai-aria-1.3/#valuetype_string) |
| *`ariaBusy`* | [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) | [true/false](https://www.w3.org/TR/wai-aria-1.3/#valuetype_true-false) |
| *`ariaChecked`* | [`aria-checked`](https://www.w3.org/TR/wai-aria-1.3/#aria-checked) | [tristate](https://www.w3.org/TR/wai-aria-1.3/#valuetype_tristate) |
| *`ariaColCount`* | [`aria-colcount`](https://www.w3.org/TR/wai-aria-1.3/#aria-colcount) | [integer](https://www.w3.org/TR/wai-aria-1.3/#valuetype_integer) |
| *`ariaColIndex`* | [`aria-colindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-colindex) | [integer](https://www.w3.org/TR/wai-aria-1.3/#valuetype_integer) |
| *`ariaColIndexText`* | [`aria-colindextext`](https://www.w3.org/TR/wai-aria-1.3/#aria-colindextext) | [string](https://www.w3.org/TR/wai-aria-1.3/#valuetype_string) |
| *`ariaColSpan`* | [`aria-colspan`](https://www.w3.org/TR/wai-aria-1.3/#aria-colspan) | [integer](https://www.w3.org/TR/wai-aria-1.3/#valuetype_integer) |
| *`ariaControlsElements`* | [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) | [ID reference list](https://www.w3.org/TR/wai-aria-1.3/#valuetype_idref_list) |
| *`ariaCurrent`* | [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) | [token](https://www.w3.org/TR/wai-aria-1.3/#valuetype_token) |
| *`ariaDescribedByElements`* | [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) | [ID reference list](https://www.w3.org/TR/wai-aria-1.3/#valuetype_idref_list) |
| *`ariaDescription`* | [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) | [string](https://www.w3.org/TR/wai-aria-1.3/#valuetype_string) |
| *`ariaDetailsElements`* | [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) | [ID reference list](https://www.w3.org/TR/wai-aria-1.3/#valuetype_idref_list) |
| *`ariaDisabled`* | [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) | [true/false](https://www.w3.org/TR/wai-aria-1.3/#valuetype_true-false) |
| *`ariaErrorMessageElements`* | [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) | [ID reference list](https://www.w3.org/TR/wai-aria-1.3/#valuetype_idref_list) |
| *`ariaExpanded`* | [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.3/#aria-expanded) | [true/false/undefined](https://www.w3.org/TR/wai-aria-1.3/#valuetype_true-false-undefined) |
| *`ariaFlowToElements`* | [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) | [ID reference list](https://www.w3.org/TR/wai-aria-1.3/#valuetype_idref_list) |
| *`ariaHasPopup`* | [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) | [token](https://www.w3.org/TR/wai-aria-1.3/#valuetype_token) |
| *`ariaHidden`* | [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) | [true/false/undefined](https://www.w3.org/TR/wai-aria-1.3/#valuetype_true-false-undefined) |
| *`ariaInvalid`* | [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) | [token](https://www.w3.org/TR/wai-aria-1.3/#valuetype_token) |
| *`ariaKeyShortcuts`* | [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) | [string](https://www.w3.org/TR/wai-aria-1.3/#valuetype_string) |
| *`ariaLabel`* | [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) | [string](https://www.w3.org/TR/wai-aria-1.3/#valuetype_string) |
| *`ariaLabelledByElements`* | [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) | [ID reference list](https://www.w3.org/TR/wai-aria-1.3/#valuetype_idref_list) |
| *`ariaLevel`* | [`aria-level`](https://www.w3.org/TR/wai-aria-1.3/#aria-level) | [integer](https://www.w3.org/TR/wai-aria-1.3/#valuetype_integer) |
| *`ariaLive`* | [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) | [token](https://www.w3.org/TR/wai-aria-1.3/#valuetype_token) |
| *`ariaModal`* | [`aria-modal`](https://www.w3.org/TR/wai-aria-1.3/#aria-modal) | [true/false](https://www.w3.org/TR/wai-aria-1.3/#valuetype_true-false) |
| *`ariaMultiLine`* | [`aria-multiline`](https://www.w3.org/TR/wai-aria-1.3/#aria-multiline) | [true/false](https://www.w3.org/TR/wai-aria-1.3/#valuetype_true-false) |
| *`ariaMultiSelectable`* | [`aria-multiselectable`](https://www.w3.org/TR/wai-aria-1.3/#aria-multiselectable) | [true/false](https://www.w3.org/TR/wai-aria-1.3/#valuetype_true-false) |
| *`ariaOrientation`* | [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.3/#aria-orientation) | [token](https://www.w3.org/TR/wai-aria-1.3/#valuetype_token) |
| *`ariaOwnsElements`* | [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) | [ID reference list](https://www.w3.org/TR/wai-aria-1.3/#valuetype_idref_list) |
| *`ariaPlaceholder`* | [`aria-placeholder`](https://www.w3.org/TR/wai-aria-1.3/#aria-placeholder) | [string](https://www.w3.org/TR/wai-aria-1.3/#valuetype_string) |
| *`ariaPosInSet`* | [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.3/#aria-posinset) | [integer](https://www.w3.org/TR/wai-aria-1.3/#valuetype_integer) |
| *`ariaPressed`* | [`aria-pressed`](https://www.w3.org/TR/wai-aria-1.3/#aria-pressed) | [tristate](https://www.w3.org/TR/wai-aria-1.3/#valuetype_tristate) |
| *`ariaReadOnly`* | [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.3/#aria-readonly) | [true/false](https://www.w3.org/TR/wai-aria-1.3/#valuetype_true-false) |
| *`ariaRelevant`* | [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) | [token list](https://www.w3.org/TR/wai-aria-1.3/#valuetype_token_list) |
| *`ariaRequired`* | [`aria-required`](https://www.w3.org/TR/wai-aria-1.3/#aria-required) | [true/false](https://www.w3.org/TR/wai-aria-1.3/#valuetype_true-false) |
| *`ariaRoleDescription`* | [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) | [string](https://www.w3.org/TR/wai-aria-1.3/#valuetype_string) |
| *`ariaRowCount`* | [`aria-rowcount`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowcount) | [integer](https://www.w3.org/TR/wai-aria-1.3/#valuetype_integer) |
| *`ariaRowIndex`* | [`aria-rowindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowindex) | [integer](https://www.w3.org/TR/wai-aria-1.3/#valuetype_integer) |
| *`ariaRowIndexText`* | [`aria-rowindextext`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowindextext) | [string](https://www.w3.org/TR/wai-aria-1.3/#valuetype_string) |
| *`ariaRowSpan`* | [`aria-rowspan`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowspan) | [integer](https://www.w3.org/TR/wai-aria-1.3/#valuetype_integer) |
| *`ariaSelected`* | [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected) | [true/false/undefined](https://www.w3.org/TR/wai-aria-1.3/#valuetype_true-false-undefined) |
| *`ariaSetSize`* | [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.3/#aria-setsize) | [integer](https://www.w3.org/TR/wai-aria-1.3/#valuetype_integer) |
| *`ariaSort`* | [`aria-sort`](https://www.w3.org/TR/wai-aria-1.3/#aria-sort) | [token](https://www.w3.org/TR/wai-aria-1.3/#valuetype_token) |
| *`ariaValueMax`* | [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemax) | [number](https://www.w3.org/TR/wai-aria-1.3/#valuetype_number) |
| *`ariaValueMin`* | [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemin) | [number](https://www.w3.org/TR/wai-aria-1.3/#valuetype_number) |
| *`ariaValueNow`* | [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuenow) | [number](https://www.w3.org/TR/wai-aria-1.3/#valuetype_number) |
| *`ariaValueText`* | [`aria-valuetext`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuetext) | [string](https://www.w3.org/TR/wai-aria-1.3/#valuetype_string) |

Note

Note: Attributes [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) and [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) were deprecated in ARIA 1.1 and do not have corresponding IDL attributes.

#### 10.3.1 Disambiguation Pattern

*This section is non-normative.*

Though specification authors can make exceptions to this pattern, the following rules were used to disambiguate names and case of the IDL attributes listed above.

- Any attribute name referencing concepts that are combinations of two or more words (such as "value text") becomes a camel-cased IDL attribute capitalizing each word boundary. For example, [`aria-valuetext`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuetext) becomes `ariaValueText` with both the V and T capitalized.
- Likewise, any attribute name referencing concepts that can be hyphenated (such as "multi-selectable") becomes a camel-cased IDL attribute capitalizing each hyphenation boundary. For example, the only valid spelling for "multi-selectable" is hyphenated, so [`aria-multiselectable`](https://www.w3.org/TR/wai-aria-1.3/#aria-multiselectable) becomes `ariaMultiSelectable` with both the M and S capitalized.
- When trusted dictionary sources list both hyphenated or non-hyphenated spellings (e.g., "multi-line" and "multiline" are both valid spellings) use the hyphenated version and apply the hyphenation rule above. For example, [`aria-multiline`](https://www.w3.org/TR/wai-aria-1.3/#aria-multiline) becomes `ariaMultiLine` with both the M and L capitalized.
- If all trusted dictionary sources list a single spelling of a compound word with no spaces or hyphens, only the first letter of the term is capitalized. For example, neither “place-holder” nor “place holder” are considered valid spellings of the term “placeholder,” so [`aria-placeholder`](https://www.w3.org/TR/wai-aria-1.3/#aria-placeholder) becomes `ariaPlaceholder` with only the P capitalized.
- There are currently no acronym-based ARIA attributes, but if future attributes include acronym usage, attempt to match existing DOM conventions (e.g., ID becomes Id).

#### 10.3.2 IDL Attribute Name Notes or Exceptions

*This section is non-normative.*

Any notes or exceptions for specific attribute names will be listed here.

- `ariaPosInSet`: The [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.3/#aria-posinset) attribute refers to an item's position in a set (two words: "in set") rather than the "inset" of an item from the beginning of the collection. Therefore the IDL attribute name is `ariaPosInSet` with the P, I, and second S capitalized, *not* `ariaPosInset`.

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
