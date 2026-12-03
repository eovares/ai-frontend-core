## 8. Implementation in Host Languages

The [roles](https://www.w3.org/TR/wai-aria-1.2/#dfn-role), [state](https://www.w3.org/TR/wai-aria-1.2/#dfn-state), and [properties](https://www.w3.org/TR/wai-aria-1.2/#dfn-property) defined in this specification do not form a complete web language or format. They are intended to be used in the context of a host language. This section discusses how host languages are to implement WAI-ARIA, to ensure that the markup specified here will integrate smoothly and effectively with the host language markup.

Although markup languages look alike superficially, they do not share language definition infrastructure. To accommodate differences in language-building approaches, the requirements are both general and modularization-specific. While allowing for differences in how the specifications are written, the intent is to maintain consistency in how the WAI-ARIA information looks to authors and how it is manipulated in the DOM by scripts.

WAI-ARIA roles, states, and properties are implemented as [attributes](https://www.w3.org/TR/wai-aria-1.2/#dfn-attribute) of [elements](https://www.w3.org/TR/wai-aria-1.2/#dfn-element). Roles are applied by placing their names among the tokens appearing in the value of a host-language-provided `role` attribute. States and properties each get their own attribute, with values as defined for each particular state or property in this specification. The name of the attribute is the aria-prefixed name of the state or property.

### 8.1 Role Attribute

An implementing host language will provide an [attribute](https://www.w3.org/TR/wai-aria-1.2/#dfn-attribute) with the following characteristics:

- The attribute name *MUST* be `role`;
- The attribute value *MUST* allow a token list as the value;
- The appearance of the name literal of any concrete WAI-ARIA [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) as one of these tokens *MUST NOT* in and of itself make the attribute value illegal in the host-language syntax; and
- The first name literal of a non-abstract WAI-ARIA role in the list of tokens in the role attribute defines the role according to which the user agent *MUST* process the element. User Agent processing for roles is defined in the [Core Accessibility API Mappings](https://www.w3.org/TR/core-aam-1.2/) [[CORE-AAM-1.2](https://www.w3.org/TR/wai-aria-1.2/#bib-core-aam-1.2)].

### 8.2 State and Property Attributes

An implementing host language *MUST* allow [attributes](https://www.w3.org/TR/wai-aria-1.2/#dfn-attribute) with the following characteristics:

- The attribute name is the name of any state or property identified in the [Supported States and Properties](https://www.w3.org/TR/wai-aria-1.2/#states_and_properties) section, such as [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy), [`aria-selected`](https://www.w3.org/TR/wai-aria-1.2/#aria-selected), [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant), [`aria-valuetext`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuetext);
- The syntax does **NOT** prevent the attribute from appearing anywhere that it is applicable, as specified in this specification;
- When these attributes appear in a document instance, the attributes will be processed as defined in this specification.

Host languages that support [XML Namespaces](https://www.w3.org/TR/2006/REC-xml-names-20060816/) [[XML-NAMES](https://www.w3.org/TR/wai-aria-1.2/#bib-xml-names)] ***MAY*** require that WAI-ARIA attributes be used with a namespace. In this case, the namespace for WAI-ARIA state and property attributes ***MUST*** be `http://www.w3.org/ns/wai-aria/`. To use WAI-ARIA in host languages that do not explicitly describe support for it, authors ***SHOULD*** use this namespace as well, if the host language supports namespaces and there is expectation that user agents will recognize the WAI-ARIA namespace. The namespace prefix is not defined by this specification but generally is expected to be "`aria`".

Note

The WAI-ARIA state and property attributes have a naming convention such that they all begin with the string "`aria-`". This is *not* a namespace prefix, it is a part of the state or property name. Therefore, when using WAI-ARIA states and properties with namespace prefixes, the complete attribute name will be like "`aria:aria-foo`".

Some host languages do not use namespaces with WAI-ARIA state and property attributes, either because the host language does not support namespaces or because the designers wish to incorporate WAI-ARIA into the core feature set. In these host languages, the namespace name for these attributes has no value. The names of these attributes do not have a prefix offset by a colon; in the terms of namespaces they are unprefixed attribute names. The ECMAScript binding of the DOM interface `getAttributeNS` for example, treats an empty string (`""`) as representing this condition, so that both `getAttribute("aria-busy")` and `getAttributeNS("", "aria-busy")` access the same [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) attribute in the DOM.

Note

According to the requirements of this section, some user agents recognize WAI-ARIA state and property attributes *with* namespaces, some *without* namespaces, and some might recognize both. Authors are advised to be aware of which form is supported for the host language they are using. Unless the host language and supporting user agents explicitly indicate that the namespace is required, authors are advised to use the attribute without namespaces. Even user agents that support namespaces generally do not publish namespaced WAI-ARIA states and properties to accessibility APIs. In particular, current implementations of HTML, including XHTML, do not support this namespace.

### 8.3 Focus Navigation

An implementing host language *MUST* provide support for the author to make all interactive elements focusable, that is, any renderable or event-receiving elements. An implementing host language *MUST* provide a facility to allow web authors to define whether these focusable, interactive elements appear in the default tab navigation order. The `tabindex` [attribute](https://www.w3.org/TR/wai-aria-1.2/#dfn-attribute) in HTML is an example of one implementation.

### 8.4 Implicit WAI-ARIA Semantics

WAI-ARIA is designed to provide [semantic](https://www.w3.org/TR/wai-aria-1.2/#dfn-semantics) information about objects when host languages lack native semantics for the object. WAI-ARIA is designed, however, to provide additional semantics for many host languages. Furthermore, host languages over time can evolve and provide new native features that correspond to WAI-ARIA features. Therefore, there are many situations in which WAI-ARIA semantics are redundant with host language semantics.

These host language features can be viewed as having "implicit WAI-ARIA semantics". User agent processing of features with implicit WAI-ARIA semantics would be similar to the processing for the WAI-ARIA feature. The processing might not be identical because of lexical differences between the host language feature and the WAI-ARIA feature, but generally the user agent would expose the same information to the accessibility API. Features with implicit WAI-ARIA semantics satisfy WAI-ARIA structural requirements such as required owned elements, required states and properties, etc. and do not require explicit WAI-ARIA semantics to be provided. On elements with implicit WAI-ARIA roles, authors can also use WAI-ARIA states and properties supported by those roles *without* requiring explicit indication of the WAI-ARIA role.

For example, if an element with the functionality already exists, such as a checkbox or radio button, use the native semantics of the host language. WAI-ARIA markup is only intended to be used to enhance the native semantics (e.g., indicating that the element is required with [`aria-required`](https://www.w3.org/TR/wai-aria-1.2/#aria-required)), or to change the semantics to a different purpose from the standard functionality of the element.

Implicit WAI-ARIA semantics affect the conflict resolution procedures in the following section, Conflicts with Host Language Semantics. Therefore, implicit WAI-ARIA semantics need to be defined in a normative specification, such as the host language specification or the [Core Accessibility API Mappings](https://www.w3.org/TR/core-aam-1.2/).

### 8.5 Conflicts with Host Language Semantics

WAI-ARIA roles, states, and properties are intended to add [semantic](https://www.w3.org/TR/wai-aria-1.2/#dfn-semantics) information when native host language elements with these semantics are not available, and are generally used on elements that have no native semantics of their own. They can also be used on elements that have similar but non-identical semantics (for example, a nested list could be used to represent a tree structure). This method can be part of a fallback strategy for older browsers that have no WAI-ARIA implementation, or because native presentation of the repurposed element reduces the amount of style and/or script needed. Except for the cases outlined below, user agents *MUST* always use the WAI-ARIA semantics to define how it exposes the element to accessibility APIs, rather than using the host language semantics.

In addition to these normal situations in which WAI-ARIA is expected to override native semantics, there are elements that are inappropriate to override with WAI-ARIA. This could be because identical host language semantics exist, so WAI-ARIA is not needed, or because semantics from WAI-ARIA directly conflict with host language semantics. When a feature in the host language with identical role semantics and values is available, and the author has no compelling reason to avoid using the host language feature, authors *SHOULD* use the host language features rather than repurpose other elements with WAI-ARIA.

Host languages can have features that have implicit WAI-ARIA semantics corresponding to roles. When a WAI-ARIA role is provided, user agents *MUST* use the semantic of the WAI-ARIA role for processing, not the native semantic, unless the role requires WAI-ARIA states and properties whose attributes are explicitly forbidden on the native element by the host language. Values for roles do not conflict in the same way as values for states and properties (for example, the HTML 'checked' attribute and the 'aria-checked' attribute could have conflicting values), and authors are expected to have valid reason to provide a WAI-ARIA role even on elements that would not normally be repurposed.

When WAI-ARIA states and properties correspond to host language features that have the same [implicit WAI-ARIA semantic](https://www.w3.org/TR/wai-aria-1.2/#implicit_semantics), it can be particularly problematic to use the WAI-ARIA feature. If the WAI-ARIA feature and the host language feature are both provided but their values are not kept in sync, user agents and assistive technologies cannot know which value to use. Therefore, to prevent providing conflicting states and properties to assistive technologies, host languages *MUST* explicitly declare where the use of WAI-ARIA attributes on each host language element conflicts with native attributes for that element. When a host language declares a WAI-ARIA attribute to be in direct semantic conflict with a native attribute for a given element, user agents *MUST* ignore the WAI-ARIA attribute and instead use the host language attribute with the same implicit semantic.

Host languages *MAY* document features that cannot be overridden with WAI-ARIA (these are called "strong native semantics"). These can be features that have implicit WAI-ARIA semantics, as well as features where the processing would be uncertain if the semantics were changed with WAI-ARIA. Conformance checkers *MAY* signal an error or warning when a WAI-ARIA role is used on elements with strong native semantics, but as described above, user agents *MUST* still use the value of the semantic of the WAI-ARIA role when exposing the element to accessibility APIs unless the native host language semantic is permanently presentational.

The opportunity for host languages to create exceptions to the WAI-ARIA override of native features is meant to avoid potential author errors or problems with intrinsic processing of host language features. Author errors could happen when a host language and WAI-ARIA provide similar but not identical features, where it might not be clear how changing one but not the other affects the accessibility API. Intrinsic processing refers to the way a feature is processed, beyond simple rendering and exposure to the Accessibility API, that cannot reasonably be changed in response to an ARIA feature, and would lead to unpredictable results were ARIA allowed. In these situations, there is good reason for host languages to limit the scope of WAI-ARIA. However, this provision does not give blanket permission for host languages to forbid the use of WAI-ARIA simply by documenting, feature by feature, that it may not be used. Host languages should create restrictions on the use of ARIA only when it is critical to effective processing of content.

Certain ARIA features are critical to building a complete model in the accessibility API. Such features are not expected to conflict with native host language semantics (though they may complement them). Therefore, host languages *MUST NOT* declare strong native semantics that prevent use of the following ARIA features:

- [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby)
- [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label)
- [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby)

### 8.6 State and Property Attribute Processing

State and property attributes are included in host languages, and therefore syntax for representation of their value types is governed by the host language. For each of the value types defined in [Value](https://www.w3.org/TR/wai-aria-1.2/#propcharacteristic_value), an appropriate value type from the host language is used. Recommended correspondences between WAI-ARIA value types and various host language value types are listed in [Mapping WAI-ARIA Value types to languages](https://www.w3.org/TR/wai-aria-1.2/#typemapping). This is a non-normative mapping in order to accommodate new host languages supporting WAI-ARIA.

The list value types—ID reference list and token list—allow more than one value of the given type to be provided. The values are separated by delimiter characters recognized by the host language for list attributes, such as space characters, commas, etc. Some languages may require a specific, single delimiter, while others may allow various delimiters.

Global states and properties are supported on any element in the host language. However, authors *MUST* only use non-global states and properties on elements with a role supporting the state or property; either defined as an explicit WAI-ARIA role, or as defined by the host language implicit WAI-ARIA semantic matching an appropriate WAI-ARIA role. When a role attribute is added to an element, the [semantics](https://www.w3.org/TR/wai-aria-1.2/#dfn-semantics) and behavior of the element, including support for WAI-ARIA states and properties, are augmented or overridden by the role behavior. User agents ***MUST*** ignore non-global states and properties used on an element without a role supporting the state or property; either defined as an explicit WAI-ARIA role, or as defined by the host language WAI-ARIA semantic matching an appropriate WAI-ARIA role. For example, the [`aria-valuetext`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuetext) attribute may be used on a [`progressbar`](https://www.w3.org/TR/wai-aria-1.2/#progressbar).

WAI-ARIA roles have associated states and properties that are qualified as "supported" or "required". An example of a property *supported* by the [combobox](https://www.w3.org/TR/wai-aria-1.2/#combobox) role is [aria-autocomplete](https://www.w3.org/TR/wai-aria-1.2/#aria-autocomplete). The property is designated "supported" in this case because a given `combobox` might or might not implement auto completion. In contrast, the `combobox` role *requires* the [aria-expanded](https://www.w3.org/TR/wai-aria-1.2/#aria-expanded) state in order to indicate that it is expandable. Comboboxes have a controlled popup element, such as a `listbox`, that is either open or closed. If the `listbox` is open, the `combobox` is in its expanded state; otherwise it is collapsed.

When WAI-ARIA roles are used, *supported* states and properties that are not present in the DOM are treated according to their default value. Keeping with the `combobox` example, a missing `aria-autocomplete` attribute is equivalent to `aria-autocomplete="none"`, meaning the `combobox` does not offer auto completion.

However, *required* states and properties that are absent are an author error. Missing required states and properties are treated as if they were present and have an implicit neutral value that is not necessarily their default value. For example, the default value of `aria-expanded` is `undefined`, meaning neither expandable nor collapsible. But that does not apply to the case of a `combobox`. In this case, `aria-expanded` is needed to convey the expandable/collapsible nature of the `combobox`. Thus, the implicit value of `aria-expanded` for the `combobox` role is `false`, meaning expandable (and currently collapsed). The characteristics table associated with each WAI-ARIA role has an "[Implicit Value for Role](https://www.w3.org/TR/wai-aria-1.2/#implictValueForRole)" entry that specifies the value of a state or property to use in the context of that role when the state or property is missing.

Elements that have implicit WAI-ARIA semantics support the full set of WAI-ARIA states and properties supported by the corresponding role. Therefore, authors *MAY* omit the role when setting states and properties. The role is only needed when the implicit WAI-ARIA role of the element needs to be changed.

Sometimes states and properties are present in the DOM but have a zero-length string ("") as their value. Authors *MAY* specify a zero-length string ("") for any supported (but not required) state or property. User agents *SHOULD* treat state and property attributes with a value of "" the same as they treat an absent attribute. For supported states and properties, this corresponds to the default value, but if it is a required attribute, it signals an author error, and the implicit value for the role is used.

#### 8.6.1 ID Reference Error Processing

[User agents](https://www.w3.org/TR/wai-aria-1.2/#dfn-user-agent) *SHOULD* ignore ID references that do not match the ID of another [element](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) in the same document.

It is the web author's responsibility to ensure that IDs are unique. If more than one element has the same ID, the user agent *SHOULD* use the first element found with the given ID. The behavior will be the same as `getElementById`.

If the same element is specified multiple times in a single WAI-ARIA relation, user agents *SHOULD* return multiple pointers to the same [element](https://www.w3.org/TR/wai-aria-1.2/#dfn-element).

[`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) is defined as referencing only a single ID reference. Any `aria-activedescendant` value that does not match an existing ID reference exactly is an author error and will not match any element in the DOM.

### 8.7 CSS Selectors

Note

This section might be removed in a future version.

Support for [attribute](https://www.w3.org/TR/wai-aria-1.2/#dfn-attribute) selectors *MUST* include WAI-ARIA attributes. For example, `.fooMenuItem[aria-haspopup="true"]` would select all [elements](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) with class `fooMenuItem`, and WAI-ARIA property [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) with value of `true`. The presentation *MUST* be updated for dynamic changes to WAI-ARIA attributes. This allows authors to match styling with WAI-ARIA [semantics](https://www.w3.org/TR/wai-aria-1.2/#dfn-semantics).
