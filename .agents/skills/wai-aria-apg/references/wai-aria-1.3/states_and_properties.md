## 6. Supported States and Properties

### 6.1 Clarification of States versus Properties

The terms "states" and "properties" refer to similar features. Both provide specific information about an [object](https://www.w3.org/TR/wai-aria-1.3/#dfn-object), and both form part of the definition of the nature of [roles](https://www.w3.org/TR/wai-aria-1.3/#dfn-role). In this document, states and properties are both treated as aria-prefixed markup [attributes](https://dom.spec.whatwg.org/#concept-attribute). However, they are maintained conceptually distinct to clarify subtle differences in their meaning. One major difference is that the values of properties (such as [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby)) are often less likely to change throughout the application life-cycle than the values of states (such as [`aria-checked`](https://www.w3.org/TR/wai-aria-1.3/#aria-checked)) which might change frequently due to user interaction. Note that the frequency of change difference is not a rule; a few properties, such as [`aria-valuetext`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuetext) are expected to change often. Because the distinction between states and properties is of little consequence to most authors, this specification refers to both "states" and "properties" simply as "attributes" whenever possible. See the definitions of [state](https://www.w3.org/TR/wai-aria-1.3/#dfn-state) and [property](https://www.w3.org/TR/wai-aria-1.3/#dfn-property) for more information.

### 6.2 Characteristics of States and Properties

States and properties have the characteristics described in the following sections.

#### 6.2.1 Related Concepts

Advisory information about features from this or other languages that correspond to this [state](https://www.w3.org/TR/wai-aria-1.3/#dfn-state) or [property](https://www.w3.org/TR/wai-aria-1.3/#dfn-property). While the correspondence might not be exact, it is useful to help understand the intent of the state or property.

#### 6.2.2 Used in Roles

Advisory information about [roles](https://www.w3.org/TR/wai-aria-1.3/#role_definitions) that use this [state](https://www.w3.org/TR/wai-aria-1.3/#dfn-state) or [property](https://www.w3.org/TR/wai-aria-1.3/#dfn-property). This information is provided to help understand the appropriate usage of the state or property. Use of a given state or property is not defined when used on roles other than those listed.

#### 6.2.3 Inherits into Roles

Advisory information about [roles](https://www.w3.org/TR/wai-aria-1.3/#role_definitions) that inherit the [state](https://www.w3.org/TR/wai-aria-1.3/#dfn-state) or [property](https://www.w3.org/TR/wai-aria-1.3/#dfn-property) from an ancestor role.

#### 6.2.4 Value

Value type of the [state](https://www.w3.org/TR/wai-aria-1.3/#dfn-state) or [property](https://www.w3.org/TR/wai-aria-1.3/#dfn-property). The value is one of the following types:

- **true/false**
  Value representing either `true` or `false`. The default value for this value type is `false` unless otherwise specified.
- **tristate**
  Value representing `true`, `false`, `mixed`, or `undefined` values. The default value for this value type is `undefined` unless otherwise specified.
- **true/false/undefined**
  Value representing `true`, `false`, or `undefined` (not applicable). The default value for this value type is `undefined` unless otherwise specified. For example, an element with [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.3/#aria-expanded) set to `false` is not currently expanded; an element with [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.3/#aria-expanded) set to `undefined` is not expandable.
- **ID reference**
  Reference to the ID of another [element](https://dom.spec.whatwg.org/#concept-element) in the same document.
- **ID reference list**
  A list of one or more ID references.
- **integer**
  A numerical value without a fractional component.
- **number**
  Any real numerical value.
- **string**
  Unconstrained value type.
- **token**
  One of a limited set of allowed values. The default value is defined in each attribute's Values table, as specified in the [Attribute Values](https://www.w3.org/TR/wai-aria-1.3/#enumerated-attribute-values) section.
- ***token list***
  A list of one or more tokens.

These are generic types for states and properties, but do not define specific representation. See [State and Property Attribute Processing](https://www.w3.org/TR/wai-aria-1.3/#state_property_processing) for details on how these values are expressed and handled in host languages.

### 6.3 ARIA Attributes

#### 6.3.1 Multi-value Attribute Values

When the ARIA attribute definition includes a table listing the attribute's allowed values, that attribute is a multi-value nullable attribute. Each value in the table is a keyword for the attribute, mapping to a state of the same name.

#### 6.3.2 IDL reflection of ARIA attributes

All ARIA attributes reflect in IDL as [nullable](https://webidl.spec.whatwg.org/#dfn-nullable-type) [`DOMString`](https://webidl.spec.whatwg.org/#idl-DOMString) attributes. This includes the boolean-like [true/false](https://www.w3.org/TR/wai-aria-1.3/#valuetype_true-false) type, and all other ARIA attributes.

Default values from the ARIA values tables *MUST NOT* reflect to IDL as the [missing value default](https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#missing-value-default) or the [invalid value default](https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#invalid-value-default) for the attribute. On getting, a missing ARIA attribute will return `null`. ARIA attributes are not validated on get. If an ARIA value is invalid, on getting, it will return its set value as a literal string, and will not return an invalid value default.

#### 6.3.3 Operating System Accessibility API mapping of multi-value ARIA attributes

Unlike IDL reflection, operating system accessibility API mappings of ARIA attributes can have defaults. Any default values from the ARIA values tables are exposed to the operating system accessibility API as described in [5.2.3 Supported States and Properties](https://www.w3.org/TR/wai-aria-1.3/#supportedState), and in [Core Accessibility API Mappings 1.1](https://www.w3.org/TR/core-aam-1.1/).

#### 6.3.4 ARIA nullable DOMString Attributes

As noted in [A. Mapping WAI-ARIA Value types to languages](https://www.w3.org/TR/wai-aria-1.3/#typemapping), attributes are included in host languages, and the syntax for representation of WAI-ARIA types is governed by the host language.

The following algorithm should be used for ARIA nullable [`DOMString`](https://webidl.spec.whatwg.org/#idl-DOMString) attributes in HTML:

On getting, if the corresponding content attribute is not present, then the IDL attribute must return null, otherwise, the IDL attribute must get the value in a transparent, case-preserving manner. On setting, if the new value is null, the content attribute must be removed, and otherwise, the content attribute must be set to the specified new value in a transparent, case-preserving manner.

Note

Note: As of ARIA 1.2, all ARIA attributes exposed via IDL are defined as nullable [`DOMString`](https://webidl.spec.whatwg.org/#idl-DOMString)s. This matches the current implementation of all major rendering engines. This specification change should result in no implementation changes; it will merely represent the current reality of web engines. However, in a future draft, the ARIA Working Group intends to change several ARIA attributes to non-nullable DOMStrings, and seek implementations. The proposed change will bring ARIA into alignment with the HTML’s usage of [enumerated attributes](https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#enumerated-attribute).

##### 6.3.4.1 Example Attribute Usage

*This section is non-normative.*

```
// HTML hidden="" example (not aria-hidden="true")
// Actual boolean type; defaults to false.

// Note: Actual boolean assignment and return value.
el.hidden = true;
el.hidden; // true

// Removal of content attribute results in missing value default: boolean false.
el.removeAttribute("hidden");
el.hidden; // false
```

```
// aria-busy example
// true/false ~ boolean-like nullable string; returns null unless set

el.ariaBusy; // null

// Note: String assignment and return value.
el.ariaBusy = "true";
el.ariaBusy; // "true"

// Removal of content attribute results in missing value default: string "false".
el.removeAttribute("aria-busy");
el.ariaBusy; // null

// Assignment of invalid "busy" value. Not validated on set or get and the literal string value "busy" is returned.
el.setAttribute("aria-busy", "busy");
el.ariaBusy; // "busy"
```

```
// aria-pressed example
// Tristate ~ true/false/mixed/undefined string; null if unspecified

// no value has been defined
button.ariaPressed; // null

// A value of "true", "false", or "mixed" for aria-pressed on a button denotes a toggle button.
button.setAttribute("aria-pressed", "true"); // Content attribute assignment.
button.ariaPressed; // "true"
button.ariaPressed = "false"; // DOM property assignment.
button.ariaPressed; // "false"

// Assignment of invalid "foo" value. Not validated on set or get and the literal string value "foo" is returned.
button.ariaPressed = "foo";
button.ariaPressed; // "foo" (Note: button is no longer a toggle button.)

// Removal of content attribute results in a null value
button.removeAttribute("aria-pressed");
button.ariaPressed; // null
```

### 6.4 Translatable Attributes

The HTML specification states that other specifications can define [translatable attributes](https://html.spec.whatwg.org/multipage/dom.html#translatable-attributes). The language and directionality of each attribute value is the same as the [language](https://html.spec.whatwg.org/multipage/dom.html#language) and [directionality](https://html.spec.whatwg.org/multipage/dom.html#the-directionality) of the element.

To be understandable by assistive technology users, the values of the following [states](https://www.w3.org/TR/wai-aria-1.3/#dfn-state) and [properties](https://www.w3.org/TR/wai-aria-1.3/#dfn-property) are [translatable attributes](https://html.spec.whatwg.org/multipage/dom.html#translatable-attributes) and should be translated when a page is localized:

- [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel)
- [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription)
- [`aria-colindextext`](https://www.w3.org/TR/wai-aria-1.3/#aria-colindextext)
- [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description)
- [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label)
- [`aria-placeholder`](https://www.w3.org/TR/wai-aria-1.3/#aria-placeholder)
- [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription)
- [`aria-rowindextext`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowindextext)
- [`aria-valuetext`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuetext)

### 6.5 *Global* States and Properties

Some [states](https://www.w3.org/TR/wai-aria-1.3/#dfn-state) and [properties](https://www.w3.org/TR/wai-aria-1.3/#dfn-property) are applicable to all host language [elements](https://dom.spec.whatwg.org/#concept-element) regardless of whether a [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) is applied. The following global states and properties are supported by all roles and by all base markup elements unless otherwise prohibited. If a role prohibits use of any global states or properties, those states or properties are listed as prohibited in the characteristics table included in the section that defines the role.

- [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic)
- [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) (Except where prohibited)
- [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) (Except where prohibited)
- [`aria-busy (state)`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy)
- [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls)
- [`aria-current (state)`](https://www.w3.org/TR/wai-aria-1.3/#aria-current)
- [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby)
- [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description)
- [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details)
- [`aria-disabled (state)`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (Global use deprecated in ARIA 1.2)
- [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect)
- [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) (Global use deprecated in ARIA 1.2)
- [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto)
- [`aria-grabbed (state)`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed)
- [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) (Global use deprecated in ARIA 1.2)
- [`aria-hidden (state)`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden)
- [`aria-invalid (state)`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (Global use deprecated in ARIA 1.2)
- [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts)
- [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) (Except where prohibited)
- [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) (Except where prohibited)
- [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live)
- [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns)
- [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant)
- [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) (Except where prohibited)

### 6.6 Taxonomy of WAI-ARIA States and Properties

States and properties are categorized as follows:

1. [Widget Attributes](https://www.w3.org/TR/wai-aria-1.3/#attrs_widgets)
2. [Live Region Attributes](https://www.w3.org/TR/wai-aria-1.3/#attrs_liveregions)
3. [Relationship Attributes](https://www.w3.org/TR/wai-aria-1.3/#attrs_relationships)

#### 6.6.1 Widget Attributes

This section contains [attributes](https://dom.spec.whatwg.org/#concept-attribute) specific to common user interface [elements](https://dom.spec.whatwg.org/#concept-element) found on GUI systems or in rich internet applications which receive user input and process user actions. These attributes are used to support the [widget roles](https://www.w3.org/TR/wai-aria-1.3/#widget_roles).

- [`aria-autocomplete`](https://www.w3.org/TR/wai-aria-1.3/#aria-autocomplete)
- [`aria-checked`](https://www.w3.org/TR/wai-aria-1.3/#aria-checked)
- [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled)
- [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage)
- [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.3/#aria-expanded)
- [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup)
- [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden)
- [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid)
- [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label)
- [`aria-level`](https://www.w3.org/TR/wai-aria-1.3/#aria-level)
- [`aria-modal`](https://www.w3.org/TR/wai-aria-1.3/#aria-modal)
- [`aria-multiline`](https://www.w3.org/TR/wai-aria-1.3/#aria-multiline)
- [`aria-multiselectable`](https://www.w3.org/TR/wai-aria-1.3/#aria-multiselectable)
- [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.3/#aria-orientation)
- [`aria-placeholder`](https://www.w3.org/TR/wai-aria-1.3/#aria-placeholder)
- [`aria-pressed`](https://www.w3.org/TR/wai-aria-1.3/#aria-pressed)
- [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.3/#aria-readonly)
- [`aria-required`](https://www.w3.org/TR/wai-aria-1.3/#aria-required)
- [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected)
- [`aria-sort`](https://www.w3.org/TR/wai-aria-1.3/#aria-sort)
- [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemax)
- [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemin)
- [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuenow)
- [`aria-valuetext`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuetext)

Widget attributes might be mapped by a [user agent](https://infra.spec.whatwg.org/#user-agent) to platform [accessibility API](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-api) [state](https://www.w3.org/TR/wai-aria-1.3/#dfn-state), for access by [assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology), or they might be accessed directly from the DOM.

#### 6.6.2 Live Region Attributes

This section contains [attributes](https://dom.spec.whatwg.org/#concept-attribute) specific to [live regions](https://www.w3.org/TR/wai-aria-1.3/#dfn-live-region) in rich internet applications. These attributes *MAY* be applied to any [element](https://dom.spec.whatwg.org/#concept-element). The purpose of these attributes is to indicate that content changes might occur without the element having focus, and to provide [assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) with information on how to process those content updates. Some [roles](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) specify a default value for the [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) attribute specific to that role. An example of a live region is a chat log that lists incoming chat meessages. User agents *MAY* ignore changes triggered by direct user action on an [element](https://dom.spec.whatwg.org/#concept-element) inside a live region (e.g., editing the value of a text field).

- [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic)
- [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy)
- [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live)
- [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant)

#### 6.6.3 Relationship Attributes

This section lists [attributes](https://dom.spec.whatwg.org/#concept-attribute) that indicate [relationships](https://www.w3.org/TR/wai-aria-1.3/#dfn-relationship) or associations between [elements](https://dom.spec.whatwg.org/#concept-element) which cannot be readily determined from the document structure.

- [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.3/#aria-activedescendant)
- [`aria-colcount`](https://www.w3.org/TR/wai-aria-1.3/#aria-colcount)
- [`aria-colindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-colindex)
- [`aria-colindextext`](https://www.w3.org/TR/wai-aria-1.3/#aria-colindextext)
- [`aria-colspan`](https://www.w3.org/TR/wai-aria-1.3/#aria-colspan)
- [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls)
- [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby)
- [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details)
- [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage)
- [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto)
- [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby)
- [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns)
- [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.3/#aria-posinset)
- [`aria-rowcount`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowcount)
- [`aria-rowindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowindex)
- [`aria-rowindextext`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowindextext)
- [`aria-rowspan`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowspan)
- [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.3/#aria-setsize)

### 6.7 State change notification

User agents *MUST* provide a way for assistive technologies to be notified when states change, either through DOM attribute change [events](https://www.w3.org/TR/wai-aria-1.3/#dfn-event) or platform accessibility API events.

### 6.8 Definitions of States and Properties (all aria-* attributes)

Below is an alphabetical list of WAI-ARIA [states](https://www.w3.org/TR/wai-aria-1.3/#dfn-state) and [properties](https://www.w3.org/TR/wai-aria-1.3/#dfn-property) to be used by authors. A detailed definition of each WAI-ARIA state and [property](https://www.w3.org/TR/wai-aria-1.3/#dfn-property) follows this compact list.

- **[aria-activedescendant](https://www.w3.org/TR/wai-aria-1.3/#aria-activedescendant)**
  [Identifies](https://www.w3.org/TR/wai-aria-1.3/#dfn-identifies) the currently active element when DOM focus is on a [`composite`](https://www.w3.org/TR/wai-aria-1.3/#composite) widget, [`combobox`](https://www.w3.org/TR/wai-aria-1.3/#combobox), [`textbox`](https://www.w3.org/TR/wai-aria-1.3/#textbox), [`group`](https://www.w3.org/TR/wai-aria-1.3/#group), or [`application`](https://www.w3.org/TR/wai-aria-1.3/#application).
- **[aria-atomic](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic)**
  [Indicates](https://www.w3.org/TR/wai-aria-1.3/#dfn-indicates) whether [assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) will present all, or only parts of, the changed region based on the change notifications defined by the [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) attribute.
- **[aria-autocomplete](https://www.w3.org/TR/wai-aria-1.3/#aria-autocomplete)**
  [Indicates](https://www.w3.org/TR/wai-aria-1.3/#dfn-indicates) whether inputting text could trigger display of one or more predictions of the user's intended value for a [`combobox`](https://www.w3.org/TR/wai-aria-1.3/#combobox), [`searchbox`](https://www.w3.org/TR/wai-aria-1.3/#searchbox), or [`textbox`](https://www.w3.org/TR/wai-aria-1.3/#textbox) and specifies how predictions would be presented if they were made.
- **[aria-braillelabel](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel)**
  [Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) a string value that labels the current element, which is intended to be converted into Braille. See related [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label).
- **[aria-brailleroledescription](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription)**
  [Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) a human-readable, author-localized abbreviated description for the [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) of an [element](https://dom.spec.whatwg.org/#concept-element), which is intended to be converted into Braille. See related [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription).
- **[aria-busy](https://www.w3.org/TR/wai-aria-1.3/#aria-busy)**
  [Indicates](https://www.w3.org/TR/wai-aria-1.3/#dfn-indicates) an element is being modified and that assistive technologies could wait until the modifications are complete before exposing them to the user.
- **[aria-checked](https://www.w3.org/TR/wai-aria-1.3/#aria-checked)**
  [Indicates](https://www.w3.org/TR/wai-aria-1.3/#dfn-indicates) the current "checked" [state](https://www.w3.org/TR/wai-aria-1.3/#dfn-state) of checkboxes, radio buttons, and other [widgets](https://www.w3.org/TR/wai-aria-1.3/#dfn-widget). See related [`aria-pressed`](https://www.w3.org/TR/wai-aria-1.3/#aria-pressed) and [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected).
- **[aria-colcount](https://www.w3.org/TR/wai-aria-1.3/#aria-colcount)**
  [Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) the total number of columns in a [`table`](https://www.w3.org/TR/wai-aria-1.3/#table), [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid), or [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid). See related [`aria-colindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-colindex).
- **[aria-colindex](https://www.w3.org/TR/wai-aria-1.3/#aria-colindex)**
  [Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) an [element's](https://dom.spec.whatwg.org/#concept-element) column index or position with respect to the total number of columns within a [`table`](https://www.w3.org/TR/wai-aria-1.3/#table), [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid), or [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid). See related [`aria-colindextext`](https://www.w3.org/TR/wai-aria-1.3/#aria-colindextext), [`aria-colcount`](https://www.w3.org/TR/wai-aria-1.3/#aria-colcount), and [`aria-colspan`](https://www.w3.org/TR/wai-aria-1.3/#aria-colspan).
- **[aria-colindextext](https://www.w3.org/TR/wai-aria-1.3/#aria-colindextext)**
  [Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) a human readable text alternative of [`aria-colindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-colindex). See related [`aria-rowindextext`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowindextext).
- **[aria-colspan](https://www.w3.org/TR/wai-aria-1.3/#aria-colspan)**
  [Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) the number of columns spanned by a cell or gridcell within a [`table`](https://www.w3.org/TR/wai-aria-1.3/#table), [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid), or [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid). See related [`aria-colindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-colindex) and [`aria-rowspan`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowspan).
- **[aria-controls](https://www.w3.org/TR/wai-aria-1.3/#aria-controls)**
  [Identifies](https://www.w3.org/TR/wai-aria-1.3/#dfn-identifies) the [element](https://dom.spec.whatwg.org/#concept-element) (or elements) whose contents or presence are controlled by the focused element or composite widget. See related [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) and [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns).
- **[aria-current](https://www.w3.org/TR/wai-aria-1.3/#aria-current)**
  [Indicates](https://www.w3.org/TR/wai-aria-1.3/#dfn-indicates) the [element](https://dom.spec.whatwg.org/#concept-element) that represents the current item within a container or set of related elements.
- **[aria-describedby](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby)**
  [Identifies](https://www.w3.org/TR/wai-aria-1.3/#dfn-identifies) the [element](https://dom.spec.whatwg.org/#concept-element) (or elements) that describes the [object](https://www.w3.org/TR/wai-aria-1.3/#dfn-object). See related [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) and [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description).
- **[aria-description](https://www.w3.org/TR/wai-aria-1.3/#aria-description)**
  [Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) a string value that describes or annotates the current element. See related [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby).
- **[aria-details](https://www.w3.org/TR/wai-aria-1.3/#aria-details)**
  [Identifies](https://www.w3.org/TR/wai-aria-1.3/#dfn-identifies) the [element](https://dom.spec.whatwg.org/#concept-element) (or elements) that provide additional information related to the [object](https://www.w3.org/TR/wai-aria-1.3/#dfn-object). See related [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby).
- **[aria-disabled](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled)**
  [Indicates](https://www.w3.org/TR/wai-aria-1.3/#dfn-indicates) that the [element](https://dom.spec.whatwg.org/#concept-element) is [perceivable](https://www.w3.org/TR/wai-aria-1.3/#dfn-perceivable) but disabled, so it is not editable or otherwise [operable](https://www.w3.org/TR/wai-aria-1.3/#dfn-operable). See related [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) and [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.3/#aria-readonly).
- **[aria-dropeffect](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect)**
  [Deprecated in ARIA 1.1] Indicates what functions can be performed when a dragged object is released on the drop target.
- **[aria-errormessage](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage)**
  [Identifies](https://www.w3.org/TR/wai-aria-1.3/#dfn-identifies) the [element](https://dom.spec.whatwg.org/#concept-element) (or elements) that provides an error message for an [object](https://www.w3.org/TR/wai-aria-1.3/#dfn-object). See related [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) and [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby).
- **[aria-expanded](https://www.w3.org/TR/wai-aria-1.3/#aria-expanded)**
  [Indicates](https://www.w3.org/TR/wai-aria-1.3/#dfn-indicates) whether a related element is expanded (shown) or collapsed (hidden).
- **[aria-flowto](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto)**
  [Identifies](https://www.w3.org/TR/wai-aria-1.3/#dfn-identifies) the next [element](https://dom.spec.whatwg.org/#concept-element) (or elements) in an alternate reading order of content which, at the user's discretion, allows assistive technology to override the general default of reading in document source order.
- **[aria-grabbed](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed)**
  [Deprecated in ARIA 1.1] Indicates an element's "grabbed" [state](https://www.w3.org/TR/wai-aria-1.3/#dfn-state) in a drag-and-drop operation.
- **[aria-haspopup](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup)**
  [Indicates](https://www.w3.org/TR/wai-aria-1.3/#dfn-indicates) the availability and type of interactive popup element, such as menu or dialog, that can be triggered by an [element](https://dom.spec.whatwg.org/#concept-element).
- **[aria-hidden](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden)**
  [Indicates](https://www.w3.org/TR/wai-aria-1.3/#dfn-indicates), when set to `true`, that an [element](https://dom.spec.whatwg.org/#concept-element) and its entire subtree are hidden from assistive technology, regardless of whether it is visibly rendered.
- **[aria-invalid](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid)**
  [Indicates](https://www.w3.org/TR/wai-aria-1.3/#dfn-indicates) the entered value does not conform to the format expected by the application. See related [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage).
- **[aria-keyshortcuts](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts)**
  [Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) keyboard shortcuts that an author has implemented to activate or give focus to an element.
- **[aria-label](https://www.w3.org/TR/wai-aria-1.3/#aria-label)**
  [Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) a string value that labels the current element. See related [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby).
- **[aria-labelledby](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby)**
  [Identifies](https://www.w3.org/TR/wai-aria-1.3/#dfn-identifies) the [element](https://dom.spec.whatwg.org/#concept-element) (or elements) that labels the current element. See related [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) and [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby).
- **[aria-level](https://www.w3.org/TR/wai-aria-1.3/#aria-level)**
  [Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) the hierarchical level of an [element](https://dom.spec.whatwg.org/#concept-element) within a structure.
- **[aria-live](https://www.w3.org/TR/wai-aria-1.3/#aria-live)**
  [Indicates](https://www.w3.org/TR/wai-aria-1.3/#dfn-indicates) that an [element](https://dom.spec.whatwg.org/#concept-element) will be updated or modified, and defines the priority of updates the [user agents](https://infra.spec.whatwg.org/#user-agent), [assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology), and user can expect from the [live region](https://www.w3.org/TR/wai-aria-1.3/#dfn-live-region).
- **[aria-modal](https://www.w3.org/TR/wai-aria-1.3/#aria-modal)**
  [Indicates](https://www.w3.org/TR/wai-aria-1.3/#dfn-indicates) whether an [element](https://dom.spec.whatwg.org/#concept-element) is modal when displayed.
- **[aria-multiline](https://www.w3.org/TR/wai-aria-1.3/#aria-multiline)**
  [Indicates](https://www.w3.org/TR/wai-aria-1.3/#dfn-indicates) whether a text box accepts multiple lines of input or only a single line.
- **[aria-multiselectable](https://www.w3.org/TR/wai-aria-1.3/#aria-multiselectable)**
  [Indicates](https://www.w3.org/TR/wai-aria-1.3/#dfn-indicates) that the user can select more than one item from the current selectable descendants.
- **[aria-orientation](https://www.w3.org/TR/wai-aria-1.3/#aria-orientation)**
  [Indicates](https://www.w3.org/TR/wai-aria-1.3/#dfn-indicates) whether the element's orientation is horizontal, vertical, or unknown/ambiguous.
- **[aria-owns](https://www.w3.org/TR/wai-aria-1.3/#aria-owns)**
  [Identifies](https://www.w3.org/TR/wai-aria-1.3/#dfn-identifies) an [element](https://dom.spec.whatwg.org/#concept-element) (or elements) in order to define a visual, functional, or contextual parent/child [relationship](https://www.w3.org/TR/wai-aria-1.3/#dfn-relationship) between DOM elements where the DOM hierarchy cannot be used to represent the relationship. See related [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls).
- **[aria-placeholder](https://www.w3.org/TR/wai-aria-1.3/#aria-placeholder)**
  [Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) a short hint (a word or short phrase) intended to aid the user with data entry when the control has no value. A hint could be a sample value or a brief description of the expected format.
- **[aria-posinset](https://www.w3.org/TR/wai-aria-1.3/#aria-posinset)**
  [Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) an [element](https://dom.spec.whatwg.org/#concept-element)'s number or position in the current set of listitems or treeitems. Not required if all elements in the set are present in the DOM. See related [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.3/#aria-setsize).
- **[aria-pressed](https://www.w3.org/TR/wai-aria-1.3/#aria-pressed)**
  [Indicates](https://www.w3.org/TR/wai-aria-1.3/#dfn-indicates) the current "pressed" [state](https://www.w3.org/TR/wai-aria-1.3/#dfn-state) of toggle buttons. See related [`aria-checked`](https://www.w3.org/TR/wai-aria-1.3/#aria-checked) and [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected).
- **[aria-readonly](https://www.w3.org/TR/wai-aria-1.3/#aria-readonly)**
  Indicates that the [element](https://dom.spec.whatwg.org/#concept-element) is not editable, but is otherwise [operable](https://www.w3.org/TR/wai-aria-1.3/#dfn-operable). See related [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled).
- **[aria-relevant](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant)**
  [Indicates](https://www.w3.org/TR/wai-aria-1.3/#dfn-indicates) what notifications the user agent will trigger when the [accessibility tree](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-tree) within a live region is modified. See related [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic).
- **[aria-required](https://www.w3.org/TR/wai-aria-1.3/#aria-required)**
  [Indicates](https://www.w3.org/TR/wai-aria-1.3/#dfn-indicates) that user input is required on the [element](https://dom.spec.whatwg.org/#concept-element) before a form can be submitted.
- **[aria-roledescription](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription)**
  [Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) a human-readable, author-localized description for the [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) of an [element](https://dom.spec.whatwg.org/#concept-element).
- **[aria-rowcount](https://www.w3.org/TR/wai-aria-1.3/#aria-rowcount)**
  [Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) the total number of rows in a [`table`](https://www.w3.org/TR/wai-aria-1.3/#table), [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid), or [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid). See related [`aria-rowindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowindex).
- **[aria-rowindex](https://www.w3.org/TR/wai-aria-1.3/#aria-rowindex)**
  [Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) an [element's](https://dom.spec.whatwg.org/#concept-element) row index or position with respect to the total number of rows within a [`table`](https://www.w3.org/TR/wai-aria-1.3/#table), [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid), or [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid). See related [`aria-rowindextext`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowindextext), [`aria-rowcount`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowcount), and [`aria-rowspan`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowspan).
- **[aria-rowindextext](https://www.w3.org/TR/wai-aria-1.3/#aria-rowindextext)**
  [Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) a human readable text alternative of [`aria-rowindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowindex). See related [`aria-colindextext`](https://www.w3.org/TR/wai-aria-1.3/#aria-colindextext).
- **[aria-rowspan](https://www.w3.org/TR/wai-aria-1.3/#aria-rowspan)**
  [Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) the number of rows spanned by a cell or gridcell within a [`table`](https://www.w3.org/TR/wai-aria-1.3/#table), [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid), or [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid). See related [`aria-rowindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowindex) and [`aria-colspan`](https://www.w3.org/TR/wai-aria-1.3/#aria-colspan).
- **[aria-selected](https://www.w3.org/TR/wai-aria-1.3/#aria-selected)**
  [Indicates](https://www.w3.org/TR/wai-aria-1.3/#dfn-indicates) the current "selected" [state](https://www.w3.org/TR/wai-aria-1.3/#dfn-state) of various [widgets](https://www.w3.org/TR/wai-aria-1.3/#dfn-widget). See related [`aria-checked`](https://www.w3.org/TR/wai-aria-1.3/#aria-checked) and [`aria-pressed`](https://www.w3.org/TR/wai-aria-1.3/#aria-pressed).
- **[aria-setsize](https://www.w3.org/TR/wai-aria-1.3/#aria-setsize)**
  [Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) the number of items in the current set of listitems or treeitems. Not required if all elements in the set are present in the DOM. See related [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.3/#aria-posinset).
- **[aria-sort](https://www.w3.org/TR/wai-aria-1.3/#aria-sort)**
  [Indicates](https://www.w3.org/TR/wai-aria-1.3/#dfn-indicates) if items in a table or grid are sorted in ascending or descending order.
- **[aria-valuemax](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemax)**
  [Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) the maximum allowed value for a range [widget](https://www.w3.org/TR/wai-aria-1.3/#dfn-widget).
- **[aria-valuemin](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemin)**
  [Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) the minimum allowed value for a range [widget](https://www.w3.org/TR/wai-aria-1.3/#dfn-widget).
- **[aria-valuenow](https://www.w3.org/TR/wai-aria-1.3/#aria-valuenow)**
  [Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) the current value for a range [widget](https://www.w3.org/TR/wai-aria-1.3/#dfn-widget). See related [`aria-valuetext`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuetext).
- **[aria-valuetext](https://www.w3.org/TR/wai-aria-1.3/#aria-valuetext)**
  [Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) the human readable text alternative of [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuenow) for a range [widget](https://www.w3.org/TR/wai-aria-1.3/#dfn-widget).

#### `aria-activedescendant` property

[Identifies](https://www.w3.org/TR/wai-aria-1.3/#dfn-identifies) the currently active element when DOM focus is on a [`composite`](https://www.w3.org/TR/wai-aria-1.3/#composite) widget, [`combobox`](https://www.w3.org/TR/wai-aria-1.3/#combobox), [`textbox`](https://www.w3.org/TR/wai-aria-1.3/#textbox), [`group`](https://www.w3.org/TR/wai-aria-1.3/#group), or [`application`](https://www.w3.org/TR/wai-aria-1.3/#application).

The `aria-activedescendant` property provides an alternative method of managing focus for interactive elements that might contain multiple [focusable](https://www.w3.org/TR/wai-aria-1.3/#dfn-focusable) descendants, such as menus, grids, and toolbars. Instead of moving DOM focus among [accessibility descendants](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-descendant), authors *MAY* set DOM focus on a container [element](https://dom.spec.whatwg.org/#concept-element) that supports `aria-activedescendant` and then use `aria-activedescendant` to refer to the element that is active.

Authors *MUST* ensure that one of the following two sets of conditions is met when setting the value of `aria-activedescendant` on an element with DOM focus:

1. The value of `aria-activedescendant` refers to an [accessibility descendant](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-descendant).
2. The element with DOM focus is a [`combobox`](https://www.w3.org/TR/wai-aria-1.3/#combobox), [`textbox`](https://www.w3.org/TR/wai-aria-1.3/#textbox) or [`searchbox`](https://www.w3.org/TR/wai-aria-1.3/#searchbox) with [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) referring to an element that supports `aria-activedescendant`, and the value of `aria-activedescendant` refers to an [accessibility descendant](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-descendant) of the controlled element. For example, in a [`combobox`](https://www.w3.org/TR/wai-aria-1.3/#combobox), focus can remain on the [`combobox`](https://www.w3.org/TR/wai-aria-1.3/#combobox) while the value of `aria-activedescendant` on the [`combobox`](https://www.w3.org/TR/wai-aria-1.3/#combobox) element refers to a descendant of a popup [`listbox`](https://www.w3.org/TR/wai-aria-1.3/#listbox) that is controlled by the [`combobox`](https://www.w3.org/TR/wai-aria-1.3/#combobox).

Authors *SHOULD* also ensure that the currently active descendant is visible and in view (or scrolls into view) when focused.

| Characteristic | Value |
| --- | --- |
| Related Concepts: | [SVG](https://www.w3.org/TR/SVG2/) [[SVG2](https://www.w3.org/TR/wai-aria-1.3/#bib-svg2)] and [DOM](https://www.w3.org/TR/dom/) [[DOM](https://www.w3.org/TR/wai-aria-1.3/#bib-dom)] active |
| Used in Roles: | [`application`](https://www.w3.org/TR/wai-aria-1.3/#application) [`combobox`](https://www.w3.org/TR/wai-aria-1.3/#combobox) [`composite`](https://www.w3.org/TR/wai-aria-1.3/#composite) [`group`](https://www.w3.org/TR/wai-aria-1.3/#group) [`textbox`](https://www.w3.org/TR/wai-aria-1.3/#textbox) |
| Inherits into Roles: | [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid) [`listbox`](https://www.w3.org/TR/wai-aria-1.3/#listbox) [`menu`](https://www.w3.org/TR/wai-aria-1.3/#menu) [`menubar`](https://www.w3.org/TR/wai-aria-1.3/#menubar) [`radiogroup`](https://www.w3.org/TR/wai-aria-1.3/#radiogroup) [`row`](https://www.w3.org/TR/wai-aria-1.3/#row) [`searchbox`](https://www.w3.org/TR/wai-aria-1.3/#searchbox) [`select`](https://www.w3.org/TR/wai-aria-1.3/#select) [`spinbutton`](https://www.w3.org/TR/wai-aria-1.3/#spinbutton) [`tablist`](https://www.w3.org/TR/wai-aria-1.3/#tablist) [`toolbar`](https://www.w3.org/TR/wai-aria-1.3/#toolbar) [`tree`](https://www.w3.org/TR/wai-aria-1.3/#tree) [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid) |
| Value: | [ID reference](https://www.w3.org/TR/wai-aria-1.3/#valuetype_idref) |

#### `aria-atomic` property

[Indicates](https://www.w3.org/TR/wai-aria-1.3/#dfn-indicates) whether [assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) will present all, or only parts of, the changed region based on the change notifications defined by the [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) attribute.

Both [accessibility APIs](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-api) and the [Document Object Model](https://www.w3.org/TR/dom/) [[DOM](https://www.w3.org/TR/wai-aria-1.3/#bib-dom)] provide events to allow the assistive technologies to determine changed areas of the document.

When the content of a [live region](https://www.w3.org/TR/wai-aria-1.3/#dfn-live-region) changes, user agents *SHOULD* examine the changed [element](https://dom.spec.whatwg.org/#concept-element) and traverse the ancestors to find the first element with [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) set, and apply the appropriate behavior for the cases below.

1. If none of the ancestors have explicitly set [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic), the default is that [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) is `false`, and assistive technologies will only present the changed node to the user.
2. If [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) is explicitly set to `false`, assistive technologies will stop searching up the ancestor chain and present only the changed node to the user.
3. If [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) is explicitly set to `true`, assistive technologies will present the entire contents of the element, including the author-defined live region label if one exists.

When [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) is `true`, assistive technologies can choose to combine several changes and present the entire changed region at once.

| Characteristic | Value |
| --- | --- |
| Used in Roles: | All elements of the base markup |
| Value: | [true/false](https://www.w3.org/TR/wai-aria-1.3/#valuetype_true-false) |

| Value | Description |
| --- | --- |
| false | Assistive technologies will present only the changed node or nodes. |
| true | Assistive technologies will present the entire changed region as a whole, including the author-defined label if one exists. |

#### `aria-autocomplete` property

[Indicates](https://www.w3.org/TR/wai-aria-1.3/#dfn-indicates) whether inputting text could trigger display of one or more predictions of the user's intended value for a [`combobox`](https://www.w3.org/TR/wai-aria-1.3/#combobox), [`searchbox`](https://www.w3.org/TR/wai-aria-1.3/#searchbox), or [`textbox`](https://www.w3.org/TR/wai-aria-1.3/#textbox) and specifies how predictions would be presented if they were made.

The `aria-autocomplete` property describes the type of interaction model a [`textbox`](https://www.w3.org/TR/wai-aria-1.3/#textbox), [`searchbox`](https://www.w3.org/TR/wai-aria-1.3/#searchbox), or [`combobox`](https://www.w3.org/TR/wai-aria-1.3/#combobox) employs when dynamically helping users complete text input. It distinguishes between two models: the inline model (`aria-autocomplete="inline"`) that presents a value completion prediction inside the text input and the list model (`aria-autocomplete="list"`) that presents a collection of possible values in a separate element that pops up adjacent to the text input. It is possible for an input to offer both models at the same time (`aria-autocomplete="both"`).

The `aria-autocomplete` property is limited to describing predictive behaviors of an input element. Authors *SHOULD* either omit specifying a value for `aria-autocomplete` or set `aria-autocomplete` to `none` if an input element provides one or more input proposals where none of the proposals are dependent on the specific input provided by the user. For instance, a combobox where the value of `aria-autocomplete` would be `none` is a search field that displays suggested values by listing the 5 most recently used search terms without any filtering of the list based on the user's input. Elements with a role that supports `aria-autocomplete` have a default value for `aria-autocomplete` of `none`.

When an inline suggestion is made as a user types in an input, suggested text for completing the value of the field dynamically appears in the field after the input cursor, and the suggested value is accepted as the value of the input if the user performs an action that causes focus to leave the field. When an element has `aria-autocomplete` set to `inline` or `both`, authors *SHOULD* ensure that the automatically suggested portion of the text is presented as selected text. This enables assistive technologies to distinguish between a user's input and the automatic suggestion and, in the event that the suggestion is not the desired value, enables the user to easily delete the suggestion or replace it by continuing to type.

If an element has `aria-autocomplete` set to `list` or `both`, authors *MUST* ensure both of the following conditions are met:

1. The element has a value specified for [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) that refers to the element that contains the collection of suggested values.
2. The element has a value for [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) that matches the role of the element that contains the collection of suggested values.

Some implementations of the list model require the user to perform an action, such as moving focus to the suggestion with the `Down Arrow` or clicking on the suggestion, in order to choose the suggestion. In such implementations, authors *MAY* manage focus by either using [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.3/#aria-activedescendant) if the collection container supports it or by moving DOM focus to the suggestion. However, other implementations of the list model automatically highlight one suggestion as the selected value that will be accepted when the field loses focus, e.g., when the user presses the `Tab` key or clicks on a different field. If an element has `aria-autocomplete` set to `list` or `both`, and if a suggestion is automatically selected as the user provides input, authors *MUST* ensure all the following conditions are met:

1. The collection of suggestions is presented in an element with a role that supports [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.3/#aria-activedescendant).
2. The value of `aria-activedescendant` set on the input field is dynamically adjusted to refer to the element containing the selected suggestion as described in the definition of [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.3/#aria-activedescendant).
3. DOM focus remains on the text input while the suggestions are displayed.

The `aria-autocomplete` property is not intended to indicate the presence of a completion suggestion, and authors *SHOULD NOT* dynamically change its value in order to communicate the presence of a suggestion. When an element has `aria-autocomplete` set to `list` or `both`, authors *SHOULD* use the [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.3/#aria-expanded) state to communicate whether the element that presents the suggestion collection is displayed.

| Characteristic | Value |
| --- | --- |
| Used in Roles: | [`combobox`](https://www.w3.org/TR/wai-aria-1.3/#combobox) [`textbox`](https://www.w3.org/TR/wai-aria-1.3/#textbox) |
| Inherits into Roles: | [`searchbox`](https://www.w3.org/TR/wai-aria-1.3/#searchbox) |
| Value: | [token](https://www.w3.org/TR/wai-aria-1.3/#valuetype_token) |

| Value | Description |
| --- | --- |
| inline | When a user is providing input, text suggesting one way to complete the provided input might be dynamically inserted after the caret. |
| list | When a user is providing input, an element containing a collection of values that could complete the provided input might be displayed. |
| both | When a user is providing input, an element containing a collection of values that could complete the provided input might be displayed. If displayed, one value in the collection is automatically selected, and the text needed to complete the automatically selected value appears after the caret in the input. |
| **none (default)** | When a user is providing input, an automatic suggestion that attempts to predict how the user intends to complete the input is not displayed. |

#### `aria-braillelabel` property

[Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) a string value that labels the current element, which is intended to be converted into Braille. See related [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label).

The purpose of [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) is similar to that of [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label). It provides the user with a recognizable name of the object in Braille.

The [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) property gives authors the ability to override how assistive technologies localize and express the accessible name of an element in Braille. Thus inappropriately using [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) might inhibit users' ability to understand an element on braille interfaces. Authors *SHOULD* limit use of [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) to instances where the name of an element when converted to Braille is not the desired user experience.

When using `aria-braillelabel`, authors *SHOULD* also ensure that:

1. The element to which `aria-braillelabel` is applied has a valid accessible name.
2. The value of `aria-braillelabel` is not empty or does not contain only [whitespace](https://infra.spec.whatwg.org/#ascii-whitespace) characters.
3. The value of `aria-braillelabel` does not contain any characters in [Unicode Braille Patterns](https://www.w3.org/TR/wai-aria-1.3/#dfn-unicode-braille) or consists of only characters in [Unicode Braille Patterns](https://www.w3.org/TR/wai-aria-1.3/#dfn-unicode-braille); the value does not only contain Braille Pattern dots-0.
4. The value of `aria-braillelabel` is not identical to the element's accessible name.

Authors *MUST NOT* specify `aria-braillelabel` on an element which has an explicit or implicit WAI-ARIA role where `aria-braillelabel` is [prohibited](https://www.w3.org/TR/wai-aria-1.3/#prohibitedattributes).

Note

Note that [Assistive Technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) with braille support can convert the accessible name to Braille. In addition, assistive technologies will be able to customize such braille output according to user preferences. Using only the accessible name, e.g., from content or via `aria-label` is **almost always** the better user experience and authors are **strongly discouraged** from using `aria-braillelabel` to replicate `aria-label`. Instead, `aria-braillelabel` is meant to be used only if the accessible name cannot provide an adequate braille representation, i.e., when a specialized braille description is very different from a text description converted to Braille. It is very important to note that when using `aria-braillelabel`, authors are solely responsible for localizing the attribute value so that it aligns with the document language. In addition, authors need to design a way to clearly communicate the use of this attribute to the user. For example, this could be done in the product documentation. This is even more important when the value consists of Unicode Braille Patterns because [Assistive Technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) will pass such content directly to the user without applying user specific braille translations; in general, authors are **strongly discouraged** from using Unicode Braille Patterns in `aria-braillelabel`.

[Assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) *SHOULD* use the value of `aria-braillelabel` when presenting the accessible name of an element in Braille, but *SHOULD NOT* change other functionality. For example, an assistive technology that provides aural rendering *SHOULD* use the accessible name.

[Assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) *SHOULD* expose the `aria-braillelabel` property as follows:

1. If the value of `aria-braillelabel` does not contain characters in [Unicode Braille Patterns](https://www.w3.org/TR/wai-aria-1.3/#dfn-unicode-braille), translate the value according to the user's preferred translation table.
2. Otherwise, pass the value to the user without translation.

The following example shows the use of `aria-braillelabel` to customize a button's name in braille output.

```
<button aria-braillelabel="****">
  <img alt="4 stars" src="images/stars.jpg">
</button>
```

In the previous example, a braille display would display "btn ****" in Braille rather than the verbose "btn gra 4 stars".

| Characteristic | Value |
| --- | --- |
| Used in Roles: | All elements of the base markup except for the following roles: [`caption`](https://www.w3.org/TR/wai-aria-1.3/#caption), [`code`](https://www.w3.org/TR/wai-aria-1.3/#code), [`definition`](https://www.w3.org/TR/wai-aria-1.3/#definition), [`deletion`](https://www.w3.org/TR/wai-aria-1.3/#deletion), [`emphasis`](https://www.w3.org/TR/wai-aria-1.3/#emphasis), [`generic`](https://www.w3.org/TR/wai-aria-1.3/#generic), [`insertion`](https://www.w3.org/TR/wai-aria-1.3/#insertion), [`mark`](https://www.w3.org/TR/wai-aria-1.3/#mark), [`none`](https://www.w3.org/TR/wai-aria-1.3/#none), [`paragraph`](https://www.w3.org/TR/wai-aria-1.3/#paragraph), [`strong`](https://www.w3.org/TR/wai-aria-1.3/#strong), [`subscript`](https://www.w3.org/TR/wai-aria-1.3/#subscript), [`suggestion`](https://www.w3.org/TR/wai-aria-1.3/#suggestion), [`superscript`](https://www.w3.org/TR/wai-aria-1.3/#superscript), [`term`](https://www.w3.org/TR/wai-aria-1.3/#term), [`time`](https://www.w3.org/TR/wai-aria-1.3/#time), [`tooltip`](https://www.w3.org/TR/wai-aria-1.3/#tooltip) |
| Value: | [string](https://www.w3.org/TR/wai-aria-1.3/#valuetype_string) |

#### `aria-brailleroledescription` property

[Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) a human-readable, author-localized abbreviated description for the [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) of an [element](https://dom.spec.whatwg.org/#concept-element), which is intended to be converted into Braille. See related [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription).

Some [assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology), such as screen readers, present the role of an element as part of the user experience. Such assistive technologies typically localize the name of the role, and they might customize it as well. Users of these assistive technologies depend on the presentation of the role name, such as "region," "button," or "slider," for an understanding of the purpose of the element and, if it is a widget, how to interact with it.

The `aria-brailleroledescription` property gives authors the ability to override how [assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) localize and express the name of a role in Braille. Thus inappropriately using `aria-brailleroledescription` might inhibit users' ability to understand or interact with an element on braille interfaces. Authors *SHOULD* limit use of `aria-brailleroledescription` to clarifying the purpose of non-interactive container roles like [`group`](https://www.w3.org/TR/wai-aria-1.3/#group) or [`region`](https://www.w3.org/TR/wai-aria-1.3/#region), or to providing a *more specific* description of a [`widget`](https://www.w3.org/TR/wai-aria-1.3/#widget) in a braille context.

Authors *MUST NOT* use `aria-brailleroledescription` without providing `aria-roledescription`. Additionally, as with `aria-roledescription`, authors *MUST NOT* specify `aria-brailleroledescription` on an element which has an explicit or implicit WAI-ARIA role where `aria-brailleroledescription` is [prohibited](https://www.w3.org/TR/wai-aria-1.3/#prohibitedattributes).

In general, `aria-brailleroledescription` is only meant to be used in rare cases when a `aria-roledescription` is excessively verbose when rendered in Braille.

When using `aria-brailleroledescription`, authors *SHOULD* also ensure that:

1. The element to which `aria-brailleroledescription` is applied has a valid WAI-ARIA role or has an implicit WAI-ARIA role semantic.
2. The value of `aria-brailleroledescription` is not empty or does not contain only [whitespace](https://infra.spec.whatwg.org/#ascii-whitespace) characters.
3. The value of `aria-brailleroledescription` does not contain any characters in [Unicode Braille Patterns](https://www.w3.org/TR/wai-aria-1.3/#dfn-unicode-braille) or consists of only characters in [Unicode Braille Patterns](https://www.w3.org/TR/wai-aria-1.3/#dfn-unicode-braille); the value does not only contain Braille Pattern dots-0.
4. The value of `aria-brailleroledescription` should not be identical to the element's WAI-ARIA `aria-roledescription`, WAI-ARIA `role` or implicit WAI-ARIA role semantic.

Note

Note that [Assistive Technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) with braille support can convert `aria-roledescription` content to Braille. In addition, assistive technologies will be able to customize such braille output according to user preferences. Using only `aria-roledescription` is **almost always** the better user experience and authors are **strongly discouraged** from using `aria-brailleroledescription` to replicate `aria-roledescription`. Instead, `aria-brailleroledescription` is meant to be used only when `aria-roledescription` cannot provide an adequate braille representation, i.e., when a specialized braille description is very different from a text description converted to Braille. It is very important to note that when using `aria-brailleroledescription`, authors are solely responsible for localizing the attribute value so that it aligns with the document language. In addition, authors need to design a way to clearly communicate the use of this attribute to the user. For example, this could be done in the product documentation. This is even more important when the value consists of Unicode Braille Patterns because [Assistive Technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) will pass such content directly to the user without applying user specific braille translations; in general, authors are **strongly discouraged** from using Unicode Braille Patterns in `aria-brailleroledescription`.

User agents *MUST NOT* expose the `aria-brailleroledescription` property if any of the following conditions exist:

1. The value of `aria-brailleroledescription` is empty or contains only whitespace characters, which includes standard [whitespace](https://infra.spec.whatwg.org/#ascii-whitespace) and the empty Braille pattern: dots-0 (U+2800).
2. The element to which `aria-brailleroledescription` is applied has an explicit or implicit WAI-ARIA role where `aria-brailleroledescription` is [prohibited](https://www.w3.org/TR/wai-aria-1.3/#prohibitedattributes).
3. The element to which `aria-brailleroledescription` is applied does not have a valid WAI-ARIA `aria-roledescription`.

[Assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) *SHOULD* use the value of `aria-brailleroledescription` when presenting the role of an element in Braille, but *SHOULD NOT* change other functionality based on the role of an element that has a value for `aria-brailleroledescription`. For example, an assistive technology that provides functions for navigating to the next [`region`](https://www.w3.org/TR/wai-aria-1.3/#region) or [`button`](https://www.w3.org/TR/wai-aria-1.3/#button) *SHOULD* allow those functions to navigate to regions and buttons that have an `aria-brailleroledescription`.

[Assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) *SHOULD* expose the `aria-brailleroledescription` property as follows:

1. If the value of `aria-brailleroledescription` does not contain characters in [Unicode Braille Patterns](https://www.w3.org/TR/wai-aria-1.3/#dfn-unicode-braille), translate the value according to the user's preferred translation table.
2. Otherwise, pass the value to the user without translation.

The following two examples show the use of `aria-brailleroledescription` to abbreviate the role of a repeated non-interactive "slide" container in a web-based presentation application.

```
<div role="article" aria-roledescription="slide" aria-brailleroledescription="sld" id="slide" aria-labelledby="slideheading">
<h1 id="slideheading">Quarterly Report</h1>
<!-- remaining slide contents -->
</div>
```

```
<article aria-roledescription="slide" aria-brailleroledescription="sld" id="slide" aria-labelledby="slideheading">
<h1 id="slideheading">Quarterly Report</h1>
<!-- remaining slide contents -->
</div>
```

In the previous examples, a braille screen reader user would read "sld Quarterly Report" rather than the more verbose "slide Quarterly Report."

| Characteristic | Value |
| --- | --- |
| Used in Roles: | All elements of the base markup except for the following roles: [`generic`](https://www.w3.org/TR/wai-aria-1.3/#generic) |
| Value: | [string](https://www.w3.org/TR/wai-aria-1.3/#valuetype_string) |

#### `aria-busy` state

[Indicates](https://www.w3.org/TR/wai-aria-1.3/#dfn-indicates) an element is being modified and that assistive technologies could wait until the modifications are complete before exposing them to the user.

The default value of `aria-busy` is `false` for all elements. When `aria-busy` is `true` for an element, assistive technologies can ignore changes to content that is an [accessibility descendant](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-descendant) that element and then process all changes made during the busy period as a single, atomic update when `aria-busy` becomes `false`.

If it is necessary to make multiple additions, modifications, or removals within a container element that is already either partially or fully rendered, authors *MAY* set `aria-busy` to `true` on the container element before the first change, and then set it to `false` when the last change is complete. For example, if multiple changes to a [live region](https://www.w3.org/TR/wai-aria-1.3/#dfn-live-region) should be spoken as a single unit of speech, authors *MAY* set `aria-busy` to `true` while the changes are being made and then set it to `false` when the changes are complete and ready to be spoken.

If an element with role [`feed`](https://www.w3.org/TR/wai-aria-1.3/#feed) is marked busy, assistive technologies might defer rendering changes that occur inside the `feed` with the exception of user-initiated changes that occur inside the [`article`](https://www.w3.org/TR/wai-aria-1.3/#article) that the user is reading during the busy period.

If changes to a rendered [`widget`](https://www.w3.org/TR/wai-aria-1.3/#widget) would create a state where the [`widget`](https://www.w3.org/TR/wai-aria-1.3/#widget) is modifying [Allowed Accessibility Child Roles](https://www.w3.org/TR/wai-aria-1.3/#mustContain) during script execution, authors *MAY* set `aria-busy` to `true` on the [`widget`](https://www.w3.org/TR/wai-aria-1.3/#widget) during the update process. For example, if a rendered tree grid required a set of simultaneous updates to multiple discontiguous branches, an alternative to replacing the complete tree element with a single update would be to mark the tree busy while each of the branches are modified.

| Characteristic | Value |
| --- | --- |
| Used in Roles: | All elements of the base markup |
| Value: | [true/false](https://www.w3.org/TR/wai-aria-1.3/#valuetype_true-false) |

| Value | Description |
| --- | --- |
| **false (default)**: | There are no expected updates for the element. |
| true | The element is being updated. |

#### `aria-checked` state

[Indicates](https://www.w3.org/TR/wai-aria-1.3/#dfn-indicates) the current "checked" [state](https://www.w3.org/TR/wai-aria-1.3/#dfn-state) of checkboxes, radio buttons, and other [widgets](https://www.w3.org/TR/wai-aria-1.3/#dfn-widget). See related [`aria-pressed`](https://www.w3.org/TR/wai-aria-1.3/#aria-pressed) and [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected).

The [`aria-checked`](https://www.w3.org/TR/wai-aria-1.3/#aria-checked) [attribute](https://dom.spec.whatwg.org/#concept-attribute) indicates whether the [element](https://dom.spec.whatwg.org/#concept-element) is checked (`true`), unchecked (`false`), or represents a group of other elements that have a mixture of checked and unchecked values (`mixed`). Most inputs only support values of `true` and `false`, but the `mixed` value is supported by certain tri-state inputs such as a [`checkbox`](https://www.w3.org/TR/wai-aria-1.3/#checkbox) or [`menuitemcheckbox`](https://www.w3.org/TR/wai-aria-1.3/#menuitemcheckbox).

The `mixed` value is *not* supported on [`radio`](https://www.w3.org/TR/wai-aria-1.3/#radio), [`menuitemradio`](https://www.w3.org/TR/wai-aria-1.3/#menuitemradio), [`switch`](https://www.w3.org/TR/wai-aria-1.3/#switch) or any element that inherits from these, and [user agents](https://infra.spec.whatwg.org/#user-agent) *MUST* treat a `mixed` value as equivalent to `false` for those [roles](https://www.w3.org/TR/wai-aria-1.3/#dfn-role).

Examples using the `mixed` value of tri-state inputs are covered in the [ARIA Authoring Practices Guide](https://www.w3.org/WAI/ARIA/apg/).

| Characteristic | Value |
| --- | --- |
| Used in Roles: | [`checkbox`](https://www.w3.org/TR/wai-aria-1.3/#checkbox) [`menuitemcheckbox`](https://www.w3.org/TR/wai-aria-1.3/#menuitemcheckbox) [`menuitemradio`](https://www.w3.org/TR/wai-aria-1.3/#menuitemradio) [`option`](https://www.w3.org/TR/wai-aria-1.3/#option) [`radio`](https://www.w3.org/TR/wai-aria-1.3/#radio) [`switch`](https://www.w3.org/TR/wai-aria-1.3/#switch) |
| Inherits into Roles: | [`treeitem`](https://www.w3.org/TR/wai-aria-1.3/#treeitem) |
| Value: | [tristate](https://www.w3.org/TR/wai-aria-1.3/#valuetype_tristate) |

| Value | Description |
| --- | --- |
| false | The element supports being checked but is not currently checked. |
| mixed | Indicates a mixed mode value for a tri-state checkbox or menuitemcheckbox. |
| true | The element is checked. |
| **undefined** (default) | The element does not support being checked. |

#### `aria-colcount` property

[Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) the total number of columns in a [`table`](https://www.w3.org/TR/wai-aria-1.3/#table), [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid), or [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid). See related [`aria-colindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-colindex).

If all of the columns are present in the DOM, it is not necessary to set this [attribute](https://dom.spec.whatwg.org/#concept-attribute) as the [user agent](https://infra.spec.whatwg.org/#user-agent) can automatically calculate the total number of columns. However, if only a portion of the columns is present in the DOM at a given moment, this attribute is needed to provide an explicit indication of the number of columns in the full table.

Authors *MUST* set the value of [`aria-colcount`](https://www.w3.org/TR/wai-aria-1.3/#aria-colcount) to an integer equal to the number of columns in the full table. If the total number of columns is unknown, authors *MUST* set the value of [`aria-colcount`](https://www.w3.org/TR/wai-aria-1.3/#aria-colcount) to `-1` to indicate that the value should not be calculated by the user agent.

The following example shows a grid with 16 columns, of which columns 2, 3, 4, and 9 are displayed to the user.

```
<div role="grid" aria-colcount="16">
  <div role="rowgroup">
    <div role="row">
      <span role="columnheader" aria-colindex="2">First Name</span>
      <span role="columnheader" aria-colindex="3">Last Name</span>
      <span role="columnheader" aria-colindex="4">Company</span>
      <span role="columnheader" aria-colindex="9">Phone</span>
    </div>
  </div>
  <div role="rowgroup">
    <div role="row">
      <span role="gridcell" aria-colindex="2">Fred</span>
      <span role="gridcell" aria-colindex="3">Jackson</span>
      <span role="gridcell" aria-colindex="4">Acme, Inc.</span>
      <span role="gridcell" aria-colindex="9">555-1234</span>
    </div>
    <div role="row">
      <span role="gridcell" aria-colindex="2">Sara</span>
      <span role="gridcell" aria-colindex="3">James</span>
      <span role="gridcell" aria-colindex="4">Acme, Inc.</span>
      <span role="gridcell" aria-colindex="9">555-1235</span>
    </div>
   …
  </div>
</div>
```

| Characteristic | Value |
| --- | --- |
| Used in Roles: | [`table`](https://www.w3.org/TR/wai-aria-1.3/#table) |
| Inherits into Roles: | [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid) [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid) |
| Value: | [integer](https://www.w3.org/TR/wai-aria-1.3/#valuetype_integer) |

#### `aria-colindex` property

[Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) an [element's](https://dom.spec.whatwg.org/#concept-element) column index or position with respect to the total number of columns within a [`table`](https://www.w3.org/TR/wai-aria-1.3/#table), [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid), or [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid). See related [`aria-colindextext`](https://www.w3.org/TR/wai-aria-1.3/#aria-colindextext), [`aria-colcount`](https://www.w3.org/TR/wai-aria-1.3/#aria-colcount), and [`aria-colspan`](https://www.w3.org/TR/wai-aria-1.3/#aria-colspan).

If all of the columns are present in the DOM, it is not necessary to set this [attribute](https://dom.spec.whatwg.org/#concept-attribute) as the [user agent](https://infra.spec.whatwg.org/#user-agent) can automatically calculate the column index of each cell or [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell). However, if only a portion of the columns is present in the DOM at a given moment, this attribute is needed to provide an explicit indication of the column of each cell or gridcell with respect to the full table.

Authors *MUST* set the value for [`aria-colindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-colindex) to an integer greater than or equal to 1, greater than the [`aria-colindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-colindex) value of any previous elements within the same row, and less than or equal to the number of columns in the full table. For a cell or gridcell which spans multiple columns, authors *MUST* set the value of [`aria-colindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-colindex) to the start of the span.

If the set of columns which is present in the DOM is contiguous, and if there are no cells which span more than one row or column in that set, then authors *MAY* place [`aria-colindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-colindex) on each row, setting the value to the index of the first column of the set. Otherwise, authors *SHOULD* place [`aria-colindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-colindex) on all of the [accessibility children](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) of each row.

The following example shows a grid with 16 columns, of which columns 2 through 5 are displayed to the user. Because the set of columns is contiguous, [`aria-colindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-colindex) can be placed on each row.

```
<div role="grid" aria-colcount="16">
  <div role="rowgroup">
    <div role="row" aria-colindex="2">
      <span role="columnheader">First Name</span>
      <span role="columnheader">Last Name</span>
      <span role="columnheader">Company</span>
      <span role="columnheader">Address</span>
    </div>
  </div>
  <div role="rowgroup">
    <div role="row" aria-colindex="2">
      <span role="gridcell">Fred</span>
      <span role="gridcell">Jackson</span>
      <span role="gridcell">Acme, Inc.</span>
      <span role="gridcell">123 Broad St.</span>
    </div>
    <div role="row" aria-colindex="2">
      <span role="gridcell">Sara</span>
      <span role="gridcell">James</span>
      <span role="gridcell">Acme, Inc.</span>
      <span role="gridcell">123 Broad St.</span>
    </div>
   …
  </div>
</div>
```

The following example shows a grid with 16 columns, of which columns 2 through 5 are displayed to the user. While the set of columns is contiguous, some of the cells span multiple rows. As a result, [`aria-colindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-colindex) needs to be placed on all of the [accessibility children](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) of each row.

```
<div role="grid" aria-colcount="16">
  <div role="rowgroup">
    <div role="row">
      <span role="columnheader" aria-colindex="2">First Name</span>
      <span role="columnheader" aria-colindex="3">Last Name</span>
      <span role="columnheader" aria-colindex="4">Company</span>
      <span role="columnheader" aria-colindex="5">Address</span>
    </div>
  </div>
  <div role="rowgroup">
    <div role="row">
      <span role="gridcell" aria-colindex="2">Fred</span>
      <span role="gridcell" aria-colindex="3">Jackson</span>
      <span role="gridcell" aria-colindex="4" aria-rowspan="2">Acme, Inc.</span>
      <span role="gridcell" aria-colindex="5" aria-rowspan="2">123 Broad St.</span>
    </div>
    <div role="row">
      <span role="gridcell" aria-colindex="2">Sara</span>
      <span role="gridcell" aria-colindex="3">James</span>
    </div>
   …
  </div>
</div>
```

The following example shows a grid with 16 columns, of which columns 2, 3, 4, and 9 are displayed to the user. Because the set of columns is non-contiguous, [`aria-colindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-colindex) needs to be placed on all of the [accessibility children](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) of each row.

```
<div role="grid" aria-colcount="16">
  <div role="rowgroup">
    <div role="row">
      <span role="columnheader" aria-colindex="2">First Name</span>
      <span role="columnheader" aria-colindex="3">Last Name</span>
      <span role="columnheader" aria-colindex="4">Company</span>
      <span role="columnheader" aria-colindex="9">Phone</span>
    </div>
  </div>
  <div role="rowgroup">
    <div role="row">
      <span role="gridcell" aria-colindex="2">Fred</span>
      <span role="gridcell" aria-colindex="3">Jackson</span>
      <span role="gridcell" aria-colindex="4">Acme, Inc.</span>
      <span role="gridcell" aria-colindex="9">555-1234</span>
    </div>
    <div role="row">
      <span role="gridcell" aria-colindex="2">Sara</span>
      <span role="gridcell" aria-colindex="3">James</span>
      <span role="gridcell" aria-colindex="4">Acme, Inc.</span>
      <span role="gridcell" aria-colindex="9">555-1235</span>
    </div>
   …
  </div>
</div>
```

| Characteristic | Value |
| --- | --- |
| Used in Roles: | [`cell`](https://www.w3.org/TR/wai-aria-1.3/#cell) [`row`](https://www.w3.org/TR/wai-aria-1.3/#row) |
| Inherits into Roles: | [`columnheader`](https://www.w3.org/TR/wai-aria-1.3/#columnheader) [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell) [`rowheader`](https://www.w3.org/TR/wai-aria-1.3/#rowheader) |
| Value: | [integer](https://www.w3.org/TR/wai-aria-1.3/#valuetype_integer) |

#### `aria-colindextext` property

[Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) a human readable text alternative of [`aria-colindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-colindex). See related [`aria-rowindextext`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowindextext).

Authors *SHOULD* only use `aria-colindextext` when the provided or calculated value of [`aria-colindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-colindex) is not meaningful or does not reflect the displayed index, as is the case with spreadsheets and chess boards.

Authors *SHOULD NOT* use `aria-colindextext` as a replacement for [`aria-colindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-colindex) because some assistive technologies rely upon the numeric column index for the purpose of keeping track of the user's position or providing alternative table navigation.

Note

Unlike [`aria-colindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-colindex), `aria-colindextext` is not a supported property of [`row`](https://www.w3.org/TR/wai-aria-1.3/#row) because user agents have no way to reliably calculate `aria-colindextext` for the purpose of exposing its value on the [`cell`](https://www.w3.org/TR/wai-aria-1.3/#cell) or [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell).

| Characteristic | Value |
| --- | --- |
| Used in Roles: | [`cell`](https://www.w3.org/TR/wai-aria-1.3/#cell) |
| Inherits into Roles: | [`columnheader`](https://www.w3.org/TR/wai-aria-1.3/#columnheader) [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell) [`rowheader`](https://www.w3.org/TR/wai-aria-1.3/#rowheader) |
| Value: | [string](https://www.w3.org/TR/wai-aria-1.3/#valuetype_integer) |

#### `aria-colspan` property

[Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) the number of columns spanned by a cell or gridcell within a [`table`](https://www.w3.org/TR/wai-aria-1.3/#table), [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid), or [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid). See related [`aria-colindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-colindex) and [`aria-rowspan`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowspan).

This [attribute](https://dom.spec.whatwg.org/#concept-attribute) is intended for cells and gridcells which are not contained in a native table. When defining the column span of cells or gridcells in a native table, authors *SHOULD* use the host language's attribute instead of [`aria-colspan`](https://www.w3.org/TR/wai-aria-1.3/#aria-colspan). If [`aria-colspan`](https://www.w3.org/TR/wai-aria-1.3/#aria-colspan) is used on an element for which the host language provides an equivalent attribute, [user agents](https://infra.spec.whatwg.org/#user-agent) *MUST* ignore the value of [`aria-colspan`](https://www.w3.org/TR/wai-aria-1.3/#aria-colspan) and instead expose the value of the host language's attribute to [assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology).

Authors *MUST* set the value of [`aria-colspan`](https://www.w3.org/TR/wai-aria-1.3/#aria-colspan) to an integer greater than or equal to 1 and less than the value which would cause the cell or gridcell to overlap the next cell or gridcell in the same row.

| Characteristic | Value |
| --- | --- |
| Used in Roles: | [`cell`](https://www.w3.org/TR/wai-aria-1.3/#cell) |
| Inherits into Roles: | [`columnheader`](https://www.w3.org/TR/wai-aria-1.3/#columnheader) [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell) [`rowheader`](https://www.w3.org/TR/wai-aria-1.3/#rowheader) |
| Value: | [integer](https://www.w3.org/TR/wai-aria-1.3/#valuetype_integer) |

#### `aria-controls` property

[Identifies](https://www.w3.org/TR/wai-aria-1.3/#dfn-identifies) the [element](https://dom.spec.whatwg.org/#concept-element) (or elements) whose contents or presence are controlled by the focused element or composite widget. See related [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) and [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns).

The `aria-controls` property is for referencing elements that are modified by the user interacting with the currently focused element or composite widget. The presence of `aria-controls` enables [assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) to programmatically associate the currently focused element with the element or elements it controls. For instance, it can be used to inform users that by interacting with the controlling element they have revealed an element or elements that were previously in the hidden state. Or, by interacting with an element, they caused the selection or value of a controlled element to change.

Instance where an `aria-controls` association could be made:

- Interacting with a text field or editable combobox results in the display of a listbox popup. Upon entering text, the associated listbox is filtered, or the selected option changes to match the text value entered by the user.
- A tree view representing a table of contents where choosing a treeitem updates content of a neighboring document pane.
- A series of checkboxes can each control what commodity prices are tracked live in a table or graph.
- An interactive element reveals associated content when selected. For instance, selecting a tab control reveals its associated tab panel. Or checking a radio button reveals additional information or form controls related to the chosen radio button.
- Radio buttons allow for filtering to a listing of search results.

Additionally, the `aria-controls` property supports multiple ID references. For example, a control can be used to highlight different instances of spelling errors. A user agent *MAY* convey to a user that there are a number of related controlled elements (the misspellings), allow the user to navigate to the controlled elements in sequence, or both.

| Characteristic | Value |
| --- | --- |
| Used in Roles: | All elements of the base markup |
| Value: | [ID reference list](https://www.w3.org/TR/wai-aria-1.3/#valuetype_idref_list) |

#### `aria-current` state

[Indicates](https://www.w3.org/TR/wai-aria-1.3/#dfn-indicates) the [element](https://dom.spec.whatwg.org/#concept-element) that represents the current item within a container or set of related elements.

The [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) [attribute](https://dom.spec.whatwg.org/#concept-attribute) is a token type. Any value not included in the list of allowed values *SHOULD* be treated by [assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) as if the value `true` had been provided. If the attribute is not present or its value is the empty string or `undefined`, the default value of `false` applies and the [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) [state](https://www.w3.org/TR/wai-aria-1.3/#dfn-state) *MUST NOT* be exposed by user agents or assistive technologies.

The [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) attribute is used when an element within a set of related elements is visually styled to indicate it is the current item in the set. For example:

- A `page` token used to indicate a page within a set of pages, where the element is visually styled to represent the current page.
- A `step` token used to indicate a step within a step-based process, where the element is visually styled to represent the current step.
- A `location` token used to indicate the element that is visually styled as the current component, such as within a flow chart.
- A `date` token used to indicate the current date within a calendar or other date collection.
- A `time` token used to indicate the current time within a timetable or other time collection.

Authors *SHOULD* only mark one element in a set of elements as current with [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current).

Authors *SHOULD NOT* use the [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) attribute as a substitute for [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected) in widgets where [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected) has the same meaning. For example, in a [`tablist`](https://www.w3.org/TR/wai-aria-1.3/#tablist), [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected) is used on a [`tab`](https://www.w3.org/TR/wai-aria-1.3/#tab) to indicate the currently-displayed [`tabpanel`](https://www.w3.org/TR/wai-aria-1.3/#tabpanel).

Note

In some use cases for widgets that support [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected), current and selected can have different meanings and can both be used within the same set of elements. For example, `aria-current="page"` can be used in a navigation [`tree`](https://www.w3.org/TR/wai-aria-1.3/#tree) to indicate which page is currently displayed, while `aria-selected="true"` indicates which page will be displayed if the user activates the [`treeitem`](https://www.w3.org/TR/wai-aria-1.3/#treeitem). Furthermore, the same tree can support operating on one or more selected pages (treeitems) by way of a context menu containing options such as "delete" and "move."

| Characteristic | Value |
| --- | --- |
| Used in Roles: | All elements of the base markup |
| Value: | [token](https://www.w3.org/TR/wai-aria-1.3/#valuetype_token) |

| Value | Description |
| --- | --- |
| page | Represents the current page within a set of pages. |
| step | Represents the current step within a process. |
| location | Represents the current location within an environment or context. |
| date | Represents the current date within a collection of dates. |
| time | Represents the current time within a set of times. |
| true | Represents the current item within a set. |
| **false (default)** | Does not represent the current item within a set. |

#### `aria-describedby` property

[Identifies](https://www.w3.org/TR/wai-aria-1.3/#dfn-identifies) the [element](https://dom.spec.whatwg.org/#concept-element) (or elements) that describes the [object](https://www.w3.org/TR/wai-aria-1.3/#dfn-object). See related [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) and [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description).

The [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) attribute is similar to [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) in that both reference other elements to calculate a text alternative (an accessible name, and description, respectively). While a concise accessible name is preferable, a description can either be concise, or provide more verbose information.

The element or elements referenced by the aria-describedby comprise the entire description. Include ID references to multiple elements if necessary, or enclose a set of elements (e.g., paragraphs) with the element referenced by the ID.

| Characteristic | Value |
| --- | --- |
| Related Concepts: | `<label>` in HTML online help HTML table cell headers |
| Used in Roles: | All elements of the base markup |
| Value: | [ID reference list](https://www.w3.org/TR/wai-aria-1.3/#valuetype_idref_list) |

#### `aria-description` property

[Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) a string value that describes or annotates the current element. See related [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby).

The [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) attribute is similar to [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) in that both provide a flat string to associate with the element (an accessible description, and name, respectively). Unlike an accessible name, which is generally preferred to be concise, a description can provide more verbose information, as necessary.

The purpose of [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) is the same as that of [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby). It provides the user with additional descriptive text for the object. The most common [accessibility API](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-api) mapping for a description is the [accessible description](https://www.w3.org/TR/accname-1.2/#dfn-accessible-description) property. User agents *MUST* give precedence to [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) over [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) when computing the accessible description property.

In cases where providing a visible description is not the desired user experience, authors *MAY* set the accessible description of the element using [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description). However, if the description text is available in the DOM, authors *SHOULD NOT* use [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description), but should use one of the following instead:

- Authors *SHOULD* use [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) when the related description or annotation elements contain a simple, small description that is best experienced as a flat string, rather than by having the user navigate to them.
- Authors *SHOULD* use [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) when the related description or annotation elements contain useful semantics or structure, or there is a lot of content within them, making it difficult to experience as a flat string. Using [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) will allow assistive technology users to visit the structured content and provide additional navigation commands, making it easier to understand the structure, or to experience the information in smaller pieces.

| Characteristic | Value |
| --- | --- |
| Related Concepts: | `title` attribute in HTML |
| Used in Roles: | All elements of the base markup |
| Value: | [string](https://www.w3.org/TR/wai-aria-1.3/#valuetype_string) |

#### `aria-details` property

[Identifies](https://www.w3.org/TR/wai-aria-1.3/#dfn-identifies) the [element](https://dom.spec.whatwg.org/#concept-element) (or elements) that provide additional information related to the [object](https://www.w3.org/TR/wai-aria-1.3/#dfn-object). See related [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby).

The `aria-details` property is for referencing elements that provide more detailed information than would normally be provided via [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby). The presence of `aria-details` enables [assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) to make users aware of the availability of extended information and navigate to it. Authors *SHOULD* ensure that elements referenced by `aria-details` are visible to all users.

Assistive technologies can use the role of elements referenced by the `aria-details` property to help users understand the types of information associated with the element. Authors *MAY* convey the type of details associated with an element as follows:

- Comment: `aria-details` refers to an element with role [`comment`](https://www.w3.org/TR/wai-aria-1.3/#comment).
- Definition: `aria-details` is applied to an element with role [`term`](https://www.w3.org/TR/wai-aria-1.3/#term) and refers to an element with role [`definition`](https://www.w3.org/TR/wai-aria-1.3/#definition).
- Caption: `aria-details` is applied to an element with role [`figure`](https://www.w3.org/TR/wai-aria-1.3/#figure) and refers to an element with role [`caption`](https://www.w3.org/TR/wai-aria-1.3/#caption), or an element within a `caption`.
- Footnote: `aria-details` refers to an element with role `doc-footnote`. This role is defined in [[DPUB-ARIA-1.0](https://www.w3.org/TR/wai-aria-1.3/#bib-dpub-aria-1-0)].
- Endnote: `aria-details` refers to an element with role `doc-endnote`. This role is defined in [[DPUB-ARIA-1.0](https://www.w3.org/TR/wai-aria-1.3/#bib-dpub-aria-1-0)].
- Description or general annotation: `aria-details` refers to an element with any other role.

Unlike elements referenced by `aria-describedby`, elements referenced by `aria-details` are not used in the Accessible Description Computation as defined in the [Accessible Name and Description Computation](https://www.w3.org/TR/accname-1.2/) [[ACCNAME-1.2](https://www.w3.org/TR/wai-aria-1.3/#bib-accname-1-2)]. Thus, the content of elements referenced by `aria-details` are not flattened to a string when presented to assistive technology users. This makes `aria-details` particularly useful when converting the information to a string would cause a loss of information or make the extended information more difficult to understand.

The `aria-details` property supports referring to multiple elements. For example, a paragraph in a document editor might reference multiple comments that are not related to each other. If a user agent relies on an accessibility API that does not support exposing multiple descriptive relations, the user agent *SHOULD* expose the relationship to the first element referenced by `aria-details`.

It is valid for an element to have both `aria-details` and a description specified with either `aria-describedby` or `aria-description`. If a user agent relies on an accessibility API that does not support exposing multiple descriptive relations, and if an element has both `aria-details` and [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby), the user agent *SHOULD* expose the `aria-details` relation and the description string computed from the [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) relationship.

A common use for `aria-details` is in digital publishing where an extended description needs to be conveyed in a book that requires structural markup or the embedding of other technology to provide illustrative content. The following example demonstrates this scenario.

```
<!-- Provision of an extended description -->
<img src="pythagorean.jpg" alt="Pythagorean Theorem" aria-details="det">
<details id="det">
  <summary>Example</summary>
  <p>
    The Pythagorean Theorem is a relationship in Euclidean Geometry between the three sides of
    a right triangle, where the square of the hypotenuse is the sum of the squares of the two
    opposing sides.
  </p>
  <p>
    The following drawing illustrates an application of the Pythagorean Theorem when used to
    construct a skateboard ramp.
  </p>
  <object data="skatebd-ramp.svg"  type="image/svg+xml"></object>
  <p>
    In this example you will notice a skateboard ramp with a base and vertical board whose width
    is the width of the ramp. To compute how long the ramp must be, simply calculate the
    base length, square it, sum it with the square of the height of the ramp, and take the
    square root of the sum.
  </p>
</details>
```

Alternatively, `aria-details` can refer to a link to a web page having the extended description, as shown in the following example.

```
<!-- Provision of an extended description -->
<img src="pythagorean.jpg" alt="Pythagorean Theorem" aria-details="det">
<p>
  See an <a href="https://example.com/pt.html" id="det">Application of the Pythagorean Theorem</a>.
</p>
```

| Characteristic | Value |
| --- | --- |
| Used in Roles: | All elements of the base markup |
| Value: | [ID reference list](https://www.w3.org/TR/wai-aria-1.3/#valuetype_idref_list) |

#### `aria-disabled` state

[Indicates](https://www.w3.org/TR/wai-aria-1.3/#dfn-indicates) that the [element](https://dom.spec.whatwg.org/#concept-element) is [perceivable](https://www.w3.org/TR/wai-aria-1.3/#dfn-perceivable) but disabled, so it is not editable or otherwise [operable](https://www.w3.org/TR/wai-aria-1.3/#dfn-operable). See related [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) and [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.3/#aria-readonly).

For example, irrelevant options in a radio group can be disabled. Disabled elements might not receive focus from the tab order. For some disabled elements, applications might choose not to support navigation to descendants. In addition to setting the [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) attribute, authors *SHOULD* change the appearance (grayed out, etc.) to indicate that the item has been disabled.

The [state](https://www.w3.org/TR/wai-aria-1.3/#dfn-state) of being disabled applies to the element with aria-disabled and all [focusable](https://www.w3.org/TR/wai-aria-1.3/#dfn-focusable) descendant elements of the element on which the [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) [attribute](https://dom.spec.whatwg.org/#concept-attribute) is applied.

Note

While [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) and proper scripting can successfully disable an element with role [`link`](https://www.w3.org/TR/wai-aria-1.3/#link), fully disabling a host language equivalent can be problematic. Authors are advised not to use [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) on elements that cannot be disabled through features of the host language alone.

Note: Usage on columnheader, rowheader and row

While [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) is currently supported on [`columnheader`](https://www.w3.org/TR/wai-aria-1.3/#columnheader), [`rowheader`](https://www.w3.org/TR/wai-aria-1.3/#rowheader), and [`row`](https://www.w3.org/TR/wai-aria-1.3/#row), in a future version the working group plans to prohibit its use on elements with any of those three roles except when they are in the context of a [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid) or [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid).

Note

This state is being deprecated as a global state in ARIA 1.2. In future versions it will only be allowed on roles where it is specifically supported.

| Characteristic | Value |
| --- | --- |
| Used in Roles: | [`application`](https://www.w3.org/TR/wai-aria-1.3/#application) [`button`](https://www.w3.org/TR/wai-aria-1.3/#button) [`composite`](https://www.w3.org/TR/wai-aria-1.3/#composite) [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell) [`group`](https://www.w3.org/TR/wai-aria-1.3/#group) [`input`](https://www.w3.org/TR/wai-aria-1.3/#input) [`link`](https://www.w3.org/TR/wai-aria-1.3/#link) [`menuitem`](https://www.w3.org/TR/wai-aria-1.3/#menuitem) [`scrollbar`](https://www.w3.org/TR/wai-aria-1.3/#scrollbar) [`separator`](https://www.w3.org/TR/wai-aria-1.3/#separator) [`tab`](https://www.w3.org/TR/wai-aria-1.3/#tab) |
| Inherits into Roles: | [`checkbox`](https://www.w3.org/TR/wai-aria-1.3/#checkbox) [`columnheader`](https://www.w3.org/TR/wai-aria-1.3/#columnheader) [`combobox`](https://www.w3.org/TR/wai-aria-1.3/#combobox) [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid) [`listbox`](https://www.w3.org/TR/wai-aria-1.3/#listbox) [`menu`](https://www.w3.org/TR/wai-aria-1.3/#menu) [`menubar`](https://www.w3.org/TR/wai-aria-1.3/#menubar) [`menuitemcheckbox`](https://www.w3.org/TR/wai-aria-1.3/#menuitemcheckbox) [`menuitemradio`](https://www.w3.org/TR/wai-aria-1.3/#menuitemradio) [`option`](https://www.w3.org/TR/wai-aria-1.3/#option) [`radio`](https://www.w3.org/TR/wai-aria-1.3/#radio) [`radiogroup`](https://www.w3.org/TR/wai-aria-1.3/#radiogroup) [`row`](https://www.w3.org/TR/wai-aria-1.3/#row) [`rowheader`](https://www.w3.org/TR/wai-aria-1.3/#rowheader) [`searchbox`](https://www.w3.org/TR/wai-aria-1.3/#searchbox) [`select`](https://www.w3.org/TR/wai-aria-1.3/#select) [`slider`](https://www.w3.org/TR/wai-aria-1.3/#slider) [`spinbutton`](https://www.w3.org/TR/wai-aria-1.3/#spinbutton) [`switch`](https://www.w3.org/TR/wai-aria-1.3/#switch) [`tablist`](https://www.w3.org/TR/wai-aria-1.3/#tablist) [`textbox`](https://www.w3.org/TR/wai-aria-1.3/#textbox) [`toolbar`](https://www.w3.org/TR/wai-aria-1.3/#toolbar) [`tree`](https://www.w3.org/TR/wai-aria-1.3/#tree) [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid) [`treeitem`](https://www.w3.org/TR/wai-aria-1.3/#treeitem) |
| Value: | [true/false](https://www.w3.org/TR/wai-aria-1.3/#valuetype_true-false) |

| Value | Description |
| --- | --- |
| **false (default)** | The element is enabled. |
| true | The element and all focusable descendants are disabled and its value cannot be changed by the user. |

#### `aria-dropeffect` property

[Deprecated in ARIA 1.1] Indicates what functions can be performed when a dragged object is released on the drop target.

Note

The `aria-dropeffect` property is expected to be replaced by a new feature in a future version of WAI-ARIA. Authors are therefore advised to treat `aria-dropeffect` as [deprecated](https://www.w3.org/TR/wai-aria-1.3/#dfn-deprecated).

This [property](https://www.w3.org/TR/wai-aria-1.3/#dfn-property) allows assistive technologies to convey the possible drag options available to users, including whether a pop-up menu of choices is provided by the application. Typically, drop effect functions can only be provided once an object has been grabbed for a drag operation as the drop effect functions available are dependent on the object being dragged.

More than one drop effect can be supported for a given [element](https://dom.spec.whatwg.org/#concept-element). Therefore, the value of this [attribute](https://dom.spec.whatwg.org/#concept-attribute) is a space-separated set of tokens indicating the possible effects, or `none` if there is no supported operation. In addition to setting the [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) attribute, authors *SHOULD* show a visual indication of potential drop targets.

| Characteristic | Value |
| --- | --- |
| Used in Roles: | All elements of the base markup |
| Value: | [token list](https://www.w3.org/TR/wai-aria-1.3/#valuetype_token_list) |

| Value | Description |
| --- | --- |
| copy | A duplicate of the source object will be dropped into the target. |
| execute | A function supported by the drop target is executed, using the drag source as an input. |
| link | A reference or shortcut to the dragged object will be created in the target object. |
| move | The source object will be removed from its current location and dropped into the target. |
| **none (default)** | No operation can be performed; effectively cancels the drag operation if an attempt is made to drop on this object. Ignored if combined with any other token value. e.g., 'none copy' is equivalent to a 'copy' value. |
| popup | There is a popup menu or dialog that allows the user to choose one of the drag operations (copy, move, link, execute) and any other drag functionality, such as cancel. |

#### `aria-errormessage` property

[Identifies](https://www.w3.org/TR/wai-aria-1.3/#dfn-identifies) the [element](https://dom.spec.whatwg.org/#concept-element) (or elements) that provides an error message for an [object](https://www.w3.org/TR/wai-aria-1.3/#dfn-object). See related [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) and [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby).

The `aria-errormessage` attribute references other elements that contain error message text. Authors *MUST* use [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) in conjunction with `aria-errormessage`.

When the value of an object is not valid, [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) is set to `true`, which indicates that the message contained by elements referenced by `aria-errormessage` is pertinent.

When an object is in a valid state, it has either [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) set to `false` or it does not have the [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) attribute. Authors *MAY* use `aria-errormessage` on an object that is currently valid, but only if the elements referenced by `aria-errormessage` are [hidden from all users](https://www.w3.org/TR/wai-aria-1.3/#dfn-hide-from-all-users), because the message they contain is not pertinent.

When `aria-errormessage` is pertinent, authors *MUST* ensure the content is not [hidden from all users](https://www.w3.org/TR/wai-aria-1.3/#dfn-hide-from-all-users) so users can navigate to and examine the error message. Similarly, when `aria-errormessage` is not pertinent, authors *MUST* either ensure the content is [hidden from all users](https://www.w3.org/TR/wai-aria-1.3/#dfn-hide-from-all-users) or remove the `aria-errormessage` attribute or its value.

User agents *MUST NOT* expose `aria-errormessage` for an object with an [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) value of `false`.

Authors *MAY* call attention to a new error message with a live region by modifying inserting the error message into the contents of a existing, rendered element with a [live region role](https://www.w3.org/TR/wai-aria-1.3/#live_region_roles), such as [`alert`](https://www.w3.org/TR/wai-aria-1.3/#alert). A live region notification is appropriate when an error message is displayed to users after they have provided an invalid value.

A typical message describes what is wrong and informs users what is required. For example, an error message might be, Invalid time: the time must be between 9:00 AM and 5:00 PM. The following example code shows markup for an initial valid state and for a subsequent invalid state. Note the changes to [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) on the text input [object](https://www.w3.org/TR/wai-aria-1.3/#dfn-object), and to [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) on the [element](https://dom.spec.whatwg.org/#concept-element) containing the text of the error message:

```
<!-- Initial valid state -->
<label for="startTime"> Please enter a start time for the meeting: </label>
<input id="startTime" type="text" aria-errormessage="msgID" value="" aria-invalid="false">
<span id="msgID" role="alert"></span>

<!-- User has input an invalid value -->
<label for="startTime"> Please enter a start time for the meeting: </label>
<input id="startTime" type="text" aria-errormessage="msgID" aria-invalid="true" value="11:30 PM" >
    <span id="msgID" role="alert">Invalid time: the time must be between 9:00 AM and 5:00 PM</span>
```

Note

This example uses `role="alert"` (which includes an implicit value of `aria-live="assertive"`) to indicate that assistive technologies will immediately announce the error message rather than completing other queued announcements first. This increases the likelihood that users are aware of the error message before they move focus out of the input.

Note

This state has been deprecated as a global state in ARIA 1.2. It is only supported on [live region roles](https://www.w3.org/TR/wai-aria-1.3/#live_region_roles).

| Characteristic | Value |
| --- | --- |
| Used in Roles: | [`application`](https://www.w3.org/TR/wai-aria-1.3/#application) [`checkbox`](https://www.w3.org/TR/wai-aria-1.3/#checkbox) [`combobox`](https://www.w3.org/TR/wai-aria-1.3/#combobox) [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell) [`listbox`](https://www.w3.org/TR/wai-aria-1.3/#listbox) [`radiogroup`](https://www.w3.org/TR/wai-aria-1.3/#radiogroup) [`slider`](https://www.w3.org/TR/wai-aria-1.3/#slider) [`spinbutton`](https://www.w3.org/TR/wai-aria-1.3/#spinbutton) [`textbox`](https://www.w3.org/TR/wai-aria-1.3/#textbox) [`tree`](https://www.w3.org/TR/wai-aria-1.3/#tree) |
| Inherits into Roles: | [`columnheader`](https://www.w3.org/TR/wai-aria-1.3/#columnheader) [`rowheader`](https://www.w3.org/TR/wai-aria-1.3/#rowheader) [`searchbox`](https://www.w3.org/TR/wai-aria-1.3/#searchbox) [`switch`](https://www.w3.org/TR/wai-aria-1.3/#switch) [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid) |
| Value: | [ID reference list](https://www.w3.org/TR/wai-aria-1.3/#valuetype_idref_list) |

#### `aria-expanded` state

[Indicates](https://www.w3.org/TR/wai-aria-1.3/#dfn-indicates) whether a related element is expanded (shown) or collapsed (hidden).

The [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.3/#aria-expanded) attribute is applied to a [focusable](https://www.w3.org/TR/wai-aria-1.3/#dfn-focusable), interactive element that toggles visibility of content of a different element. If the element with [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.3/#aria-expanded) is also a [`treeitem`](https://www.w3.org/TR/wai-aria-1.3/#treeitem) in a [`tree`](https://www.w3.org/TR/wai-aria-1.3/#tree) or a [`row`](https://www.w3.org/TR/wai-aria-1.3/#row) in a [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid), then the author *SHOULD* ensure the element is also the [accessibility parent](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-parent) of the content it expands and collapses. Otherwise, the author *SHOULD* ensure the element with [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.3/#aria-expanded) is not the [accessibility parent](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-parent) of the content that is expanding or collapsing. Rather, identify that relationship between the interactive element and the element being controlled using [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls).

For example, [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.3/#aria-expanded) is applied to a parent [`treeitem`](https://www.w3.org/TR/wai-aria-1.3/#treeitem) to indicate whether its child branch of the tree is shown.

```
<ul role="tree">
  <li role="treeitem" aria-expanded="false" aria-selected="false">
    <span>Fruits</span>
    <ul role="group" hidden>
      <li role="treeitem" aria-selected="false">Apricot</li>
      <li role="treeitem" aria-selected="false">Mangosteen</li>
      <li role="treeitem" aria-selected="false">Yuzu</li>
    </ul>
  </li>
</ul>
```

Similarly, it can be applied to a [`button`](https://www.w3.org/TR/wai-aria-1.3/#button) to control the visibility of another element and its content on the current page.

```
<button type="button" aria-controls="mangosteen" aria-expanded="false">Mangosteen</button>
<div id="mangosteen" hidden>
  An edible fruit native to tropical lands surrounding the Indian Ocean.
</div>
```

| Characteristic | Value |
| --- | --- |
| Used in Roles: | [`application`](https://www.w3.org/TR/wai-aria-1.3/#application) [`button`](https://www.w3.org/TR/wai-aria-1.3/#button) [`checkbox`](https://www.w3.org/TR/wai-aria-1.3/#checkbox) [`combobox`](https://www.w3.org/TR/wai-aria-1.3/#combobox) [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell) [`link`](https://www.w3.org/TR/wai-aria-1.3/#link) [`menuitem`](https://www.w3.org/TR/wai-aria-1.3/#menuitem) [`row`](https://www.w3.org/TR/wai-aria-1.3/#row) [`rowheader`](https://www.w3.org/TR/wai-aria-1.3/#rowheader) [`tab`](https://www.w3.org/TR/wai-aria-1.3/#tab) [`treeitem`](https://www.w3.org/TR/wai-aria-1.3/#treeitem) |
| Inherits into Roles: | [`columnheader`](https://www.w3.org/TR/wai-aria-1.3/#columnheader) [`menuitemcheckbox`](https://www.w3.org/TR/wai-aria-1.3/#menuitemcheckbox) [`menuitemradio`](https://www.w3.org/TR/wai-aria-1.3/#menuitemradio) [`switch`](https://www.w3.org/TR/wai-aria-1.3/#switch) |
| Value: | [true/false/undefined](https://www.w3.org/TR/wai-aria-1.3/#valuetype_true-false-undefined) |

| Value | Description |
| --- | --- |
| false | The grouping element this element controls or is the accessibility parent of is collapsed. |
| true | The grouping element this element controls or is the accessibility parent of is expanded. |
| **undefined (default)** | The element does not own or control a grouping element that is expandable. |

#### `aria-flowto` property

[Identifies](https://www.w3.org/TR/wai-aria-1.3/#dfn-identifies) the next [element](https://dom.spec.whatwg.org/#concept-element) (or elements) in an alternate reading order of content which, at the user's discretion, allows assistive technology to override the general default of reading in document source order.

When [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) has a single ID reference, it allows [assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) to, at the user's request, forego normal document reading order and go to the targeted [object](https://www.w3.org/TR/wai-aria-1.3/#dfn-object). However, when [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) is provided with multiple ID references, assistive technologies *SHOULD* present the referenced elements as path choices.

In the case of one or more ID references, [user agents](https://infra.spec.whatwg.org/#user-agent) or assistive technologies *SHOULD* give the user the option of navigating to any of the targeted elements. The name of the path can be determined by the name of the target element of the [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [attribute](https://dom.spec.whatwg.org/#concept-attribute). [Accessibility APIs](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-api) can provide named path [relationships](https://www.w3.org/TR/wai-aria-1.3/#dfn-relationship).

| Characteristic | Value |
| --- | --- |
| Used in Roles: | All elements of the base markup |
| Value: | [ID reference list](https://www.w3.org/TR/wai-aria-1.3/#valuetype_idref_list) |

#### `aria-grabbed` state

[Deprecated in ARIA 1.1] Indicates an element's "grabbed" [state](https://www.w3.org/TR/wai-aria-1.3/#dfn-state) in a drag-and-drop operation.

Note

The `aria-grabbed` state is expected to be replaced by a new feature in a future version of WAI-ARIA. Authors are therefore advised to treat `aria-grabbed` as [deprecated](https://www.w3.org/TR/wai-aria-1.3/#dfn-deprecated).

Setting `aria-grabbed` to `true` indicates that the [element](https://dom.spec.whatwg.org/#concept-element) has been selected for dragging. Setting `aria-grabbed` to `false` indicates that the element can be grabbed for a drag-and-drop operation, but is not currently grabbed. If `aria-grabbed` is unspecified or set to `undefined` (default), the element cannot be grabbed.

When [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) is set to `true`, authors *SHOULD* update the [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [attribute](https://dom.spec.whatwg.org/#concept-attribute) of all potential drop targets. When an element is not grabbed (the value is set to `false` or `undefined`, or the attribute is removed), authors *SHOULD* revert the [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) attributes of the associated drop targets to `none`.

| Characteristic | Value |
| --- | --- |
| Used in Roles: | All elements of the base markup |
| Value: | [true/false/undefined](https://www.w3.org/TR/wai-aria-1.3/#valuetype_true-false-undefined) |

| Value | Description |
| --- | --- |
| false | Indicates that the element supports being dragged. |
| true | Indicates that the element has been "grabbed" for dragging. |
| **undefined (default)** | Indicates that the element does not support being dragged. |

#### `aria-haspopup` property

[Indicates](https://www.w3.org/TR/wai-aria-1.3/#dfn-indicates) the availability and type of interactive popup element, such as menu or dialog, that can be triggered by an [element](https://dom.spec.whatwg.org/#concept-element).

A popup element usually appears as a block of content that is on top of other content. Authors *MUST* ensure that the role of the element that serves as the container for the popup content is [`menu`](https://www.w3.org/TR/wai-aria-1.3/#menu), [`listbox`](https://www.w3.org/TR/wai-aria-1.3/#listbox), [`tree`](https://www.w3.org/TR/wai-aria-1.3/#tree), [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid), or [`dialog`](https://www.w3.org/TR/wai-aria-1.3/#dialog), and that the value of `aria-haspopup` matches the role of the popup container.

For the popup element to be keyboard accessible, authors *SHOULD* ensure that the element that can trigger the popup is [focusable](https://www.w3.org/TR/wai-aria-1.3/#dfn-focusable), that there is a keyboard mechanism for opening the popup, and that the popup element manages focus of all its descendants as described in [Managing Focus](https://www.w3.org/TR/wai-aria-1.3/#managingfocus).

The `aria-haspopup` property is a token type. [User agents](https://infra.spec.whatwg.org/#user-agent) *MUST* treat any value of `aria-haspopup` that is not included in the list of allowed values, including the empty string, as if the value `false` had been provided. To provide backward compatibility with ARIA 1.0 content, user agents *MUST* treat an `aria-haspopup` value of `true` as equivalent to a value of `menu`.

[Assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) and user agents *SHOULD NOT* expose the `aria-haspopup` property if it has a value of `false`.

Note

A [`tooltip`](https://www.w3.org/TR/wai-aria-1.3/#tooltip) is not considered to be a popup in this context.

Note

`aria-haspopup` is most relevant to use when there is a visual indicator in the element that triggers the popup. For example, many controls styled with a downward pointing triangle, chevron, or ellipsis (three consecutive dots) have become standard visual indicators that a popup will display when the control is activated. If some functional difference is relevant to display to a sighted user by means of a different visual style, that functional difference is usually relevant to convey to users of assistive technology. If there is no visual indication that an element will trigger a popup, authors are advised to consider whether use of `aria-haspopup` is necessary, and avoid using it when it's not.

Note

This property is being deprecated as a global property in ARIA 1.2. In future versions it will only be allowed on roles where it is specifically supported.

| Characteristic | Value |
| --- | --- |
| Related Concepts: | [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) |
| Used in Roles: | [`application`](https://www.w3.org/TR/wai-aria-1.3/#application) [`button`](https://www.w3.org/TR/wai-aria-1.3/#button) [`combobox`](https://www.w3.org/TR/wai-aria-1.3/#combobox) [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell) [`link`](https://www.w3.org/TR/wai-aria-1.3/#link) [`menuitem`](https://www.w3.org/TR/wai-aria-1.3/#menuitem) [`slider`](https://www.w3.org/TR/wai-aria-1.3/#slider) [`tab`](https://www.w3.org/TR/wai-aria-1.3/#tab) [`textbox`](https://www.w3.org/TR/wai-aria-1.3/#textbox) [`treeitem`](https://www.w3.org/TR/wai-aria-1.3/#treeitem) |
| Inherits into Roles: | [`columnheader`](https://www.w3.org/TR/wai-aria-1.3/#columnheader) [`menuitemcheckbox`](https://www.w3.org/TR/wai-aria-1.3/#menuitemcheckbox) [`menuitemradio`](https://www.w3.org/TR/wai-aria-1.3/#menuitemradio) [`rowheader`](https://www.w3.org/TR/wai-aria-1.3/#rowheader) [`searchbox`](https://www.w3.org/TR/wai-aria-1.3/#searchbox) |
| Value: | [token](https://www.w3.org/TR/wai-aria-1.3/#valuetype_token) |

| Value | Description |
| --- | --- |
| **false (default)** | Indicates the element does not have a popup. |
| true | Indicates the popup is a [`menu`](https://www.w3.org/TR/wai-aria-1.3/#menu). |
| menu | Indicates the popup is a [`menu`](https://www.w3.org/TR/wai-aria-1.3/#menu). |
| listbox | Indicates the popup is a [`listbox`](https://www.w3.org/TR/wai-aria-1.3/#listbox). |
| tree | Indicates the popup is a [`tree`](https://www.w3.org/TR/wai-aria-1.3/#tree). |
| grid | Indicates the popup is a [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid). |
| dialog | Indicates the popup is a [`dialog`](https://www.w3.org/TR/wai-aria-1.3/#dialog). |

#### `aria-hidden` state

[Indicates](https://www.w3.org/TR/wai-aria-1.3/#dfn-indicates), when set to `true`, that an [element](https://dom.spec.whatwg.org/#concept-element) and its entire subtree are hidden from assistive technology, regardless of whether it is visibly rendered.

User agents determine an element's [hidden](https://www.w3.org/TR/wai-aria-1.3/#dfn-hidden) status based on whether it is rendered, and the rendering is usually controlled by CSS. For example, an element whose `display` property is set to `none` is not rendered. An element will be [excluded from the accessibility tree](https://www.w3.org/TR/wai-aria-1.3/#tree_exclusion) if it or any of its [accessibility ancestors](https://www.w3.org/TR/wai-aria-1.3/#tree_relationships) are [hidden](https://www.w3.org/TR/wai-aria-1.3/#dfn-hidden) or have their `aria-hidden` attribute value set to `true`.

Authors *MUST NOT* use `aria-hidden` to hide the root element or the host language element that [represents](https://html.spec.whatwg.org/multipage/dom.html#represents) or contains the contents of the primary document in view. For instance, the `html` or `body` elements in an HTML document. Authors *MAY*, with caution, use `aria-hidden` to hide visibly rendered content from assistive technologies *only* if the act of hiding this content is intended to improve the experience for users of assistive technologies by removing redundant or extraneous content. Authors using `aria-hidden` to hide visible content from screen readers *MUST* ensure that identical or equivalent meaning and functionality is exposed to assistive technologies.

Note

Authors are advised to use extreme caution and consider a wide range of disabilities when hiding visibly rendered content from assistive technologies. For example, a sighted, dexterity-impaired individual might use voice-controlled assistive technologies to access a visual interface. If an author hides visible link text "Go to checkout" and exposes similar, yet non-identical link text "Check out now" to the accessibility API, the user might be unable to access the interface they perceive using voice control software. Similar problems can also arise for screen reader users. For example, a sighted telephone support technician might attempt to have the blind screen reader user click the "Go to checkout" link, which they might be unable to find using a type-ahead item search ("Go to…"), since that text would have been hidden by the use of the attribute.

Note

As of ARIA 1.3, `aria-hidden="false"` is now synonymous with `aria-hidden="undefined"`.

Note

The original intent for `aria-hidden="false"` was to allow user agents to expose content that was otherwise hidden from the accessibility tree. However, due to ambiguity in the specification and inconsistent browser support for the `false` value, the original intent is no longer supported.

To prevent authors erroneously hiding entire window-rendered documents only to those using assistive technology, user agents *MUST NOT* expose the hidden state to assistive technologies if it is specified on the root element or the host language element that [represents](https://html.spec.whatwg.org/multipage/dom.html#represents) or contains the contents of the primary document in view. For instance, the `html` or `body` elements in an HTML document, or the root `svg` element if it is rendered as its own primary document in the browser window. If authors were to specify `aria-hidden="true"` on the opening tag for an embedded document, for instance on a `math` or `svg` embedded within an HTML document, user agents would still be expected to hide these elements from assistive technologies.

| Characteristic | Value |
| --- | --- |
| Used in Roles: | All elements of the base markup |
| Value: | [true/false/undefined](https://www.w3.org/TR/wai-aria-1.3/#valuetype_true-false-undefined) |

| Value | Description |
| --- | --- |
| false | The element's [hidden](https://www.w3.org/TR/wai-aria-1.3/#dfn-hidden) state is determined by the user agent based on whether it is rendered. Synonym of `undefined`. |
| true | The element is [hidden](https://www.w3.org/TR/wai-aria-1.3/#dfn-hidden) from the accessibility API. |
| **undefined (default)** | The element's [hidden](https://www.w3.org/TR/wai-aria-1.3/#dfn-hidden) state is determined by the user agent based on whether it is rendered. |

#### `aria-invalid` state

[Indicates](https://www.w3.org/TR/wai-aria-1.3/#dfn-indicates) the entered value does not conform to the format expected by the application. See related [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage).

If the value is computed to be invalid or out-of-range, the author *SHOULD* set this [attribute](https://dom.spec.whatwg.org/#concept-attribute) to `true`. [user agents](https://infra.spec.whatwg.org/#user-agent) *SHOULD* inform the user of the error. Authors *SHOULD* provide suggestions for corrections if they are known.

When the user attempts to submit data involving a field for which [`aria-required`](https://www.w3.org/TR/wai-aria-1.3/#aria-required) is `true`, authors *MAY* use the [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) attribute to signal there is an error. However, if the user has not attempted to submit the form, authors *SHOULD NOT* set the [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) attribute on required [widgets](https://www.w3.org/TR/wai-aria-1.3/#dfn-widget) simply because the user has not yet entered data.

For future expansion, the [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) attribute is a token type. Any value not recognized in the list of allowed values *MUST* be treated by user agents as if the value `true` had been provided. If the attribute is not present, or its value is `false`, or its value is the empty string, the default value of `false` applies.

Note

This state is being deprecated as a global state in ARIA 1.2. In future versions it will only be allowed on roles where it is specifically supported.

| Characteristic | Value |
| --- | --- |
| Used in Roles: | [`application`](https://www.w3.org/TR/wai-aria-1.3/#application) [`checkbox`](https://www.w3.org/TR/wai-aria-1.3/#checkbox) [`combobox`](https://www.w3.org/TR/wai-aria-1.3/#combobox) [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell) [`listbox`](https://www.w3.org/TR/wai-aria-1.3/#listbox) [`radiogroup`](https://www.w3.org/TR/wai-aria-1.3/#radiogroup) [`slider`](https://www.w3.org/TR/wai-aria-1.3/#slider) [`spinbutton`](https://www.w3.org/TR/wai-aria-1.3/#spinbutton) [`textbox`](https://www.w3.org/TR/wai-aria-1.3/#textbox) [`tree`](https://www.w3.org/TR/wai-aria-1.3/#tree) |
| Inherits into Roles: | [`columnheader`](https://www.w3.org/TR/wai-aria-1.3/#columnheader) [`rowheader`](https://www.w3.org/TR/wai-aria-1.3/#rowheader) [`searchbox`](https://www.w3.org/TR/wai-aria-1.3/#searchbox) [`switch`](https://www.w3.org/TR/wai-aria-1.3/#switch) [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid) |
| Value: | [token](https://www.w3.org/TR/wai-aria-1.3/#valuetype_token) |

| Value | Description |
| --- | --- |
| grammar | A grammatical error was detected. |
| **false (default)** | There are no detected errors in the value. |
| spelling | A spelling error was detected. |
| true | The value entered by the user has failed validation. |

#### `aria-keyshortcuts` property

[Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) keyboard shortcuts that an author has implemented to activate or give focus to an element.

The value of the `aria-keyshortcuts` attribute is a space-separated list of keyboard shortcuts that can be pressed to activate a command or textbox widget. The keys defined in the shortcuts represent the physical keys pressed and not the actual characters generated. Each keyboard shortcut consists of one or more tokens delimited by the plus sign ("+") representing zero or more modifier keys and exactly one non-modifier key that must be pressed simultaneously to activate the given shortcut.

Authors *MUST* specify modifier keys exactly according to the [UI Events KeyboardEvent key Values](https://www.w3.org/TR/uievents-key/) spec [[uievents-key](https://www.w3.org/TR/wai-aria-1.3/#bib-uievents-key)] - for example, "Alt", "Control", "Shift", "Meta", or "AltGraph". Note that Meta corresponds to the Command key, and Alt to the Option key, on Apple computers.

The valid names for non-modifier keys are any printable character such as "A", "B", "1", "2", "$", "Plus" for a plus sign, "Space" for the spacebar, or the names of any other non-modifier key specified in the [UI Events KeyboardEvent key Values](https://www.w3.org/TR/uievents-key/) spec [[uievents-key](https://www.w3.org/TR/wai-aria-1.3/#bib-uievents-key)] - for example, "Enter", "Tab", "ArrowRight", "PageDown", "Escape", or "F1". The use of "Space" for the spacebar is an exception to the [UI Events KeyboardEvent key Values](https://www.w3.org/TR/uievents-key/) spec [[uievents-key](https://www.w3.org/TR/wai-aria-1.3/#bib-uievents-key)] as the space or spacebar key is encoded as `' '` and would be treated as a whitespace character.

Authors *MUST* ensure modifier keys come first when they are part of a keyboard shortcut. Authors *MUST* ensure that required non-modifier keys come last when they are part of a shortcut. The order of the modifier keys is not otherwise significant, so "Alt+Shift+T" and "Shift+Alt+T" are equivalent, but "T+Shift+Alt" is not valid because all of the modifier keys don't come first, and "Alt" is not valid because it doesn't include at least one non-modifier key.

When specifying an alphabetic key, both the uppercase and lowercase variants are considered equivalent: "a" and "A" are the same.

When implementing keyboard shortcuts authors should consider the keyboards they intend to support to avoid unintended results. Keyboard designs vary significantly based on the device used and the languages supported. For example, many modifier keys are used in conjunction with other keys to create common punctuation symbols, create number characters, swap keyboard sides on bilingual keyboards to switch languages, and perform a number of other functions.

For many supported keyboards, authors can prevent conflicts by avoiding keys other than ASCII letters, as number characters and common punctuation often require modifiers. Here, the keyboard shortcut entered does not equate to the key generated. For example, in French keyboard layouts, the number characters are not available until you press the Shift key, so a keyboard shortcut defined as "Shift+2" would be ambiguous as this is how one would type the "2" character on a French keyboard.

If the character used is determined by a modifier key, the author *MUST* specify the actual key used to generate the character, that is generated by the key, and not the resulting character. This convention enables the assistive technology to accurately convey what keys must be used to generate the shortcut. For example, on most U.S. English keyboards, the percent sign "%" can be input by pressing Shift+5. The correct way to specify this shortcut is "Shift+5". It is incorrect to specify "%" or "Shift+%". However, note that on some international keyboards the percent sign might be an unmodified key, in which case "%" and "Shift+%" could be correct on those keyboards.

If the key that needs to be specified is illegal in the host language or would cause a string to be terminated, authors *MUST* use the string escaping sequence of the host language to specify it. For example, the single-quote character can be encoded as "&#39;" in HTML.

Examples of valid keyboard shortcuts include:

- "A"
- "Shift+Space"
- "Control+Alt+."
- "Control+Shift+&#39;"
- "Alt+Shift+P Control+F"
- "Meta+C Meta+Shift+C"

User agents *MUST NOT* change keyboard behavior in response to the `aria-keyshortcuts` attribute. Authors *MUST* handle scripted keyboard events to process `aria-keyshortcuts`. The `aria-keyshortcuts` attribute exposes the existence of these shortcuts so that assistive technologies can communicate this information to users.

Authors *SHOULD* provide a way to expose keyboard shortcuts so that all users can discover them, such as through the use of a tooltip. Authors *MUST* ensure that `aria-keyshortcuts` applied to disabled elements are unavailable.

Authors *SHOULD* avoid implementing shortcut keys that inhibit operating system, user agent, or assistive technology functionality. This requires the author to carefully consider both which keys to assign and the contexts and conditions in which the keys are available to the user. For guidance, see the keyboard shortcuts section of the [ARIA Authoring Practices Guide](https://www.w3.org/WAI/ARIA/apg/).

Authors *SHOULD* consider whether the keyboard shortcut will be valid in each language and physical keyboard layout, and consider localizing the shortcut in languages, locales, and common hardware keyboard configurations.

| Characteristic | Value |
| --- | --- |
| Related Concepts: | [Keyboard shortcut](https://en.wikipedia.org/wiki/Keyboard_shortcut) |
| Used in Roles: | All elements of the base markup |
| Value: | [string](https://www.w3.org/TR/wai-aria-1.3/#valuetype_string) |

#### `aria-label` property

[Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) a string value that labels the current element. See related [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby).

The purpose of [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) is the same as that of [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby). It provides the user with a recognizable name of the object. The most common [accessibility API](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-api) mapping for a label is the [accessible name](https://www.w3.org/TR/accname-1.2/#dfn-accessible-name) property.

Most host languages provide an attribute that could be used to name the element (e.g., the `title` attribute in HTML), yet this could present a browser tooltip. In the cases where DOM content or a tooltip is undesirable, authors *MAY* set the accessible name of the element using [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label), if the element does not [prohibit](https://www.w3.org/TR/wai-aria-1.3/#prohibitedattributes) use of the attribute. If the label text is available in the DOM (i.e., typically visible text content), authors *SHOULD* use [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) and *SHOULD NOT* use [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label). There might be instances where the name of an element cannot be determined programmatically from the DOM, and there are cases where referencing DOM content is not the desired user experience. Authors *MUST NOT* specify `aria-label` on an element which has an explicit or implicit WAI-ARIA role where `aria-label` is [prohibited](https://www.w3.org/TR/wai-aria-1.3/#prohibitedattributes). As required by the [Accessible Name and Description Computation](https://www.w3.org/TR/accname-1.2/) [[ACCNAME-1.2](https://www.w3.org/TR/wai-aria-1.3/#bib-accname-1-2)], user agents give precedence to [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) over [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) when computing the accessible name property.

| Characteristic | Value |
| --- | --- |
| Used in Roles: | All elements of the base markup except for the following roles: [`caption`](https://www.w3.org/TR/wai-aria-1.3/#caption), [`code`](https://www.w3.org/TR/wai-aria-1.3/#code), [`definition`](https://www.w3.org/TR/wai-aria-1.3/#definition), [`deletion`](https://www.w3.org/TR/wai-aria-1.3/#deletion), [`emphasis`](https://www.w3.org/TR/wai-aria-1.3/#emphasis), [`generic`](https://www.w3.org/TR/wai-aria-1.3/#generic), [`insertion`](https://www.w3.org/TR/wai-aria-1.3/#insertion), [`mark`](https://www.w3.org/TR/wai-aria-1.3/#mark), [`none`](https://www.w3.org/TR/wai-aria-1.3/#none), [`paragraph`](https://www.w3.org/TR/wai-aria-1.3/#paragraph), [`strong`](https://www.w3.org/TR/wai-aria-1.3/#strong), [`subscript`](https://www.w3.org/TR/wai-aria-1.3/#subscript), [`suggestion`](https://www.w3.org/TR/wai-aria-1.3/#suggestion), [`superscript`](https://www.w3.org/TR/wai-aria-1.3/#superscript), [`term`](https://www.w3.org/TR/wai-aria-1.3/#term), [`time`](https://www.w3.org/TR/wai-aria-1.3/#time), [`tooltip`](https://www.w3.org/TR/wai-aria-1.3/#tooltip) |
| Value: | [string](https://www.w3.org/TR/wai-aria-1.3/#valuetype_string) |

#### `aria-labelledby` property

[Identifies](https://www.w3.org/TR/wai-aria-1.3/#dfn-identifies) the [element](https://dom.spec.whatwg.org/#concept-element) (or elements) that labels the current element. See related [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) and [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby).

The purpose of [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) is the same as that of [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label). It provides the user with a recognizable name of the object. The most common [accessibility API](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-api) mapping for a label is the [accessible name](https://www.w3.org/TR/accname-1.2/#dfn-accessible-name) property.

If the interface is such that it is not possible to have a visible label on the screen, authors *SHOULD* use [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) and *SHOULD NOT* use [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby). Authors *MUST NOT* specify `aria-labelledby` on an element which has an explicit or implicit WAI-ARIA role where `aria-labelledby` is [prohibited](https://www.w3.org/TR/wai-aria-1.3/#prohibitedattributes). As required by the [Accessible Name and Description Computation](https://www.w3.org/TR/accname-1.2/) [[ACCNAME-1.2](https://www.w3.org/TR/wai-aria-1.3/#bib-accname-1-2)], user agents give precedence to [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) over [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) when computing the accessible name property.

The [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) attribute is similar to [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) in that both reference other elements to calculate a text alternative (an accessible name, and description, respectively). While a concise accessible name is preferable, a description can either be concise, or provide more verbose information.

Note

The expected spelling of this property in U.S. English is "labeledby." However, the [accessibility API](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-api) features to which this property is mapped have established the "labelledby" spelling. This property is spelled that way to match the convention and minimize the difficulty for developers.

| Characteristic | Value |
| --- | --- |
| Related Concepts: | `<label>` in HTML |
| Used in Roles: | All elements of the base markup except for the following roles: [`caption`](https://www.w3.org/TR/wai-aria-1.3/#caption), [`code`](https://www.w3.org/TR/wai-aria-1.3/#code), [`definition`](https://www.w3.org/TR/wai-aria-1.3/#definition), [`deletion`](https://www.w3.org/TR/wai-aria-1.3/#deletion), [`emphasis`](https://www.w3.org/TR/wai-aria-1.3/#emphasis), [`generic`](https://www.w3.org/TR/wai-aria-1.3/#generic), [`insertion`](https://www.w3.org/TR/wai-aria-1.3/#insertion), [`mark`](https://www.w3.org/TR/wai-aria-1.3/#mark), [`none`](https://www.w3.org/TR/wai-aria-1.3/#none), [`paragraph`](https://www.w3.org/TR/wai-aria-1.3/#paragraph), [`strong`](https://www.w3.org/TR/wai-aria-1.3/#strong), [`subscript`](https://www.w3.org/TR/wai-aria-1.3/#subscript), [`suggestion`](https://www.w3.org/TR/wai-aria-1.3/#suggestion), [`superscript`](https://www.w3.org/TR/wai-aria-1.3/#superscript), [`term`](https://www.w3.org/TR/wai-aria-1.3/#term), [`time`](https://www.w3.org/TR/wai-aria-1.3/#time), [`tooltip`](https://www.w3.org/TR/wai-aria-1.3/#tooltip) |
| Value: | [ID reference list](https://www.w3.org/TR/wai-aria-1.3/#valuetype_idref_list) |

#### `aria-level` property

[Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) the hierarchical level of an [element](https://dom.spec.whatwg.org/#concept-element) within a structure.

This can be applied inside trees to tree items, to headings inside a document, to nested grids, nested tablists and to other structural items that might appear inside a container or participate in an ownership hierarchy. The value for [`aria-level`](https://www.w3.org/TR/wai-aria-1.3/#aria-level) is an integer greater than or equal to 1.

Levels increase with depth. If the DOM ancestry does not accurately represent the level, authors *SHOULD* explicitly define the [`aria-level`](https://www.w3.org/TR/wai-aria-1.3/#aria-level) [attribute](https://dom.spec.whatwg.org/#concept-attribute).

This attribute is applied to elements that act as leaf nodes within the orientation of the set, for example, on elements with role [`treeitem`](https://www.w3.org/TR/wai-aria-1.3/#treeitem) rather than elements with role [`group`](https://www.w3.org/TR/wai-aria-1.3/#group). This means that multiple elements in a set can have the same value for this attribute. Although it would be less repetitive to provide a single value on the container, restricting this to leaf nodes ensures that there is a single way for [assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) to use the attribute.

If the DOM ancestry accurately represents the level, the [user agent](https://infra.spec.whatwg.org/#user-agent) can calculate the level of an item from the document structure. This attribute can be used to provide an explicit indication of the level when that is not possible to calculate from the document structure or the [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) attribute. User agent support for automatic calculation of level might vary; authors *SHOULD* test with [user agents](https://infra.spec.whatwg.org/#user-agent) and assistive technologies to determine whether this attribute is needed. If the author intends for the user agent to calculate the level, the author *SHOULD* omit this attribute.

Note

In the case of a [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid), [`aria-level`](https://www.w3.org/TR/wai-aria-1.3/#aria-level) is supported on elements with the role [`row`](https://www.w3.org/TR/wai-aria-1.3/#row), not elements with role [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell). At first glance, this might seem inconsistent with the application of [`aria-level`](https://www.w3.org/TR/wai-aria-1.3/#aria-level) on [`treeitem`](https://www.w3.org/TR/wai-aria-1.3/#treeitem) elements, but it is consistent in that the [`row`](https://www.w3.org/TR/wai-aria-1.3/#row) acts as the leaf node within the vertical orientation of the [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid), whereas the [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell) is a leaf node within the horizontal orientation of each [`row`](https://www.w3.org/TR/wai-aria-1.3/#row). Level is not supported on sets of cells within rows, so the [`aria-level`](https://www.w3.org/TR/wai-aria-1.3/#aria-level) attribute is applied to the element with the role [`row`](https://www.w3.org/TR/wai-aria-1.3/#row).

Note

On elements with role [`heading`](https://www.w3.org/TR/wai-aria-1.3/#heading), values for [`aria-level`](https://www.w3.org/TR/wai-aria-1.3/#aria-level) above 6 can create difficulties for users. Also, at the time of this writing, most combinations of user agents and assistive technologies only support [`aria-level`](https://www.w3.org/TR/wai-aria-1.3/#aria-level) integers 1-9 on headings.

| Characteristic | Value |
| --- | --- |
| Used in Roles: | [`comment`](https://www.w3.org/TR/wai-aria-1.3/#comment) [`heading`](https://www.w3.org/TR/wai-aria-1.3/#heading) [`row`](https://www.w3.org/TR/wai-aria-1.3/#row) [`treeitem`](https://www.w3.org/TR/wai-aria-1.3/#treeitem) |
| Value: | [integer](https://www.w3.org/TR/wai-aria-1.3/#valuetype_integer) |

#### `aria-live` property

[Indicates](https://www.w3.org/TR/wai-aria-1.3/#dfn-indicates) that an [element](https://dom.spec.whatwg.org/#concept-element) will be updated or modified, and defines the priority of updates the [user agents](https://infra.spec.whatwg.org/#user-agent), [assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology), and user can expect from the [live region](https://www.w3.org/TR/wai-aria-1.3/#dfn-live-region).

The values of this [attribute](https://dom.spec.whatwg.org/#concept-attribute) are expressed in degrees of importance. When regions are specified as `polite`, assistive technologies will notify users of updates but generally do not interrupt the current task, and updates take low priority. When regions are specified as `assertive`, assistive technologies will immediately notify the user of relevant modifications to the live region, and could potentially clear the speech queue of previous updates.

Priority levels (`off`, `polite`, `assertive`) act as an ordering mechanism for updates and serve as a recommendation to user agents or assistive technologies. The value can be overridden by user agents, assistive technologies, or the user. For example, if assistive technologies can determine that a change occurred in response to a key press or a mouse click, the assistive technologies might present that change immediately even if the value of the [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) attribute states otherwise.

Since different users have different needs, it is up to the user to tweak their assistive technologies' response to a live region. Assistive technologies might choose to implement increasing and decreasing levels of granularity so that the user can exercise control over queues and interruptions.

When the [property](https://www.w3.org/TR/wai-aria-1.3/#dfn-property) is not set on an [object](https://www.w3.org/TR/wai-aria-1.3/#dfn-object) that needs to send updates, the priority level is the value of the nearest ancestor that sets the [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) attribute.

The [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) attribute is the primary determination for the order of presentation of changes to live regions. Implementations will also consider the default level of priority in a [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) when the [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) attribute is not set in the ancestor chain (e.g., [`log`](https://www.w3.org/TR/wai-aria-1.3/#log) changes are `polite` by default). Modifications to live regions which are `assertive` will be presented immediately, followed by `polite` items. User agents or assistive technologies can choose to clear queued changes when an assertive change occurs. (e.g., changes in an assertive region can remove all currently queued changes)

When live regions are marked as `polite`, assistive technologies *SHOULD* announce updates at the next graceful opportunity, such as at the end of speaking the current sentence or when the user pauses typing. When live regions are marked as `assertive`, assistive technologies *SHOULD* immediately notify the user of modifications to the live region. Because an interruption might disorient users or cause them to not complete their current task, authors *SHOULD NOT* use the `assertive` value unless the interruption is imperative.

Typically, assistive technology will only convey *changes* to a live region, not the initial contents of a live region. To ensure content in a live region is announced, authors *SHOULD* create a rendered but empty live region as early as possible (such as on page load), and then modify the content of the live region when the author expects changes to be spoken or brailled. The exception to this live region convention is `alert`, due to system accessibility notifications events required for the role. While an [`alert`](https://www.w3.org/TR/wai-aria-1.3/#alert) is a live region, its content is announced by assistive technology when the alert is rendered on the page and when the content changes.

| Characteristic | Value |
| --- | --- |
| Used in Roles: | All elements of the base markup |
| Value: | [token](https://www.w3.org/TR/wai-aria-1.3/#valuetype_token) |

| Value | Description |
| --- | --- |
| assertive | Indicates that updates to the region have the highest priority and should be presented the user immediately. |
| **off (default)** | Indicates that updates to the region will not be presented to the user. |
| polite | Indicates that updates to the region should be presented at the next graceful opportunity, such as at the end of speaking the current sentence or when the user pauses typing. |

#### `aria-modal` property

[Indicates](https://www.w3.org/TR/wai-aria-1.3/#dfn-indicates) whether an [element](https://dom.spec.whatwg.org/#concept-element) is modal when displayed.

The [`aria-modal`](https://www.w3.org/TR/wai-aria-1.3/#aria-modal) [attribute](https://dom.spec.whatwg.org/#concept-attribute) is used to indicate that the presence of a "modal" element precludes usage of other content on the page. For example, when a modal dialog is displayed, it is expected that the user's interaction is limited to the contents of the dialog, until the modal dialog loses focus or is no longer displayed.

When a modal element is displayed, assistive technologies *SHOULD* navigate to the element unless focus has explicitly been set elsewhere. Some assistive technologies limit navigation to the modal element's contents. If focus moves to an element outside the modal element, assistive technologies *SHOULD NOT* limit navigation to the modal element.

When a modal element is displayed, authors *MUST* ensure the interface can be controlled using only descendants of the modal element. In other words, if a modal dialog has a close button, the button should be a descendant of the dialog. When a modal element is displayed, authors *SHOULD* mark all other contents as inert (such as "inert subtrees" in HTML) if the ability to do so exists in the host language.

| Characteristic | Value |
| --- | --- |
| Used in Roles: | [`window`](https://www.w3.org/TR/wai-aria-1.3/#window) |
| Inherits into Roles: | [`alertdialog`](https://www.w3.org/TR/wai-aria-1.3/#alertdialog) [`dialog`](https://www.w3.org/TR/wai-aria-1.3/#dialog) |
| Value: | [true/false](https://www.w3.org/TR/wai-aria-1.3/#valuetype_true-false) |

| Value | Description |
| --- | --- |
| **false (default)** | Element is not modal. |
| true | Element is modal. |

#### `aria-multiline` property

[Indicates](https://www.w3.org/TR/wai-aria-1.3/#dfn-indicates) whether a text box accepts multiple lines of input or only a single line.

Note

In most user agent implementations, the default behavior of the `ENTER` or `RETURN` key is different between the single-line and multi-line text fields in HTML. When user has focus in a single-line `<input type="text">` element, the keystroke usually submits the form. When user has focus in a multi-line `<textarea>` element, the keystroke inserts a line break. The WAI-ARIA `textbox` role differentiates these types of boxes with the [`aria-multiline`](https://www.w3.org/TR/wai-aria-1.3/#aria-multiline) attribute, so authors are advised to be aware of this distinction when designing the field.

| Characteristic | Value |
| --- | --- |
| Used in Roles: | [`textbox`](https://www.w3.org/TR/wai-aria-1.3/#textbox) |
| Inherits into Roles: | [`searchbox`](https://www.w3.org/TR/wai-aria-1.3/#searchbox) |
| Value: | [true/false](https://www.w3.org/TR/wai-aria-1.3/#valuetype_true-false) |

| Value | Description |
| --- | --- |
| **false (default)** | This is a single-line text box. |
| true | This is a multi-line text box. |

#### `aria-multiselectable` property

[Indicates](https://www.w3.org/TR/wai-aria-1.3/#dfn-indicates) that the user can select more than one item from the current selectable descendants.

Authors *SHOULD* ensure that selected descendants have the [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected) [attribute](https://dom.spec.whatwg.org/#concept-attribute) set to `true`, and selectable descendants that are not selected have the [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected) attribute set to `false`. Authors *SHOULD NOT* use the [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected) attribute on descendants that are not selectable.

Note

Lists and trees are examples of roles that might allow users to select more than one item at a time.

| Characteristic | Value |
| --- | --- |
| Used in Roles: | [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid) [`listbox`](https://www.w3.org/TR/wai-aria-1.3/#listbox) [`tablist`](https://www.w3.org/TR/wai-aria-1.3/#tablist) [`tree`](https://www.w3.org/TR/wai-aria-1.3/#tree) |
| Inherits into Roles: | [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid) |
| Value: | [true/false](https://www.w3.org/TR/wai-aria-1.3/#valuetype_true-false) |

| Value | Description |
| --- | --- |
| **false (default)** | Only one item can be selected. |
| true | More than one item in the widget can be selected at a time. |

#### `aria-orientation` property

[Indicates](https://www.w3.org/TR/wai-aria-1.3/#dfn-indicates) whether the element's orientation is horizontal, vertical, or unknown/ambiguous.

Note

In ARIA 1.1, the default value for [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.3/#aria-orientation) changed from `horizontal` to `undefined`. Implicit defaults are defined on some roles (e.g., [`slider`](https://www.w3.org/TR/wai-aria-1.3/#slider) defaults to horizontal; [`scrollbar`](https://www.w3.org/TR/wai-aria-1.3/#scrollbar) defaults to vertical) but remain undefined on roles where an expected default orientation is ambiguous (e.g., [`radiogroup`](https://www.w3.org/TR/wai-aria-1.3/#radiogroup)).

| Characteristic | Value |
| --- | --- |
| Used in Roles: | [`scrollbar`](https://www.w3.org/TR/wai-aria-1.3/#scrollbar) [`select`](https://www.w3.org/TR/wai-aria-1.3/#select) [`separator`](https://www.w3.org/TR/wai-aria-1.3/#separator) [`slider`](https://www.w3.org/TR/wai-aria-1.3/#slider) [`tablist`](https://www.w3.org/TR/wai-aria-1.3/#tablist) [`toolbar`](https://www.w3.org/TR/wai-aria-1.3/#toolbar) |
| Inherits into Roles: | [`listbox`](https://www.w3.org/TR/wai-aria-1.3/#listbox) [`menu`](https://www.w3.org/TR/wai-aria-1.3/#menu) [`menubar`](https://www.w3.org/TR/wai-aria-1.3/#menubar) [`radiogroup`](https://www.w3.org/TR/wai-aria-1.3/#radiogroup) [`tree`](https://www.w3.org/TR/wai-aria-1.3/#tree) [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid) |
| Value: | [token](https://www.w3.org/TR/wai-aria-1.3/#valuetype_token) |

| Value | Description |
| --- | --- |
| horizontal | The element is oriented horizontally. |
| **undefined (default)** | The element's orientation is unknown/ambiguous. |
| vertical | The element is oriented vertically. |

#### `aria-owns` property

[Identifies](https://www.w3.org/TR/wai-aria-1.3/#dfn-identifies) an [element](https://dom.spec.whatwg.org/#concept-element) (or elements) in order to define a visual, functional, or contextual parent/child [relationship](https://www.w3.org/TR/wai-aria-1.3/#dfn-relationship) between DOM elements where the DOM hierarchy cannot be used to represent the relationship. See related [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls).

The value of the [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [attribute](https://dom.spec.whatwg.org/#concept-attribute) is a space-separated ID reference list that references one or more elements in the document by ID. The reason for adding [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) is to expose a parent/child contextual relationship to [assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) that is otherwise impossible to infer from the DOM.

If an element has both [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) and DOM children then the order of the [accessibility children](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) with respect to the parent/child relationship is the DOM children first, then the elements referenced in [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns). If the author intends that the DOM children are not first, then list the DOM children in [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) in the desired order. Authors *SHOULD NOT* use [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) as a replacement for the DOM hierarchy. If the relationship is represented in the DOM, do not use [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns).

Authors *MUST* ensure that an element's ID is not specified in more than one other element's [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) attribute at any time. In other words, an element can have only one explicit owner. Authors *MUST NOT* create circular references with [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns). In the case of authoring error with [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns), the user agent *MAY* ignore some [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) element references in order to build a consistent model of the content.

Authors *MUST NOT* specify [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) on an element which has [Presentational Children](https://www.w3.org/TR/wai-aria-1.3/#childrenArePresentational).

[`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) is resolved in the order it is encountered in the DOM. Every element referenced by [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) will determine its [exposure to the accessibility tree](https://www.w3.org/TR/wai-aria-1.3/#tree_exclusion) after its change in ownership is resolved. However:

- User agents *MUST NOT* resolve [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) when it is set on an element that has been [excluded from the accessibility tree](https://www.w3.org/TR/wai-aria-1.3/#tree_exclusion).
- User agents *MUST NOT* resolve [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) when it references an element that is, or has a DOM ancestor that is, [hidden from all users](https://www.w3.org/TR/wai-aria-1.3/#dfn-hide-from-all-users).

In the following example, “(opens in a new window)” is [included in the accessibility tree](https://www.w3.org/TR/wai-aria-1.3/#tree_inclusion) by virtue of its changed ownership.

```
<a href="https://www.w3.org/" target="_blank" aria-owns="new-window-warning">
  World Wide Web Consortium
</a>
<div aria-hidden="true">
  <span id="new-window-warning"> (opens in a new window)</span>
</div>
```

In the following example, “(opens in a new window)” remains [excluded from the accessibility tree](https://www.w3.org/TR/wai-aria-1.3/#tree_exclusion) since its DOM ancestor is [hidden from all users](https://www.w3.org/TR/wai-aria-1.3/#dfn-hide-from-all-users) in host language terms.

```
<a href="https://www.w3.org/" aria-owns="new-window-warning">
  World Wide Web Consortium
</a>
<div hidden>
  <span id="new-window-warning"> (opens in a new window)</span>
</div>
```

In the following example, `<div id="instructions">` and its text content remain exposed and unmoved [in the accessibility tree](https://www.w3.org/TR/wai-aria-1.3/#tree_inclusion) since the would-be accessibility parent element with `aria-owns` is [hidden from all users](https://www.w3.org/TR/wai-aria-1.3/#dfn-hide-from-all-users).

```
<div hidden aria-owns="instructions">
  ...
</div>
...
<div id="instructions">
  Instructions go here...
</div>
```

| Characteristic | Value |
| --- | --- |
| Used in Roles: | All elements of the base markup |
| Value: | [ID reference list](https://www.w3.org/TR/wai-aria-1.3/#valuetype_idref_list) |

#### `aria-placeholder` property

[Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) a short hint (a word or short phrase) intended to aid the user with data entry when the control has no value. A hint could be a sample value or a brief description of the expected format.

Authors *SHOULD NOT* use [`aria-placeholder`](https://www.w3.org/TR/wai-aria-1.3/#aria-placeholder) instead of a label as their purposes are different: The label indicates what kind of information is expected. The placeholder text is a hint about the expected value. See related [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) and [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label).

Authors *SHOULD* present this hint to the user by displaying the hint text at any time the control's value is the empty string. This includes cases where the control first receives focus, and when users remove a previously-entered value.

Note

As is the case with the related `placeholder` attribute in HTML, use of placeholder text as a replacement for a displayed label can reduce the accessibility and usability of the control for a range of users including older users and users with cognitive, mobility, fine motor skill or vision impairments. While the hint given by the control's label is shown at all times, the short hint given in the placeholder attribute is only shown before the user enters a value. Furthermore, placeholder text might be mistaken for a pre-filled value, and as commonly implemented the default color of the placeholder text provides insufficient contrast and the lack of a separate visible label reduces the size of the hit region available for setting focus on the control.

Note

The following examples do not use the HTML `label` element as it cannot be used to label HTML elements with `contenteditable`.

The following example shows a [`searchbox`](https://www.w3.org/TR/wai-aria-1.3/#searchbox) in which the user has entered a value:

```
<span id="label">Birthday:</span>
<div contenteditable role="searchbox" aria-labelledby="label" aria-placeholder="MM-DD-YYYY">03-14-1879</div>
```

The following example shows the same [`searchbox`](https://www.w3.org/TR/wai-aria-1.3/#searchbox) in which the user has not yet entered a value or has removed a previously-entered value:

```
<span id="label">Birthday:</span>
<div contenteditable role="searchbox" aria-labelledby="label" aria-placeholder="MM-DD-YYYY">MM-DD-YYYY</div>
```

| Characteristic | Value |
| --- | --- |
| Related Concepts: | `placeholder` attribute in HTML |
| Used in Roles: | [`textbox`](https://www.w3.org/TR/wai-aria-1.3/#textbox) |
| Inherits into Roles: | [`searchbox`](https://www.w3.org/TR/wai-aria-1.3/#searchbox) |
| Value: | [string](https://www.w3.org/TR/wai-aria-1.3/#valuetype_string) |

#### `aria-posinset` property

[Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) an [element](https://dom.spec.whatwg.org/#concept-element)'s number or position in the current set of listitems or treeitems. Not required if all elements in the set are present in the DOM. See related [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.3/#aria-setsize).

If all items in a set are present in the document structure, it is not necessary to set this [attribute](https://dom.spec.whatwg.org/#concept-attribute), as the [user agent](https://infra.spec.whatwg.org/#user-agent) can automatically calculate the set size and position for each item. However, if only a portion of the set is present in the document structure at a given moment, this [property](https://www.w3.org/TR/wai-aria-1.3/#dfn-property) is needed to provide an explicit indication of an element's position.

The following example shows items 5 through 8 in a set of 16.

```
<h2 id="label_fruit"> Available Fruit </h2>
<ul role="listbox" aria-labelledby="label_fruit">
  <li role="option" aria-setsize="16" aria-posinset="5"> apples </li>
  <li role="option" aria-setsize="16" aria-posinset="6"> bananas </li>
  <li role="option" aria-setsize="16" aria-posinset="7"> cantaloupes </li>
  <li role="option" aria-setsize="16" aria-posinset="8"> dates </li>
</ul>
```

When specifying [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.3/#aria-posinset), authors *MUST* specify a value that is an integer greater than or equal to 1, and less than or equal to the size of the set when that size is known. If authors specify [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.3/#aria-posinset), authors *MUST* also specify a value for [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.3/#aria-setsize).

When specifying `aria-posinset` on a [`menuitem`](https://www.w3.org/TR/wai-aria-1.3/#menuitem), [`menuitemcheckbox`](https://www.w3.org/TR/wai-aria-1.3/#menuitemcheckbox), or [`menuitemradio`](https://www.w3.org/TR/wai-aria-1.3/#menuitemradio), authors *SHOULD* set the value of `aria-posinset` with respect to the total number of items in the [`menu`](https://www.w3.org/TR/wai-aria-1.3/#menu), excluding any separators.

| Characteristic | Value |
| --- | --- |
| Used in Roles: | [`article`](https://www.w3.org/TR/wai-aria-1.3/#article) [`comment`](https://www.w3.org/TR/wai-aria-1.3/#comment) [`listitem`](https://www.w3.org/TR/wai-aria-1.3/#listitem) [`menuitem`](https://www.w3.org/TR/wai-aria-1.3/#menuitem) [`option`](https://www.w3.org/TR/wai-aria-1.3/#option) [`radio`](https://www.w3.org/TR/wai-aria-1.3/#radio) [`row`](https://www.w3.org/TR/wai-aria-1.3/#row) [`tab`](https://www.w3.org/TR/wai-aria-1.3/#tab) |
| Inherits into Roles: | [`menuitemcheckbox`](https://www.w3.org/TR/wai-aria-1.3/#menuitemcheckbox) [`menuitemradio`](https://www.w3.org/TR/wai-aria-1.3/#menuitemradio) [`treeitem`](https://www.w3.org/TR/wai-aria-1.3/#treeitem) |
| Value: | [integer](https://www.w3.org/TR/wai-aria-1.3/#valuetype_integer) |

#### `aria-pressed` state

[Indicates](https://www.w3.org/TR/wai-aria-1.3/#dfn-indicates) the current "pressed" [state](https://www.w3.org/TR/wai-aria-1.3/#dfn-state) of toggle buttons. See related [`aria-checked`](https://www.w3.org/TR/wai-aria-1.3/#aria-checked) and [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected).

Toggle buttons require a full press-and-release cycle to change their value. Activating it once changes the value to `true`, and activating it another time changes the value back to `false`. A value of `mixed` means that the values of more than one item controlled by the button do not all share the same value. If the [attribute](https://dom.spec.whatwg.org/#concept-attribute) is not present, the button is not a toggle button.

The [`aria-pressed`](https://www.w3.org/TR/wai-aria-1.3/#aria-pressed) attribute is similar but not identical to the [`aria-checked`](https://www.w3.org/TR/wai-aria-1.3/#aria-checked) attribute. Operating systems support `pressed` on buttons and `checked` on checkboxes.

| Characteristic | Value |
| --- | --- |
| Used in Roles: | [`button`](https://www.w3.org/TR/wai-aria-1.3/#button) |
| Value: | [tristate](https://www.w3.org/TR/wai-aria-1.3/#valuetype_tristate) |

| Value | Description |
| --- | --- |
| false | The element supports being pressed but is not currently pressed. |
| mixed | Indicates a mixed mode value for a tri-state toggle button. |
| true | The element is pressed. |
| **undefined (default)** | The element does not support being pressed. |

#### `aria-readonly` property

Indicates that the [element](https://dom.spec.whatwg.org/#concept-element) is not editable, but is otherwise [operable](https://www.w3.org/TR/wai-aria-1.3/#dfn-operable). See related [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled).

This means the user can read but not set the value of the [widget](https://www.w3.org/TR/wai-aria-1.3/#dfn-widget). Readonly elements are relevant to the user, and authors *SHOULD NOT* restrict navigation to the element or its [focusable](https://www.w3.org/TR/wai-aria-1.3/#dfn-focusable) descendants. Other actions such as copying the value of the element are also supported. This is in contrast to disabled elements, to which applications might not allow user navigation to descendants.

Examples include:

- A form element which represents a constant.
- Row or column headers in a spreadsheet grid.
- The result of a calculation such as a shopping cart total.

| Characteristic | Value |
| --- | --- |
| Related Concepts: | `readonly` attribute in HTML |
| Used in Roles: | [`checkbox`](https://www.w3.org/TR/wai-aria-1.3/#checkbox) [`combobox`](https://www.w3.org/TR/wai-aria-1.3/#combobox) [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid) [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell) [`listbox`](https://www.w3.org/TR/wai-aria-1.3/#listbox) [`radiogroup`](https://www.w3.org/TR/wai-aria-1.3/#radiogroup) [`slider`](https://www.w3.org/TR/wai-aria-1.3/#slider) [`spinbutton`](https://www.w3.org/TR/wai-aria-1.3/#spinbutton) [`textbox`](https://www.w3.org/TR/wai-aria-1.3/#textbox) |
| Inherits into Roles: | [`columnheader`](https://www.w3.org/TR/wai-aria-1.3/#columnheader) [`rowheader`](https://www.w3.org/TR/wai-aria-1.3/#rowheader) [`searchbox`](https://www.w3.org/TR/wai-aria-1.3/#searchbox) [`switch`](https://www.w3.org/TR/wai-aria-1.3/#switch) [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid) |
| Value: | [true/false](https://www.w3.org/TR/wai-aria-1.3/#valuetype_true-false) |

| Value | Description |
| --- | --- |
| **false (default)** | The user can set the value of the element. |
| true | The user cannot change the value of the element. |

#### `aria-relevant` property

[Indicates](https://www.w3.org/TR/wai-aria-1.3/#dfn-indicates) what notifications the user agent will trigger when the [accessibility tree](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-tree) within a live region is modified. See related [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic).

The [attribute](https://dom.spec.whatwg.org/#concept-attribute) is represented as a space-separated list of the following values: `additions`, `removals`, `text`; or a single catch-all value `all`.

This is used to describe [semantically](https://www.w3.org/TR/wai-aria-1.3/#dfn-semantics) meaningful changes, as opposed to merely presentational ones. For example, nodes that are removed from the top of a log are merely removed for purposes of creating room for other entries, and the removal of them does not have meaning. However, in the case of a buddy list, removal of a buddy name indicates that they are no longer online, and this is a meaningful [event](https://www.w3.org/TR/wai-aria-1.3/#dfn-event). In that case [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) will be set to `all`. When the [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) attribute is not provided, the default value, `additions text`, indicates that text modifications and node additions are relevant, but that node removals are irrelevant.

Note

[`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) values of removals or all are to be used sparingly. Assistive technologies only need to be informed of content removal when its removal represents an important change, such as a buddy leaving a chat room.

Note

Text removals should only be considered relevant if one of the specified values is 'removals' or 'all'. For example, for a text change from 'foo' to 'bar' in a live region with a default [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) value, the text addition ('bar') would be spoken, but the text removal ('foo') would not.

[`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) is an optional attribute of live regions. This is a suggestion to [assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology), but assistive technologies are not required to present changes of all the relevant types.

When [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) is not defined, an element's value is inherited from the nearest ancestor with a defined value. Although the value is a [token list](https://www.w3.org/TR/wai-aria-1.3/#valuetype_token_list), inherited values are not additive; the value provided on a descendant element completely overrides any inherited value from an ancestor element.

When text changes are denoted as relevant, user agents *MUST* monitor any descendant node change that affects the [Accessible Name and Description Computation](https://www.w3.org/TR/accname-1.2/) [[ACCNAME-1.2](https://www.w3.org/TR/wai-aria-1.3/#bib-accname-1-2)] of the live region as if the accessible name were determined from contents ([nameFrom: contents](https://www.w3.org/TR/wai-aria-1.3/#namecalculation)). For example, a text change would be triggered if the HTML `alt` attribute of a contained image changed. However, no change would be triggered if there was a text change to a node outside the live region, even if that node was referenced (via [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby)) by an element contained in the live region.

| Characteristic | Value |
| --- | --- |
| Used in Roles: | All elements of the base markup |
| Value: | [token list](https://www.w3.org/TR/wai-aria-1.3/#valuetype_token_list) |

| Value | Description |
| --- | --- |
| additions | Element nodes are added to the [accessibility tree](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-tree) within the live region. |
| **additions text (default)** | Equivalent to the combination of values, "additions text". |
| all | Equivalent to the combination of all values, "additions removals text". |
| removals | Text content, a text alternative, or an element node within the live region is removed from the [accessibility tree](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-tree). |
| text | Text content or a text alternative is added to any descendant in the [accessibility tree](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-tree) of the live region. |

#### `aria-required` property

[Indicates](https://www.w3.org/TR/wai-aria-1.3/#dfn-indicates) that user input is required on the [element](https://dom.spec.whatwg.org/#concept-element) before a form can be submitted.

For example, if the user needs to fill in an address field, the author will need to set the field's [`aria-required`](https://www.w3.org/TR/wai-aria-1.3/#aria-required) attribute to `true`.

Note

The fact that the element is required is often presented visually (such as a sign or symbol after the [widget](https://www.w3.org/TR/wai-aria-1.3/#dfn-widget)). Using the [`aria-required`](https://www.w3.org/TR/wai-aria-1.3/#aria-required) [attribute](https://dom.spec.whatwg.org/#concept-attribute) allows the author to explicitly convey to [assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) that an element is required.

Unless an exactly equivalent native attribute is available, host languages *SHOULD* allow authors to use the [`aria-required`](https://www.w3.org/TR/wai-aria-1.3/#aria-required) attribute on host language form elements that require input or selection by the user.

| Characteristic | Value |
| --- | --- |
| Related Concepts: | `required` attribute in HTML |
| Used in Roles: | [`checkbox`](https://www.w3.org/TR/wai-aria-1.3/#checkbox) [`combobox`](https://www.w3.org/TR/wai-aria-1.3/#combobox) [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell) [`listbox`](https://www.w3.org/TR/wai-aria-1.3/#listbox) [`radiogroup`](https://www.w3.org/TR/wai-aria-1.3/#radiogroup) [`spinbutton`](https://www.w3.org/TR/wai-aria-1.3/#spinbutton) [`textbox`](https://www.w3.org/TR/wai-aria-1.3/#textbox) [`tree`](https://www.w3.org/TR/wai-aria-1.3/#tree) |
| Inherits into Roles: | [`columnheader`](https://www.w3.org/TR/wai-aria-1.3/#columnheader) [`rowheader`](https://www.w3.org/TR/wai-aria-1.3/#rowheader) [`searchbox`](https://www.w3.org/TR/wai-aria-1.3/#searchbox) [`switch`](https://www.w3.org/TR/wai-aria-1.3/#switch) [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid) |
| Value: | [true/false](https://www.w3.org/TR/wai-aria-1.3/#valuetype_true-false) |

| Value | Description |
| --- | --- |
| **false (default)** | User input is not necessary to submit the form. |
| true | Users need to provide input on an element before a form is submitted. |

#### `aria-roledescription` property

[Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) a human-readable, author-localized description for the [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) of an [element](https://dom.spec.whatwg.org/#concept-element).

Some [assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology), such as screen readers, present the role of an element as part of the user experience. Such assistive technologies typically localize the name of the role, and they might customize it as well. Users of these assistive technologies depend on the presentation of the role name, such as "region," "button," or "slider," for an understanding of the purpose of the element and, if it is a widget, how to interact with it.

The `aria-roledescription` property gives authors the ability to override how assistive technologies localize and express the name of a role. Thus inappropriately using `aria-roledescription` might inhibit users' ability to understand or interact with an element. Authors *SHOULD* limit use of `aria-roledescription` to clarifying the purpose of non-interactive container roles like [`group`](https://www.w3.org/TR/wai-aria-1.3/#group) or [`region`](https://www.w3.org/TR/wai-aria-1.3/#region), or to providing a *more specific* description of a [`widget`](https://www.w3.org/TR/wai-aria-1.3/#widget).

When using `aria-roledescription`, authors *SHOULD* also ensure that:

1. The element to which `aria-roledescription` is applied has a valid WAI-ARIA role or has an implicit WAI-ARIA role semantic.
2. The value of `aria-roledescription` is not empty or does not contain only [whitespace](https://infra.spec.whatwg.org/#ascii-whitespace) characters.

Note

Depending on the assistive technology, user verbosity settings, or other factors, certain elements' role descriptions might not be conveyed. If specifying `aria-roledescription` on such elements, then the custom role descriptions might also not be conveyed by these assistive technologies.

Additionally, authors *MUST NOT* specify `aria-roledescription` on an element which has an explicit or implicit WAI-ARIA role where `aria-roledescription` is [prohibited](https://www.w3.org/TR/wai-aria-1.3/#prohibitedattributes).

User agents *MUST NOT* expose the `aria-roledescription` property if any of the following conditions exist:

1. The element to which `aria-roledescription` is applied has an explicit or implicit WAI-ARIA role where `aria-roledescription` is [prohibited](https://www.w3.org/TR/wai-aria-1.3/#prohibitedattributes).
2. The value of `aria-roledescription` is undefined or the empty string.

[Assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) *SHOULD* use the value of `aria-roledescription` when presenting the role of an element, but *SHOULD NOT* change other functionality based on the role of an element that has a value for `aria-roledescription`. For example, an assistive technology that provides functions for navigating to the next [`region`](https://www.w3.org/TR/wai-aria-1.3/#region) or [`button`](https://www.w3.org/TR/wai-aria-1.3/#button) *SHOULD* allow those functions to navigate to regions and buttons that have an `aria-roledescription`.

The following two examples show the use of `aria-roledescription` to indicate that a non-interactive container is a "slide" in a web-based presentation application.

```
<div role="article" aria-roledescription="slide" id="slide" aria-labelledby="slideheading">
<h1 id="slideheading">Quarterly Report</h1>
<!-- remaining slide contents -->
</div>
```

```
<article aria-roledescription="slide" id="slide" aria-labelledby="slideheading">
<h1 id="slideheading">Quarterly Report</h1>
<!-- remaining slide contents -->
</article>
```

In the previous examples, a screen reader user might hear "Quarterly Report, slide" rather than the more vague "Quarterly Report, article" or "Quarterly Report, group."

| Characteristic | Value |
| --- | --- |
| Used in Roles: | All elements of the base markup except for the following roles: [`generic`](https://www.w3.org/TR/wai-aria-1.3/#generic) |
| Value: | [string](https://www.w3.org/TR/wai-aria-1.3/#valuetype_string) |

#### `aria-rowcount` property

[Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) the total number of rows in a [`table`](https://www.w3.org/TR/wai-aria-1.3/#table), [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid), or [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid). See related [`aria-rowindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowindex).

If all of the rows are present in the DOM, it is not necessary to set this [attribute](https://dom.spec.whatwg.org/#concept-attribute) as the [user agent](https://infra.spec.whatwg.org/#user-agent) can automatically calculate the total number of rows. However, if only a portion of the rows is present in the DOM at a given moment, this attribute is needed to provide an explicit indication of the number of rows in the full table.

Authors *MUST* set the value of [`aria-rowcount`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowcount) to an integer equal to the number of rows in the full table. If the total number of rows is unknown, authors *MUST* set the value of [`aria-rowcount`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowcount) to `-1` to indicate that the value should not be calculated by the user agent.

The following example shows a grid with 2000 rows, of which the first row and rows 100 through 102 are displayed to the user.

```
<div role="grid" aria-rowcount="2000">
  <div role="rowgroup">
    <div role="row" aria-rowindex="1">
      <span role="columnheader">First Name</span>
      <span role="columnheader">Last Name</span>
      <span role="columnheader">Company</span>
      <span role="columnheader">Phone</span>
    </div>
  </div>
  <div role="rowgroup">
    <div role="row" aria-rowindex="100">
      <span role="gridcell">Fred</span>
      <span role="gridcell">Jackson</span>
      <span role="gridcell">Acme, Inc.</span>
      <span role="gridcell">555-1234</span>
    </div>
    <div role="row" aria-rowindex="101">
      <span role="gridcell">Sara</span>
      <span role="gridcell">James</span>
      <span role="gridcell">Acme, Inc.</span>
      <span role="gridcell">555-1235</span>
    </div>
    <div role="row" aria-rowindex="102">
      <span role="gridcell">Taylor</span>
      <span role="gridcell">Johnson</span>
      <span role="gridcell">Acme, Inc.</span>
      <span role="gridcell">555-1236</span>
    </div>
  </div>
</div>
```

| Characteristic | Value |
| --- | --- |
| Used in Roles: | [`table`](https://www.w3.org/TR/wai-aria-1.3/#table) |
| Inherits into Roles: | [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid) [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid) |
| Value: | [integer](https://www.w3.org/TR/wai-aria-1.3/#valuetype_integer) |

#### `aria-rowindex` property

[Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) an [element's](https://dom.spec.whatwg.org/#concept-element) row index or position with respect to the total number of rows within a [`table`](https://www.w3.org/TR/wai-aria-1.3/#table), [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid), or [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid). See related [`aria-rowindextext`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowindextext), [`aria-rowcount`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowcount), and [`aria-rowspan`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowspan).

If all of the rows are present in the DOM, it is not necessary to set this [attribute](https://dom.spec.whatwg.org/#concept-attribute) as the [user agent](https://infra.spec.whatwg.org/#user-agent) can automatically calculate the index of each row. However, if only a portion of the rows is present in the DOM at a given moment, this attribute is needed to provide an explicit indication of each row's position with respect to the full table.

Authors *MUST* set the value for [`aria-rowindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowindex) to an integer greater than or equal to 1, greater than the [`aria-rowindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowindex) value of any previous rows, and less than or equal to the number of rows in the full table. For a cell or gridcell which spans multiple rows, authors *MUST* set the value of [`aria-rowindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowindex) to the start of the span.

Authors *SHOULD* place [`aria-rowindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowindex) on each row. Authors *MAY* also place [`aria-rowindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowindex) on all of the [accessibility children](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) of each row.

The following example shows a grid with 2000 rows, of which the first row and rows 100 through 102 are displayed to the user.

```
<div role="grid" aria-rowcount="2000">
  <div role="rowgroup">
    <div role="row" aria-rowindex="1">
      <span role="columnheader">First Name</span>
      <span role="columnheader">Last Name</span>
      <span role="columnheader">Company</span>
      <span role="columnheader">Phone</span>
    </div>
  </div>
  <div role="rowgroup">
    <div role="row" aria-rowindex="100">
      <span role="gridcell">Fred</span>
      <span role="gridcell">Jackson</span>
      <span role="gridcell">Acme, Inc.</span>
      <span role="gridcell">555-1234</span>
    </div>
    <div role="row" aria-rowindex="101">
      <span role="gridcell">Sara</span>
      <span role="gridcell">James</span>
      <span role="gridcell">Acme, Inc.</span>
      <span role="gridcell">555-1235</span>
    </div>
    <div role="row" aria-rowindex="102">
      <span role="gridcell">Taylor</span>
      <span role="gridcell">Johnson</span>
      <span role="gridcell">Acme, Inc.</span>
      <span role="gridcell">555-1236</span>
    </div>
  </div>
</div>
```

The following example shows the grid from the previous example with [`aria-rowindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowindex) also placed on all of the [accessibility children](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) of each row.

```
<div role="grid" aria-rowcount="2000">
  <div role="rowgroup">
    <div role="row" aria-rowindex="1">
      <span role="columnheader" aria-rowindex="1">First Name</span>
      <span role="columnheader" aria-rowindex="1">Last Name</span>
      <span role="columnheader" aria-rowindex="1">Company</span>
      <span role="columnheader" aria-rowindex="1">Phone</span>
    </div>
  </div>
  <div role="rowgroup">
    <div role="row" aria-rowindex="100">
      <span role="gridcell" aria-rowindex="100">Fred</span>
      <span role="gridcell" aria-rowindex="100">Jackson</span>
      <span role="gridcell" aria-rowindex="100">Acme, Inc.</span>
      <span role="gridcell" aria-rowindex="100">555-1234</span>
    </div>
    <div role="row" aria-rowindex="101">
      <span role="gridcell" aria-rowindex="101">Sara</span>
      <span role="gridcell" aria-rowindex="101">James</span>
      <span role="gridcell" aria-rowindex="101">Acme, Inc.</span>
      <span role="gridcell" aria-rowindex="101">555-1235</span>
    </div>
    <div role="row" aria-rowindex="102">
      <span role="gridcell" aria-rowindex="102">Taylor</span>
      <span role="gridcell" aria-rowindex="102">Johnson</span>
      <span role="gridcell" aria-rowindex="102">Acme, Inc.</span>
      <span role="gridcell" aria-rowindex="102">555-1236</span>
    </div>
  </div>
</div>
```

| Characteristic | Value |
| --- | --- |
| Used in Roles: | [`cell`](https://www.w3.org/TR/wai-aria-1.3/#cell) [`row`](https://www.w3.org/TR/wai-aria-1.3/#row) |
| Inherits into Roles: | [`columnheader`](https://www.w3.org/TR/wai-aria-1.3/#columnheader) [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell) [`rowheader`](https://www.w3.org/TR/wai-aria-1.3/#rowheader) |
| Value: | [integer](https://www.w3.org/TR/wai-aria-1.3/#valuetype_integer) |

#### `aria-rowindextext` property

[Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) a human readable text alternative of [`aria-rowindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowindex). See related [`aria-colindextext`](https://www.w3.org/TR/wai-aria-1.3/#aria-colindextext).

Authors *SHOULD* only use `aria-rowindextext` when the provided or calculated value of [`aria-rowindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowindex) is not meaningful or does not reflect the displayed index, as can be seen in the game Battleship.

Authors *SHOULD NOT* use `aria-rowindextext` as a replacement for [`aria-rowindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowindex) because some assistive technologies rely upon the numeric row index for the purpose of keeping track of the user's position or providing alternative table navigation.

Authors *SHOULD* place `aria-rowindextext` on each row. Authors *MAY* also place `aria-rowindextext` on all of the [accessibility children](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) of each row.

| Characteristic | Value |
| --- | --- |
| Used in Roles: | [`cell`](https://www.w3.org/TR/wai-aria-1.3/#cell) [`row`](https://www.w3.org/TR/wai-aria-1.3/#row) |
| Inherits into Roles: | [`columnheader`](https://www.w3.org/TR/wai-aria-1.3/#columnheader) [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell) [`rowheader`](https://www.w3.org/TR/wai-aria-1.3/#rowheader) |
| Value: | [string](https://www.w3.org/TR/wai-aria-1.3/#valuetype_integer) |

#### `aria-rowspan` property

[Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) the number of rows spanned by a cell or gridcell within a [`table`](https://www.w3.org/TR/wai-aria-1.3/#table), [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid), or [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid). See related [`aria-rowindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowindex) and [`aria-colspan`](https://www.w3.org/TR/wai-aria-1.3/#aria-colspan).

This [attribute](https://dom.spec.whatwg.org/#concept-attribute) is intended for cells and gridcells which are not contained in a native table. When defining the row span of cells or gridcells in a native table, authors *SHOULD* use the host language's attribute instead of [`aria-rowspan`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowspan). If [`aria-rowspan`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowspan) is used on an element for which the host language provides an equivalent attribute, [user agents](https://infra.spec.whatwg.org/#user-agent) *MUST* ignore the value of [`aria-rowspan`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowspan) and instead expose the value of the host language's attribute to [assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology).

Authors *MUST* set the value of [`aria-rowspan`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowspan) to an integer greater than or equal to 0 and less than the value which would cause the cell or gridcell to overlap the next cell or gridcell in the same column. Setting the value to 0 indicates that the cell or gridcell is to span all the remaining rows in the row group.

| Characteristic | Value |
| --- | --- |
| Used in Roles: | [`cell`](https://www.w3.org/TR/wai-aria-1.3/#cell) |
| Inherits into Roles: | [`columnheader`](https://www.w3.org/TR/wai-aria-1.3/#columnheader) [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell) [`rowheader`](https://www.w3.org/TR/wai-aria-1.3/#rowheader) |
| Value: | [integer](https://www.w3.org/TR/wai-aria-1.3/#valuetype_integer) |

#### `aria-selected` state

[Indicates](https://www.w3.org/TR/wai-aria-1.3/#dfn-indicates) the current "selected" [state](https://www.w3.org/TR/wai-aria-1.3/#dfn-state) of various [widgets](https://www.w3.org/TR/wai-aria-1.3/#dfn-widget). See related [`aria-checked`](https://www.w3.org/TR/wai-aria-1.3/#aria-checked) and [`aria-pressed`](https://www.w3.org/TR/wai-aria-1.3/#aria-pressed).

This [attribute](https://dom.spec.whatwg.org/#concept-attribute) is used to indicate which elements within single-selection and multiple-selection [`composite`](https://www.w3.org/TR/wai-aria-1.3/#composite) widgets are selected.

The [`option`](https://www.w3.org/TR/wai-aria-1.3/#option), [`tab`](https://www.w3.org/TR/wai-aria-1.3/#tab), and [`treeitem`](https://www.w3.org/TR/wai-aria-1.3/#treeitem) roles permit user agents to provide an implicit value for [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected) when specified conditions are met. User agents *MUST NOT* provide an implicit value for aria-selected in any other circumstance.

| Characteristic | Value |
| --- | --- |
| Used in Roles: | [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell) [`option`](https://www.w3.org/TR/wai-aria-1.3/#option) [`row`](https://www.w3.org/TR/wai-aria-1.3/#row) [`tab`](https://www.w3.org/TR/wai-aria-1.3/#tab) |
| Inherits into Roles: | [`columnheader`](https://www.w3.org/TR/wai-aria-1.3/#columnheader) [`rowheader`](https://www.w3.org/TR/wai-aria-1.3/#rowheader) [`treeitem`](https://www.w3.org/TR/wai-aria-1.3/#treeitem) |
| Value: | [true/false/undefined](https://www.w3.org/TR/wai-aria-1.3/#valuetype_true-false-undefined) |

| Value | Description |
| --- | --- |
| false | The selectable element is not selected. |
| true | The selectable element is selected. |
| **undefined (default)** | The element is not selectable. |

#### `aria-setsize` property

[Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) the number of items in the current set of listitems or treeitems. Not required if all elements in the set are present in the DOM. See related [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.3/#aria-posinset).

This [property](https://www.w3.org/TR/wai-aria-1.3/#dfn-property) is marked on the members of a set, not the container element that collects the members of the set. To orient the user by saying an element is "item X out of Y," the [assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) would use X equal to the [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.3/#aria-posinset) [attribute](https://dom.spec.whatwg.org/#concept-attribute) and Y equal to the `aria-setsize` attribute.

If all items up to the current item in a set are present in the document structure, it is not necessary to set this [attribute](https://dom.spec.whatwg.org/#concept-attribute), as the [user agent](https://infra.spec.whatwg.org/#user-agent) can automatically calculate the position for these items. However, if all previous items in the set are not present in the document structure at a given moment, the author *MUST* set this [attribute](https://dom.spec.whatwg.org/#concept-attribute)to provide an explicit indication of an element's position.

When specifying `aria-setsize`, authors *MUST* set the value to an integer equal to the number of items in the set. If the total number of items is unknown, authors *SHOULD* set the value of `aria-setsize` to `-1`.

When specifying `aria-setsize` on a [`menuitem`](https://www.w3.org/TR/wai-aria-1.3/#menuitem), [`menuitemcheckbox`](https://www.w3.org/TR/wai-aria-1.3/#menuitemcheckbox), or [`menuitemradio`](https://www.w3.org/TR/wai-aria-1.3/#menuitemradio), authors *SHOULD* set the value of `aria-setsize` based on the total number of items in the [`menu`](https://www.w3.org/TR/wai-aria-1.3/#menu), excluding any separators.

The following example shows items 5 through 8 in a set of 16.

```
<h2 id="label_fruit"> Available Fruit </h2>
<ul role="listbox" aria-labelledby="label_fruit">
  <li role="option" aria-setsize="16" aria-posinset="5"> apples </li>
  <li role="option" aria-setsize="16" aria-posinset="6"> bananas </li>
  <li role="option" aria-setsize="16" aria-posinset="7"> cantaloupes </li>
  <li role="option" aria-setsize="16" aria-posinset="8"> dates </li>
</ul>
```

The following example shows items 5 through 8 in a set whose total size is unknown.

```
<h2 id="label_fruit"> Available Fruit </h2>
<ul role="listbox" aria-labelledby="label_fruit">
  <li role="option" aria-setsize="-1" aria-posinset="5"> apples </li>
  <li role="option" aria-setsize="-1" aria-posinset="6"> bananas </li>
  <li role="option" aria-setsize="-1" aria-posinset="7"> cantaloupes </li>
  <li role="option" aria-setsize="-1" aria-posinset="8"> dates </li>
</ul>
```

| Characteristic | Value |
| --- | --- |
| Used in Roles: | [`article`](https://www.w3.org/TR/wai-aria-1.3/#article) [`comment`](https://www.w3.org/TR/wai-aria-1.3/#comment) [`listitem`](https://www.w3.org/TR/wai-aria-1.3/#listitem) [`menuitem`](https://www.w3.org/TR/wai-aria-1.3/#menuitem) [`option`](https://www.w3.org/TR/wai-aria-1.3/#option) [`radio`](https://www.w3.org/TR/wai-aria-1.3/#radio) [`row`](https://www.w3.org/TR/wai-aria-1.3/#row) [`tab`](https://www.w3.org/TR/wai-aria-1.3/#tab) |
| Inherits into Roles: | [`menuitemcheckbox`](https://www.w3.org/TR/wai-aria-1.3/#menuitemcheckbox) [`menuitemradio`](https://www.w3.org/TR/wai-aria-1.3/#menuitemradio) [`treeitem`](https://www.w3.org/TR/wai-aria-1.3/#treeitem) |
| Value: | [integer](https://www.w3.org/TR/wai-aria-1.3/#valuetype_integer) |

#### `aria-sort` property

[Indicates](https://www.w3.org/TR/wai-aria-1.3/#dfn-indicates) if items in a table or grid are sorted in ascending or descending order.

Authors *SHOULD* only apply this [property](https://www.w3.org/TR/wai-aria-1.3/#dfn-property) to table headers or grid headers. If the property is not provided, there is no defined sort order. For each table or grid, authors *SHOULD* apply [`aria-sort`](https://www.w3.org/TR/wai-aria-1.3/#aria-sort) to only one header at a time.

| Characteristic | Value |
| --- | --- |
| Used in Roles: | [`columnheader`](https://www.w3.org/TR/wai-aria-1.3/#columnheader) [`rowheader`](https://www.w3.org/TR/wai-aria-1.3/#rowheader) |
| Value: | [token](https://www.w3.org/TR/wai-aria-1.3/#valuetype_token) |

| Value | Description |
| --- | --- |
| ascending | Items are sorted in ascending order. |
| descending | Items are sorted in descending order. |
| **none (default)** | There is no defined sort applied. |
| other | A sort algorithm other than ascending or descending has been applied. |

#### `aria-valuemax` property

[Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) the maximum allowed value for a range [widget](https://www.w3.org/TR/wai-aria-1.3/#dfn-widget).

Authors *MUST* ensure the value of [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemax) is greater than or equal to the value of [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemin). If the [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuenow) has a known maximum and minimum, the author *SHOULD* provide properties for [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemax) and [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemin).

Note

A range widget starts with a given value, which can be increased until reaching the maximum value, defined by this [property](https://www.w3.org/TR/wai-aria-1.3/#dfn-property). Declaring the minimum and maximum values allows assistive technology to convey the size of the range to users.

| Characteristic | Value |
| --- | --- |
| Related Concepts: | `<input type="range">` element `max` attribute in HTML |
| Used in Roles: | [`range`](https://www.w3.org/TR/wai-aria-1.3/#range) [`scrollbar`](https://www.w3.org/TR/wai-aria-1.3/#scrollbar) [`separator`](https://www.w3.org/TR/wai-aria-1.3/#separator) [`slider`](https://www.w3.org/TR/wai-aria-1.3/#slider) [`spinbutton`](https://www.w3.org/TR/wai-aria-1.3/#spinbutton) |
| Inherits into Roles: | [`meter`](https://www.w3.org/TR/wai-aria-1.3/#meter) [`progressbar`](https://www.w3.org/TR/wai-aria-1.3/#progressbar) |
| Value: | [number](https://www.w3.org/TR/wai-aria-1.3/#valuetype_number) |

#### `aria-valuemin` property

[Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) the minimum allowed value for a range [widget](https://www.w3.org/TR/wai-aria-1.3/#dfn-widget).

Authors *MUST* ensure the value of [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemin) is less than or equal to the value of [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemax). If the [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuenow) has a known maximum and minimum, the author *SHOULD* provide properties for [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemax) and [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemin).

Note

A range widget starts with a given value, which can be decreased until reaching the minimum value, defined by this [property](https://www.w3.org/TR/wai-aria-1.3/#dfn-property). Declaring the minimum and maximum values allows assistive technology to convey the size of the range to users.

| Characteristic | Value |
| --- | --- |
| Related Concepts: | `<input type="range">` element `min` attribute in HTML |
| Used in Roles: | [`range`](https://www.w3.org/TR/wai-aria-1.3/#range) [`scrollbar`](https://www.w3.org/TR/wai-aria-1.3/#scrollbar) [`separator`](https://www.w3.org/TR/wai-aria-1.3/#separator) [`slider`](https://www.w3.org/TR/wai-aria-1.3/#slider) [`spinbutton`](https://www.w3.org/TR/wai-aria-1.3/#spinbutton) |
| Inherits into Roles: | [`meter`](https://www.w3.org/TR/wai-aria-1.3/#meter) [`progressbar`](https://www.w3.org/TR/wai-aria-1.3/#progressbar) |
| Value: | [number](https://www.w3.org/TR/wai-aria-1.3/#valuetype_number) |

#### `aria-valuenow` property

[Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) the current value for a range [widget](https://www.w3.org/TR/wai-aria-1.3/#dfn-widget). See related [`aria-valuetext`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuetext).

This property is used, for example, on a range widget such as a slider or progress bar.

If the current value is not known (for example, an indeterminate progress bar), the author *SHOULD NOT* set the [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuenow) [attribute](https://dom.spec.whatwg.org/#concept-attribute). If the [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuenow) attribute is absent, no information is implied about the current value. If the [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuenow) has a known maximum and minimum, the author *SHOULD* provide properties for [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemax) and [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemin).

The value of [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuenow) is a decimal number. If the range is a set of numeric values, then [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuenow) is one of those values. For example, if the range is [0, 1], a valid [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuenow) is 0.5. A value outside the range, such as -2.5 or 1.1, is invalid.

For [`progressbar`](https://www.w3.org/TR/wai-aria-1.3/#progressbar) elements and [`scrollbar`](https://www.w3.org/TR/wai-aria-1.3/#scrollbar) elements, assistive technologies *SHOULD* render the value to users as a percent, calculated as a position on the range from [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemin) to [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemax) if both are defined, otherwise the actual value with a percent indicator. For elements with role [`slider`](https://www.w3.org/TR/wai-aria-1.3/#slider) and [`spinbutton`](https://www.w3.org/TR/wai-aria-1.3/#spinbutton), assistive technologies *SHOULD* render the actual value to users.

When the rendered value cannot be accurately represented as a number, authors *SHOULD* use the [`aria-valuetext`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuetext) attribute in conjunction with [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuenow) to provide a user-friendly representation of the range's current value. For example, a slider might have rendered values of `small`, `medium`, and `large`. In this case, the values of [`aria-valuetext`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuetext) would be one of the strings: `small`, `medium`, or `large`.

Note

If [`aria-valuetext`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuetext) is specified, assistive technologies render that instead of the value of [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuenow).

| Characteristic | Value |
| --- | --- |
| Related Concepts: | `<input type="range">` element `value` attribute in HTML |
| Used in Roles: | [`meter`](https://www.w3.org/TR/wai-aria-1.3/#meter) [`range`](https://www.w3.org/TR/wai-aria-1.3/#range) [`scrollbar`](https://www.w3.org/TR/wai-aria-1.3/#scrollbar) [`separator`](https://www.w3.org/TR/wai-aria-1.3/#separator) [`slider`](https://www.w3.org/TR/wai-aria-1.3/#slider) [`spinbutton`](https://www.w3.org/TR/wai-aria-1.3/#spinbutton) |
| Inherits into Roles: | [`progressbar`](https://www.w3.org/TR/wai-aria-1.3/#progressbar) |
| Value: | [number](https://www.w3.org/TR/wai-aria-1.3/#valuetype_number) |

#### `aria-valuetext` property

[Defines](https://www.w3.org/TR/wai-aria-1.3/#dfn-defines) the human readable text alternative of [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuenow) for a range [widget](https://www.w3.org/TR/wai-aria-1.3/#dfn-widget).

This property is used, for example, on a range widget such as a slider or progress bar.

If the [`aria-valuetext`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuetext) attribute is set, authors *SHOULD* also set the [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuenow) attribute, unless that value is unknown (for example, on an indeterminate [`progressbar`](https://www.w3.org/TR/wai-aria-1.3/#progressbar)).

Authors *SHOULD* only set the [`aria-valuetext`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuetext) attribute when the rendered value cannot be meaningfully represented as a number. For example, a slider might have rendered values of `small`, `medium`, and `large`. In this case, the values of [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuenow) could range from 1 through 3, which indicate the position of each value in the value space, but the [`aria-valuetext`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuetext) would be one of the strings: `small`, `medium`, or `large`. If the [`aria-valuetext`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuetext) attribute is absent, the [assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) will rely solely on the [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuenow) attribute for the current value.

If [`aria-valuetext`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuetext) is specified, assistive technologies *SHOULD* render that value instead of the value of [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuenow).

| Characteristic | Value |
| --- | --- |
| Used in Roles: | [`range`](https://www.w3.org/TR/wai-aria-1.3/#range) [`separator`](https://www.w3.org/TR/wai-aria-1.3/#separator) [`spinbutton`](https://www.w3.org/TR/wai-aria-1.3/#spinbutton) |
| Inherits into Roles: | [`meter`](https://www.w3.org/TR/wai-aria-1.3/#meter) [`progressbar`](https://www.w3.org/TR/wai-aria-1.3/#progressbar) [`scrollbar`](https://www.w3.org/TR/wai-aria-1.3/#scrollbar) [`slider`](https://www.w3.org/TR/wai-aria-1.3/#slider) |
| Value: | [string](https://www.w3.org/TR/wai-aria-1.3/#valuetype_string) |
