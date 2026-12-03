## 5. The Roles Model

This section defines WAI-ARIA [roles](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) and describes their characteristics and properties.

The roles, their characteristics, the states and properties they support, and specification of how they can be used in markup, shall be considered normative.

In order to reflect the content in the DOM, user agents *SHOULD* map the role attribute to the appropriate value in the implemented accessibility API, and user agents *SHOULD* update the mapping when the role attribute changes.

### 5.1 Relationships Between Concepts

The Roles Model uses the following relationships to relate WAI-ARIA roles to each other and to concepts from other specifications, such as HTML.

#### 5.1.1 Superclass Role

The [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) that the current subclassed role extends in the Roles Model. This extension causes all the states and properties of the superclass role to propagate to the subclass role. Other than well known stable specifications, inheritance can be restricted to items defined inside this specification, so that external items cannot be changed and affect inherited classes.

#### 5.1.2 Subclass Roles

Informative list of [roles](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) for which this role is the superclass. This is provided to facilitate reading of the specification but adds no new information.

#### 5.1.3 Related Concepts

Informative data about a similar or related idea from other specifications. Concepts that are related are not necessarily identical. Related concepts do not inherit properties from each other. Hence if the definition of one concept changes, the properties, behavior, and definition of its related concept is not affected.

For example, a progress bar is like a status indicator. Therefore, the [`progressbar`](https://www.w3.org/TR/wai-aria-1.3/#progressbar) [widget](https://www.w3.org/TR/wai-aria-1.3/#dfn-widget) has a related concept which includes [`status`](https://www.w3.org/TR/wai-aria-1.3/#status). However, if the definition of [`status`](https://www.w3.org/TR/wai-aria-1.3/#status) is modified, the definition of a [`progressbar`](https://www.w3.org/TR/wai-aria-1.3/#progressbar) is not affected.

#### 5.1.4 Base Concept

Informative data about [objects](https://www.w3.org/TR/wai-aria-1.3/#dfn-object) that are considered prototypes for the [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role). Base concept is similar to type, but without inheritance of limitations and properties. Base concepts are designed as a substitute for inheritance for external concepts. A base concept is like a [related concept](https://www.w3.org/TR/wai-aria-1.3/#relatedConcept) except that the base concept is almost identical to the role definition.

For example, the [`checkbox`](https://www.w3.org/TR/wai-aria-1.3/#checkbox) defined in this document has similar functionality and anticipated behavior to a `<input type="checkbox">` defined in HTML. Therefore, a [`checkbox`](https://www.w3.org/TR/wai-aria-1.3/#checkbox) has an [[HTML](https://www.w3.org/TR/wai-aria-1.3/#bib-html)] `checkbox` as a `baseConcept`. However, if the original [[HTML](https://www.w3.org/TR/wai-aria-1.3/#bib-html)] checkbox baseConcept definition is modified, the definition of a [`checkbox`](https://www.w3.org/TR/wai-aria-1.3/#checkbox) in this document will not be affected, because there is no actual inheritance of the respective type.

### 5.2 Characteristics of Roles

Roles are defined and described by their characteristics. Characteristics define the structural function of a role, such as what a role is, concepts behind it, and what instances the role can or must contain. In the case of [widgets](https://www.w3.org/TR/wai-aria-1.3/#dfn-widget) this also includes how it interacts with the [user agent](https://infra.spec.whatwg.org/#user-agent) based on mapping to HTML forms. States and properties from WAI-ARIA that are supported by the role are also indicated.

Roles define the following characteristics.

#### 5.2.1 Abstract Roles

Abstract [roles](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) are the foundation upon which all other WAI-ARIA roles are built. Authors *MUST NOT* use abstract roles because they are not implemented in the API binding. User agents *MUST NOT* map abstract roles to the standard role mechanism of the accessibility API. Abstract roles are provided to help with the following:

1. Organize the Roles Model and provide roles with a meaning in the context of known concepts.
2. Streamline the addition of roles that include necessary features.

#### 5.2.2 Required States and Properties

[States](https://www.w3.org/TR/wai-aria-1.3/#dfn-state) and [properties](https://www.w3.org/TR/wai-aria-1.3/#dfn-property) specifically required for the [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) and subclass roles. Authors *MUST* provide a non-empty value for required states and properties. Authors *MUST NOT* use the value `undefined` for required states and properties, unless `undefined` is an explicitly-supported value of that state or property.

When an [object](https://www.w3.org/TR/wai-aria-1.3/#dfn-object) inherits from multiple ancestors and one ancestor indicates that property is supported while another ancestor indicates that it is required, the property is required in the inheriting object.

Note

A host language attribute with the appropriate [implicit WAI-ARIA semantic](https://www.w3.org/TR/wai-aria-1.3/#implicit_semantics) fulfills this requirement.

#### 5.2.3 Supported States and Properties

[States](https://www.w3.org/TR/wai-aria-1.3/#dfn-state) and [properties](https://www.w3.org/TR/wai-aria-1.3/#dfn-property) specifically applicable to the [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) and child roles. Authors *MAY* provide values for supported states and properties, but need not in cases where default values are sufficient. [user agents](https://infra.spec.whatwg.org/#user-agent) *MUST* map all supported states and properties for the role to an accessibility API. If the state or property is undefined and it has a default value for the role, [user agents](https://infra.spec.whatwg.org/#user-agent) *SHOULD* expose the default value.

Note

A host language attribute with the appropriate [implicit WAI-ARIA semantic](https://www.w3.org/TR/wai-aria-1.3/#implicit_semantics) fulfills this requirement.

#### 5.2.4 Inherited States and Properties

Informative list of properties that are inherited by a [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) from superclass roles. [States](https://www.w3.org/TR/wai-aria-1.3/#dfn-state) and [properties](https://www.w3.org/TR/wai-aria-1.3/#dfn-property) are inherited from superclass roles in the Roles Model, not from ancestor [elements](https://dom.spec.whatwg.org/#concept-element) in the DOM tree. These properties are not explicitly defined on the role, as the inheritance of properties is automatic. This information is provided to facilitate reading of the specification. The set of supported states and properties combined with inherited states and properties forms the full set of states and properties supported by the role.

#### 5.2.5 *Prohibited* States and Properties

List of states and properties that are prohibited on a [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role). Authors *MUST NOT* specify a prohibited state or property.

Note

A host language attribute with the appropriate [implicit WAI-ARIA semantic](https://www.w3.org/TR/wai-aria-1.3/#implicit_semantics) would also prohibit a state or property in this section.

#### 5.2.6 Allowed Accessibility Child Roles

A list of roles which are allowed on an [accessibility child](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) of the element with this [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role). If the list is not empty, authors *MUST* only add [accessibility children](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) with allowed roles. For example, an element with the role [`list`](https://www.w3.org/TR/wai-aria-1.3/#list) allows [accessibility children](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) with the role [`listitem`](https://www.w3.org/TR/wai-aria-1.3/#listitem), but does not allow [accessibility children](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) with the role [`option`](https://www.w3.org/TR/wai-aria-1.3/#option). If the list is empty, then there are no restrictions on accessibility child roles.

Descendants which are not children of an element ancestor are not constrained by *allowed accessibility child roles*. For example, an `image` is not an [allowed accessibility child](https://www.w3.org/TR/wai-aria-1.3/#mustContain) of a `list`, but it is a valid descendant if it is also a descendant of the `list`'s [allowed accessibility child](https://www.w3.org/TR/wai-aria-1.3/#mustContain) `listitem`.

Note

A role that has 'allowed accessibility child roles' does not imply the reverse relationship. Elements with roles in this list do not always have to be found within elements of the given role. See [required accessibility parent roles](https://www.w3.org/TR/wai-aria-1.3/#scope) for requirements about the context where elements of a given role will be contained.

Note

An element with a [subclass role](https://www.w3.org/TR/wai-aria-1.3/#subclassroles) of the 'allowed accessibility child role' does not fulfill this requirement. For example, the [`listbox`](https://www.w3.org/TR/wai-aria-1.3/#listbox) role allows an [accessibility child](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) using the [`option`](https://www.w3.org/TR/wai-aria-1.3/#option) or [`group`](https://www.w3.org/TR/wai-aria-1.3/#group) role. Although the [`group`](https://www.w3.org/TR/wai-aria-1.3/#group) role is the superclass of [`row`](https://www.w3.org/TR/wai-aria-1.3/#row), adding an [accessibility child](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) with a role of [`row`](https://www.w3.org/TR/wai-aria-1.3/#row) will not fulfill the requirement that [`listbox`](https://www.w3.org/TR/wai-aria-1.3/#listbox) allows children with [`option`](https://www.w3.org/TR/wai-aria-1.3/#option) or [`group`](https://www.w3.org/TR/wai-aria-1.3/#group) roles.

Note

An element with the appropriate [implicit WAI-ARIA semantic](https://www.w3.org/TR/wai-aria-1.3/#implicit_semantics) fulfills this requirement.

Note

Host languages may further restrict accessibility child roles.

Note

Examples of valid ways to mark up allowed accessibility child roles include:

1. Direct DOM child: `<div role="listbox"> <div role="option">option text</div> </div>`
2. DOM child with generics intervening: `<div role="listbox"> <div> <div role="option">option text</div> </div> </div>`
3. Direct `aria-owns` relationship: `<div role="listbox" aria-owns="id1"></div> <div role="option" id="id1">option text</div>`
4. `aria-owns` relationship with generics intervening: `<div role="listbox" aria-owns="id1"></div> <div id="id1"> <div> <div role="option">option text</div> </div> </div>`

#### 5.2.7 Required Accessibility Parent Role

Lists all roles that are allowed for the [accessibility parent](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-parent) of an element with the current [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role). If the list is not empty, authors *MUST* ensure that an element with the current role is an [accessibility child](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) of an element with a role from this list. For example, an element with role `listitem` is only meaningful when it is a child of an element with role `list`.

[User agents](https://infra.spec.whatwg.org/#user-agent) *SHOULD* ignore the current role if the role of the [accessibility parent](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-parent) is not in this list.

Note

An [accessibility parent](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-parent) with the appropriate [implicit WAI-ARIA semantic](https://www.w3.org/TR/wai-aria-1.3/#implicit_semantics) fulfills this requirement.

#### 5.2.8 Name From

Determines which content contributes to the [Accessible Name and Description Computation](https://www.w3.org/TR/accname-1.2/) [[ACCNAME-1.2](https://www.w3.org/TR/wai-aria-1.3/#bib-accname-1-2)].

One of the following values:

1. author: name comes from values provided by the author in explicit markup features such as the [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) attribute, the [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) attribute, or the host language labeling mechanism, such as the `alt` or `title` attributes in HTML, with HTML `title` attribute having the lowest precedence for specifying a text alternative.
2. contents: name comes from the text value of the [element](https://dom.spec.whatwg.org/#concept-element) node. Although this might be allowed in addition to "author" in some [roles](https://www.w3.org/TR/wai-aria-1.3/#dfn-role), this is used in content only if higher priority "author" features are not provided. Priority is defined by the [Accessible Name and Description Computation](https://www.w3.org/TR/accname-1.2/) [[ACCNAME-1.2](https://www.w3.org/TR/wai-aria-1.3/#bib-accname-1-2)].
3. prohibited: the element does not support name from author. Authors *MUST NOT* use the [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) or [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) attributes to name the element.

##### 5.2.8.1 Roles Supporting Name from Author

- [`alert`](https://www.w3.org/TR/wai-aria-1.3/#alert)
- [`alertdialog`](https://www.w3.org/TR/wai-aria-1.3/#alertdialog)
- [`application`](https://www.w3.org/TR/wai-aria-1.3/#application) (name required)
- [`article`](https://www.w3.org/TR/wai-aria-1.3/#article)
- [`banner`](https://www.w3.org/TR/wai-aria-1.3/#banner)
- [`blockquote`](https://www.w3.org/TR/wai-aria-1.3/#blockquote)
- [`button`](https://www.w3.org/TR/wai-aria-1.3/#button) (name required)
- [`cell`](https://www.w3.org/TR/wai-aria-1.3/#cell)
- [`checkbox`](https://www.w3.org/TR/wai-aria-1.3/#checkbox) (name required)
- [`columnheader`](https://www.w3.org/TR/wai-aria-1.3/#columnheader) (name required)
- [`combobox`](https://www.w3.org/TR/wai-aria-1.3/#combobox) (name required)
- [`comment`](https://www.w3.org/TR/wai-aria-1.3/#comment)
- [`complementary`](https://www.w3.org/TR/wai-aria-1.3/#complementary)
- [`contentinfo`](https://www.w3.org/TR/wai-aria-1.3/#contentinfo)
- [`dialog`](https://www.w3.org/TR/wai-aria-1.3/#dialog)
- [`directory`](https://www.w3.org/TR/wai-aria-1.3/#directory)
- [`document`](https://www.w3.org/TR/wai-aria-1.3/#document)
- [`feed`](https://www.w3.org/TR/wai-aria-1.3/#feed)
- [`figure`](https://www.w3.org/TR/wai-aria-1.3/#figure)
- [`form`](https://www.w3.org/TR/wai-aria-1.3/#form)
- [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid)
- [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell)
- [`group`](https://www.w3.org/TR/wai-aria-1.3/#group)
- [`heading`](https://www.w3.org/TR/wai-aria-1.3/#heading) (name required)
- [`image`](https://www.w3.org/TR/wai-aria-1.3/#image) (name required)
- [`link`](https://www.w3.org/TR/wai-aria-1.3/#link) (name required)
- [`list`](https://www.w3.org/TR/wai-aria-1.3/#list)
- [`listbox`](https://www.w3.org/TR/wai-aria-1.3/#listbox) (name required)
- [`listitem`](https://www.w3.org/TR/wai-aria-1.3/#listitem)
- [`log`](https://www.w3.org/TR/wai-aria-1.3/#log)
- [`main`](https://www.w3.org/TR/wai-aria-1.3/#main)
- [`marquee`](https://www.w3.org/TR/wai-aria-1.3/#marquee)
- [`math`](https://www.w3.org/TR/wai-aria-1.3/#math)
- [`menu`](https://www.w3.org/TR/wai-aria-1.3/#menu)
- [`menubar`](https://www.w3.org/TR/wai-aria-1.3/#menubar)
- [`menuitem`](https://www.w3.org/TR/wai-aria-1.3/#menuitem) (name required)
- [`menuitemcheckbox`](https://www.w3.org/TR/wai-aria-1.3/#menuitemcheckbox) (name required)
- [`menuitemradio`](https://www.w3.org/TR/wai-aria-1.3/#menuitemradio) (name required)
- [`meter`](https://www.w3.org/TR/wai-aria-1.3/#meter) (name required)
- [`navigation`](https://www.w3.org/TR/wai-aria-1.3/#navigation)
- [`note`](https://www.w3.org/TR/wai-aria-1.3/#note)
- [`option`](https://www.w3.org/TR/wai-aria-1.3/#option) (name required)
- [`progressbar`](https://www.w3.org/TR/wai-aria-1.3/#progressbar) (name required)
- [`radio`](https://www.w3.org/TR/wai-aria-1.3/#radio) (name required)
- [`radiogroup`](https://www.w3.org/TR/wai-aria-1.3/#radiogroup)
- [`region`](https://www.w3.org/TR/wai-aria-1.3/#region) (name required)
- [`row`](https://www.w3.org/TR/wai-aria-1.3/#row)
- [`rowgroup`](https://www.w3.org/TR/wai-aria-1.3/#rowgroup)
- [`rowheader`](https://www.w3.org/TR/wai-aria-1.3/#rowheader) (name required)
- [`scrollbar`](https://www.w3.org/TR/wai-aria-1.3/#scrollbar)
- [`search`](https://www.w3.org/TR/wai-aria-1.3/#search)
- [`searchbox`](https://www.w3.org/TR/wai-aria-1.3/#searchbox) (name required)
- [`sectionfooter`](https://www.w3.org/TR/wai-aria-1.3/#sectionfooter)
- [`sectionheader`](https://www.w3.org/TR/wai-aria-1.3/#sectionheader)
- [`separator`](https://www.w3.org/TR/wai-aria-1.3/#separator)
- [`slider`](https://www.w3.org/TR/wai-aria-1.3/#slider) (name required)
- [`spinbutton`](https://www.w3.org/TR/wai-aria-1.3/#spinbutton) (name required)
- [`status`](https://www.w3.org/TR/wai-aria-1.3/#status)
- [`switch`](https://www.w3.org/TR/wai-aria-1.3/#switch) (name required)
- [`tab`](https://www.w3.org/TR/wai-aria-1.3/#tab) (name required)
- [`table`](https://www.w3.org/TR/wai-aria-1.3/#table)
- [`tablist`](https://www.w3.org/TR/wai-aria-1.3/#tablist)
- [`tabpanel`](https://www.w3.org/TR/wai-aria-1.3/#tabpanel) (name required)
- [`textbox`](https://www.w3.org/TR/wai-aria-1.3/#textbox) (name required)
- [`timer`](https://www.w3.org/TR/wai-aria-1.3/#timer)
- [`toolbar`](https://www.w3.org/TR/wai-aria-1.3/#toolbar)
- [`tree`](https://www.w3.org/TR/wai-aria-1.3/#tree) (name required)
- [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid) (name required)
- [`treeitem`](https://www.w3.org/TR/wai-aria-1.3/#treeitem) (name required)

##### 5.2.8.2 Roles Supporting Name from Content

- [`button`](https://www.w3.org/TR/wai-aria-1.3/#button) (name required)
- [`cell`](https://www.w3.org/TR/wai-aria-1.3/#cell)
- [`checkbox`](https://www.w3.org/TR/wai-aria-1.3/#checkbox) (name required)
- [`columnheader`](https://www.w3.org/TR/wai-aria-1.3/#columnheader) (name required)
- [`comment`](https://www.w3.org/TR/wai-aria-1.3/#comment)
- [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell)
- [`heading`](https://www.w3.org/TR/wai-aria-1.3/#heading) (name required)
- [`link`](https://www.w3.org/TR/wai-aria-1.3/#link) (name required)
- [`menuitem`](https://www.w3.org/TR/wai-aria-1.3/#menuitem) (name required)
- [`menuitemcheckbox`](https://www.w3.org/TR/wai-aria-1.3/#menuitemcheckbox) (name required)
- [`menuitemradio`](https://www.w3.org/TR/wai-aria-1.3/#menuitemradio) (name required)
- [`option`](https://www.w3.org/TR/wai-aria-1.3/#option) (name required)
- [`radio`](https://www.w3.org/TR/wai-aria-1.3/#radio) (name required)
- [`row`](https://www.w3.org/TR/wai-aria-1.3/#row)
- [`rowheader`](https://www.w3.org/TR/wai-aria-1.3/#rowheader) (name required)
- [`switch`](https://www.w3.org/TR/wai-aria-1.3/#switch) (name required)
- [`tab`](https://www.w3.org/TR/wai-aria-1.3/#tab) (name required)
- [`treeitem`](https://www.w3.org/TR/wai-aria-1.3/#treeitem) (name required)

##### 5.2.8.3 Roles which cannot be named (Name prohibited)

- [`caption`](https://www.w3.org/TR/wai-aria-1.3/#caption)
- [`code`](https://www.w3.org/TR/wai-aria-1.3/#code)
- [`definition`](https://www.w3.org/TR/wai-aria-1.3/#definition)
- [`deletion`](https://www.w3.org/TR/wai-aria-1.3/#deletion)
- [`emphasis`](https://www.w3.org/TR/wai-aria-1.3/#emphasis)
- [`generic`](https://www.w3.org/TR/wai-aria-1.3/#generic)
- [`insertion`](https://www.w3.org/TR/wai-aria-1.3/#insertion)
- [`mark`](https://www.w3.org/TR/wai-aria-1.3/#mark)
- [`none`](https://www.w3.org/TR/wai-aria-1.3/#none)
- [`paragraph`](https://www.w3.org/TR/wai-aria-1.3/#paragraph)
- [`strong`](https://www.w3.org/TR/wai-aria-1.3/#strong)
- [`subscript`](https://www.w3.org/TR/wai-aria-1.3/#subscript)
- [`suggestion`](https://www.w3.org/TR/wai-aria-1.3/#suggestion)
- [`superscript`](https://www.w3.org/TR/wai-aria-1.3/#superscript)
- [`term`](https://www.w3.org/TR/wai-aria-1.3/#term)
- [`time`](https://www.w3.org/TR/wai-aria-1.3/#time)
- [`tooltip`](https://www.w3.org/TR/wai-aria-1.3/#tooltip)

#### 5.2.9 Children Presentational

Indicates whether DOM descendants are presentational. [user agents](https://infra.spec.whatwg.org/#user-agent) *SHOULD NOT* expose descendants of this [element](https://dom.spec.whatwg.org/#concept-element) through the platform [accessibility API](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-api). If [user agents](https://infra.spec.whatwg.org/#user-agent) do not hide the descendant nodes, some information might be read twice.

Authors *MUST NOT* specify [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) on an element which has Presentational Children.

#### 5.2.10 Implicit Value for Role

Many states and properties have default values. Occasionally, the default value when used on a given role should be different from the usual default. Roles that require a state or property to have a non-standard default value indicate this in the "Implicit Value for Role". This is expressed in the form "Default for `state or property name` is `new default value`". Roles that define this have the new default value for the state or property if the author does not provide an explicit value.

### 5.3 Categorization of Roles

To support the current user scenario, this specification categorizes [roles](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) that define user interface [widgets](https://www.w3.org/TR/wai-aria-1.3/#dfn-widget) (sliders, tree controls, etc.) and those that define page structure (sections, navigation, etc.). Note that some assistive technologies provide special modes of interaction for regions marked with role `application` or `document`.

A visual description of the relationships among roles is available in the [ARIA 1.2 Class Diagram](https://www.w3.org/WAI/ARIA/1.2/class-diagram/).

Roles are categorized as follows:

1. [Abstract Roles](https://www.w3.org/TR/wai-aria-1.3/#abstract_roles)
2. [Widget Roles](https://www.w3.org/TR/wai-aria-1.3/#widget_roles)
3. [Document Structure Roles](https://www.w3.org/TR/wai-aria-1.3/#document_structure_roles)
4. [Landmark Roles](https://www.w3.org/TR/wai-aria-1.3/#landmark_roles)
5. [Live Region Roles](https://www.w3.org/TR/wai-aria-1.3/#live_region_roles)
6. [Window Roles](https://www.w3.org/TR/wai-aria-1.3/#window_roles)

#### 5.3.1 Abstract Roles

The following [roles](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) are used to support the WAI-ARIA Roles Model for the purpose of defining general role concepts.

Abstract roles are used for the ontology. Authors *MUST NOT* use abstract roles in content.

- [`command`](https://www.w3.org/TR/wai-aria-1.3/#command)
- [`composite`](https://www.w3.org/TR/wai-aria-1.3/#composite)
- [`input`](https://www.w3.org/TR/wai-aria-1.3/#input)
- [`landmark`](https://www.w3.org/TR/wai-aria-1.3/#landmark)
- [`range`](https://www.w3.org/TR/wai-aria-1.3/#range)
- [`roletype`](https://www.w3.org/TR/wai-aria-1.3/#roletype)
- [`section`](https://www.w3.org/TR/wai-aria-1.3/#section)
- [`sectionhead`](https://www.w3.org/TR/wai-aria-1.3/#sectionhead)
- [`select`](https://www.w3.org/TR/wai-aria-1.3/#select)
- [`structure`](https://www.w3.org/TR/wai-aria-1.3/#structure)
- [`widget`](https://www.w3.org/TR/wai-aria-1.3/#widget)
- [`window`](https://www.w3.org/TR/wai-aria-1.3/#window)

#### 5.3.2 Widget Roles

The following roles act as standalone user interface widgets or as part of larger, composite widgets.

- [`button`](https://www.w3.org/TR/wai-aria-1.3/#button)
- [`checkbox`](https://www.w3.org/TR/wai-aria-1.3/#checkbox)
- [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell)
- [`link`](https://www.w3.org/TR/wai-aria-1.3/#link)
- [`menuitem`](https://www.w3.org/TR/wai-aria-1.3/#menuitem)
- [`menuitemcheckbox`](https://www.w3.org/TR/wai-aria-1.3/#menuitemcheckbox)
- [`menuitemradio`](https://www.w3.org/TR/wai-aria-1.3/#menuitemradio)
- [`option`](https://www.w3.org/TR/wai-aria-1.3/#option)
- [`progressbar`](https://www.w3.org/TR/wai-aria-1.3/#progressbar)
- [`radio`](https://www.w3.org/TR/wai-aria-1.3/#radio)
- [`scrollbar`](https://www.w3.org/TR/wai-aria-1.3/#scrollbar)
- [`searchbox`](https://www.w3.org/TR/wai-aria-1.3/#searchbox)
- [`separator`](https://www.w3.org/TR/wai-aria-1.3/#separator) (when focusable)
- [`slider`](https://www.w3.org/TR/wai-aria-1.3/#slider)
- [`spinbutton`](https://www.w3.org/TR/wai-aria-1.3/#spinbutton)
- [`switch`](https://www.w3.org/TR/wai-aria-1.3/#switch)
- [`tab`](https://www.w3.org/TR/wai-aria-1.3/#tab)
- [`tabpanel`](https://www.w3.org/TR/wai-aria-1.3/#tabpanel)
- [`textbox`](https://www.w3.org/TR/wai-aria-1.3/#textbox)
- [`treeitem`](https://www.w3.org/TR/wai-aria-1.3/#treeitem)

The following roles act as composite user interface widgets. These roles typically act as containers that manage other, contained widgets.

- [`combobox`](https://www.w3.org/TR/wai-aria-1.3/#combobox)
- [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid)
- [`listbox`](https://www.w3.org/TR/wai-aria-1.3/#listbox)
- [`menu`](https://www.w3.org/TR/wai-aria-1.3/#menu)
- [`menubar`](https://www.w3.org/TR/wai-aria-1.3/#menubar)
- [`radiogroup`](https://www.w3.org/TR/wai-aria-1.3/#radiogroup)
- [`tablist`](https://www.w3.org/TR/wai-aria-1.3/#tablist)
- [`tree`](https://www.w3.org/TR/wai-aria-1.3/#tree)
- [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid)

#### 5.3.3 Document Structure Roles

The following [roles](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) describe structures that organize content in a page. Document structures are not usually interactive.

- [`application`](https://www.w3.org/TR/wai-aria-1.3/#application)
- [`article`](https://www.w3.org/TR/wai-aria-1.3/#article)
- [`blockquote`](https://www.w3.org/TR/wai-aria-1.3/#blockquote)
- [`caption`](https://www.w3.org/TR/wai-aria-1.3/#caption)
- [`cell`](https://www.w3.org/TR/wai-aria-1.3/#cell)
- [`code`](https://www.w3.org/TR/wai-aria-1.3/#code)
- [`columnheader`](https://www.w3.org/TR/wai-aria-1.3/#columnheader)
- [`comment`](https://www.w3.org/TR/wai-aria-1.3/#comment)
- [`definition`](https://www.w3.org/TR/wai-aria-1.3/#definition)
- [`deletion`](https://www.w3.org/TR/wai-aria-1.3/#deletion)
- [`directory`](https://www.w3.org/TR/wai-aria-1.3/#directory)
- [`document`](https://www.w3.org/TR/wai-aria-1.3/#document)
- [`emphasis`](https://www.w3.org/TR/wai-aria-1.3/#emphasis)
- [`feed`](https://www.w3.org/TR/wai-aria-1.3/#feed)
- [`figure`](https://www.w3.org/TR/wai-aria-1.3/#figure)
- [`generic`](https://www.w3.org/TR/wai-aria-1.3/#generic)
- [`group`](https://www.w3.org/TR/wai-aria-1.3/#group)
- [`heading`](https://www.w3.org/TR/wai-aria-1.3/#heading)
- [`img`](https://www.w3.org/TR/wai-aria-1.3/#img)
- [`insertion`](https://www.w3.org/TR/wai-aria-1.3/#insertion)
- [`list`](https://www.w3.org/TR/wai-aria-1.3/#list)
- [`listitem`](https://www.w3.org/TR/wai-aria-1.3/#listitem)
- [`mark`](https://www.w3.org/TR/wai-aria-1.3/#mark)
- [`math`](https://www.w3.org/TR/wai-aria-1.3/#math)
- [`meter`](https://www.w3.org/TR/wai-aria-1.3/#meter)
- [`none`](https://www.w3.org/TR/wai-aria-1.3/#none)
- [`note`](https://www.w3.org/TR/wai-aria-1.3/#note)
- [`paragraph`](https://www.w3.org/TR/wai-aria-1.3/#paragraph)
- [`presentation`](https://www.w3.org/TR/wai-aria-1.3/#presentation)
- [`row`](https://www.w3.org/TR/wai-aria-1.3/#row)
- [`rowgroup`](https://www.w3.org/TR/wai-aria-1.3/#rowgroup)
- [`rowheader`](https://www.w3.org/TR/wai-aria-1.3/#rowheader)
- [`separator`](https://www.w3.org/TR/wai-aria-1.3/#separator) (when not focusable)
- [`strong`](https://www.w3.org/TR/wai-aria-1.3/#strong)
- [`subscript`](https://www.w3.org/TR/wai-aria-1.3/#subscript)
- [`suggestion`](https://www.w3.org/TR/wai-aria-1.3/#suggestion)
- [`superscript`](https://www.w3.org/TR/wai-aria-1.3/#superscript)
- [`table`](https://www.w3.org/TR/wai-aria-1.3/#table)
- [`term`](https://www.w3.org/TR/wai-aria-1.3/#term)
- [`time`](https://www.w3.org/TR/wai-aria-1.3/#time)
- [`toolbar`](https://www.w3.org/TR/wai-aria-1.3/#toolbar)
- [`tooltip`](https://www.w3.org/TR/wai-aria-1.3/#tooltip)

#### 5.3.4 Landmark Roles

The following [roles](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) are regions of the page intended as navigational [landmarks](https://www.w3.org/TR/wai-aria-1.3/#dfn-landmark). All of these roles inherit from the `landmark` base type and all are imported from the [Role Attribute](https://www.w3.org/TR/role-attribute/#s_role_module_attributes) [[ROLE-ATTRIBUTE](https://www.w3.org/TR/wai-aria-1.3/#bib-role-attribute)]. The roles are included here in order to make them clearly part of the WAI-ARIA Roles Model.

- [`banner`](https://www.w3.org/TR/wai-aria-1.3/#banner)
- [`complementary`](https://www.w3.org/TR/wai-aria-1.3/#complementary)
- [`contentinfo`](https://www.w3.org/TR/wai-aria-1.3/#contentinfo)
- [`form`](https://www.w3.org/TR/wai-aria-1.3/#form)
- [`main`](https://www.w3.org/TR/wai-aria-1.3/#main)
- [`navigation`](https://www.w3.org/TR/wai-aria-1.3/#navigation)
- [`region`](https://www.w3.org/TR/wai-aria-1.3/#region)
- [`search`](https://www.w3.org/TR/wai-aria-1.3/#search)

#### 5.3.5 Live Region Roles

The following [roles](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) are [live regions](https://www.w3.org/TR/wai-aria-1.3/#dfn-live-region) and can be modified by [live region attributes](https://www.w3.org/TR/wai-aria-1.3/#attrs_liveregions).

Typically, assistive technology will only convey *changes* to a live region, not the initial contents of a live region. To ensure content in a live region is announced, authors *SHOULD* create a rendered but empty live region as early as possible (such as on page load), and then modify the content of the live region when the author expects changes to be spoken or brailled. The exception to this live region convention is `alert`, due to system accessibility notifications events required for the role. While an [`alert`](https://www.w3.org/TR/wai-aria-1.3/#alert) is a live region, its content is announced by assistive technology when the alert is rendered on the page and when the content changes.

- [`alert`](https://www.w3.org/TR/wai-aria-1.3/#alert)
- [`log`](https://www.w3.org/TR/wai-aria-1.3/#log)
- [`status`](https://www.w3.org/TR/wai-aria-1.3/#status)

#### 5.3.6 Window Roles

The following [roles](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) act as windows within the browser or application.

- [`alertdialog`](https://www.w3.org/TR/wai-aria-1.3/#alertdialog)
- [`dialog`](https://www.w3.org/TR/wai-aria-1.3/#dialog)

### 5.4 Definition of Roles

Below is an alphabetical list of WAI-ARIA [roles](https://www.w3.org/TR/wai-aria-1.3/#dfn-role).

Abstract roles are used for the ontology. Authors *MUST NOT* use abstract roles in content.

- **[`alert`](https://www.w3.org/TR/wai-aria-1.3/#alert)**
  A type of [live region](https://www.w3.org/TR/wai-aria-1.3/#dfn-live-region) with important, and usually time-sensitive, information. See related [`alertdialog`](https://www.w3.org/TR/wai-aria-1.3/#alertdialog) and [`status`](https://www.w3.org/TR/wai-aria-1.3/#status).
- **[`alertdialog`](https://www.w3.org/TR/wai-aria-1.3/#alertdialog)**
  A type of dialog that contains an alert message, where initial focus goes to an [element](https://dom.spec.whatwg.org/#concept-element) within the dialog. See related [`alert`](https://www.w3.org/TR/wai-aria-1.3/#alert) and [`dialog`](https://www.w3.org/TR/wai-aria-1.3/#dialog).
- **[`application`](https://www.w3.org/TR/wai-aria-1.3/#application)**
  A [`structure`](https://www.w3.org/TR/wai-aria-1.3/#structure) containing one or more [focusable](https://www.w3.org/TR/wai-aria-1.3/#dfn-focusable) elements requiring user input, such as keyboard or gesture events, that do not follow a standard interaction pattern supported by a [`widget`](https://www.w3.org/TR/wai-aria-1.3/#widget) role.
- **[`article`](https://www.w3.org/TR/wai-aria-1.3/#article)**
  A section of a page that consists of a composition that forms an independent part of a document, page, or site.
- **[`banner`](https://www.w3.org/TR/wai-aria-1.3/#banner)**
  A [`landmark`](https://www.w3.org/TR/wai-aria-1.3/#landmark) that contains mostly site-oriented content, rather than page-specific content.
- **[`blockquote`](https://www.w3.org/TR/wai-aria-1.3/#blockquote)**
  A section of content that is quoted from another source.
- **[`button`](https://www.w3.org/TR/wai-aria-1.3/#button)**
  An input that allows for user-triggered actions when clicked or pressed. See related [`link`](https://www.w3.org/TR/wai-aria-1.3/#link).
- **[`caption`](https://www.w3.org/TR/wai-aria-1.3/#caption)**
  Visible content that names, or describes a [`figure`](https://www.w3.org/TR/wai-aria-1.3/#figure), [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid), [`group`](https://www.w3.org/TR/wai-aria-1.3/#group), [`radiogroup`](https://www.w3.org/TR/wai-aria-1.3/#radiogroup), [`table`](https://www.w3.org/TR/wai-aria-1.3/#table) or [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid).
- **[`cell`](https://www.w3.org/TR/wai-aria-1.3/#cell)**
  A cell in a tabular container. See related [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell).
- **[`checkbox`](https://www.w3.org/TR/wai-aria-1.3/#checkbox)**
  A checkable input that has three possible values: `true`, `false`, or `mixed`.
- **[`code`](https://www.w3.org/TR/wai-aria-1.3/#code)**
  A section whose content represents a fragment of computer code.
- **[`columnheader`](https://www.w3.org/TR/wai-aria-1.3/#columnheader)**
  A cell containing header information for a column.
- **[`combobox`](https://www.w3.org/TR/wai-aria-1.3/#combobox)**
  An [`input`](https://www.w3.org/TR/wai-aria-1.3/#input) that controls another element, such as a [`listbox`](https://www.w3.org/TR/wai-aria-1.3/#listbox) or [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid), that can dynamically pop up to help the user set the value of the [`input`](https://www.w3.org/TR/wai-aria-1.3/#input).
- **[`command` (abstract role)](https://www.w3.org/TR/wai-aria-1.3/#command)**
  A form of widget that performs an action but does not receive input data.
- **[`comment`](https://www.w3.org/TR/wai-aria-1.3/#comment)**
  A comment contains content expressing reaction to other content.
- **[`complementary`](https://www.w3.org/TR/wai-aria-1.3/#complementary)**
  A [`landmark`](https://www.w3.org/TR/wai-aria-1.3/#landmark) that is designed to be complementary to the main content that it is a sibling to, or a direct descendant of. The contents of a complementary landmark would be expected to remain meaningful if it were to be separated from the main content it is relevant to.
- **[`composite` (abstract role)](https://www.w3.org/TR/wai-aria-1.3/#composite)**
  A [widget](https://www.w3.org/TR/wai-aria-1.3/#dfn-widget) that can contain navigable [accessibility descendants](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-descendant).
- **[`contentinfo`](https://www.w3.org/TR/wai-aria-1.3/#contentinfo)**
  A [`landmark`](https://www.w3.org/TR/wai-aria-1.3/#landmark) that contains information about the parent document.
- **[`definition`](https://www.w3.org/TR/wai-aria-1.3/#definition)**
  A definition of a term or concept. See related [`term`](https://www.w3.org/TR/wai-aria-1.3/#term).
- **[`deletion`](https://www.w3.org/TR/wai-aria-1.3/#deletion)**
  A deletion represents content that is marked as removed, content that is being suggested for removal, or content that is no longer relevant in the context of its accompanying content. See related [`insertion`](https://www.w3.org/TR/wai-aria-1.3/#insertion).
- **[`dialog`](https://www.w3.org/TR/wai-aria-1.3/#dialog)**
  A dialog is a descendant window of the primary window of a web application. For HTML pages, the primary application window is the entire web document.
- **[`directory`](https://www.w3.org/TR/wai-aria-1.3/#directory)**
  [Deprecated in ARIA 1.2] A list of references to members of a group, such as a static table of contents.
- **[`document`](https://www.w3.org/TR/wai-aria-1.3/#document)**
  An [element](https://dom.spec.whatwg.org/#concept-element) containing content that [assistive technology](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) users might want to browse in a reading mode.
- **[`emphasis`](https://www.w3.org/TR/wai-aria-1.3/#emphasis)**
  One or more emphasized characters. See related [`strong`](https://www.w3.org/TR/wai-aria-1.3/#strong).
- **[`feed`](https://www.w3.org/TR/wai-aria-1.3/#feed)**
  A scrollable [`list`](https://www.w3.org/TR/wai-aria-1.3/#list) of [`articles`](https://www.w3.org/TR/wai-aria-1.3/#article) where scrolling might cause [`articles`](https://www.w3.org/TR/wai-aria-1.3/#article) to be added to or removed from either end of the list.
- **[`figure`](https://www.w3.org/TR/wai-aria-1.3/#figure)**
  A perceivable [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) of content that typically contains a [graphical document](https://www.w3.org/TR/wai-aria-1.3/#dfn-graphical-document), images, media player, code snippets, or example text. The parts of a `figure` *MAY* be user-navigable.
- **[`form`](https://www.w3.org/TR/wai-aria-1.3/#form)**
  A [`landmark`](https://www.w3.org/TR/wai-aria-1.3/#landmark) region that contains a collection of items and objects that, as a whole, combine to create a form. See related [`search`](https://www.w3.org/TR/wai-aria-1.3/#search).
- **[`generic`](https://www.w3.org/TR/wai-aria-1.3/#generic)**
  A nameless container [element](https://dom.spec.whatwg.org/#concept-element) that has no semantic meaning on its own.
- **[`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid)**
  A composite [`widget`](https://www.w3.org/TR/wai-aria-1.3/#widget) containing a collection of one or more rows with one or more cells where some or all cells in the grid are [focusable](https://www.w3.org/TR/wai-aria-1.3/#dfn-focusable) by using methods of two-dimensional navigation, such as directional arrow keys.
- **[`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell)**
  A [`cell`](https://www.w3.org/TR/wai-aria-1.3/#cell) in a [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid) or [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid).
- **[`group`](https://www.w3.org/TR/wai-aria-1.3/#group)**
  A set of user interface [objects](https://www.w3.org/TR/wai-aria-1.3/#dfn-object) and information that is not intended to be included in a page summary or table of contents by [assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology).
- **[`heading`](https://www.w3.org/TR/wai-aria-1.3/#heading)**
  A heading for a section of the page.
- **[`image`](https://www.w3.org/TR/wai-aria-1.3/#image)**
  A container for a collection of [elements](https://dom.spec.whatwg.org/#concept-element) that form an image. See synonym [`img`](https://www.w3.org/TR/wai-aria-1.3/#img).
- **[`img`](https://www.w3.org/TR/wai-aria-1.3/#img)**
  A container for a collection of [elements](https://dom.spec.whatwg.org/#concept-element) that form an image. See synonym [`image`](https://www.w3.org/TR/wai-aria-1.3/#image).
- **[`input` (abstract role)](https://www.w3.org/TR/wai-aria-1.3/#input)**
  A generic type of [widget](https://www.w3.org/TR/wai-aria-1.3/#dfn-widget) that allows user input.
- **[`insertion`](https://www.w3.org/TR/wai-aria-1.3/#insertion)**
  An insertion contains content that is marked as added or content that is being suggested for addition. See related [`deletion`](https://www.w3.org/TR/wai-aria-1.3/#deletion).
- **[`landmark` (abstract role)](https://www.w3.org/TR/wai-aria-1.3/#landmark)**
  A perceivable [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) containing content that is relevant to a specific, author-specified purpose and sufficiently important that users will likely want to be able to navigate to the section easily and to have it listed in a summary of the page. Such a page summary could be generated dynamically by a user agent or assistive technology.
- **[`link`](https://www.w3.org/TR/wai-aria-1.3/#link)**
  An interactive reference to an internal or external resource that, when activated, causes the user agent to navigate to that resource. See related [`button`](https://www.w3.org/TR/wai-aria-1.3/#button).
- **[`list`](https://www.w3.org/TR/wai-aria-1.3/#list)**
  A [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) containing [`listitem`](https://www.w3.org/TR/wai-aria-1.3/#listitem) elements. See related [`listbox`](https://www.w3.org/TR/wai-aria-1.3/#listbox).
- **[`listbox`](https://www.w3.org/TR/wai-aria-1.3/#listbox)**
  A [widget](https://www.w3.org/TR/wai-aria-1.3/#dfn-widget) that allows the user to select one or more items from a list of choices. See related [`combobox`](https://www.w3.org/TR/wai-aria-1.3/#combobox) and [`list`](https://www.w3.org/TR/wai-aria-1.3/#list).
- **[`listitem`](https://www.w3.org/TR/wai-aria-1.3/#listitem)**
  A single item in a list or directory.
- **[`log`](https://www.w3.org/TR/wai-aria-1.3/#log)**
  A type of [live region](https://www.w3.org/TR/wai-aria-1.3/#dfn-live-region) where new information is added in meaningful order and old information can disappear.
- **[`main`](https://www.w3.org/TR/wai-aria-1.3/#main)**
  A [`landmark`](https://www.w3.org/TR/wai-aria-1.3/#landmark) containing the main content of a document.
- **[`mark`](https://www.w3.org/TR/wai-aria-1.3/#mark)**
  Content which is marked or highlighted for reference or notation purposes, due to the content's relevance in the enclosing context.
- **[`marquee`](https://www.w3.org/TR/wai-aria-1.3/#marquee)**
  A section of content where non-essential information changes frequently.
- **[`math`](https://www.w3.org/TR/wai-aria-1.3/#math)**
  Content that represents a mathematical expression.
- **[`menu`](https://www.w3.org/TR/wai-aria-1.3/#menu)**
  A type of [widget](https://www.w3.org/TR/wai-aria-1.3/#dfn-widget) that offers a list of choices to the user.
- **[`menubar`](https://www.w3.org/TR/wai-aria-1.3/#menubar)**
  A presentation of [`menu`](https://www.w3.org/TR/wai-aria-1.3/#menu) that usually remains visible and is usually presented horizontally.
- **[`menuitem`](https://www.w3.org/TR/wai-aria-1.3/#menuitem)**
  An option in a set of choices contained by a [`menu`](https://www.w3.org/TR/wai-aria-1.3/#menu) or [`menubar`](https://www.w3.org/TR/wai-aria-1.3/#menubar).
- **[`menuitemcheckbox`](https://www.w3.org/TR/wai-aria-1.3/#menuitemcheckbox)**
  A [`menuitem`](https://www.w3.org/TR/wai-aria-1.3/#menuitem) with a checkable state whose possible values are `true`, `false`, or `mixed`.
- **[`menuitemradio`](https://www.w3.org/TR/wai-aria-1.3/#menuitemradio)**
  A checkable [`menuitem`](https://www.w3.org/TR/wai-aria-1.3/#menuitem) in a set of elements with the same role, only one of which can be checked at a time.
- **[`meter`](https://www.w3.org/TR/wai-aria-1.3/#meter)**
  An [element](https://dom.spec.whatwg.org/#concept-element) that represents a scalar measurement within a known range, or a fractional value. See related [`progressbar`](https://www.w3.org/TR/wai-aria-1.3/#progressbar).
- **[`navigation`](https://www.w3.org/TR/wai-aria-1.3/#navigation)**
  A [`landmark`](https://www.w3.org/TR/wai-aria-1.3/#landmark) containing a collection of navigational [elements](https://dom.spec.whatwg.org/#concept-element) (usually links) for navigating the document or related documents.
- **[`none`](https://www.w3.org/TR/wai-aria-1.3/#none)**
  An [element](https://dom.spec.whatwg.org/#concept-element) whose implicit native role semantics will not be mapped to the [accessibility API](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-api). See synonym [`presentation`](https://www.w3.org/TR/wai-aria-1.3/#presentation).
- **[`note`](https://www.w3.org/TR/wai-aria-1.3/#note)**
  A [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) whose content represents additional information or parenthetical context to the primary content it supplements.
- **[`option`](https://www.w3.org/TR/wai-aria-1.3/#option)**
  An item in a [`listbox`](https://www.w3.org/TR/wai-aria-1.3/#listbox).
- **[`paragraph`](https://www.w3.org/TR/wai-aria-1.3/#paragraph)**
  A paragraph of content.
- **[`presentation`](https://www.w3.org/TR/wai-aria-1.3/#presentation)**
  An [element](https://dom.spec.whatwg.org/#concept-element) whose implicit native role semantics will not be mapped to the [accessibility API](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-api). See synonym [`none`](https://www.w3.org/TR/wai-aria-1.3/#none).
- **[`progressbar`](https://www.w3.org/TR/wai-aria-1.3/#progressbar)**
  An [element](https://dom.spec.whatwg.org/#concept-element) that displays the progress status for tasks that take a long time.
- **[`radio`](https://www.w3.org/TR/wai-aria-1.3/#radio)**
  A checkable input in a group of elements with the same role, only one of which can be checked at a time.
- **[`radiogroup`](https://www.w3.org/TR/wai-aria-1.3/#radiogroup)**
  A group of [`radio`](https://www.w3.org/TR/wai-aria-1.3/#radio) buttons.
- **[`range` (abstract role)](https://www.w3.org/TR/wai-aria-1.3/#range)**
  An element representing a range of values.
- **[`region`](https://www.w3.org/TR/wai-aria-1.3/#region)**
  A [`landmark`](https://www.w3.org/TR/wai-aria-1.3/#landmark) containing content that is relevant to a specific, author-specified purpose and sufficiently important that users will likely want to be able to navigate to the section easily and to have it listed in a summary of the page. Such a page summary could be generated dynamically by a user agent or assistive technology.
- **[`roletype` (abstract role)](https://www.w3.org/TR/wai-aria-1.3/#roletype)**
  The base [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) from which all other roles inherit.
- **[`row`](https://www.w3.org/TR/wai-aria-1.3/#row)**
  A row of cells in a tabular container.
- **[`rowgroup`](https://www.w3.org/TR/wai-aria-1.3/#rowgroup)**
  A structure containing one or more row elements in a tabular container.
- **[`rowheader`](https://www.w3.org/TR/wai-aria-1.3/#rowheader)**
  A cell containing header information for a row.
- **[`scrollbar`](https://www.w3.org/TR/wai-aria-1.3/#scrollbar)**
  A graphical object that controls the scrolling of content within a viewing area, regardless of whether the content is fully displayed within the viewing area.
- **[`search`](https://www.w3.org/TR/wai-aria-1.3/#search)**
  A [`landmark`](https://www.w3.org/TR/wai-aria-1.3/#landmark) region that contains a collection of items and objects that, as a whole, combine to create a search facility. See related [`form`](https://www.w3.org/TR/wai-aria-1.3/#form) and [`searchbox`](https://www.w3.org/TR/wai-aria-1.3/#searchbox).
- **[`searchbox`](https://www.w3.org/TR/wai-aria-1.3/#searchbox)**
  A type of textbox intended for specifying search criteria. See related [`textbox`](https://www.w3.org/TR/wai-aria-1.3/#textbox) and [`search`](https://www.w3.org/TR/wai-aria-1.3/#search).
- **[`section` (abstract role)](https://www.w3.org/TR/wai-aria-1.3/#section)**
  A renderable structural containment unit on a page.
- **[`sectionfooter`](https://www.w3.org/TR/wai-aria-1.3/#sectionfooter)**
  A set of user interface objects and information representing information about its closest ancestral content group. For instance, a `sectionfooter` can include information about who wrote the specific section of content, such as an [`article`](https://www.w3.org/TR/wai-aria-1.3/#article). It can contain links to related documents, copyright information or other indices and colophon specific to the current section of the page.
- **[`sectionhead` (abstract role)](https://www.w3.org/TR/wai-aria-1.3/#sectionhead)**
  A structure that labels or summarizes the topic of its related section.
- **[`sectionheader`](https://www.w3.org/TR/wai-aria-1.3/#sectionheader)**
  A set of user interface objects and information that represents a collection of introductory items for the element's closest ancestral content group. For instance, a `sectionheader` can include the heading, introductory statement and related meta data for a section of content, for instance a [`region`](https://www.w3.org/TR/wai-aria-1.3/#region) or [`article`](https://www.w3.org/TR/wai-aria-1.3/#article), within a web page.
- **[`select` (abstract role)](https://www.w3.org/TR/wai-aria-1.3/#select)**
  A form widget that allows the user to make selections from a set of choices.
- **[`separator`](https://www.w3.org/TR/wai-aria-1.3/#separator)**
  A divider that separates and distinguishes sections of content or groups of menuitems.
- **[`slider`](https://www.w3.org/TR/wai-aria-1.3/#slider)**
  An input where the user selects a value from within a given range.
- **[`spinbutton`](https://www.w3.org/TR/wai-aria-1.3/#spinbutton)**
  A form of [`range`](https://www.w3.org/TR/wai-aria-1.3/#range) that expects the user to select from among discrete choices.
- **[`status`](https://www.w3.org/TR/wai-aria-1.3/#status)**
  A type of [live region](https://www.w3.org/TR/wai-aria-1.3/#dfn-live-region) whose content is advisory information for the user but is not important enough to justify an [`alert`](https://www.w3.org/TR/wai-aria-1.3/#alert), often but not necessarily presented as a status bar.
- **[`strong`](https://www.w3.org/TR/wai-aria-1.3/#strong)**
  Content that is important, serious, or urgent. See related [`emphasis`](https://www.w3.org/TR/wai-aria-1.3/#emphasis).
- **[`structure` (abstract role)](https://www.w3.org/TR/wai-aria-1.3/#structure)**
  A document structural [element](https://dom.spec.whatwg.org/#concept-element).
- **[`subscript`](https://www.w3.org/TR/wai-aria-1.3/#subscript)**
  One or more subscripted characters. See related [`superscript`](https://www.w3.org/TR/wai-aria-1.3/#superscript).
- **[`suggestion`](https://www.w3.org/TR/wai-aria-1.3/#suggestion)**
  A single proposed change to content.
- **[`superscript`](https://www.w3.org/TR/wai-aria-1.3/#superscript)**
  One or more superscripted characters. See related [`subscript`](https://www.w3.org/TR/wai-aria-1.3/#subscript).
- **[`switch`](https://www.w3.org/TR/wai-aria-1.3/#switch)**
  A type of checkbox that represents on/off values, as opposed to checked/unchecked values. See related [`checkbox`](https://www.w3.org/TR/wai-aria-1.3/#checkbox).
- **[`tab`](https://www.w3.org/TR/wai-aria-1.3/#tab)**
  A grouping label providing a mechanism for selecting the tab content that is to be rendered to the user.
- **[`table`](https://www.w3.org/TR/wai-aria-1.3/#table)**
  A [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) containing data arranged in rows and columns. See related [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid).
- **[`tablist`](https://www.w3.org/TR/wai-aria-1.3/#tablist)**
  A list of [`tab`](https://www.w3.org/TR/wai-aria-1.3/#tab) [elements](https://dom.spec.whatwg.org/#concept-element), which are references to [`tabpanel`](https://www.w3.org/TR/wai-aria-1.3/#tabpanel) elements.
- **[`tabpanel`](https://www.w3.org/TR/wai-aria-1.3/#tabpanel)**
  A container for the resources associated with a [`tab`](https://www.w3.org/TR/wai-aria-1.3/#tab), where each [`tab`](https://www.w3.org/TR/wai-aria-1.3/#tab) is contained in a [`tablist`](https://www.w3.org/TR/wai-aria-1.3/#tablist).
- **[`term`](https://www.w3.org/TR/wai-aria-1.3/#term)**
  A word or phrase with an optional corresponding definition. See related [`definition`](https://www.w3.org/TR/wai-aria-1.3/#definition).
- **[`textbox`](https://www.w3.org/TR/wai-aria-1.3/#textbox)**
  A type of input that allows free-form text as its value.
- **[`time`](https://www.w3.org/TR/wai-aria-1.3/#time)**
  An element that represents a specific point in time.
- **[`timer`](https://www.w3.org/TR/wai-aria-1.3/#timer)**
  A section of content containing a numerical counter which indicates an amount of elapsed time from a start point, or the time remaining until an end point.
- **[`toolbar`](https://www.w3.org/TR/wai-aria-1.3/#toolbar)**
  A collection of commonly used function buttons or controls represented in compact visual form.
- **[`tooltip`](https://www.w3.org/TR/wai-aria-1.3/#tooltip)**
  A contextual popup that displays a description for an element.
- **[`tree`](https://www.w3.org/TR/wai-aria-1.3/#tree)**
  A [`widget`](https://www.w3.org/TR/wai-aria-1.3/#widget) that allows the user to select one or more items from a hierarchically organized collection.
- **[`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid)**
  A [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid) whose rows can be expanded and collapsed in the same manner as for a [`tree`](https://www.w3.org/TR/wai-aria-1.3/#tree).
- **[`treeitem`](https://www.w3.org/TR/wai-aria-1.3/#treeitem)**
  An item in a [`tree`](https://www.w3.org/TR/wai-aria-1.3/#tree).
- **[`widget` (abstract role)](https://www.w3.org/TR/wai-aria-1.3/#widget)**
  An interactive component of a graphical user interface (GUI).
- **[`window` (abstract role)](https://www.w3.org/TR/wai-aria-1.3/#window)**
  A browser or application window.

#### `alert` role

A type of [live region](https://www.w3.org/TR/wai-aria-1.3/#dfn-live-region) with important, and usually time-sensitive, information. See related [`alertdialog`](https://www.w3.org/TR/wai-aria-1.3/#alertdialog) and [`status`](https://www.w3.org/TR/wai-aria-1.3/#status).

Alerts are used to convey messages that will be immediately important to users. In the case of audio warnings, visibly displayed alerts provide an accessible alternative to audible alerts for Deaf or hard-of-hearing users. Likewise, alerts can provide an accessible alternative to the visible alerts for blind, deaf-blind, or low-vision users, and others with certain developmental disabilities. The `alert` [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) is applied to the element containing the alert message.

Alert is a special type of assertive live region that is intended to cause immediate notification for assistive technology users. If the operating system allows, the [user agent](https://infra.spec.whatwg.org/#user-agent) *SHOULD* fire a system alert [event](https://www.w3.org/TR/wai-aria-1.3/#dfn-event) through the accessibility API when the alert is rendered.

Neither authors nor user agents are required to set or manage focus to an alert in order for it to be processed. Since alerts are not required to receive focus, authors *SHOULD NOT* require users to close an alert. If an author desires focus to move to a message when it is conveyed, the author *SHOULD* use [`alertdialog`](https://www.w3.org/TR/wai-aria-1.3/#alertdialog) instead of `alert`.

Elements with the role `alert` have an implicit [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) value of `assertive`, and an implicit [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) value of `true`.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) |
| Subclass Roles: | [`alertdialog`](https://www.w3.org/TR/wai-aria-1.3/#alertdialog) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |
| Implicit Value for Role: | Default for [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) is `assertive`. Default for [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) is `true`. |

#### `alertdialog` role

A type of dialog that contains an alert message, where initial focus goes to an [element](https://dom.spec.whatwg.org/#concept-element) within the dialog. See related [`alert`](https://www.w3.org/TR/wai-aria-1.3/#alert) and [`dialog`](https://www.w3.org/TR/wai-aria-1.3/#dialog).

Alert dialogs are used to convey messages to alert the user. The `alertdialog` [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) goes on the [node](https://dom.spec.whatwg.org/#concept-node) containing both the alert message and the rest of the dialog. Authors *SHOULD* make alert dialogs modal by ensuring that, while the `alertdialog` is shown, keyboard and mouse interactions only operate within the dialog. See [`aria-modal`](https://www.w3.org/TR/wai-aria-1.3/#aria-modal).

Alertdialog is a special type of dialog that is intended to cause an immediate, alert-level notification for assistive technology users. If the operating system allows, the [user agent](https://infra.spec.whatwg.org/#user-agent) *SHOULD* fire a system alert [event](https://www.w3.org/TR/wai-aria-1.3/#dfn-event) through the accessibility API when the alert dialog is rendered.

Unlike [`alert`](https://www.w3.org/TR/wai-aria-1.3/#alert), `alertdialog` can receive a response from the user. For example, to confirm that the user understands the alert being generated. When the alert dialog is displayed, authors *SHOULD* set focus to an active element within the alert dialog, such as a form control or confirmation button. The [user agent](https://infra.spec.whatwg.org/#user-agent) *SHOULD* fire a system alert [event](https://www.w3.org/TR/wai-aria-1.3/#dfn-event) through the accessibility API when the alert is created, provided one is specified by the intended [accessibility API](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-api).

Authors *SHOULD* provide an accessible name for an `alertdialog`, which can be done with the [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) or [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) attribute.

Authors *SHOULD* use [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) on an `alertdialog` to reference the alert message element in the dialog. If they do not, an [assistive technology](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) can resort to its internal recovery mechanism to determine the contents of the alert message.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`alert`](https://www.w3.org/TR/wai-aria-1.3/#alert) [`dialog`](https://www.w3.org/TR/wai-aria-1.3/#dialog) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-modal`](https://www.w3.org/TR/wai-aria-1.3/#aria-modal) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |

#### `application` role

A [`structure`](https://www.w3.org/TR/wai-aria-1.3/#structure) containing one or more [focusable](https://www.w3.org/TR/wai-aria-1.3/#dfn-focusable) elements requiring user input, such as keyboard or gesture events, that do not follow a standard interaction pattern supported by a [`widget`](https://www.w3.org/TR/wai-aria-1.3/#widget) role.

Some [user agents](https://infra.spec.whatwg.org/#user-agent) and [assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) have a browse mode where standard input events, such as up and down arrow key events, are intercepted and used to control a reading cursor. This browse mode behavior prevents elements that do not have a [`widget`](https://www.w3.org/TR/wai-aria-1.3/#widget) role from receiving and using such keyboard and gesture events to provide interactive functionality.

When there is a need to create an element with an interaction model that is not supported by any of the WAI-ARIA [`widget`](https://www.w3.org/TR/wai-aria-1.3/#widget) roles, authors *MAY* give that element role `application`. And, when a user navigates into an element with role `application`, [assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) that intercept standard input events *SHOULD* switch to a mode that passes most or all standard input events through to the web application.

For example, a presentation slide editor uses arrow keys to change the positions of textbox and image elements on the slide. There are not any WAI-ARIA [`widget`](https://www.w3.org/TR/wai-aria-1.3/#widget) roles that correspond to such an interaction model so an author could give the slide container role `application`, an [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) of "Slide Editor", and use [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) to provide instructions.

Because only the focusable elements contained in an `application` element are accessible to users of some assistive technologies, authors *MUST* use one of the following techniques to ensure all non-decorative static text or image content inside an application is accessible:

1. Associate the content with a focusable element using [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) or [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby).
2. Place the content in a focusable element that has role [`document`](https://www.w3.org/TR/wai-aria-1.3/#document) or [`article`](https://www.w3.org/TR/wai-aria-1.3/#article).
3. Manage focus of [accessibility descendants](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-descendant) as described in [Managing Focus](https://www.w3.org/TR/wai-aria-1.3/#managingfocus), updating the value of [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.3/#aria-activedescendant) to reference the [element](https://dom.spec.whatwg.org/#concept-element) containing the focused content.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`structure`](https://www.w3.org/TR/wai-aria-1.3/#structure) |
| Supported States and Properties: | [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.3/#aria-activedescendant) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.3/#aria-expanded) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |
| Accessible Name Required: | True |

#### `article` role

A section of a page that consists of a composition that forms an independent part of a document, page, or site.

An article is not a navigational [landmark](https://www.w3.org/TR/wai-aria-1.3/#dfn-landmark), but can be nested to form a discussion where assistive technologies could pay attention to article nesting to assist the user in following the discussion. An article could be a forum post, a magazine or newspaper article, a web log entry, a user-submitted comment, or any other independent item of content. It is *independent* in that its contents could stand alone, for example in syndication. However, the [element](https://dom.spec.whatwg.org/#concept-element) is still associated with its ancestors; for instance, contact information that applies to a parent body element still covers the article as well. When nesting articles, the child articles represent content that is related to the content of the parent article. For instance, a web log entry on a site that accepts user-submitted comments could represent the comments as articles nested within the article for the web log entry. Author, heading, date, or other information associated with an article does not apply to nested articles.

When the user navigates to an element assigned the role of `article`, [assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) that typically intercept standard keyboard events *SHOULD* switch to document browsing mode, as opposed to passing keyboard events through to the web application. Some assistive technologies provide a feature allowing the user to navigate the hierarchy of any nested `article` elements.

When an `article` is in the context of a [`feed`](https://www.w3.org/TR/wai-aria-1.3/#feed), the author *MAY* specify values for [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.3/#aria-posinset) and [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.3/#aria-setsize).

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`document`](https://www.w3.org/TR/wai-aria-1.3/#document) |
| Subclass Roles: | [`comment`](https://www.w3.org/TR/wai-aria-1.3/#comment) |
| Related Concepts: | `<article>` in HTML |
| Supported States and Properties: | [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.3/#aria-posinset) [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.3/#aria-setsize) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |

#### `banner` role

A [`landmark`](https://www.w3.org/TR/wai-aria-1.3/#landmark) that contains mostly site-oriented content, rather than page-specific content.

Site-oriented content typically includes things such as the logo or identity of the site sponsor, and a site-specific search tool. A banner usually appears at the top of the page and typically spans the full width.

[Assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) *SHOULD* enable users to quickly navigate to elements with role `banner`. [user agents](https://infra.spec.whatwg.org/#user-agent) *SHOULD* treat elements with role `banner` as navigational [landmarks](https://www.w3.org/TR/wai-aria-1.3/#dfn-landmark). [user agents](https://infra.spec.whatwg.org/#user-agent) *MAY* enable users to quickly navigate to elements with role `banner`.

The author *SHOULD* mark no more than one [element](https://dom.spec.whatwg.org/#concept-element) on a page with the `banner` [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role).

Note

Because `document` and `application` elements can be nested in the DOM, they can have multiple `banner` elements as DOM descendants, assuming each of those is associated with different document nodes, either by a DOM nesting (e.g., [`document`](https://www.w3.org/TR/wai-aria-1.3/#document) within [`document`](https://www.w3.org/TR/wai-aria-1.3/#document)) or by use of the [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [attribute](https://dom.spec.whatwg.org/#concept-attribute).

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`landmark`](https://www.w3.org/TR/wai-aria-1.3/#landmark) |
| Related Concepts: | `<header>` in HTML |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |

#### `blockquote` role

A section of content that is quoted from another source.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) |
| Related Concepts: | `<blockquote>` in HTML |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |

#### `button` role

An input that allows for user-triggered actions when clicked or pressed. See related [`link`](https://www.w3.org/TR/wai-aria-1.3/#link).

Buttons are mostly used for discrete actions. Standardizing the appearance of buttons enhances the user's recognition of the [widgets](https://www.w3.org/TR/wai-aria-1.3/#dfn-widget) as buttons and allows for a more compact display in toolbars.

Buttons support the optional [attribute](https://dom.spec.whatwg.org/#concept-attribute) [`aria-pressed`](https://www.w3.org/TR/wai-aria-1.3/#aria-pressed). Buttons with a non-empty [`aria-pressed`](https://www.w3.org/TR/wai-aria-1.3/#aria-pressed) attribute are toggle buttons. When [`aria-pressed`](https://www.w3.org/TR/wai-aria-1.3/#aria-pressed) is `true` the button is in a "pressed" [state](https://www.w3.org/TR/wai-aria-1.3/#dfn-state), when [`aria-pressed`](https://www.w3.org/TR/wai-aria-1.3/#aria-pressed) is `false` it is not pressed. If the attribute is not present, the button is a simple command button.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`command`](https://www.w3.org/TR/wai-aria-1.3/#command) |
| Base Concept: | `<button>` in HTML |
| Related Concepts: | [`link`](https://www.w3.org/TR/wai-aria-1.3/#link) |
| Supported States and Properties: | [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.3/#aria-expanded) [`aria-pressed`](https://www.w3.org/TR/wai-aria-1.3/#aria-pressed) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | contents author |
| Accessible Name Required: | True |
| Children Presentational: | True |

#### `caption` role

Visible content that names, or describes a [`figure`](https://www.w3.org/TR/wai-aria-1.3/#figure), [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid), [`group`](https://www.w3.org/TR/wai-aria-1.3/#group), [`radiogroup`](https://www.w3.org/TR/wai-aria-1.3/#radiogroup), [`table`](https://www.w3.org/TR/wai-aria-1.3/#table) or [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid).

When using `caption` authors *SHOULD* ensure:

- The `caption` is a descendant of a [`figure`](https://www.w3.org/TR/wai-aria-1.3/#figure), [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid), [`group`](https://www.w3.org/TR/wai-aria-1.3/#group), [`radiogroup`](https://www.w3.org/TR/wai-aria-1.3/#radiogroup), [`table`](https://www.w3.org/TR/wai-aria-1.3/#table), or [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid).
- The `caption` is the first non-`generic` descendant of a [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid), [`group`](https://www.w3.org/TR/wai-aria-1.3/#group), [`radiogroup`](https://www.w3.org/TR/wai-aria-1.3/#radiogroup), [`table`](https://www.w3.org/TR/wai-aria-1.3/#table) or [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid).
- The `caption` is the first or last non-`generic` descendant of a [`figure`](https://www.w3.org/TR/wai-aria-1.3/#figure).

If the `caption` represents an accessible name for its containing element, authors *SHOULD* specify [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) on the containing element to reference the element with role `caption`.

```
<div role="radiogroup" aria-labelledby="cap">
   <div role="caption" id="cap">
     Choose your favorite fruit
   </div>
   <!-- ... -->
```

If a `caption` contains content that serves as both a name and description for its containing element, authors *MAY* instead specify [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) to reference an element within the `caption` that represents the "name" of the containing element, and specify [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) to reference an element within the `caption` that represents the descriptive content.

```
<div role="table" aria-labelledby="name" aria-describedby="desc">
   <div role="caption">
     <div id="name">Contest Entrants</div>
     <div id="desc">
       This table shows the total number of entrants (500) the
       contest accepted over the past four weeks.
     </div>
   </div>
   <!-- ... -->
```

If the `caption` represents a long-form description, or if the description contains semantic elements which are important in understanding the description, authors *MAY* instead specify [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) to reference an element within the `caption` that represents the "name" of the containing element, and specify [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) to reference an element within the `caption` that represents the descriptive content.

```
<div role="figure" aria-labelledby="name" aria-details="details">
  <!-- figure content here, such as a complex data viz SVG -->
   <div role="caption">
     <div id="name">Sales information for 20XX</div>
     <div id="details">
       This barchart represents the total amount of sales over the course
       of five years. <a href="...">Sales information for last year</a> can
       be reviewed, or you can overlay <button aria-pressed="false">previous year</button>
       information in this graphic.
     </div>
   </div>
   <!-- ... -->
```

If a `caption` contains only a description, without a suitable text string to serve as the accessible name for its containing element, then [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) or [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) *MAY* be used to provide an accessible name, and the `caption` *MAY* be treated solely as descriptive content, referenced via [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details).

```
<div role="figure" aria-label="Sales information" aria-details="details">
  <!-- figure content here, such as a complex data viz SVG -->
   <div role="caption" id="details">
     This barchart represents the total amount of sales over the course
     of five years. <a href="...">Sales information for last year</a> can
     be reviewed, or you can overlay <button aria-pressed="false">previous year</button>
     information in this graphic.
   </div>
   <!-- ... -->
```

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) |
| Related Concepts: | `<caption>` in HTML `<figcaption>` in HTML `<legend>` in HTML |
| Required Accessibility Parent Roles: | [`figure`](https://www.w3.org/TR/wai-aria-1.3/#figure) [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid) [`group`](https://www.w3.org/TR/wai-aria-1.3/#group) [`radiogroup`](https://www.w3.org/TR/wai-aria-1.3/#radiogroup) [`table`](https://www.w3.org/TR/wai-aria-1.3/#table) [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Prohibited States and Properties: | [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) |
| Name From: | prohibited |

#### `cell` role

A cell in a tabular container. See related [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell).

Authors *MUST* ensure [elements](https://dom.spec.whatwg.org/#concept-element) with [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) cell are the [accessibility children](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) of an element with the [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) [`row`](https://www.w3.org/TR/wai-aria-1.3/#row).

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) |
| Subclass Roles: | [`columnheader`](https://www.w3.org/TR/wai-aria-1.3/#columnheader) [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell) [`rowheader`](https://www.w3.org/TR/wai-aria-1.3/#rowheader) |
| Base Concept: | `<td>` in HTML |
| Required Accessibility Parent Roles: | [`row`](https://www.w3.org/TR/wai-aria-1.3/#row) |
| Supported States and Properties: | [`aria-colindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-colindex) [`aria-colindextext`](https://www.w3.org/TR/wai-aria-1.3/#aria-colindextext) [`aria-colspan`](https://www.w3.org/TR/wai-aria-1.3/#aria-colspan) [`aria-rowindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowindex) [`aria-rowindextext`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowindextext) [`aria-rowspan`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowspan) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | contents author |

#### `checkbox` role

A checkable input that has three possible values: `true`, `false`, or `mixed`.

The [`aria-checked`](https://www.w3.org/TR/wai-aria-1.3/#aria-checked) [attribute](https://dom.spec.whatwg.org/#concept-attribute) of a `checkbox` indicates whether the input is checked (`true`), unchecked (`false`), or represents a group of [elements](https://dom.spec.whatwg.org/#concept-element) that have a mixture of checked and unchecked values (`mixed`). Many checkboxes do not use the `mixed` value, and thus are effectively boolean checkboxes.

Note

Due to the strong native semantics of HTML's native checkbox, authors are advised against using `aria-checked` on an `input type=checkbox`. Rather, use the native `checked` attribute or the `indeterminate` IDL attribute to specify the checkbox's "checked" or "mixed" state, respectively.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`input`](https://www.w3.org/TR/wai-aria-1.3/#input) |
| Subclass Roles: | [`switch`](https://www.w3.org/TR/wai-aria-1.3/#switch) |
| Related Concepts: | `<input type="checkbox">` in HTML [`option`](https://www.w3.org/TR/wai-aria-1.3/#option) |
| Required States and Properties: | [`aria-checked`](https://www.w3.org/TR/wai-aria-1.3/#aria-checked) |
| Supported States and Properties: | [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.3/#aria-expanded) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.3/#aria-readonly) [`aria-required`](https://www.w3.org/TR/wai-aria-1.3/#aria-required) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | contents author |
| Accessible Name Required: | True |
| Children Presentational: | True |

#### `code` role

A section whose content represents a fragment of computer code.

The primary purpose of the code role is to inform assistive technologies that the content is computer code and thus might require special presentation, in particular with respect to synthesized speech. More specifically, screen readers and other tools which provide text-to-speech presentation of content *SHOULD* prefer full punctuation verbosity to ensure common symbols (e.g., "-") are spoken.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) |
| Related Concepts: | `<code>` in HTML |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Prohibited States and Properties: | [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) |
| Name From: | prohibited |

#### `columnheader` role

A cell containing header information for a column.

`columnheader` can be used as a column header in a table or grid. It could also be used in a pie chart to show a similar [relationship](https://www.w3.org/TR/wai-aria-1.3/#dfn-relationship) in the data.

The `columnheader` establishes a relationship between it and all cells in the corresponding column. It is the structural equivalent to an HTML `th` [element](https://dom.spec.whatwg.org/#concept-element) with a column scope.

Authors *MUST* ensure [elements](https://dom.spec.whatwg.org/#concept-element) with [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) `columnheader` are the [accessibility children](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) of an element with the role [`row`](https://www.w3.org/TR/wai-aria-1.3/#row).

Applying the [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected) state on a columnheader *MUST* not cause the user agent to automatically propagate the [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected) state to all the cells in the corresponding column. An author *MAY* choose to propagate selection in this manner depending on the specific application.

While the `columnheader` role can be used in both interactive grids and non-interactive tables, the use of [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.3/#aria-readonly) and [`aria-required`](https://www.w3.org/TR/wai-aria-1.3/#aria-required) is only applicable to interactive elements. Therefore, authors *SHOULD NOT* use [`aria-required`](https://www.w3.org/TR/wai-aria-1.3/#aria-required) or [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.3/#aria-readonly) in a `columnheader` that descends from a [`table`](https://www.w3.org/TR/wai-aria-1.3/#table), and user agents *SHOULD NOT* expose either property to [assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) unless the `columnheader` descends from a [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid).

Note

Because cells are organized into rows, there is not a single container element for the column. The column is the set of [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell) elements in a particular position within their respective [`row`](https://www.w3.org/TR/wai-aria-1.3/#row) containers.

Note: Usage of aria-disabled

While [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) is currently supported on [`columnheader`](https://www.w3.org/TR/wai-aria-1.3/#columnheader), in a future version the working group plans to prohibit its use on elements with role [`columnheader`](https://www.w3.org/TR/wai-aria-1.3/#columnheader) except when the element is in the context of a [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid) or [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid).

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`cell`](https://www.w3.org/TR/wai-aria-1.3/#cell) [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell) [`sectionhead`](https://www.w3.org/TR/wai-aria-1.3/#sectionhead) |
| Base Concept: | `<th scope="col">` in HTML |
| Required Accessibility Parent Roles: | [`row`](https://www.w3.org/TR/wai-aria-1.3/#row) |
| Supported States and Properties: | [`aria-sort`](https://www.w3.org/TR/wai-aria-1.3/#aria-sort) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-colindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-colindex) [`aria-colindextext`](https://www.w3.org/TR/wai-aria-1.3/#aria-colindextext) [`aria-colspan`](https://www.w3.org/TR/wai-aria-1.3/#aria-colspan) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.3/#aria-expanded) (state) [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.3/#aria-readonly) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-required`](https://www.w3.org/TR/wai-aria-1.3/#aria-required) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) [`aria-rowindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowindex) [`aria-rowindextext`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowindextext) [`aria-rowspan`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowspan) [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected) (state) |
| Name From: | contents author |
| Accessible Name Required: | True |

#### `combobox` role

An [`input`](https://www.w3.org/TR/wai-aria-1.3/#input) that controls another element, such as a [`listbox`](https://www.w3.org/TR/wai-aria-1.3/#listbox) or [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid), that can dynamically pop up to help the user set the value of the [`input`](https://www.w3.org/TR/wai-aria-1.3/#input).

Editor's note: Major Changes to combobox role in ARIA 1.2

The Guidance for [`combobox`](https://www.w3.org/TR/wai-aria-1.3/#combobox) has changed significantly in ARIA 1.2 due to problems with implementation of the previous patterns. Authors and developers of User Agents, Assistive Technologies, and Conformance Checkers are advised to review this section carefully to understand the changes. Explanation of the changes is available in the [ARIA repository wiki](https://github.com/w3c/aria/blob/main/documentation/archive/1.2/Resolving%20ARIA%201.1%20Combobox%20Issues.md).

A `combobox` functionally combines a named input field with the ability to assist value selection via a supplementary popup element. A `combobox` input *MAY* be either a single-line text field that supports editing and typing or an element that only displays the current value of the `combobox`. If the `combobox` supports text input and provides autocompletion behavior as described in [`aria-autocomplete`](https://www.w3.org/TR/wai-aria-1.3/#aria-autocomplete), authors *MUST* set [`aria-autocomplete`](https://www.w3.org/TR/wai-aria-1.3/#aria-autocomplete) on the `combobox` element to the value that corresponds to the provided behavior.

Typically, the initial state of a `combobox` is collapsed. In the collapsed state, only the `combobox` element and a separate, optional popup control [`button`](https://www.w3.org/TR/wai-aria-1.3/#button) are visible. A `combobox` is said to be expanded when both the `combobox` element showing its current value and its associated popup element are visible. Authors *MUST* set [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.3/#aria-expanded) to `true` on an element with role `combobox` when it is expanded and `false` when it is collapsed.

Elements with the role `combobox` have an implicit [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) value of `listbox`. If the `combobox` popup element has a role other than [`listbox`](https://www.w3.org/TR/wai-aria-1.3/#listbox), authors *MUST* specify an [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) value of [`tree`](https://www.w3.org/TR/wai-aria-1.3/#tree), [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid), [`menu`](https://www.w3.org/TR/wai-aria-1.3/#menu), or [`dialog`](https://www.w3.org/TR/wai-aria-1.3/#dialog) that corresponds to the role of its popup.

If the user interface includes an additional icon that allows the visibility of the popup to be controlled via pointer and touch events, authors *SHOULD* ensure that element has role [`button`](https://www.w3.org/TR/wai-aria-1.3/#button), that it is [focusable](https://www.w3.org/TR/wai-aria-1.3/#dfn-focusable) but not included in the page `Tab` sequence, and that it is not a descendant of the element with role `combobox`. In addition, to be keyboard accessible, authors *SHOULD* provide keyboard mechanisms for moving focus between the `combobox` element and elements contained in the popup. For example, one common convention is that `Down Arrow` moves focus from the input to the first focusable descendant of the popup element. If the popup element supports [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.3/#aria-activedescendant), in lieu of moving focus, such keyboard mechanisms can control the value of [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.3/#aria-activedescendant) on the `combobox` element. When a descendant of the popup element is active, authors *MAY* set [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.3/#aria-activedescendant) on the `combobox` to a value that refers to the active element within the popup while focus remains on the `combobox` element.

User agents *MUST* expose the value of elements with role `combobox` to [assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology). The value of a `combobox` is represented by one of the following:

- If the `combobox` element is a host language element that provides a value, such as an HTML `input` element, the value of the combobox is the value of that element.
- Otherwise, the value of the `combobox` is represented by its descendant elements and can be determined using the same method used to compute the name of a [`button`](https://www.w3.org/TR/wai-aria-1.3/#button) from its descendant content.

```
<label id="tag_label" for="tag_combo">Tag</label>
  <input type="text" id="tag_combo"
      role="combobox" aria-autocomplete="list"
      aria-haspopup="listbox" aria-expanded="true"
      aria-controls="popup_listbox" aria-activedescendant="selected_option">
<ul role="listbox" id="popup_listbox" aria-labelledby="tag_label">
   <li role="option">Zebra</li>
   <li role="option" id="selected_option">Zoom</li>
</ul>
```

Editor's note: Validity changes combobox for ARIA 1.2

Please review the following carefully. As a result of these changes a combobox following the ARIA 1.1 combobox specification will no longer conform with the ARIA specification.

Note

The structural requirements for `combobox` defined by this version of the specification are different from the requirements defined by ARIA 1.0 and ARIA 1.1:

- The ARIA 1.0 specification required the input element with the `combobox` role to be a single-line text field and reference the popup element with [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) instead of [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls).
- The ARIA 1.1 specification, which was not broadly supported by assistive technologies, required the `combobox` to be a non-focusable element with two required [accessibility children](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) -- a focusable [`textbox`](https://www.w3.org/TR/wai-aria-1.3/#textbox) and a popup element controlled by the [`textbox`](https://www.w3.org/TR/wai-aria-1.3/#textbox).
- The changes introduced in ARIA 1.2 improve interoperability with assistive technologies and enable authors to create presentations of combobox that more closely imitate a native HTML `select` element.

The features and behaviors of combobox implementations vary widely. Consequently, there are many important authoring considerations. See the [ARIA Authoring Practices Guide](https://www.w3.org/WAI/ARIA/apg/) for additional details on implementing combobox design patterns.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`input`](https://www.w3.org/TR/wai-aria-1.3/#input) |
| Related Concepts: | `<select>` in HTML |
| Required States and Properties: | [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.3/#aria-expanded) |
| Supported States and Properties: | [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.3/#aria-activedescendant) [`aria-autocomplete`](https://www.w3.org/TR/wai-aria-1.3/#aria-autocomplete) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.3/#aria-readonly) [`aria-required`](https://www.w3.org/TR/wai-aria-1.3/#aria-required) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |
| Accessible Name Required: | True |
| Implicit Value for Role: | Default for [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) is `listbox`. |

#### `command` abstract role

A form of widget that performs an action but does not receive input data.

`command` is an [abstract role](https://www.w3.org/TR/wai-aria-1.3/#isAbstract) used for the ontology. Authors *MUST NOT* use `command` role in content.

| Characteristic | Value |
| --- | --- |
| Is Abstract: | True |
| Superclass Role: | [`widget`](https://www.w3.org/TR/wai-aria-1.3/#widget) |
| Subclass Roles: | [`button`](https://www.w3.org/TR/wai-aria-1.3/#button) [`link`](https://www.w3.org/TR/wai-aria-1.3/#link) [`menuitem`](https://www.w3.org/TR/wai-aria-1.3/#menuitem) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |

#### `comment` role

A comment contains content expressing reaction to other content.

Comments can annotate any visible content, from small spans of text, to other comments, to entire articles. Authors *SHOULD* identify the relationships between comments and the commented content, as follows:

1. If the comment is a reply to another `comment`:
  - If all ancestor comments are available in the DOM, make each reply `comment` a semantic descendant of the `comment` to which it is replying, either by making it a DOM descendant element or by using [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns).
  - Alternatively, if all ancestor comments are not in the DOM, such as when comments are paginated, the hierarchical level *MAY* be indicated via [`aria-level`](https://www.w3.org/TR/wai-aria-1.3/#aria-level). Additional group positional information *MAY* be indicated via [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.3/#aria-posinset) and [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.3/#aria-setsize).
2. Otherwise, if the comment relates to other content in the page:
  - Provide [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) on the element containing the commented content with a value refering to the element with role `comment`.
  - If there are multiple comments related to the same commented content, either provide a value for [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) on the commented content that refers to each individual comment, or use [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) to refer to a parent container of the comments. If [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) refers to an element containing comments rather than `comment` elements, authors *SHOULD* assign a role of [`group`](https://www.w3.org/TR/wai-aria-1.3/#group) or [`region`](https://www.w3.org/TR/wai-aria-1.3/#region) to the referenced container.

If the author has not explicitly declared [`aria-level`](https://www.w3.org/TR/wai-aria-1.3/#aria-level), [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.3/#aria-posinset), or [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.3/#aria-setsize) for a `comment` element, user agents *MUST* automatically compute the missing values and expose them to assistive technologies.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`article`](https://www.w3.org/TR/wai-aria-1.3/#article) |
| Supported States and Properties: | [`aria-level`](https://www.w3.org/TR/wai-aria-1.3/#aria-level) [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.3/#aria-posinset) [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.3/#aria-setsize) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | contents author |

#### `complementary` role

A [`landmark`](https://www.w3.org/TR/wai-aria-1.3/#landmark) that is designed to be complementary to the main content that it is a sibling to, or a direct descendant of. The contents of a complementary landmark would be expected to remain meaningful if it were to be separated from the main content it is relevant to.

There are various types of content that would appropriately have this [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role). For example, in the case of a portal, this can include but not be limited to show times, current weather, related articles, or stocks to watch. If the complementary content is completely separable from the main content, it might be appropriate to use a more general role.

[Assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) *SHOULD* enable users to quickly navigate to elements with role `complementary`. [user agents](https://infra.spec.whatwg.org/#user-agent) *SHOULD* treat elements with role `complementary` as navigational [landmarks](https://www.w3.org/TR/wai-aria-1.3/#dfn-landmark). [user agents](https://infra.spec.whatwg.org/#user-agent) *MAY* enable users to quickly navigate to elements with role `complementary`.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`landmark`](https://www.w3.org/TR/wai-aria-1.3/#landmark) |
| Related Concepts: | `<aside>` in HTML |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |

#### `composite` abstract role

A [widget](https://www.w3.org/TR/wai-aria-1.3/#dfn-widget) that can contain navigable [accessibility descendants](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-descendant).

Authors *SHOULD* ensure that a composite widget exists as a single navigation stop within the larger navigation system of the web page. Once the composite widget has focus, authors *SHOULD* provide a separate navigation mechanism for users to navigate to [elements](https://dom.spec.whatwg.org/#concept-element) that are [accessibility descendants](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-descendant) of the composite element.

`composite` is an [abstract role](https://www.w3.org/TR/wai-aria-1.3/#isAbstract) used for the ontology. Authors *MUST NOT* use `composite` role in content.

| Characteristic | Value |
| --- | --- |
| Is Abstract: | True |
| Superclass Role: | [`widget`](https://www.w3.org/TR/wai-aria-1.3/#widget) |
| Subclass Roles: | [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid) [`select`](https://www.w3.org/TR/wai-aria-1.3/#select) [`spinbutton`](https://www.w3.org/TR/wai-aria-1.3/#spinbutton) [`tablist`](https://www.w3.org/TR/wai-aria-1.3/#tablist) |
| Supported States and Properties: | [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.3/#aria-activedescendant) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |

#### `contentinfo` role

A [`landmark`](https://www.w3.org/TR/wai-aria-1.3/#landmark) that contains information about the parent document.

Examples of information included in this region of the page are copyrights and links to privacy statements.

[Assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) *SHOULD* enable users to quickly navigate to elements with role `contentinfo`. [user agents](https://infra.spec.whatwg.org/#user-agent) *SHOULD* treat elements with role `contentinfo` as navigational [landmarks](https://www.w3.org/TR/wai-aria-1.3/#dfn-landmark). [user agents](https://infra.spec.whatwg.org/#user-agent) *MAY* enable users to quickly navigate to elements with role `contentinfo`.

The author *SHOULD* mark no more than one [element](https://dom.spec.whatwg.org/#concept-element) on a page with the `contentinfo` role.

Note

Because `document` and `application` elements can be nested in the DOM, they can have multiple `contentinfo` elements as DOM descendants, assuming each of those is associated with different document nodes, either by a DOM nesting (e.g., [`document`](https://www.w3.org/TR/wai-aria-1.3/#document) within [`document`](https://www.w3.org/TR/wai-aria-1.3/#document)) or by use of the [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) attribute.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`landmark`](https://www.w3.org/TR/wai-aria-1.3/#landmark) |
| Related Concepts: | `<footer>` in HTML |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |

#### `definition` role

A definition of a term or concept. See related [`term`](https://www.w3.org/TR/wai-aria-1.3/#term).

Authors *MUST* identify the [element](https://dom.spec.whatwg.org/#concept-element) being defined and assign that element a role of [`term`](https://www.w3.org/TR/wai-aria-1.3/#term).

Authors *SHOULD NOT* use the `definition` role on interactive elements such as form controls because doing so could prevent users of assistive technologies from interacting with those elements.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Prohibited States and Properties: | [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) |
| Name From: | prohibited |

#### `deletion` role

A deletion represents content that is marked as removed, content that is being suggested for removal, or content that is no longer relevant in the context of its accompanying content. See related [`insertion`](https://www.w3.org/TR/wai-aria-1.3/#insertion).

Deletions are typically used to either mark differences between two versions of content or to designate content suggested for removal in scenarios where multiple people are revising content.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) |
| Related Concepts: | `<del>` in HTML `<s>` in HTML |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Prohibited States and Properties: | [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) |
| Name From: | prohibited |

#### `dialog` role

A dialog is a descendant window of the primary window of a web application. For HTML pages, the primary application window is the entire web document.

Dialogs are often used to prompt the user to enter or respond to information, or can represent content related to understanding or modifying the content of the primary application window. A dialog that is designed to interrupt workflow and prevent users from interacting with the primary web application is usually modal. See related [`alertdialog`](https://www.w3.org/TR/wai-aria-1.3/#alertdialog). A dialog that allows for the user to switch between interacting with the content of the primary web application and the content the dialog is usually modeless (i.e., non-modal). In lieu of using robust host language features for marking content of the primary web application as `inert`, authors *SHOULD* use the [`aria-modal`](https://www.w3.org/TR/wai-aria-1.3/#aria-modal) attribute, and constrain focus to dialogs. See the [WAI-ARIA Authoring Practices: Dialog (modal) pattern](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/) for additional details on implementing modal dialog design patterns.

Authors *SHOULD* provide an accessible name for a dialog, which can be done with the [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) or [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) attribute.

Authors *SHOULD* ensure that all dialogs (both modal and non-modal) have at least one [focusable](https://www.w3.org/TR/wai-aria-1.3/#dfn-focusable) descendant element. Authors *SHOULD* focus an element in the modal dialog when it is displayed, and authors *SHOULD* constrain keyboard focus to focusable elements within a modal dialog, until dismissed.

Authors *SHOULD* provide a dialog an accessible description, with the [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) attribute, for instances where authors have set initial keyboard focus on an element that follows content that outlines the purpose of the dialog. Assistive technology *SHOULD* give precedence to exposing author defined dialog accessible descriptions when a dialog is invoked and user focus is moved to a descendant of the dialog element.

Note

Authors are strongly encouraged to use [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby), rather than [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description), to provide descriptions to dialogs. While `aria-description` could be used to provide an accessible description for a dialog, it will provide a better and more consistent user experience to reference visible content that can also be independently read by all users. Doing so will help ensure important descriptive information is less likely to be missed.

In the following example, the first text field will receive initial focus when the dialog is rendered. As this means focus will be set "after" the preceding content that provides instructions for the form fields, an `aria-describedby` attribute is used to expose this content as a description for the `dialog`.

```
<div role="dialog" aria-labelledby="h" aria-describedby="d" aria-modal="true" ...>
  <h2 id="h">Add Shipping Address</h2>
  <p id="d">By placing an order on this website, you acknowledge we will be sending you tons of junk mail for you to immediately recycle. Thanks!</p>
  <label>
    Street: <input autofocus ...>
  </label>
  ...
</div>
```

Note

In the description of this role, the term "web application" does not refer to the [`application`](https://www.w3.org/TR/wai-aria-1.3/#application) role, which specifies specific assistive technology behaviors.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`window`](https://www.w3.org/TR/wai-aria-1.3/#window) |
| Subclass Roles: | [`alertdialog`](https://www.w3.org/TR/wai-aria-1.3/#alertdialog) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-modal`](https://www.w3.org/TR/wai-aria-1.3/#aria-modal) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |

#### `directory` role

[Deprecated in ARIA 1.2] A list of references to members of a group, such as a static table of contents.

Note

As exposed by accessibility APIs, the `directory` [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) is essentially equivalent to the `list` [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role). So, using `directory` does not provide any additional benefits to assistive technology users. Authors are advised to treat `directory` as deprecated and to use `list`, or a host language's equivalent semantics instead.

A `directory` is a static table of contents, whether linked or unlinked. This includes tables of contents built with lists, including nested lists. Dynamic tables of contents, however, might use a [`tree`](https://www.w3.org/TR/wai-aria-1.3/#tree) role instead.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`list`](https://www.w3.org/TR/wai-aria-1.3/#list) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |

#### `document` role

An [element](https://dom.spec.whatwg.org/#concept-element) containing content that [assistive technology](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) users might want to browse in a reading mode.

When [user agent](https://infra.spec.whatwg.org/#user-agent) focus moves to an element assigned the role of `document`, [assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) having a reading mode for browsing static content *MAY* switch to that reading mode and intercept standard input events, such as Up or Down arrow keyboard events, to control the reading cursor.

Because [assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) that have a reading mode default to that mode for all elements except for those with either a [`widget`](https://www.w3.org/TR/wai-aria-1.3/#widget) or [`application`](https://www.w3.org/TR/wai-aria-1.3/#application) role, the only circumstance where the `document` role is useful for changing assistive technology behavior is when the element with role `document` is a [focusable](https://www.w3.org/TR/wai-aria-1.3/#dfn-focusable) [accessibility child](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) of a [`widget`](https://www.w3.org/TR/wai-aria-1.3/#widget) or [`application`](https://www.w3.org/TR/wai-aria-1.3/#application). For example, given an [`application`](https://www.w3.org/TR/wai-aria-1.3/#application) element which contains some static rich text, the author can apply role `document` to the element containing the text and give it a `tabindex` of `0`. When a screen reader user presses the Tab key and places focus on the `document` element, the user will be able to read the text with the screen reader's reading cursor.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`structure`](https://www.w3.org/TR/wai-aria-1.3/#structure) |
| Subclass Roles: | [`article`](https://www.w3.org/TR/wai-aria-1.3/#article) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |

#### `emphasis` role

One or more emphasized characters. See related [`strong`](https://www.w3.org/TR/wai-aria-1.3/#strong).

The purpose of the `emphasis` role is to stress or emphasize content. It is not for communicating changes in typographical presentation that do not impact the meaning of the content. Authors *SHOULD* use the `emphasis` role only if its absence would change the meaning of the content.

The `emphasis` role is not intended to convey importance; for that purpose, the [`strong`](https://www.w3.org/TR/wai-aria-1.3/#strong) role is more appropriate.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) |
| Related Concepts: | `<em>` in HTML |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Prohibited States and Properties: | [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) |
| Name From: | prohibited |

#### `feed` role

A scrollable [`list`](https://www.w3.org/TR/wai-aria-1.3/#list) of [`articles`](https://www.w3.org/TR/wai-aria-1.3/#article) where scrolling might cause [`articles`](https://www.w3.org/TR/wai-aria-1.3/#article) to be added to or removed from either end of the list.

A `feed` enables users of [assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) that have a document browse mode, such as screen readers, to use the browse mode reading cursor to both read and scroll through a stream of rich content that might continue scrolling infinitely by loading more content as the user reads. In a `feed`, [assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) provide a web application with signals of the user's reading cursor movement by moving [user agent](https://infra.spec.whatwg.org/#user-agent) focus, enabling the application to both add new content and visually position content as the user browses the page. The `feed` also lets authors inform assistive technologies when additions and removals are occurring so assistive technologies can more reliably update their reading view without disrupting reading or degrading performance.

For example, a `feed` could be used to present a stream of news stories where each [`article`](https://www.w3.org/TR/wai-aria-1.3/#article) contains a story with text, links, images, and comments as well as widgets for sharing and commenting. As a screen reader user reads and interacts with each story and moves the screen reader reading cursor from story to story, each story scrolls into view and, as needed, new stories are loaded.

A `feed` is a container element whose children have role [`article`](https://www.w3.org/TR/wai-aria-1.3/#article). When [`articles`](https://www.w3.org/TR/wai-aria-1.3/#article) are added or removed from either or both ends of a `feed`, authors *SHOULD* set [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) to `true` on the `feed` element before the changes are made and set it to `false` after the changes are complete. Authors *SHOULD* avoid inserting or removing [`articles`](https://www.w3.org/TR/wai-aria-1.3/#article) in the middle of a `feed`. These requirements help [assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) gracefully respond to changes in the `feed` content that occur simultaneously with user commands to move the reading cursor within the `feed`.

Authors *SHOULD* make each [`article`](https://www.w3.org/TR/wai-aria-1.3/#article) in a `feed` [focusable](https://www.w3.org/TR/wai-aria-1.3/#dfn-focusable) and ensure that the application scrolls an [`article`](https://www.w3.org/TR/wai-aria-1.3/#article) into view when [user agent](https://infra.spec.whatwg.org/#user-agent) focus is set on the [`article`](https://www.w3.org/TR/wai-aria-1.3/#article) or one of its descendant elements. For example, in HTML, each [`article`](https://www.w3.org/TR/wai-aria-1.3/#article) element should have a `tabindex` value of either `-1` or `0`.

When an [assistive technology](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) reading cursor moves from one [`article`](https://www.w3.org/TR/wai-aria-1.3/#article) to another, [assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) *SHOULD* set user agent focus on the [`article`](https://www.w3.org/TR/wai-aria-1.3/#article) that contains the reading cursor. If the reading cursor lands on a focusable element inside the [`article`](https://www.w3.org/TR/wai-aria-1.3/#article), the assistive technology *MAY* set focus on that element in lieu of setting focus on the containing [`article`](https://www.w3.org/TR/wai-aria-1.3/#article).

Because the ability to scroll to another [`article`](https://www.w3.org/TR/wai-aria-1.3/#article) with an [assistive technology](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) reading cursor depends on the presence of another [`article`](https://www.w3.org/TR/wai-aria-1.3/#article) in the page, authors *SHOULD* attempt to load additional [`articles`](https://www.w3.org/TR/wai-aria-1.3/#article) before [user agent](https://infra.spec.whatwg.org/#user-agent) focus reaches an [`article`](https://www.w3.org/TR/wai-aria-1.3/#article) at either end of the set of [`articles`](https://www.w3.org/TR/wai-aria-1.3/#article) that has been loaded. Alternatively, authors *MAY* include an [`article`](https://www.w3.org/TR/wai-aria-1.3/#article) at either or both ends of the loaded set of [`articles`](https://www.w3.org/TR/wai-aria-1.3/#article) that includes an element, such as a [`button`](https://www.w3.org/TR/wai-aria-1.3/#button), that lets the user request more [`articles`](https://www.w3.org/TR/wai-aria-1.3/#article) to be loaded.

In addition to providing a brief label, authors *MAY* apply [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) to [`article`](https://www.w3.org/TR/wai-aria-1.3/#article) elements in a `feed` to suggest to screen readers which elements to speak after the label when users navigate by [`article`](https://www.w3.org/TR/wai-aria-1.3/#article). Screen readers *MAY* provide users with a way to quickly scan `feed` content by speaking both the label and [accessible description](https://www.w3.org/TR/accname-1.2/#dfn-accessible-description) when navigating by [`article`](https://www.w3.org/TR/wai-aria-1.3/#article), enabling the user to ignore repetitive or less important elements, such as embedded interaction widgets, that the author has left out of the description.

Authors *SHOULD* provide keyboard commands for moving focus among [`articles`](https://www.w3.org/TR/wai-aria-1.3/#article) in a `feed` so users who do not utilize an assistive technology that provides [`article`](https://www.w3.org/TR/wai-aria-1.3/#article) navigation features can use the keyboard to navigate the `feed`.

If the number of articles available in a `feed` supply is static, authors *MAY* specify [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.3/#aria-setsize) on [`article`](https://www.w3.org/TR/wai-aria-1.3/#article) elements in that `feed`. However, if the total number is extremely large, indefinite, or changes often, authors *MAY* set [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.3/#aria-setsize) to `-1` to communicate the unknown size of the set.

See the [ARIA Authoring Practices Guide](https://www.w3.org/WAI/ARIA/apg/) for additional details on implementing a feed design pattern.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`list`](https://www.w3.org/TR/wai-aria-1.3/#list) |
| Allowed Accessibility Child Roles: | [`article`](https://www.w3.org/TR/wai-aria-1.3/#article) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |

#### `figure` role

A perceivable [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) of content that typically contains a [graphical document](https://www.w3.org/TR/wai-aria-1.3/#dfn-graphical-document), images, media player, code snippets, or example text. The parts of a `figure` *MAY* be user-navigable.

Authors *SHOULD* provide a reference to the `figure` from the main text, but the `figure` need not be displayed at the same location as the referencing element. Authors *MAY* provide a `figure` a [`caption`](https://www.w3.org/TR/wai-aria-1.3/#caption) which can include its name, descriptive text, or both. If a `caption` is provided, and it serves as a description to the contents of the `figure`, authors *SHOULD* associate it to the `figure` element using [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details).

Authors *MAY* provide a `figure` an accessible name using [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) or use [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) to reference other text in the page to serve as the element's label and accessible name.

Please refer to the [`caption`](https://www.w3.org/TR/wai-aria-1.3/#caption) role for more information on how to associate a `figure` with its `caption`.

[Assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) *SHOULD* enable users to quickly navigate to figures. [User agents](https://infra.spec.whatwg.org/#user-agent) *MAY* enable users to quickly navigate to figures.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) |
| Related Concepts: | `<figure>` in HTML |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |

#### `form` role

A [`landmark`](https://www.w3.org/TR/wai-aria-1.3/#landmark) region that contains a collection of items and objects that, as a whole, combine to create a form. See related [`search`](https://www.w3.org/TR/wai-aria-1.3/#search).

A form can contain a mix of host language form controls, scripted controls, and hyperlinks. Authors are reminded to use native host language semantics to create form controls whenever possible. If the purpose of a form is to submit search criteria, authors *SHOULD* use the [`search`](https://www.w3.org/TR/wai-aria-1.3/#search) role instead of the generic `form` role.

Authors *SHOULD* give each element with role `form` a brief label that describes the purpose of the form. Authors *SHOULD* reference a visible label with [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) if a visible label is present. Authors *SHOULD* include the label inside of a heading whenever possible. The heading *MAY* be an instance of the standard host language heading element or an instance of an element with role [`heading`](https://www.w3.org/TR/wai-aria-1.3/#heading).

If an author uses a script to submit a form based on a user action that would otherwise not trigger an `onsubmit` event (for example, a form submission triggered by the user changing a form element's value), the author *SHOULD* provide the user with advance notification of the behavior.

[Assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) *SHOULD* enable users to quickly navigate to elements with role `form`. [User agents](https://infra.spec.whatwg.org/#user-agent) *SHOULD* treat elements with role `form` and an accessible name as navigational [landmarks](https://www.w3.org/TR/wai-aria-1.3/#dfn-landmark). [User agents](https://infra.spec.whatwg.org/#user-agent) *MAY* enable users to quickly navigate to elements with role `form`.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`landmark`](https://www.w3.org/TR/wai-aria-1.3/#landmark) |
| Base Concept: | `<form>` in HTML |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |

#### `generic` role

A nameless container [element](https://dom.spec.whatwg.org/#concept-element) that has no semantic meaning on its own.

The `generic` role is intended for use as the implicit role of generic elements in host languages (such as HTML `div` or `span`), so is primarily for implementors of user agents. Authors *SHOULD NOT* use this role in content. Authors *MAY* use [`presentation`](https://www.w3.org/TR/wai-aria-1.3/#presentation) or [`none`](https://www.w3.org/TR/wai-aria-1.3/#none) to remove implicit accessibility semantics, or a semantic container role such as [`group`](https://www.w3.org/TR/wai-aria-1.3/#group) to semantically group descendants in a named container.

Like an element with role [`presentation`](https://www.w3.org/TR/wai-aria-1.3/#presentation), an element with role `generic` can provide a limited number of accessible states and properties for its descendants, such as [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) attributes.

However, unlike elements with role `presentation`, user agents expose `generic` elements in [accessibility APIs](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-api) when permitted accessibility attributes have been specified. User agents *MAY* otherwise ignore `generic` elements if such permitted attributes have not been specified.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`structure`](https://www.w3.org/TR/wai-aria-1.3/#structure) |
| Related Concepts: | HTML `div`, HTML `span` |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) |
| Prohibited States and Properties: | [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | prohibited |

#### `grid` role

A composite [`widget`](https://www.w3.org/TR/wai-aria-1.3/#widget) containing a collection of one or more rows with one or more cells where some or all cells in the grid are [focusable](https://www.w3.org/TR/wai-aria-1.3/#dfn-focusable) by using methods of two-dimensional navigation, such as directional arrow keys.

The `grid` role does not imply a specific visual, e.g., tabular, presentation. It describes [relationships](https://www.w3.org/TR/wai-aria-1.3/#dfn-relationship) among [elements](https://dom.spec.whatwg.org/#concept-element). It can be used for purposes as simple as grouping a collection of checkboxes or navigation links or as complex as creating a full-featured spreadsheet application.

The cell elements of a `grid` have role [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell). Authors *MAY* designate a cell as a row or column header by using either the [`rowheader`](https://www.w3.org/TR/wai-aria-1.3/#rowheader) or [`columnheader`](https://www.w3.org/TR/wai-aria-1.3/#columnheader) [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) in lieu of the [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell) role. Authors *MUST* ensure elements with role [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell), [`columnheader`](https://www.w3.org/TR/wai-aria-1.3/#columnheader), or [`rowheader`](https://www.w3.org/TR/wai-aria-1.3/#rowheader) are [accessibility children](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) of elements with role [`row`](https://www.w3.org/TR/wai-aria-1.3/#row), which are in turn are [accessibility children](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) of an element with role [`rowgroup`](https://www.w3.org/TR/wai-aria-1.3/#rowgroup), or `grid`.

To be [keyboard accessible](https://www.w3.org/TR/wai-aria-1.3/#dfn-keyboard-accessible), authors *MUST* manage focus of descendants of a `grid` as described in [Managing Focus](https://www.w3.org/TR/wai-aria-1.3/#managingfocus). When a user is navigating the `grid` content with a keyboard, authors *SHOULD* set focus as follows:

- If a [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell) contains a single interactive [`widget`](https://www.w3.org/TR/wai-aria-1.3/#widget) that will not consume arrow key presses when it receives focus, such as a [`checkbox`](https://www.w3.org/TR/wai-aria-1.3/#checkbox), [`button`](https://www.w3.org/TR/wai-aria-1.3/#button), or [`link`](https://www.w3.org/TR/wai-aria-1.3/#link), authors *MAY* set focus on the interactive element contained in that cell. This allows the contained widget to be directly operable.
- Otherwise, authors *SHOULD* ensure the element that receives focus is a [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell), [`rowheader`](https://www.w3.org/TR/wai-aria-1.3/#rowheader), or [`columnheader`](https://www.w3.org/TR/wai-aria-1.3/#columnheader) element.

Authors *SHOULD* provide a mechanism for changing to an interaction or edit mode that allows users to navigate and interact with content contained inside a focusable cell if that focusable cell contains any of the following:

- a widget that requires arrow keys to operate, e.g., a [`combobox`](https://www.w3.org/TR/wai-aria-1.3/#combobox) or [`radiogroup`](https://www.w3.org/TR/wai-aria-1.3/#radiogroup)
- multiple interactive elements
- editable content

For example, if a cell in a spreadsheet contains a [`combobox`](https://www.w3.org/TR/wai-aria-1.3/#combobox) or editable text, the `Enter` key might be used to activate a cell interaction or editing mode when that cell has focus so the directional arrow keys can be used to operate the contained [`combobox`](https://www.w3.org/TR/wai-aria-1.3/#combobox) or [`textbox`](https://www.w3.org/TR/wai-aria-1.3/#textbox). Depending on the implementation, pressing `Enter` again, `Tab`, `Escape`, or another key might switch the application back to the grid navigation mode.

Authors *MAY* use a [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell) to display the result of a formula, which could be editable by the user. In a spreadsheet application, for example, a [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell) might show a value calculated from a formula until the user activates the [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell) for editing when a [`textbox`](https://www.w3.org/TR/wai-aria-1.3/#textbox) appears in the [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell) containing the formula in an editable state.

If [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.3/#aria-readonly) is set on an element with role `grid`, [user agents](https://infra.spec.whatwg.org/#user-agent) *MUST* propagate the value to all [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell) elements that are [accessibility descendants](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-descendant) of that `grid` and expose the value in the accessibility API. An author *MAY* override the propagated value of [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.3/#aria-readonly) for an individual [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell) element.

In a `grid` that provides cell content editing functions, if the content of a focusable [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell) element is not editable, authors *MAY* set [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.3/#aria-readonly) to `true` on the `gridcell` element. However, the value of [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.3/#aria-readonly), whether specified for a `grid` or individual cells, only indicates whether the content contained in cells is editable. It does not represent availability of functions for navigating or manipulating the `grid` itself.

An unspecified value for [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.3/#aria-readonly) does not imply that a `grid` or a [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell) contains editable content. For example, if a `grid` presents a collection of elements that are not editable, such as a collection of [`link`](https://www.w3.org/TR/wai-aria-1.3/#link) elements representing dates in a datepicker, it is not necessary for the author to specify a value for [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.3/#aria-readonly).

Authors *MAY* indicate that a focusable [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell) is selectable as the object of an action with the [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected) attribute. If the `grid` allows multiple [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell)s to be selected, the author *SHOULD* set [`aria-multiselectable`](https://www.w3.org/TR/wai-aria-1.3/#aria-multiselectable) to `true` on the element with role `grid`.

Since WAI-ARIA can augment an element of the host language, a `grid` can reuse the elements and attributes of a native table, such as an HTML `table` element. For example, if an author applies the `grid` role to an HTML `table` element, the author does not need to apply the [`row`](https://www.w3.org/TR/wai-aria-1.3/#row) and [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell) roles to the descendant HTML `tr` and `td` elements because the [user agent](https://infra.spec.whatwg.org/#user-agent) will automatically make the appropriate translations. When the author is reusing a native host language table element and needs a [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell) element to span multiple rows or columns, the author *SHOULD* apply the appropriate host language attributes instead of WAI-ARIA [`aria-rowspan`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowspan) or [`aria-colspan`](https://www.w3.org/TR/wai-aria-1.3/#aria-colspan) properties.

Authors *SHOULD* provide an accessible name for a `grid`, which can be done with the [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) or [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) attribute. Authors *SHOULD* reference a visible label with [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) if a visible label is present for the `grid`.

See the [ARIA Authoring Practices Guide](https://www.w3.org/WAI/ARIA/apg/) for additional details on implementing grid design patterns.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`composite`](https://www.w3.org/TR/wai-aria-1.3/#composite) [`table`](https://www.w3.org/TR/wai-aria-1.3/#table) |
| Subclass Roles: | [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid) |
| Base Concept: | `<table>` in HTML |
| Allowed Accessibility Child Roles: | [`caption`](https://www.w3.org/TR/wai-aria-1.3/#caption) [`row`](https://www.w3.org/TR/wai-aria-1.3/#row) [`rowgroup`](https://www.w3.org/TR/wai-aria-1.3/#rowgroup) with [accessibility child](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) [`row`](https://www.w3.org/TR/wai-aria-1.3/#row) |
| Supported States and Properties: | [`aria-multiselectable`](https://www.w3.org/TR/wai-aria-1.3/#aria-multiselectable) [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.3/#aria-readonly) |
| Inherited States and Properties: | [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.3/#aria-activedescendant) [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-colcount`](https://www.w3.org/TR/wai-aria-1.3/#aria-colcount) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) [`aria-rowcount`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowcount) |
| Name From: | author |

#### `gridcell` role

A [`cell`](https://www.w3.org/TR/wai-aria-1.3/#cell) in a [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid) or [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid).

A `gridcell` can be [focusable](https://www.w3.org/TR/wai-aria-1.3/#dfn-focusable), editable, and selectable. A `gridcell` can have [relationships](https://www.w3.org/TR/wai-aria-1.3/#dfn-relationship) such as [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) to address the application of functional relationships.

If an author intends a `gridcell` to have a row header, column header, or both, and if the relevant headers cannot be determined from the DOM structure, authors *SHOULD* explicitly indicate which header cells are relevant to the `gridcell` by applying [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) on the `gridcell` and referencing [elements](https://dom.spec.whatwg.org/#concept-element) with [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) [`rowheader`](https://www.w3.org/TR/wai-aria-1.3/#rowheader) or [`columnheader`](https://www.w3.org/TR/wai-aria-1.3/#columnheader).

In a [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid), authors *MAY* define a `gridcell` as expandable by using the [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.3/#aria-expanded) attribute. If the [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.3/#aria-expanded) attribute is provided, it applies only to the individual cell. It is not a proxy for the container [`row`](https://www.w3.org/TR/wai-aria-1.3/#row), which also can be expanded. The main use case for providing this attribute on a `gridcell` is pivot table behavior.

Authors *MUST* ensure [elements](https://dom.spec.whatwg.org/#concept-element) with [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) gridcell are [accessibility children](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) of an element with the [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) [`row`](https://www.w3.org/TR/wai-aria-1.3/#row).

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`cell`](https://www.w3.org/TR/wai-aria-1.3/#cell) [`widget`](https://www.w3.org/TR/wai-aria-1.3/#widget) |
| Subclass Roles: | [`columnheader`](https://www.w3.org/TR/wai-aria-1.3/#columnheader) [`rowheader`](https://www.w3.org/TR/wai-aria-1.3/#rowheader) |
| Base Concept: | `<td>` in HTML |
| Required Accessibility Parent Roles: | [`row`](https://www.w3.org/TR/wai-aria-1.3/#row) |
| Supported States and Properties: | [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.3/#aria-expanded) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.3/#aria-readonly) [`aria-required`](https://www.w3.org/TR/wai-aria-1.3/#aria-required) [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-colindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-colindex) [`aria-colindextext`](https://www.w3.org/TR/wai-aria-1.3/#aria-colindextext) [`aria-colspan`](https://www.w3.org/TR/wai-aria-1.3/#aria-colspan) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) [`aria-rowindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowindex) [`aria-rowindextext`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowindextext) [`aria-rowspan`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowspan) |
| Name From: | contents author |

#### `group` role

A set of user interface [objects](https://www.w3.org/TR/wai-aria-1.3/#dfn-object) and information that is not intended to be included in a page summary or table of contents by [assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology).

Contrast with [`region`](https://www.w3.org/TR/wai-aria-1.3/#region), which is a grouping of user interface objects and information that will be included in a page summary or table of contents.

Authors *SHOULD* use a `group` to form a logical collection of items in a [widget](https://www.w3.org/TR/wai-aria-1.3/#dfn-widget), such as children in a tree widget forming a collection of siblings in a hierarchy. However, when a `group` is used in the context of a [`listbox`](https://www.w3.org/TR/wai-aria-1.3/#listbox), for example, authors *MUST* limit its children to [`option`](https://www.w3.org/TR/wai-aria-1.3/#option) elements. Therefore, proper handling of `group` by authors and assistive technologies is determined by the context in which it is provided.

Authors *MAY* nest `group` elements. If a section is significant enough to warrant inclusion in the web page's table of contents, the author *SHOULD* assign it a [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) of [`region`](https://www.w3.org/TR/wai-aria-1.3/#region) or a [standard landmark role](https://www.w3.org/TR/wai-aria-1.3/#landmark_roles).

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) |
| Subclass Roles: | [`row`](https://www.w3.org/TR/wai-aria-1.3/#row) [`select`](https://www.w3.org/TR/wai-aria-1.3/#select) [`toolbar`](https://www.w3.org/TR/wai-aria-1.3/#toolbar) |
| Related Concepts: | `<fieldset>` in HTML |
| Supported States and Properties: | [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.3/#aria-activedescendant) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |

#### `heading` role

A heading for a section of the page.

To ensure elements with a role of `heading` are organized into a logical outline, authors *MUST* use the [`aria-level`](https://www.w3.org/TR/wai-aria-1.3/#aria-level) attribute to indicate the proper nesting level.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`sectionhead`](https://www.w3.org/TR/wai-aria-1.3/#sectionhead) |
| Related Concepts: | `<h1>`, `<h2>`, `<h3>`, `<h4>`, `<h5>`, and `<h6>` in HTML |
| Required States and Properties: | [`aria-level`](https://www.w3.org/TR/wai-aria-1.3/#aria-level) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | contents author |
| Accessible Name Required: | True |

#### `image` role

A container for a collection of [elements](https://dom.spec.whatwg.org/#concept-element) that form an image. See synonym [`img`](https://www.w3.org/TR/wai-aria-1.3/#img).

An `img` can contain captions and descriptive text, as well as multiple image files that when viewed together give the impression of a single image. An `img` represents a single graphic within a document, whether or not it is formed by a collection of drawing [objects](https://www.w3.org/TR/wai-aria-1.3/#dfn-object). In order for an element with a [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) of `img` to be [perceivable](https://www.w3.org/TR/wai-aria-1.3/#dfn-perceivable), authors *MUST* provide the element with an [accessible name](https://www.w3.org/TR/accname-1.2/#dfn-accessible-name). This can be done using the [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) or [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) attribute.

Note

Note regarding the ARIA 1.3 `image` role.

The `image` role was added to ARIA in version 1.3 as a synonym of the ARIA 1.0 [`img`](https://www.w3.org/TR/wai-aria-1.3/#img) role. The `image` role improves syntactic consistency with the names of other roles, which are complete words or concatenations of complete words.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) |
| Related Concepts: | `<img>` in HTML |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |
| Accessible Name Required: | True |
| Children Presentational: | True |

#### `img` role

A container for a collection of [elements](https://dom.spec.whatwg.org/#concept-element) that form an image. See synonym [`image`](https://www.w3.org/TR/wai-aria-1.3/#image).

#### `input` abstract role

A generic type of [widget](https://www.w3.org/TR/wai-aria-1.3/#dfn-widget) that allows user input.

`input` is an [abstract role](https://www.w3.org/TR/wai-aria-1.3/#isAbstract) used for the ontology. Authors *MUST NOT* use `input` role in content.

| Characteristic | Value |
| --- | --- |
| Is Abstract: | True |
| Superclass Role: | [`widget`](https://www.w3.org/TR/wai-aria-1.3/#widget) |
| Subclass Roles: | [`checkbox`](https://www.w3.org/TR/wai-aria-1.3/#checkbox) [`combobox`](https://www.w3.org/TR/wai-aria-1.3/#combobox) [`option`](https://www.w3.org/TR/wai-aria-1.3/#option) [`radio`](https://www.w3.org/TR/wai-aria-1.3/#radio) [`slider`](https://www.w3.org/TR/wai-aria-1.3/#slider) [`spinbutton`](https://www.w3.org/TR/wai-aria-1.3/#spinbutton) [`textbox`](https://www.w3.org/TR/wai-aria-1.3/#textbox) |
| Supported States and Properties: | [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |

#### `insertion` role

An insertion contains content that is marked as added or content that is being suggested for addition. See related [`deletion`](https://www.w3.org/TR/wai-aria-1.3/#deletion).

Insertions are typically used to either mark differences between two versions of content or to designate content suggested for addition in scenarios where multiple people are revising content.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) |
| Related Concepts: | `<ins>` in HTML |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Prohibited States and Properties: | [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) |
| Name From: | prohibited |

#### `landmark` abstract role

A perceivable [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) containing content that is relevant to a specific, author-specified purpose and sufficiently important that users will likely want to be able to navigate to the section easily and to have it listed in a summary of the page. Such a page summary could be generated dynamically by a user agent or assistive technology.

`landmark` is an abstract role used for the ontology. Authors *MUST NOT* use `landmark` role in content.

Authors designate the purpose of the content by assigning a role that is a subclass of the landmark role and, when needed, by providing a brief, descriptive label.

Elements with a role that is a subclass of the landmark role are known as [landmark](https://www.w3.org/TR/wai-aria-1.3/#dfn-landmark) regions or navigational landmark regions.

[Assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) *SHOULD* enable users to quickly navigate to landmark regions. [user agents](https://infra.spec.whatwg.org/#user-agent) *MAY* enable users to quickly navigate to landmark regions.

| Characteristic | Value |
| --- | --- |
| Is Abstract: | True |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) |
| Subclass Roles: | [`banner`](https://www.w3.org/TR/wai-aria-1.3/#banner) [`complementary`](https://www.w3.org/TR/wai-aria-1.3/#complementary) [`contentinfo`](https://www.w3.org/TR/wai-aria-1.3/#contentinfo) [`form`](https://www.w3.org/TR/wai-aria-1.3/#form) [`main`](https://www.w3.org/TR/wai-aria-1.3/#main) [`navigation`](https://www.w3.org/TR/wai-aria-1.3/#navigation) [`region`](https://www.w3.org/TR/wai-aria-1.3/#region) [`search`](https://www.w3.org/TR/wai-aria-1.3/#search) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |

#### `link` role

An interactive reference to an internal or external resource that, when activated, causes the user agent to navigate to that resource. See related [`button`](https://www.w3.org/TR/wai-aria-1.3/#button).

If this is a native link in the host language (such as an HTML anchor with an `href` value), activating the link causes the [user agent](https://infra.spec.whatwg.org/#user-agent) to navigate to that resource. If this is a simulated link, the author is responsible for managing navigation.

Note

If pressing the link triggers an action but does not change browser focus or page location, authors are advised to consider using the [`button`](https://www.w3.org/TR/wai-aria-1.3/#button) role instead of the `link` role.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`command`](https://www.w3.org/TR/wai-aria-1.3/#command) |
| Related Concepts: | `<a>` in HTML `<link>` in HTML |
| Supported States and Properties: | [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.3/#aria-expanded) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | contents author |
| Accessible Name Required: | True |

#### `list` role

A [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) containing [`listitem`](https://www.w3.org/TR/wai-aria-1.3/#listitem) elements. See related [`listbox`](https://www.w3.org/TR/wai-aria-1.3/#listbox).

Lists contain children whose [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) is [`listitem`](https://www.w3.org/TR/wai-aria-1.3/#listitem).

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) |
| Subclass Roles: | [`directory`](https://www.w3.org/TR/wai-aria-1.3/#directory) [`feed`](https://www.w3.org/TR/wai-aria-1.3/#feed) |
| Base Concept: | `<ol>` in HTML `<ul>` in HTML |
| Allowed Accessibility Child Roles: | [`listitem`](https://www.w3.org/TR/wai-aria-1.3/#listitem) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |

#### `listbox` role

A [widget](https://www.w3.org/TR/wai-aria-1.3/#dfn-widget) that allows the user to select one or more items from a list of choices. See related [`combobox`](https://www.w3.org/TR/wai-aria-1.3/#combobox) and [`list`](https://www.w3.org/TR/wai-aria-1.3/#list).

Items within the list are static and, unlike standard HTML `select` [elements](https://dom.spec.whatwg.org/#concept-element), can contain images. List boxes contain children whose [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) is [`option`](https://www.w3.org/TR/wai-aria-1.3/#option) or elements whose [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) is [`group`](https://www.w3.org/TR/wai-aria-1.3/#group) which in turn contain children whose [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) is [`option`](https://www.w3.org/TR/wai-aria-1.3/#option).

To be [keyboard accessible](https://www.w3.org/TR/wai-aria-1.3/#dfn-keyboard-accessible), authors *MUST* manage focus of [`option`](https://www.w3.org/TR/wai-aria-1.3/#option) descendants for all instances of this [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role), as described in [Managing Focus](https://www.w3.org/TR/wai-aria-1.3/#managingfocus).

Elements with the role `listbox` have an implicit [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.3/#aria-orientation) value of `vertical`.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`select`](https://www.w3.org/TR/wai-aria-1.3/#select) |
| Related Concepts: | [`list`](https://www.w3.org/TR/wai-aria-1.3/#list) `<select>` in HTML |
| Allowed Accessibility Child Roles: | [`group`](https://www.w3.org/TR/wai-aria-1.3/#group) with [accessibility child](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) [`option`](https://www.w3.org/TR/wai-aria-1.3/#option) [`option`](https://www.w3.org/TR/wai-aria-1.3/#option) |
| Supported States and Properties: | [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) [`aria-multiselectable`](https://www.w3.org/TR/wai-aria-1.3/#aria-multiselectable) [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.3/#aria-readonly) [`aria-required`](https://www.w3.org/TR/wai-aria-1.3/#aria-required) |
| Inherited States and Properties: | [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.3/#aria-activedescendant) [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.3/#aria-orientation) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |
| Accessible Name Required: | True |
| Implicit Value for Role: | Default for [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.3/#aria-orientation) is `vertical`. |

#### `listitem` role

A single item in a list or directory.

Authors *MUST* ensure [elements](https://dom.spec.whatwg.org/#concept-element) whose [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) is `listitem` are [accessibility children](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) of an [element](https://dom.spec.whatwg.org/#concept-element) whose [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) is [`list`](https://www.w3.org/TR/wai-aria-1.3/#list).

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) |
| Subclass Roles: | [`treeitem`](https://www.w3.org/TR/wai-aria-1.3/#treeitem) |
| Base Concept: | `<li>` in HTML |
| Required Accessibility Parent Roles: | [`directory`](https://www.w3.org/TR/wai-aria-1.3/#directory) [`list`](https://www.w3.org/TR/wai-aria-1.3/#list) |
| Supported States and Properties: | [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.3/#aria-posinset) [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.3/#aria-setsize) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |

#### `log` role

A type of [live region](https://www.w3.org/TR/wai-aria-1.3/#dfn-live-region) where new information is added in meaningful order and old information can disappear.

Examples include chat logs, messaging history, game log, or an error log. In contrast to other live regions, in this [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) there is a [relationship](https://www.w3.org/TR/wai-aria-1.3/#dfn-relationship) between the arrival of new items in the log and the reading order. The log contains a meaningful sequence and new information is added only to the end of the log, not at arbitrary points.

Elements with the role `log` have an implicit [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) value of `polite`.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |
| Implicit Value for Role: | Default for [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) is `polite`. |

#### `main` role

A [`landmark`](https://www.w3.org/TR/wai-aria-1.3/#landmark) containing the main content of a document.

This marks the content that is directly related to or expands upon the central topic of the document. The `main` [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) is a non-obtrusive alternative for "skip to main content" links, where the navigation option to go to the main content (or other [landmarks](https://www.w3.org/TR/wai-aria-1.3/#dfn-landmark)) is provided by [assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology), or by a [user agent](https://infra.spec.whatwg.org/#user-agent) or browser extension, through a keyboard shortcut or UI feature such as a side panel or dialog.

[Assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) *SHOULD* enable users to quickly navigate to elements with role `main`. [user agents](https://infra.spec.whatwg.org/#user-agent) *SHOULD* treat elements with role `main` as navigational [landmarks](https://www.w3.org/TR/wai-aria-1.3/#dfn-landmark). [user agents](https://infra.spec.whatwg.org/#user-agent) *MAY* enable users to quickly navigate to elements with role `main`.

The author *SHOULD* mark no more than one [element](https://dom.spec.whatwg.org/#concept-element) on a page with the `main` role.

Note

Because `document` and `application` elements can be nested in the DOM, they can have multiple `main` elements as DOM descendants, assuming each of those is associated with different document nodes, either by a DOM nesting (e.g., [`document`](https://www.w3.org/TR/wai-aria-1.3/#document) within [`document`](https://www.w3.org/TR/wai-aria-1.3/#document)) or by use of the [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) attribute.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`landmark`](https://www.w3.org/TR/wai-aria-1.3/#landmark) |
| Related Concepts: | `<main>` in HTML |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |

#### `mark` role

Content which is marked or highlighted for reference or notation purposes, due to the content's relevance in the enclosing context.

Example uses for `mark` include:

- Highlighting text in a quotation which is of special interest but is not marked in the original source material, comparable to using a highlighter pen to mark passages of a print article.
- Indicating portions of the content that are relevant to the user's current activity, such as highlighting text matches found by a search feature.

Authors *SHOULD NOT* use `mark` for purely decorative styling such as syntax highlighting.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) |
| Related Concepts: | `<mark>` in HTML |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Prohibited States and Properties: | [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) |
| Name From: | prohibited |

#### `marquee` role

A section of content where non-essential information changes frequently.

Common usages of `marquee` include stock tickers and ad banners.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |

#### `math` role

Content that represents a mathematical expression.

Content with the role `math` is intended to be marked up in an accessible format such as [MathML](https://www.w3.org/TR/MathML3/) [[MathML3](https://www.w3.org/TR/wai-aria-1.3/#bib-mathml3)], or with another type of textual representation such as TeX or LaTeX, which can be converted to an accessible format by native browser implementations or a polyfill library.

While it is not ideal to use an image of a mathematical expression, there exists a significant amount of legacy content where images are used to represent mathematical expressions. Authors *SHOULD* ensure that images of math are labeled by text that describes the mathematical expression as it might be spoken.

Note

Browsers that support native implementations of MathML are able to provide a more robust, accessible math experience than can be accomplished with plain text approximations of math. Some rendering engines have close integration with screen readers that allow spacial touch exploration of the formula and refreshable braille display output in the [Nemeth Braille](https://www.w3.org/TR/wai-aria-1.3/#dfn-nemeth-braille) format. This level of integration is not supported with images of mathematical formulas, even if the author provides a plain text approximation.

At the time of this writing, some mainstream browsers do not support MathML natively, and must be retrofit using a JavaScript polyfill library. When authoring math content, use native MathML wherever possible, and test thoroughly. Use a polyfill library or provide a fallback image with a text alternative approximation if necessary.

#### MathML Example with Embedded TeX Annotation

```
<!-- Note: Use a JavaScript polyfill library to ensure
     this renders in user agents that do not support MathML. -->
<!-- The math element has an implicit role="math". -->
<math xmlns="http://www.w3.org/1998/Math/MathML">
  <mrow>
    <mi>x</mi>
    <mo>=</mo>
    <mfrac>
      <mrow>
        <mo form="prefix">−</mo>
        <mi>b</mi>
        <mo>±</mo>
        <msqrt>
          <msup>
            <mi>b</mi>
            <mn>2</mn>
          </msup>
          <mo>−</mo>
          <mn>4</mn>
          <mo>&#x2062;<!-- &InvisibleTimes; --></mo>
          <mi>a</mi>
          <mo>&#x2062;<!-- &InvisibleTimes; --></mo>
          <mi>c</mi>
        </msqrt>
      </mrow>
      <mrow>
        <mn>2</mn>
        <mo>&#x2062;<!-- &InvisibleTimes; --></mo>
        <mi>a</mi>
      </mrow>
    </mfrac>
  </mrow>
  <annotation encoding="TeX">
    x=\frac{-b\pm\sqrt{b^2-4ac}}{2a}
  </annotation>
</math>
```

#### Plain HTML or Polyfill DOM Result of the MathML Quadratic Formula

If a rendering engine does not support a native math format such as MathML, authors *MAY* use JavaScript to downgrade the content to a format the browser can display, such as this HTML image using a data URI and plain text alternative.

```
<img role="math" src="..." alt="x=⟮−b±√⟮b²−4ac⟯⟯÷2a">
```

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |

#### `menu` role

A type of [widget](https://www.w3.org/TR/wai-aria-1.3/#dfn-widget) that offers a list of choices to the user.

A menu is a container, generally rendered as a popup or overlay, for a set of menu items that can be invoked to perform an action or function. The function is almost always closely related or directly related to the element that the user activated to invoke the menu. Activating a menu item both performs the associated function of the menu item, and results in the automatic dismissal of the menu.

The `menu` [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) is appropriate when a set of menu items is presented in a manner similar to a popup menu. For instance, a menu could be used to represent a context menu for its invoking element, or it would be used to render sub-menus for items of a [`menubar`](https://www.w3.org/TR/wai-aria-1.3/#menubar) or another `menu` popup.

To be [keyboard accessible](https://www.w3.org/TR/wai-aria-1.3/#dfn-keyboard-accessible), authors *MUST* manage focus of descendants for all instances of this [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role), as described in [Managing Focus](https://www.w3.org/TR/wai-aria-1.3/#managingfocus).

Elements with the role `menu` have an implicit [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.3/#aria-orientation) value of `vertical`.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`select`](https://www.w3.org/TR/wai-aria-1.3/#select) |
| Subclass Roles: | [`menubar`](https://www.w3.org/TR/wai-aria-1.3/#menubar) |
| Related Concepts: | [`list`](https://www.w3.org/TR/wai-aria-1.3/#list) |
| Allowed Accessibility Child Roles: | [`group`](https://www.w3.org/TR/wai-aria-1.3/#group) with [accessibility child](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) [`menuitem`](https://www.w3.org/TR/wai-aria-1.3/#menuitem) [`group`](https://www.w3.org/TR/wai-aria-1.3/#group) with [accessibility child](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) [`menuitemradio`](https://www.w3.org/TR/wai-aria-1.3/#menuitemradio) [`group`](https://www.w3.org/TR/wai-aria-1.3/#group) with [accessibility child](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) [`menuitemcheckbox`](https://www.w3.org/TR/wai-aria-1.3/#menuitemcheckbox) [`menuitem`](https://www.w3.org/TR/wai-aria-1.3/#menuitem) [`menuitemcheckbox`](https://www.w3.org/TR/wai-aria-1.3/#menuitemcheckbox) [`menuitemradio`](https://www.w3.org/TR/wai-aria-1.3/#menuitemradio) [`separator`](https://www.w3.org/TR/wai-aria-1.3/#separator) |
| Inherited States and Properties: | [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.3/#aria-activedescendant) [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.3/#aria-orientation) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |
| Implicit Value for Role: | Default for [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.3/#aria-orientation) is `vertical`. |

#### `menubar` role

A presentation of [`menu`](https://www.w3.org/TR/wai-aria-1.3/#menu) that usually remains visible and is usually presented horizontally.

The `menubar` [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) is used to create a menu bar similar to those found in Windows, Mac, and Gnome desktop applications. A menu bar is used to create a consistent set of frequently used commands. Authors *SHOULD* ensure that `menubar` interaction is similar to the typical menu bar interaction in a desktop graphical user interface.

To be [keyboard accessible](https://www.w3.org/TR/wai-aria-1.3/#dfn-keyboard-accessible), authors *MUST* manage focus of descendants for all instances of this [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role), as described in [Managing Focus](https://www.w3.org/TR/wai-aria-1.3/#managingfocus).

Elements with the role `menubar` have an implicit [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.3/#aria-orientation) value of `horizontal`.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`menu`](https://www.w3.org/TR/wai-aria-1.3/#menu) |
| Related Concepts: | [`toolbar`](https://www.w3.org/TR/wai-aria-1.3/#toolbar) |
| Allowed Accessibility Child Roles: | [`group`](https://www.w3.org/TR/wai-aria-1.3/#group) with [accessibility child](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) [`menuitem`](https://www.w3.org/TR/wai-aria-1.3/#menuitem) [`group`](https://www.w3.org/TR/wai-aria-1.3/#group) with [accessibility child](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) [`menuitemradio`](https://www.w3.org/TR/wai-aria-1.3/#menuitemradio) [`group`](https://www.w3.org/TR/wai-aria-1.3/#group) with [accessibility child](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) [`menuitemcheckbox`](https://www.w3.org/TR/wai-aria-1.3/#menuitemcheckbox) [`menuitem`](https://www.w3.org/TR/wai-aria-1.3/#menuitem) [`menuitemcheckbox`](https://www.w3.org/TR/wai-aria-1.3/#menuitemcheckbox) [`menuitemradio`](https://www.w3.org/TR/wai-aria-1.3/#menuitemradio) [`separator`](https://www.w3.org/TR/wai-aria-1.3/#separator) |
| Inherited States and Properties: | [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.3/#aria-activedescendant) [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.3/#aria-orientation) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |
| Implicit Value for Role: | Default for [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.3/#aria-orientation) is `horizontal`. |

#### `menuitem` role

An option in a set of choices contained by a [`menu`](https://www.w3.org/TR/wai-aria-1.3/#menu) or [`menubar`](https://www.w3.org/TR/wai-aria-1.3/#menubar).

Authors *MUST* ensure [elements](https://dom.spec.whatwg.org/#concept-element) with [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) `menuitem` are [accessibility children](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) of an element with role [`menu`](https://www.w3.org/TR/wai-aria-1.3/#menu), [`menubar`](https://www.w3.org/TR/wai-aria-1.3/#menubar), or an element with role [`group`](https://www.w3.org/TR/wai-aria-1.3/#group) that is an [accessibility child](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) of an element with role [`menu`](https://www.w3.org/TR/wai-aria-1.3/#menu) or [`menubar`](https://www.w3.org/TR/wai-aria-1.3/#menubar).

Authors *MAY* disable a menu item with the [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) attribute. If the menu item has its [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) attribute set to `true`, it indicates that the menu item can be used to launch a sub-level menu, and authors *SHOULD* display a new sub-level menu when the menu item is activated.

In order to identify that they are related [widgets](https://www.w3.org/TR/wai-aria-1.3/#dfn-widget), authors *MUST* ensure that menu items are [accessibility descendants](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-descendant) of an element with role [`menu`](https://www.w3.org/TR/wai-aria-1.3/#menu) or [`menubar`](https://www.w3.org/TR/wai-aria-1.3/#menubar). Authors *MAY* separate menu items into sets by use of a [`separator`](https://www.w3.org/TR/wai-aria-1.3/#separator) or an element with an equivalent role from the native markup language.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`command`](https://www.w3.org/TR/wai-aria-1.3/#command) |
| Subclass Roles: | [`menuitemcheckbox`](https://www.w3.org/TR/wai-aria-1.3/#menuitemcheckbox) [`menuitemradio`](https://www.w3.org/TR/wai-aria-1.3/#menuitemradio) |
| Related Concepts: | [`listitem`](https://www.w3.org/TR/wai-aria-1.3/#listitem) [`option`](https://www.w3.org/TR/wai-aria-1.3/#option) |
| Required Accessibility Parent Roles: | [`menu`](https://www.w3.org/TR/wai-aria-1.3/#menu) [`menubar`](https://www.w3.org/TR/wai-aria-1.3/#menubar) [`group`](https://www.w3.org/TR/wai-aria-1.3/#group) with [accessibility parent](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-parent) [`menu`](https://www.w3.org/TR/wai-aria-1.3/#menu) [`group`](https://www.w3.org/TR/wai-aria-1.3/#group) with [accessibility parent](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-parent) [`menubar`](https://www.w3.org/TR/wai-aria-1.3/#menubar) |
| Supported States and Properties: | [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.3/#aria-expanded) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.3/#aria-posinset) [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.3/#aria-setsize) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | contents author |
| Accessible Name Required: | True |

#### `menuitemcheckbox` role

A [`menuitem`](https://www.w3.org/TR/wai-aria-1.3/#menuitem) with a checkable state whose possible values are `true`, `false`, or `mixed`.

Authors *MUST* ensure [elements](https://dom.spec.whatwg.org/#concept-element) with [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) `menuitemcheckbox` are [accessibility children](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) of an element with role [`menu`](https://www.w3.org/TR/wai-aria-1.3/#menu), [`menubar`](https://www.w3.org/TR/wai-aria-1.3/#menubar), or an element with role [`group`](https://www.w3.org/TR/wai-aria-1.3/#group) that is an [accessibility child](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) of an element with role [`menu`](https://www.w3.org/TR/wai-aria-1.3/#menu) or [`menubar`](https://www.w3.org/TR/wai-aria-1.3/#menubar).

The [`aria-checked`](https://www.w3.org/TR/wai-aria-1.3/#aria-checked) [attribute](https://dom.spec.whatwg.org/#concept-attribute) of a `menuitemcheckbox` indicates whether the menu item is checked (`true`), unchecked (`false`), or represents a sub-level menu of other menu items that have a mixture of checked and unchecked values (`mixed`).

In order to identify that they are related [widgets](https://www.w3.org/TR/wai-aria-1.3/#dfn-widget), authors *MUST* ensure that menu item checkboxes are the [accessibility descendants](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-descendant) of an element with role [`menu`](https://www.w3.org/TR/wai-aria-1.3/#menu) or [`menubar`](https://www.w3.org/TR/wai-aria-1.3/#menubar). Authors *MAY* separate menu items into sets by use of a [`separator`](https://www.w3.org/TR/wai-aria-1.3/#separator) or an element with an equivalent role from the native markup language.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`menuitem`](https://www.w3.org/TR/wai-aria-1.3/#menuitem) |
| Related Concepts: | [`menuitemradio`](https://www.w3.org/TR/wai-aria-1.3/#menuitemradio) |
| Required Accessibility Parent Roles: | [`menu`](https://www.w3.org/TR/wai-aria-1.3/#menu) [`menubar`](https://www.w3.org/TR/wai-aria-1.3/#menubar) [`group`](https://www.w3.org/TR/wai-aria-1.3/#group) with [accessibility parent](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-parent) [`menu`](https://www.w3.org/TR/wai-aria-1.3/#menu) [`group`](https://www.w3.org/TR/wai-aria-1.3/#group) with [accessibility parent](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-parent) [`menubar`](https://www.w3.org/TR/wai-aria-1.3/#menubar) |
| Required States and Properties: | [`aria-checked`](https://www.w3.org/TR/wai-aria-1.3/#aria-checked) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.3/#aria-expanded) (state) [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.3/#aria-posinset) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.3/#aria-setsize) |
| Name From: | contents author |
| Accessible Name Required: | True |
| Children Presentational: | True |

#### `menuitemradio` role

A checkable [`menuitem`](https://www.w3.org/TR/wai-aria-1.3/#menuitem) in a set of elements with the same role, only one of which can be checked at a time.

Authors *MUST* ensure [elements](https://dom.spec.whatwg.org/#concept-element) with [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) `menuitemradio` are [accessibility children](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) of an element with role [`menu`](https://www.w3.org/TR/wai-aria-1.3/#menu), [`menubar`](https://www.w3.org/TR/wai-aria-1.3/#menubar), or an element with role [`group`](https://www.w3.org/TR/wai-aria-1.3/#group) that is an [accessibility child](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) of an element with role [`menu`](https://www.w3.org/TR/wai-aria-1.3/#menu) or [`menubar`](https://www.w3.org/TR/wai-aria-1.3/#menubar).

Authors *SHOULD* enforce that only one `menuitemradio` in a group can be checked at the same time. When one item in the group is checked, the previously checked item becomes unchecked (its [`aria-checked`](https://www.w3.org/TR/wai-aria-1.3/#aria-checked) [attribute](https://dom.spec.whatwg.org/#concept-attribute) becomes `false`).

In order to identify that they are related [widgets](https://www.w3.org/TR/wai-aria-1.3/#dfn-widget), authors *MUST* ensure that menu item radios are [accessibility descendants](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-descendant) of an element with role [`menu`](https://www.w3.org/TR/wai-aria-1.3/#menu) or [`menubar`](https://www.w3.org/TR/wai-aria-1.3/#menubar).

If a [`menu`](https://www.w3.org/TR/wai-aria-1.3/#menu) or [`menubar`](https://www.w3.org/TR/wai-aria-1.3/#menubar) contains more than one group of `menuitemradio` elements, or if the menu contains one group and other, unrelated menu items, authors *SHOULD* contain each set of related `menuitemradio` elements in an element using the [`group`](https://www.w3.org/TR/wai-aria-1.3/#group) role. Authors *MAY* also delimit the group from other menu items with an element using the [`separator`](https://www.w3.org/TR/wai-aria-1.3/#separator) role, or an element with an equivalent role from the native markup language.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`menuitem`](https://www.w3.org/TR/wai-aria-1.3/#menuitem) |
| Related Concepts: | [`menuitemcheckbox`](https://www.w3.org/TR/wai-aria-1.3/#menuitemcheckbox) |
| Required Accessibility Parent Roles: | [`menu`](https://www.w3.org/TR/wai-aria-1.3/#menu) [`menubar`](https://www.w3.org/TR/wai-aria-1.3/#menubar) [`group`](https://www.w3.org/TR/wai-aria-1.3/#group) with [accessibility parent](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-parent) [`menu`](https://www.w3.org/TR/wai-aria-1.3/#menu) [`group`](https://www.w3.org/TR/wai-aria-1.3/#group) with [accessibility parent](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-parent) [`menubar`](https://www.w3.org/TR/wai-aria-1.3/#menubar) |
| Required States and Properties: | [`aria-checked`](https://www.w3.org/TR/wai-aria-1.3/#aria-checked) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.3/#aria-expanded) (state) [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.3/#aria-posinset) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.3/#aria-setsize) |
| Name From: | contents author |
| Accessible Name Required: | True |
| Children Presentational: | True |

#### `meter` role

An [element](https://dom.spec.whatwg.org/#concept-element) that represents a scalar measurement within a known range, or a fractional value. See related [`progressbar`](https://www.w3.org/TR/wai-aria-1.3/#progressbar).

Authors *MAY* set [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemin) and [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemax) to indicate the minimum and maximum values for the `meter`. Otherwise, their implicit values follow the same rules as `<input type="range">` in HTML:

- If `aria-valuemin` is missing or not a [number](https://www.w3.org/TR/wai-aria-1.3/#valuetype_number), it defaults to 0 (zero).
- If `aria-valuemax` is missing or not a [number](https://www.w3.org/TR/wai-aria-1.3/#valuetype_number), it defaults to 100.

The value of [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuenow) *MUST NOT* fall below or exceed the computed values of `aria-valuemin` and `aria-valuemax`, respectively.

Authors *SHOULD NOT* use the `meter` role to indicate progress; the [`progressbar`](https://www.w3.org/TR/wai-aria-1.3/#progressbar) role exists to address that need.

Note

Presently, there are no WAI-ARIA properties corresponding to the `low`, `optimum`, and `high` attributes supported on the `<meter>` element in HTML. The addition of these properties will be considered for ARIA version 1.3.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`range`](https://www.w3.org/TR/wai-aria-1.3/#range) |
| Related Concepts: | `<meter>` in HTML |
| Required States and Properties: | [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuenow) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemax) [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemin) [`aria-valuetext`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuetext) |
| Name From: | author |
| Accessible Name Required: | True |
| Children Presentational: | True |
| Implicit Value for Role: | Default for [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemin) is `0`. Default for [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemax) is `100`. |

#### `navigation` role

A [`landmark`](https://www.w3.org/TR/wai-aria-1.3/#landmark) containing a collection of navigational [elements](https://dom.spec.whatwg.org/#concept-element) (usually links) for navigating the document or related documents.

[Assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) *SHOULD* enable users to quickly navigate to elements with role `navigation`. [user agents](https://infra.spec.whatwg.org/#user-agent) *SHOULD* treat elements with role `navigation` as navigational [landmarks](https://www.w3.org/TR/wai-aria-1.3/#dfn-landmark). [user agents](https://infra.spec.whatwg.org/#user-agent) *MAY* enable users to quickly navigate to elements with role `navigation`.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`landmark`](https://www.w3.org/TR/wai-aria-1.3/#landmark) |
| Related Concepts: | `<nav>` in HTML |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |

#### `none` role

An [element](https://dom.spec.whatwg.org/#concept-element) whose implicit native role semantics will not be mapped to the [accessibility API](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-api). See synonym [`presentation`](https://www.w3.org/TR/wai-aria-1.3/#presentation).

Note

Note regarding the ARIA 1.1 [`none`](https://www.w3.org/TR/wai-aria-1.3/#none) role.

In ARIA 1.1, the working group introduced [`none`](https://www.w3.org/TR/wai-aria-1.3/#none) as a synonym to the `presentation` role, due to author confusion surrounding the intended meaning of the word "presentation" or "presentational." Many individuals erroneously consider `role="presentation"` to be synonymous with `aria-hidden="true"`, and we believe `role="none"` conveys the actual meaning more unambiguously.

The intended use is when an element is used to change the look of the page but does not have all the functional, interactive, or structural relevance implied by the element type, or can be used to provide for an accessible fallback in older browsers that do not support WAI-ARIA.

Example use cases:

- An element whose content is completely presentational (like a spacer image, decorative graphic, or clearing element);
- An image that is in a container with the [`img`](https://www.w3.org/TR/wai-aria-1.3/#img) [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) and where the full text alternative is available and is marked up with [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) and (if needed) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby);
- An element used as an additional markup "hook" for CSS; or
- A layout table and/or any of its associated rows, cells, etc.

For any element with a role of [`none`](https://www.w3.org/TR/wai-aria-1.3/#none)/[`presentation`](https://www.w3.org/TR/wai-aria-1.3/#presentation) and which is not [focusable](https://www.w3.org/TR/wai-aria-1.3/#dfn-focusable), the user agent *MUST NOT* expose the implicit native semantics of the element (the role and its states and properties) to accessibility APIs. However, the user agent *MUST* expose content and descendant elements that do not have an explicit or inherited role of [`none`](https://www.w3.org/TR/wai-aria-1.3/#none)/[`presentation`](https://www.w3.org/TR/wai-aria-1.3/#presentation). Thus, the [`none`](https://www.w3.org/TR/wai-aria-1.3/#none)/[`presentation`](https://www.w3.org/TR/wai-aria-1.3/#presentation) role causes a given element to be treated as having no role or to be removed from the [accessibility tree](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-tree), but does not cause the content contained within the element to be removed from the accessibility tree.

For example, the following two markup snippets will be exposed similarly to an accessibility API.

```
<!-- 1. role="none" negates the implicit 'heading' role semantics but does not affect the contents, including the nested hyperlink. -->
<h1 role="none"> Sample Content <a href="...">let's go!</a> </h1>

<!-- 2. A span has an implicit 'generic' role and no other attributes important to accessibility, so only its content is exposed, including the hyperlink. -->
<span> Sample Content <a href="...">let's go!</a> </span>
```

In HTML, the `<img>` [element](https://dom.spec.whatwg.org/#concept-element) is treated as a single entity regardless of the type of image file. Consequently, using `role="none"` or `role="presentation"` on an HTML `img` is equivalent to using `aria-hidden="true"`. In order to make the image contents accessible, authors can embed the object using an `<object>` or `<iframe>` [element](https://dom.spec.whatwg.org/#concept-element), or use inline SVG code, and follow the accessibility guidelines for the image content.

Authors *SHOULD NOT* provide a non-empty text alternative when the `none`/`presentation` role is applied to an image.

In the following code sample, the containing [`img`](https://www.w3.org/TR/wai-aria-1.3/#img) and is appropriately labeled by the caption paragraph. In this example the `img` element can be marked as [`none`](https://www.w3.org/TR/wai-aria-1.3/#none)/[`presentation`](https://www.w3.org/TR/wai-aria-1.3/#presentation) because the role and the text alternatives are provided by the containing element.

```
<div role="img" aria-labelledby="caption">
  <img src="example.png" role="none" alt="">
  <p id="caption">A visible text caption labeling the image.</p>
</div>
```

In the following code sample, because the anchor (HTML `a` element) is acting as the treeitem, the list item (HTML `li` element) is assigned an explicit WAI-ARIA role of [`none`](https://www.w3.org/TR/wai-aria-1.3/#none)/[`presentation`](https://www.w3.org/TR/wai-aria-1.3/#presentation) to override the user agent's implicit native semantics for list items.

```
<ul role="tree">
  <li role="none">
	<a role="treeitem" aria-expanded="true">An expanded tree node</a>
  </li>
  …
</ul>
```

##### Presentational Role Inheritance

The [`none`](https://www.w3.org/TR/wai-aria-1.3/#none)/[`presentation`](https://www.w3.org/TR/wai-aria-1.3/#presentation) role is used on an element that has implicit native semantics, meaning that there is a default accessibility API role for the element. Some elements are only complete when additional descendant elements are provided. For example, in HTML, table elements (matching the [`table`](https://www.w3.org/TR/wai-aria-1.3/#table) role) require `tr` descendants (which have an implicit [`row`](https://www.w3.org/TR/wai-aria-1.3/#row) [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role)), which in turn require `th` or `td` children (the [`columnheader`](https://www.w3.org/TR/wai-aria-1.3/#columnheader) or [`rowheader`](https://www.w3.org/TR/wai-aria-1.3/#rowheader) and [`cell`](https://www.w3.org/TR/wai-aria-1.3/#cell) roles, respectively). Similarly, lists require list item children. The descendant elements that complete the semantics of an element are described in WAI-ARIA as [Allowed Accessibility Child Roles](https://www.w3.org/TR/wai-aria-1.3/#mustContain).

When an explicit or inherited role of [`none`](https://www.w3.org/TR/wai-aria-1.3/#none)/[`presentation`](https://www.w3.org/TR/wai-aria-1.3/#presentation) is applied to an element with the implicit semantic of a WAI-ARIA role that has [Allowed Accessibility Child Roles](https://www.w3.org/TR/wai-aria-1.3/#mustContain), in addition to the element with the explicit role of [`none`](https://www.w3.org/TR/wai-aria-1.3/#none)/[`presentation`](https://www.w3.org/TR/wai-aria-1.3/#presentation), the user agent *MUST* apply an inherited role of [`none`](https://www.w3.org/TR/wai-aria-1.3/#none) to any [accessibility descendants](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-descendant) that do not have an explicit role defined. Also, when an explicit or inherited role of [`none`](https://www.w3.org/TR/wai-aria-1.3/#none)/[`presentation`](https://www.w3.org/TR/wai-aria-1.3/#presentation) is applied to a host language element which has specifically allowed children as defined by the host language specification, in addition to the element with the explicit role of [`none`](https://www.w3.org/TR/wai-aria-1.3/#none)/[`presentation`](https://www.w3.org/TR/wai-aria-1.3/#presentation), the user agent *MUST* apply an inherited role of [`none`](https://www.w3.org/TR/wai-aria-1.3/#none) to any specifically allowed children that do not have an explicit role defined.

For any element with an explicit or inherited role of [`none`](https://www.w3.org/TR/wai-aria-1.3/#none)/[`presentation`](https://www.w3.org/TR/wai-aria-1.3/#presentation) and which is not focusable, user agents *MUST* ignore role-specific WAI-ARIA states and properties for that element. For example, in HTML, a `ul` or `ol` element with a role of [`none`](https://www.w3.org/TR/wai-aria-1.3/#none)/[`presentation`](https://www.w3.org/TR/wai-aria-1.3/#presentation) will have the implicit native semantics of its `li` elements removed because the [`list`](https://www.w3.org/TR/wai-aria-1.3/#list) role to which the `ul` or `ol` corresponds has an [Allowed Accessibility Child Role](https://www.w3.org/TR/wai-aria-1.3/#mustContain) of [`listitem`](https://www.w3.org/TR/wai-aria-1.3/#listitem). Likewise, the implicit native semantics of an HTML `table` element's `thead`/`tbody`/`tfoot`/`tr`/`th`/`td` descendants will also be removed, because the HTML specification indicates that these are required structural descendants of the `table` element.

Note

Only the implicit native semantics of elements that correspond to WAI-ARIA [Allowed Accessibility Child Roles](https://www.w3.org/TR/wai-aria-1.3/#mustContain) are removed. All other content remains intact, including nested tables or lists, unless those elements also have an explicit role of [`none`](https://www.w3.org/TR/wai-aria-1.3/#none)/[`presentation`](https://www.w3.org/TR/wai-aria-1.3/#presentation) specified.

For example, according to an accessibility API, the following markup elements might have identical or very similar role semantics (generic or none role) and identical content.

```
<!-- 1. [role="none"] negates the implicit 'list' and 'listitem' role semantics but does not affect the contents. -->
<ul role="none">
  <li> Sample Content </li>
  <li> More Sample Content </li>
</ul>

<!-- 2. There is no implicit role for "foo", so only the contents are exposed. -->
<foo>
  <foo> Sample Content </foo>
  <foo> More Sample Content </foo>
</foo>
```

Note

There are other WAI-ARIA roles with specific [allowed accessibility children](https://www.w3.org/TR/wai-aria-1.3/#mustContain) for which this situation is applicable (e.g., feeds and listboxes), but tables and lists are the most common real-world cases in which the none/presentation inheritance is likely to apply.

For any element with an explicit or inherited role of [`none`](https://www.w3.org/TR/wai-aria-1.3/#none)/[`presentation`](https://www.w3.org/TR/wai-aria-1.3/#presentation), user agents *MUST* apply an inherited role of [`none`](https://www.w3.org/TR/wai-aria-1.3/#none) to all host-language-specific labeling elements for the presentational element. For example, a `table` element with a role of [`none`](https://www.w3.org/TR/wai-aria-1.3/#none)/[`presentation`](https://www.w3.org/TR/wai-aria-1.3/#presentation) will have the implicit native semantics of its `caption` element removed, because the caption is merely a label for the presentational table.

Editor's note

Information about [resolving conflicts in the none/presentation role](https://www.w3.org/TR/wai-aria-1.3/#conflict_resolution_presentation_none) has been moved to [Handling Author Errors](https://www.w3.org/TR/wai-aria-1.3/#document-handling_author-errors)

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`structure`](https://www.w3.org/TR/wai-aria-1.3/#structure) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Prohibited States and Properties: | [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) |
| Name From: | prohibited |

#### `note` role

A [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) whose content represents additional information or parenthetical context to the primary content it supplements.

A `note` is content provided by the author of the page or document, it is not to be used for providing reactions or suggestions. For these purposes, please review [`comment`](https://www.w3.org/TR/wai-aria-1.3/#comment) and [`suggestion`](https://www.w3.org/TR/wai-aria-1.3/#suggestion).

When used within the normal flow of a page's content, a `note` has an implicit association with the content that it supplements. The following example demonstrates using a `note` to call out additional information in the natural reading order of a page:

```
<p>... the following results outline support for the tested features.</p>
<div role="note">
  <p>Please keep in mind that at the time of publishing this page all results were accurate.</p>
  <p>If you find any variations in results, please let us know!</p>
</div>
<p>...</p>
```

In cases where an element with role [`note`](https://www.w3.org/TR/wai-aria-1.3/#note) has been determined to need a programmatic association with the content it supplements, authors can use one of the following mechanisms to associate the elements:

- If the `note` contains structured or interactive content (for example, a link, button, list, table, etc.) use [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details).
- If the `note` is brief and consists of static text, use [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby).

```
 <!-- using aria-details to reference a note containing a link -->
 ...
<button aria-details="info-note">Get Started</button>
...
<div role="note" id="info-note">
  <p>Need more information before you get started?</p>
  <p>Visit our <a href="...">product description page</a> to get all the information you need.</p>
</div>
```

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |

#### `option` role

An item in a [`listbox`](https://www.w3.org/TR/wai-aria-1.3/#listbox).

Authors *MUST* ensure [elements](https://dom.spec.whatwg.org/#concept-element) with [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) `option` are [accessibility children](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) of an element with [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) [`listbox`](https://www.w3.org/TR/wai-aria-1.3/#listbox) or of an element with [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) [`group`](https://www.w3.org/TR/wai-aria-1.3/#group) that is the [accessibility child](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) of an element with [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) `listbox`. Options not associated with a [`listbox`](https://www.w3.org/TR/wai-aria-1.3/#listbox) might not be correctly mapped to an [accessibility API](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-api).

In certain conditions, a user agent *MAY* provide an implicit value for [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected) for each [`option`](https://www.w3.org/TR/wai-aria-1.3/#option) in a [`listbox`](https://www.w3.org/TR/wai-aria-1.3/#listbox), and if it does, the user agent *MUST* ensure the following conditions are met before providing an implicit value:

- The value of [`aria-multiselectable`](https://www.w3.org/TR/wai-aria-1.3/#aria-multiselectable) on the [`listbox`](https://www.w3.org/TR/wai-aria-1.3/#listbox) is `false` or `undefined`.
- None of the [`option`](https://www.w3.org/TR/wai-aria-1.3/#option) elements in the [`listbox`](https://www.w3.org/TR/wai-aria-1.3/#listbox) have an explicitly declared value for [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected) or [`aria-checked`](https://www.w3.org/TR/wai-aria-1.3/#aria-checked).

If a user agent provides an implicit [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected) value for an [`option`](https://www.w3.org/TR/wai-aria-1.3/#option), the value *SHOULD* be `true` if the [`option`](https://www.w3.org/TR/wai-aria-1.3/#option) has DOM focus or the [`listbox`](https://www.w3.org/TR/wai-aria-1.3/#listbox) has DOM focus and the [`option`](https://www.w3.org/TR/wai-aria-1.3/#option) is referenced by [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.3/#aria-activedescendant). Otherwise, if a user agent provides an implicit [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected) value for an [`option`](https://www.w3.org/TR/wai-aria-1.3/#option), the value *SHOULD* be `false`.

Authors *SHOULD* indicate selection for [`option`](https://www.w3.org/TR/wai-aria-1.3/#option) elements using one of the following:

- An [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected) value of `true` on the selected option within a single-select [`listbox`](https://www.w3.org/TR/wai-aria-1.3/#listbox), and optionally [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected) values of `false` on unselected options.
- Either [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected) or [`aria-checked`](https://www.w3.org/TR/wai-aria-1.3/#aria-checked) on all options within a multi-select [`listbox`](https://www.w3.org/TR/wai-aria-1.3/#listbox), with a value of `true` on selected options, and a value of `false` on unselected options.

Authors *SHOULD NOT* specify both [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected) and [`aria-checked`](https://www.w3.org/TR/wai-aria-1.3/#aria-checked) on [`option`](https://www.w3.org/TR/wai-aria-1.3/#option) elements contained by the same [`listbox`](https://www.w3.org/TR/wai-aria-1.3/#listbox) except in the extremely rare circumstances where all the following conditions are met:

- The meaning and purpose of [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected) is different from the meaning and purpose of [`aria-checked`](https://www.w3.org/TR/wai-aria-1.3/#aria-checked) in the user interface.
- The user interface makes the meaning and purpose of each state apparent.
- The user interface provides a separate method for controlling each state.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`input`](https://www.w3.org/TR/wai-aria-1.3/#input) |
| Subclass Roles: | [`treeitem`](https://www.w3.org/TR/wai-aria-1.3/#treeitem) |
| Base Concept: | `<option>` in HTML |
| Related Concepts: | [`listitem`](https://www.w3.org/TR/wai-aria-1.3/#listitem) |
| Required Accessibility Parent Roles: | [`listbox`](https://www.w3.org/TR/wai-aria-1.3/#listbox) [`group`](https://www.w3.org/TR/wai-aria-1.3/#group) with parent [`listbox`](https://www.w3.org/TR/wai-aria-1.3/#listbox) |
| Supported States and Properties: | [`aria-checked`](https://www.w3.org/TR/wai-aria-1.3/#aria-checked) [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.3/#aria-posinset) [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected) [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.3/#aria-setsize) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | contents author |
| Accessible Name Required: | True |
| Children Presentational: | True |

#### `paragraph` role

A paragraph of content.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) |
| Related Concepts: | `<p>` in HTML |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Prohibited States and Properties: | [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) |
| Name From: | prohibited |

#### `presentation` role

An [element](https://dom.spec.whatwg.org/#concept-element) whose implicit native role semantics will not be mapped to the [accessibility API](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-api). See synonym [`none`](https://www.w3.org/TR/wai-aria-1.3/#none).

Note

Note regarding the ARIA 1.1 [`none`](https://www.w3.org/TR/wai-aria-1.3/#none) role.

In ARIA 1.1, the working group introduced [`none`](https://www.w3.org/TR/wai-aria-1.3/#none) as the preferred synonym to the [`presentation`](https://www.w3.org/TR/wai-aria-1.3/#presentation) role, due to author confusion surrounding the intended meaning of the word "presentation" or "presentational." Many individuals erroneously consider `role="presentation"` to be synonymous with `aria-hidden="true"`, and the ARIA Working Group believes `role="none"` conveys the actual meaning more unambiguously.

#### `progressbar` role

An [element](https://dom.spec.whatwg.org/#concept-element) that displays the progress status for tasks that take a long time.

A progressbar indicates that the user's request has been received and the application is making progress toward completing the requested action.

Authors *MAY* set [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemin) and [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemax) to indicate the minimum and maximum progress indicator values. Otherwise, their implicit values follow the same rules as `<input type="range">` in HTML:

- If `aria-valuemin` is missing or not a [number](https://www.w3.org/TR/wai-aria-1.3/#valuetype_number), it defaults to 0 (zero).
- If `aria-valuemax` is missing or not a [number](https://www.w3.org/TR/wai-aria-1.3/#valuetype_number), it defaults to 100.

The author *SHOULD* supply a value for [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuenow) unless the value is indeterminate, in which case the author *SHOULD* omit the [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuenow) attribute. Authors *SHOULD* update this value when the visual progress indicator is updated. If the `progressbar` is describing the loading progress of a particular region of a page, authors *SHOULD* both use [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) to reference the progressbar status, and set the [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) attribute to `true` on the region until it is finished loading. It is not possible for the user to alter the value of a `progressbar` because it is always read-only.

Note

Assistive technologies generally will render the value of [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuenow) as a percent of a range between the value of [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemin) and [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemax), unless [`aria-valuetext`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuetext) is specified.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`range`](https://www.w3.org/TR/wai-aria-1.3/#range) [`widget`](https://www.w3.org/TR/wai-aria-1.3/#widget) |
| Related Concepts: | [`status`](https://www.w3.org/TR/wai-aria-1.3/#status) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemax) [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemin) [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuenow) [`aria-valuetext`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuetext) |
| Name From: | author |
| Accessible Name Required: | True |
| Children Presentational: | True |
| Implicit Value for Role: | Default for [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemin) is `0`. Default for [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemax) is `100`. |

#### `radio` role

A checkable input in a group of elements with the same role, only one of which can be checked at a time.

Authors *SHOULD* ensure that [elements](https://dom.spec.whatwg.org/#concept-element) with role `radio` are explicitly grouped in order to indicate which ones affect the same value. This is achieved by enclosing the radio elements in an element with role [`radiogroup`](https://www.w3.org/TR/wai-aria-1.3/#radiogroup). If it is not possible to make the radio buttons DOM children of the [`radiogroup`](https://www.w3.org/TR/wai-aria-1.3/#radiogroup), authors *SHOULD* use the [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [attribute](https://dom.spec.whatwg.org/#concept-attribute) on the [`radiogroup`](https://www.w3.org/TR/wai-aria-1.3/#radiogroup) element to indicate the [relationship](https://www.w3.org/TR/wai-aria-1.3/#dfn-relationship) to its children.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`input`](https://www.w3.org/TR/wai-aria-1.3/#input) |
| Related Concepts: | `<input type="radio">` in HTML |
| Required States and Properties: | [`aria-checked`](https://www.w3.org/TR/wai-aria-1.3/#aria-checked) |
| Supported States and Properties: | [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.3/#aria-posinset) [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.3/#aria-setsize) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | contents author |
| Accessible Name Required: | True |
| Children Presentational: | True |

#### `radiogroup` role

A group of [`radio`](https://www.w3.org/TR/wai-aria-1.3/#radio) buttons.

A `radiogroup` is a type of [`select`](https://www.w3.org/TR/wai-aria-1.3/#select) list that can only have a single entry checked at any one time. Authors *SHOULD* enforce that only one radio button in a group can be checked at the same time. When one item in the group is checked, the previously checked item becomes unchecked (its [`aria-checked`](https://www.w3.org/TR/wai-aria-1.3/#aria-checked) [attribute](https://dom.spec.whatwg.org/#concept-attribute) becomes `false`).

Authors *SHOULD* provide an accessible name for a `radiogroup`, which can be done with the [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) or [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) attribute. Authors *SHOULD* reference a visible label with [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) if a visible label is present for the `radiogroup`.

Note: Radiogroups containing other non-radio content

While a `radiogroup` is primarily meant to group and thus associate related `radio` buttons, a `radiogroup` can contain other non-`radio` button elements. For instance, descriptive text beyond what serves as the radio button's label, or even in some cases, form controls or other information that are enabled, revealed or both when a specific radio button has been chosen (checked).

However, including non-radio button content into a `radiogroup` is not without its potential UX drawbacks. As it is generally expected to use arrow keys to navigate between radio buttons, any non-radio button content could go unnoticed by some users, as arrowing through the radio buttons would mean that any other tabbable elements (e.g., hyperlinks or other form fields) would be skipped. When creating a `radiogroup` with other arbitrary content, consider if the non-radio content could be just as impactful if it was presented as an immediate sibling *after* the `radiogroup`.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`select`](https://www.w3.org/TR/wai-aria-1.3/#select) |
| Related Concepts: | [`list`](https://www.w3.org/TR/wai-aria-1.3/#list) |
| Supported States and Properties: | [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.3/#aria-readonly) [`aria-required`](https://www.w3.org/TR/wai-aria-1.3/#aria-required) |
| Inherited States and Properties: | [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.3/#aria-activedescendant) [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.3/#aria-orientation) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |

#### `range` abstract role

An element representing a range of values.

`range` is an [abstract role](https://www.w3.org/TR/wai-aria-1.3/#isAbstract) used for the ontology. Authors *MUST NOT* use `range` role in content.

| Characteristic | Value |
| --- | --- |
| Is Abstract: | True |
| Superclass Role: | [`structure`](https://www.w3.org/TR/wai-aria-1.3/#structure) |
| Subclass Roles: | [`meter`](https://www.w3.org/TR/wai-aria-1.3/#meter) [`progressbar`](https://www.w3.org/TR/wai-aria-1.3/#progressbar) [`scrollbar`](https://www.w3.org/TR/wai-aria-1.3/#scrollbar) [`slider`](https://www.w3.org/TR/wai-aria-1.3/#slider) [`spinbutton`](https://www.w3.org/TR/wai-aria-1.3/#spinbutton) |
| Supported States and Properties: | [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemax) [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemin) [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuenow) [`aria-valuetext`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuetext) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |

#### `region` role

A [`landmark`](https://www.w3.org/TR/wai-aria-1.3/#landmark) containing content that is relevant to a specific, author-specified purpose and sufficiently important that users will likely want to be able to navigate to the section easily and to have it listed in a summary of the page. Such a page summary could be generated dynamically by a user agent or assistive technology.

Authors *SHOULD* limit use of the region role to sections containing content with a purpose that is not accurately described by one of the other [landmark roles](https://www.w3.org/TR/wai-aria-1.3/#landmark_roles), such as [`main`](https://www.w3.org/TR/wai-aria-1.3/#main), [`complementary`](https://www.w3.org/TR/wai-aria-1.3/#complementary), or [`navigation`](https://www.w3.org/TR/wai-aria-1.3/#navigation).

Authors *MUST* give each element with role region a brief label that describes the purpose of the content in the region. Authors *SHOULD* reference a visible label with [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) if a visible label is present. Authors *SHOULD* include the label inside of a heading whenever possible. The heading *MAY* be an instance of the standard host language heading element or an instance of an element with role [`heading`](https://www.w3.org/TR/wai-aria-1.3/#heading).

[Assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) *SHOULD* enable users to quickly navigate to elements with role `region`. [User agents](https://infra.spec.whatwg.org/#user-agent) *SHOULD* treat elements with role `region` and an accessible name as navigational [landmarks](https://www.w3.org/TR/wai-aria-1.3/#dfn-landmark). [User agents](https://infra.spec.whatwg.org/#user-agent) *MAY* enable users to quickly navigate to elements with role `region`.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`landmark`](https://www.w3.org/TR/wai-aria-1.3/#landmark) |
| Related Concepts: | `<section>` in HTML |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |
| Accessible Name Required: | True |

#### `roletype` abstract role

The base [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) from which all other roles inherit.

Properties of this role describe the structural and functional purpose of [objects](https://www.w3.org/TR/wai-aria-1.3/#dfn-object) that are assigned this role. A role is a concept that can be used to understand and operate instances.

`roletype` is an [abstract role](https://www.w3.org/TR/wai-aria-1.3/#isAbstract) used for the ontology. Authors *MUST NOT* use `roletype` role in content.

| Characteristic | Value |
| --- | --- |
| Is Abstract: | True |
| Subclass Roles: | [`structure`](https://www.w3.org/TR/wai-aria-1.3/#structure) [`widget`](https://www.w3.org/TR/wai-aria-1.3/#widget) [`window`](https://www.w3.org/TR/wai-aria-1.3/#window) |
| Supported States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) (Except where prohibited) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) (Except where prohibited) [`aria-busy (state)`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current (state)`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled (state)`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (Global use deprecated in ARIA 1.2) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) (Global use deprecated in ARIA 1.2) [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed (state)`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) (Global use deprecated in ARIA 1.2) [`aria-hidden (state)`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) [`aria-invalid (state)`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (Global use deprecated in ARIA 1.2) [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) (Except where prohibited) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) (Except where prohibited) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) (Except where prohibited) |

#### `row` role

A row of cells in a tabular container.

Rows contain [`cell`](https://www.w3.org/TR/wai-aria-1.3/#cell) or [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell) [elements](https://dom.spec.whatwg.org/#concept-element), and thus serve to organize a [`table`](https://www.w3.org/TR/wai-aria-1.3/#table), [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid), or [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid).

While the row role can be used in a [`table`](https://www.w3.org/TR/wai-aria-1.3/#table), [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid), or [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid), the semantics of [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.3/#aria-expanded), [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.3/#aria-posinset), [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.3/#aria-setsize), and [`aria-level`](https://www.w3.org/TR/wai-aria-1.3/#aria-level) are only applicable to the hierarchical structure of an interactive tree grid. Therefore, authors *MUST NOT* apply [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.3/#aria-expanded), [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.3/#aria-posinset), [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.3/#aria-setsize), and [`aria-level`](https://www.w3.org/TR/wai-aria-1.3/#aria-level) to a [`row`](https://www.w3.org/TR/wai-aria-1.3/#row) that descends from a [`table`](https://www.w3.org/TR/wai-aria-1.3/#table) or [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid), and user agents *SHOULD NOT* expose any of these four properties to assistive technologies unless the [`row`](https://www.w3.org/TR/wai-aria-1.3/#row) descends from a [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid).

Authors *MUST* ensure [elements](https://dom.spec.whatwg.org/#concept-element) with [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) `row` are [accessibility children](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) of an element with the role [`table`](https://www.w3.org/TR/wai-aria-1.3/#table), [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid), [`rowgroup`](https://www.w3.org/TR/wai-aria-1.3/#rowgroup), or [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid).

Note: Usage of aria-disabled

While [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) is currently supported on [`row`](https://www.w3.org/TR/wai-aria-1.3/#row), in a future version the working group plans to prohibit its on elements with role [`row`](https://www.w3.org/TR/wai-aria-1.3/#row) except when the element is in the context of a [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid) or [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid).

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`group`](https://www.w3.org/TR/wai-aria-1.3/#group) [`widget`](https://www.w3.org/TR/wai-aria-1.3/#widget) |
| Base Concept: | `<tr>` in HTML |
| Required Accessibility Parent Roles: | [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid) [`table`](https://www.w3.org/TR/wai-aria-1.3/#table) [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid) [`rowgroup`](https://www.w3.org/TR/wai-aria-1.3/#rowgroup) |
| Allowed Accessibility Child Roles: | [`cell`](https://www.w3.org/TR/wai-aria-1.3/#cell) [`columnheader`](https://www.w3.org/TR/wai-aria-1.3/#columnheader) [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell) [`rowheader`](https://www.w3.org/TR/wai-aria-1.3/#rowheader) |
| Supported States and Properties: | [`aria-colindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-colindex) [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.3/#aria-expanded) [`aria-level`](https://www.w3.org/TR/wai-aria-1.3/#aria-level) [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.3/#aria-posinset) [`aria-rowindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowindex) [`aria-rowindextext`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowindextext) [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.3/#aria-setsize) [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected) |
| Inherited States and Properties: | [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.3/#aria-activedescendant) [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | contents author |

#### `rowgroup` role

A structure containing one or more row elements in a tabular container.

The `rowgroup` role establishes a [relationship](https://www.w3.org/TR/wai-aria-1.3/#dfn-relationship) with its [accessibility children](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) of role [`row`](https://www.w3.org/TR/wai-aria-1.3/#row). It is a structural equivalent to the `thead`, `tfoot`, and `tbody` elements in an HTML `table` [element](https://dom.spec.whatwg.org/#concept-element).

Authors *MUST* ensure [elements](https://dom.spec.whatwg.org/#concept-element) with [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) `rowgroup` are [accessibility children](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) of an element with the role [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid), [`table`](https://www.w3.org/TR/wai-aria-1.3/#table), or [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid).

Note

The `rowgroup` role exists, in part, to support role symmetry in HTML, and allows for the propagation of presentation inheritance on HTML `table` elements with an explicit `presentation` role applied.

Note

This role does not differentiate between types of row groups (e.g., `thead` vs. `tbody`), but an issue has been raised for WAI-ARIA 2.0.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`structure`](https://www.w3.org/TR/wai-aria-1.3/#structure) |
| Base Concept: | `<tbody>`, `<tfoot>` and `<thead>`in HTML |
| Required Accessibility Parent Roles: | [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid) [`table`](https://www.w3.org/TR/wai-aria-1.3/#table) [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid) |
| Allowed Accessibility Child Roles: | [`row`](https://www.w3.org/TR/wai-aria-1.3/#row) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |

#### `rowheader` role

A cell containing header information for a row.

The [`rowheader`](https://www.w3.org/TR/wai-aria-1.3/#rowheader) role can be used to identify a cell as a header for a row in a [`table`](https://www.w3.org/TR/wai-aria-1.3/#table), [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid), or [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid). The rowheader establishes a [relationship](https://www.w3.org/TR/wai-aria-1.3/#dfn-relationship) between it and all cells in the corresponding row. It is a structural equivalent to setting `scope="row"` on an HTML `th` [element](https://dom.spec.whatwg.org/#concept-element).

Authors *MUST* ensure [elements](https://dom.spec.whatwg.org/#concept-element) with [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) `rowheader` are [accessibility children](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) of an element with the role [`row`](https://www.w3.org/TR/wai-aria-1.3/#row).

Applying the [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected) state on a rowheader *MUST NOT* cause the user agent to automatically propagate the [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected) state to all the cells in the corresponding row. An author *MAY* choose to propagate selection in this manner depending on the specific application.

While the `rowheader` role can be used in both interactive grids and non-interactive tables, the use of [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.3/#aria-expanded), [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.3/#aria-readonly), and [`aria-required`](https://www.w3.org/TR/wai-aria-1.3/#aria-required) is only applicable to interactive elements. Therefore, authors *SHOULD NOT* use [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.3/#aria-expanded), [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.3/#aria-readonly), or [`aria-required`](https://www.w3.org/TR/wai-aria-1.3/#aria-required) in a `rowheader` that descends from a [`table`](https://www.w3.org/TR/wai-aria-1.3/#table), and user agents *SHOULD NOT* expose these properties to [assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) unless the `rowheader` descends from a [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid) or [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid).

Note: Usage of aria-disabled

While [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) is currently supported on [`rowheader`](https://www.w3.org/TR/wai-aria-1.3/#rowheader), in a future version the working group plans to prohibit its use on elements with role [`rowheader`](https://www.w3.org/TR/wai-aria-1.3/#rowheader) except when the element is in the context of a [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid) or [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid).

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`cell`](https://www.w3.org/TR/wai-aria-1.3/#cell) [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell) [`sectionhead`](https://www.w3.org/TR/wai-aria-1.3/#sectionhead) |
| Base Concept: | `<th scope="row">` in HTML |
| Required Accessibility Parent Roles: | [`row`](https://www.w3.org/TR/wai-aria-1.3/#row) |
| Supported States and Properties: | [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.3/#aria-expanded) [`aria-sort`](https://www.w3.org/TR/wai-aria-1.3/#aria-sort) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-colindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-colindex) [`aria-colindextext`](https://www.w3.org/TR/wai-aria-1.3/#aria-colindextext) [`aria-colspan`](https://www.w3.org/TR/wai-aria-1.3/#aria-colspan) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.3/#aria-readonly) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-required`](https://www.w3.org/TR/wai-aria-1.3/#aria-required) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) [`aria-rowindex`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowindex) [`aria-rowindextext`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowindextext) [`aria-rowspan`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowspan) [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected) (state) |
| Name From: | contents author |
| Accessible Name Required: | True |

#### `scrollbar` role

A graphical object that controls the scrolling of content within a viewing area, regardless of whether the content is fully displayed within the viewing area.

A scrollbar represents the current value and range of possible values via the size of the scrollbar and position of the thumb with respect to the visible range of the orientation (horizontal or vertical) it controls. Its orientation represents the orientation of the scrollbar and the scrolling effect on the viewing area controlled by the scrollbar. It is typically possible to add to or subtract from the current value by using directional keys such as arrow keys.

Authors *MAY* set the [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) attribute on the scrollbar element to reference the scrollable area it controls.

Authors *MAY* set [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemin) and [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemax) to indicate the minimum and maximum thumb position. Otherwise, their implicit values follow the same rules as `<input type="range">` in HTML:

- If `aria-valuemin` is missing or not a [number](https://www.w3.org/TR/wai-aria-1.3/#valuetype_number), it defaults to 0 (zero).
- If `aria-valuemax` is missing or not a [number](https://www.w3.org/TR/wai-aria-1.3/#valuetype_number), it defaults to 100.

Authors *MUST* set the [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuenow) attribute to indicate the current thumb position. If aria-valuenow is missing or has an unexpected value, [user agents](https://infra.spec.whatwg.org/#user-agent) *MAY* implement the repair techniques specified in the [section describing handling author errors in states and properties](https://www.w3.org/TR/wai-aria-1.3/#authorErrorDefaultValuesTable), which are equivalent to the repair techniques for `<input type="range">` in HTML.

Elements with the role `scrollbar` have an implicit [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.3/#aria-orientation) value of `vertical`.

Note

Assistive technologies generally will render the value of [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuenow) as a percent of a range between the value of [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemin) and [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemax), unless [`aria-valuetext`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuetext) is specified. It is best to set the values for [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemin), [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemax), and [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuenow) in a manner that is appropriate for this calculation.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`range`](https://www.w3.org/TR/wai-aria-1.3/#range) [`widget`](https://www.w3.org/TR/wai-aria-1.3/#widget) |
| Required States and Properties: | [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuenow) |
| Supported States and Properties: | [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.3/#aria-orientation) [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemax) [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemin) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) [`aria-valuetext`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuetext) |
| Name From: | author |
| Children Presentational: | True |
| Implicit Value for Role: | Default for [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.3/#aria-orientation) is `vertical`. Default for [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemin) is `0`. Default for [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemax) is `100`. |

#### `search` role

A [`landmark`](https://www.w3.org/TR/wai-aria-1.3/#landmark) region that contains a collection of items and objects that, as a whole, combine to create a search facility. See related [`form`](https://www.w3.org/TR/wai-aria-1.3/#form) and [`searchbox`](https://www.w3.org/TR/wai-aria-1.3/#searchbox).

A search region can be a mix of host language form controls, scripted controls, and hyperlinks.

[Assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) *SHOULD* enable users to quickly navigate to elements with role `search`. [user agents](https://infra.spec.whatwg.org/#user-agent) *SHOULD* treat elements with role `search` as navigational [landmarks](https://www.w3.org/TR/wai-aria-1.3/#dfn-landmark). [user agents](https://infra.spec.whatwg.org/#user-agent) *MAY* enable users to quickly navigate to elements with role `search`.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`landmark`](https://www.w3.org/TR/wai-aria-1.3/#landmark) |
| Base Concept: | HTML `search` |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |

#### `searchbox` role

A type of textbox intended for specifying search criteria. See related [`textbox`](https://www.w3.org/TR/wai-aria-1.3/#textbox) and [`search`](https://www.w3.org/TR/wai-aria-1.3/#search).

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`textbox`](https://www.w3.org/TR/wai-aria-1.3/#textbox) |
| Base Concept: | `<input type="search">` in HTML |
| Inherited States and Properties: | [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.3/#aria-activedescendant) [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-autocomplete`](https://www.w3.org/TR/wai-aria-1.3/#aria-autocomplete) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-multiline`](https://www.w3.org/TR/wai-aria-1.3/#aria-multiline) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-placeholder`](https://www.w3.org/TR/wai-aria-1.3/#aria-placeholder) [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.3/#aria-readonly) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-required`](https://www.w3.org/TR/wai-aria-1.3/#aria-required) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |
| Accessible Name Required: | True |

#### `section` abstract role

A renderable structural containment unit on a page.

`section` is an [abstract role](https://www.w3.org/TR/wai-aria-1.3/#isAbstract) used for the ontology. Authors *MUST NOT* use `section` role in content.

| Characteristic | Value |
| --- | --- |
| Is Abstract: | True |
| Superclass Role: | [`structure`](https://www.w3.org/TR/wai-aria-1.3/#structure) |
| Subclass Roles: | [`alert`](https://www.w3.org/TR/wai-aria-1.3/#alert) [`blockquote`](https://www.w3.org/TR/wai-aria-1.3/#blockquote) [`caption`](https://www.w3.org/TR/wai-aria-1.3/#caption) [`cell`](https://www.w3.org/TR/wai-aria-1.3/#cell) [`code`](https://www.w3.org/TR/wai-aria-1.3/#code) [`definition`](https://www.w3.org/TR/wai-aria-1.3/#definition) [`deletion`](https://www.w3.org/TR/wai-aria-1.3/#deletion) [`emphasis`](https://www.w3.org/TR/wai-aria-1.3/#emphasis) [`figure`](https://www.w3.org/TR/wai-aria-1.3/#figure) [`group`](https://www.w3.org/TR/wai-aria-1.3/#group) [`image`](https://www.w3.org/TR/wai-aria-1.3/#image) [`insertion`](https://www.w3.org/TR/wai-aria-1.3/#insertion) [`landmark`](https://www.w3.org/TR/wai-aria-1.3/#landmark) [`list`](https://www.w3.org/TR/wai-aria-1.3/#list) [`listitem`](https://www.w3.org/TR/wai-aria-1.3/#listitem) [`log`](https://www.w3.org/TR/wai-aria-1.3/#log) [`mark`](https://www.w3.org/TR/wai-aria-1.3/#mark) [`marquee`](https://www.w3.org/TR/wai-aria-1.3/#marquee) [`math`](https://www.w3.org/TR/wai-aria-1.3/#math) [`note`](https://www.w3.org/TR/wai-aria-1.3/#note) [`paragraph`](https://www.w3.org/TR/wai-aria-1.3/#paragraph) [`sectionfooter`](https://www.w3.org/TR/wai-aria-1.3/#sectionfooter) [`sectionheader`](https://www.w3.org/TR/wai-aria-1.3/#sectionheader) [`status`](https://www.w3.org/TR/wai-aria-1.3/#status) [`strong`](https://www.w3.org/TR/wai-aria-1.3/#strong) [`subscript`](https://www.w3.org/TR/wai-aria-1.3/#subscript) [`suggestion`](https://www.w3.org/TR/wai-aria-1.3/#suggestion) [`superscript`](https://www.w3.org/TR/wai-aria-1.3/#superscript) [`table`](https://www.w3.org/TR/wai-aria-1.3/#table) [`tabpanel`](https://www.w3.org/TR/wai-aria-1.3/#tabpanel) [`term`](https://www.w3.org/TR/wai-aria-1.3/#term) [`time`](https://www.w3.org/TR/wai-aria-1.3/#time) [`tooltip`](https://www.w3.org/TR/wai-aria-1.3/#tooltip) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |

#### `sectionfooter` role

A set of user interface objects and information representing information about its closest ancestral content group. For instance, a `sectionfooter` can include information about who wrote the specific section of content, such as an [`article`](https://www.w3.org/TR/wai-aria-1.3/#article). It can contain links to related documents, copyright information or other indices and colophon specific to the current section of the page.

A `sectionfooter` does not represent information about the parent document, or globally repeating content found across multiple pages related to the website. For such content, the [`contentinfo`](https://www.w3.org/TR/wai-aria-1.3/#contentinfo) role would be more appropriate.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) |
| Base Concept: | `<footer>` in HTML |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |

#### `sectionhead` abstract role

A structure that labels or summarizes the topic of its related section.

`sectionhead` is an [abstract role](https://www.w3.org/TR/wai-aria-1.3/#isAbstract) used for the ontology. Authors *MUST NOT* use `sectionhead` role in content.

| Characteristic | Value |
| --- | --- |
| Is Abstract: | True |
| Superclass Role: | [`structure`](https://www.w3.org/TR/wai-aria-1.3/#structure) |
| Subclass Roles: | [`columnheader`](https://www.w3.org/TR/wai-aria-1.3/#columnheader) [`heading`](https://www.w3.org/TR/wai-aria-1.3/#heading) [`rowheader`](https://www.w3.org/TR/wai-aria-1.3/#rowheader) [`tab`](https://www.w3.org/TR/wai-aria-1.3/#tab) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |

#### `sectionheader` role

A set of user interface objects and information that represents a collection of introductory items for the element's closest ancestral content group. For instance, a `sectionheader` can include the heading, introductory statement and related meta data for a section of content, for instance a [`region`](https://www.w3.org/TR/wai-aria-1.3/#region) or [`article`](https://www.w3.org/TR/wai-aria-1.3/#article), within a web page.

A `sectionheader` does not represent site-oriented or globally repeating content found across multiple pages of a website. For such content, the [`banner`](https://www.w3.org/TR/wai-aria-1.3/#banner) role would be more appropriate.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) |
| Base Concept: | `<header>` in HTML |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |

#### `select` abstract role

A form widget that allows the user to make selections from a set of choices.

`select` is an [abstract role](https://www.w3.org/TR/wai-aria-1.3/#isAbstract) used for the ontology. Authors *MUST NOT* use `select` role in content.

| Characteristic | Value |
| --- | --- |
| Is Abstract: | True |
| Superclass Role: | [`composite`](https://www.w3.org/TR/wai-aria-1.3/#composite) [`group`](https://www.w3.org/TR/wai-aria-1.3/#group) |
| Subclass Roles: | [`listbox`](https://www.w3.org/TR/wai-aria-1.3/#listbox) [`menu`](https://www.w3.org/TR/wai-aria-1.3/#menu) [`radiogroup`](https://www.w3.org/TR/wai-aria-1.3/#radiogroup) [`tree`](https://www.w3.org/TR/wai-aria-1.3/#tree) |
| Supported States and Properties: | [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.3/#aria-orientation) |
| Inherited States and Properties: | [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.3/#aria-activedescendant) [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |

#### `separator` role

A divider that separates and distinguishes sections of content or groups of menuitems.

There are two types of separators: a static [`structure`](https://www.w3.org/TR/wai-aria-1.3/#structure) that provides only a visible boundary and a [focusable](https://www.w3.org/TR/wai-aria-1.3/#dfn-focusable), interactive [`widget`](https://www.w3.org/TR/wai-aria-1.3/#widget) that is also moveable. If a `separator` is not focusable, it is revealed to [assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) as a static structural element. For example, a static `separator` can be used to help visually divide two groups of menu items in a menu or to provide a horizontal rule between two sections of a page.

Authors *MAY* make a `separator` focusable to create a [`widget`](https://www.w3.org/TR/wai-aria-1.3/#widget) that both provides a visible boundary between two sections of content and enables the user to change the relative size of the sections by changing the position of the `separator`. A variable `separator` widget can be moved continuously within a range, whereas a fixed `separator` widget supports only two discrete positions. Typically, a fixed `separator` widget is used to toggle one of the sections between expanded and collapsed states.

If the `separator` is focusable, authors *MUST* set the value of [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuenow) to a [number](https://www.w3.org/TR/wai-aria-1.3/#valuetype_number) reflecting the current position of the `separator` and update that value when it changes. Authors *SHOULD* also provide the value of [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemin) if it is not `0` and the value of [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemax) if it is not `100`. If missing or not a number, the implicit values of these attributes are as follows:

- The implicit value of `aria-valuemin` is `0`.
- The implicit value of `aria-valuemax` is `100`.

In applications where there is more than one focusable `separator`, authors *SHOULD* provide an accessible name for each one.

Elements with the role `separator` have an implicit [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.3/#aria-orientation) value of `horizontal`.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`structure`](https://www.w3.org/TR/wai-aria-1.3/#structure) (if not focusable) [`widget`](https://www.w3.org/TR/wai-aria-1.3/#widget) (if focusable) |
| Related Concepts: | `<hr>` in HTML |
| Required States and Properties: | [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuenow) (if focusable) |
| Supported States and Properties: | [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (if focusable) [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.3/#aria-orientation) [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemax) (if focusable) [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemin) (if focusable) [`aria-valuetext`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuetext) (if focusable) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |
| Children Presentational: | True |
| Implicit Value for Role: | Default for [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.3/#aria-orientation) is `horizontal`. Default for [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemin) is `0`. Default for [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemax) is `100`. |

#### `slider` role

An input where the user selects a value from within a given range.

A slider represents the current value and range of possible values via the size of the slider and position of the thumb. It is typically possible to add to or subtract from the current value by using directional keys such as arrow keys.

Authors *MAY* set the [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemin) and [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemax) attributes. Otherwise, their implicit values follow the same rules as `<input type="range">` in HTML:

- If `aria-valuemin` is missing or not a [number](https://www.w3.org/TR/wai-aria-1.3/#valuetype_number), it defaults to 0 (zero).
- If `aria-valuemax` is missing or not a [number](https://www.w3.org/TR/wai-aria-1.3/#valuetype_number), it defaults to 100.

Authors *MUST* set the [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuenow) attribute. If aria-valuenow is missing or has an unexpected value, browsers *MAY* implement the repair techniques specified in the [section describing handling author errors in states and properties](https://www.w3.org/TR/wai-aria-1.3/#authorErrorDefaultValuesTable), which are equivalent to the repair techniques for `<input type="range">` in HTML.

Elements with the role `slider` have an implicit [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.3/#aria-orientation) value of `horizontal`.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`input`](https://www.w3.org/TR/wai-aria-1.3/#input) [`range`](https://www.w3.org/TR/wai-aria-1.3/#range) |
| Required States and Properties: | [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuenow) |
| Supported States and Properties: | [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.3/#aria-orientation) [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.3/#aria-readonly) [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemax) [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemin) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) [`aria-valuetext`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuetext) |
| Name From: | author |
| Accessible Name Required: | True |
| Children Presentational: | True |
| Implicit Value for Role: | Default for [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.3/#aria-orientation) is `horizontal`. Default for [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemin) is `0`. Default for [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemax) is `100`. |

#### `spinbutton` role

A form of [`range`](https://www.w3.org/TR/wai-aria-1.3/#range) that expects the user to select from among discrete choices.

A `spinbutton` typically allows users to change its displayed value by activating increment and decrement buttons that step through a set of allowed values. Some implementations display the value in an text field that allows editing and typing but typically limits input in ways that help prevent invalid values.

Although a `spinbutton` is similar in appearance to many presentations of `select`, it is advisable to use `spinbutton` when working with known ranges (especially in the case of large ranges) as opposed to distinct options. For example, a `spinbutton` representing a range from 1 to 1,000,000 would provide much better performance than a `select` [widget](https://www.w3.org/TR/wai-aria-1.3/#dfn-widget) representing the same values.

Authors *MAY* create a `spinbutton` with [accessibility children](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child), but *MUST* limit those elements to a [`textbox`](https://www.w3.org/TR/wai-aria-1.3/#textbox) and/or two [`buttons`](https://www.w3.org/TR/wai-aria-1.3/#button). Alternatively, authors *MAY* apply the [`spinbutton`](https://www.w3.org/TR/wai-aria-1.3/#spinbutton) role to a text input and create sibling buttons to support the increment and decrement functions.

To be [keyboard accessible](https://www.w3.org/TR/wai-aria-1.3/#dfn-keyboard-accessible), authors *SHOULD* manage focus of descendants for all instances of this [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role), as described in [Managing Focus](https://www.w3.org/TR/wai-aria-1.3/#managingfocus). When a `spinbutton` receives focus, authors *SHOULD* ensure focus is placed on the [`textbox`](https://www.w3.org/TR/wai-aria-1.3/#textbox) element if one is present, and on the `spinbutton` itself otherwise. Authors *SHOULD* also ensure the `up` and `down` arrows on a keyboard perform the increment and decrement functions and that the increment and decrement [`button`](https://www.w3.org/TR/wai-aria-1.3/#button) elements are *NOT* included in the primary navigation ring, e.g., the Tab ring in HTML.

Authors *SHOULD* set the [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuenow) attribute when the [`spinbutton`](https://www.w3.org/TR/wai-aria-1.3/#spinbutton) has a value. Authors *SHOULD* set the [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemin) attribute when there is a minimum value, and the [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemax) attribute when there is a maximum value.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`composite`](https://www.w3.org/TR/wai-aria-1.3/#composite) [`input`](https://www.w3.org/TR/wai-aria-1.3/#input) [`range`](https://www.w3.org/TR/wai-aria-1.3/#range) |
| Supported States and Properties: | [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.3/#aria-readonly) [`aria-required`](https://www.w3.org/TR/wai-aria-1.3/#aria-required) [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemax) [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemin) [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuenow) [`aria-valuetext`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuetext) |
| Inherited States and Properties: | [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.3/#aria-activedescendant) [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |
| Accessible Name Required: | True |
| Implicit Value for Role: | Default for [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemin) is that there is no minimum value. Default for [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuemax) is that there is no maximum value. Default for [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuenow) is that there is no current value. |

#### `status` role

A type of [live region](https://www.w3.org/TR/wai-aria-1.3/#dfn-live-region) whose content is advisory information for the user but is not important enough to justify an [`alert`](https://www.w3.org/TR/wai-aria-1.3/#alert), often but not necessarily presented as a status bar.

Authors *SHOULD* ensure an element with role `status` does not receive focus as a result of change in status.

Status is a form of [live region](https://www.w3.org/TR/wai-aria-1.3/#dfn-live-region). If another part of the page controls what appears in the status, authors *SHOULD* make the [relationship](https://www.w3.org/TR/wai-aria-1.3/#dfn-relationship) explicit with the [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [attribute](https://dom.spec.whatwg.org/#concept-attribute).

[Assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) *MAY* reserve some cells of a Braille display to render the status.

Elements with the role `status` have an implicit [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) value of `polite` and an implicit [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) value of `true`.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) |
| Subclass Roles: | [`timer`](https://www.w3.org/TR/wai-aria-1.3/#timer) |
| Related Concepts: | `<output>` in HTML |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |
| Implicit Value for Role: | Default for [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) is `polite`. Default for [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) is `true`. |

#### `strong` role

Content that is important, serious, or urgent. See related [`emphasis`](https://www.w3.org/TR/wai-aria-1.3/#emphasis).

The purpose of the `strong` role is to communicate strong importance, seriousness, or urgency. It is not for communicating changes in typographical presentation that are not important to the meaning of the content. Authors *SHOULD* use the `strong` role only if its absence would change the meaning of the content.

The `strong` role is not intended to convey stress or emphasis; for that purpose, the [`emphasis`](https://www.w3.org/TR/wai-aria-1.3/#emphasis) role is more appropriate.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) |
| Related Concepts: | `<strong>` in HTML |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Prohibited States and Properties: | [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) |
| Name From: | prohibited |

#### `structure` abstract role

A document structural [element](https://dom.spec.whatwg.org/#concept-element).

[Roles](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) for document structure support the accessibility of dynamic web content by helping [assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) determine active content versus static document content. Structural roles by themselves do not all map to [accessibility APIs](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-api), but are used to create [widget](https://www.w3.org/TR/wai-aria-1.3/#dfn-widget) roles or assist content adaptation for assistive technologies.

`structure` is an [abstract role](https://www.w3.org/TR/wai-aria-1.3/#isAbstract) used for the ontology. Authors *MUST NOT* use `structure` role in content.

| Characteristic | Value |
| --- | --- |
| Is Abstract: | True |
| Superclass Role: | [`roletype`](https://www.w3.org/TR/wai-aria-1.3/#roletype) |
| Subclass Roles: | [`application`](https://www.w3.org/TR/wai-aria-1.3/#application) [`document`](https://www.w3.org/TR/wai-aria-1.3/#document) [`generic`](https://www.w3.org/TR/wai-aria-1.3/#generic) [`none`](https://www.w3.org/TR/wai-aria-1.3/#none) [`range`](https://www.w3.org/TR/wai-aria-1.3/#range) [`rowgroup`](https://www.w3.org/TR/wai-aria-1.3/#rowgroup) [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) [`sectionhead`](https://www.w3.org/TR/wai-aria-1.3/#sectionhead) [`separator`](https://www.w3.org/TR/wai-aria-1.3/#separator) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |

#### `subscript` role

One or more subscripted characters. See related [`superscript`](https://www.w3.org/TR/wai-aria-1.3/#superscript).

The `subscript` role is intended to be used only to mark up typographical conventions that have specific meanings; not for typographical presentation for presentation's sake. In general, authors *SHOULD* use this role only if the absence of the subscript would change the meaning of the content.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) |
| Related Concepts: | `<sub>` and `<sup>` in HTML |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Prohibited States and Properties: | [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) |
| Name From: | prohibited |

#### `suggestion` role

A single proposed change to content.

For example, in an editing system that supports multiple users, one user can suggest a change, and another user would be responsible for accepting or rejecting the suggestion.

Authors *MUST* ensure that a `suggestion` contains either one [`insertion`](https://www.w3.org/TR/wai-aria-1.3/#insertion) child or one [`deletion`](https://www.w3.org/TR/wai-aria-1.3/#deletion) child or ensure that it contains two children where one is an [`insertion`](https://www.w3.org/TR/wai-aria-1.3/#insertion) and the other is a [`deletion`](https://www.w3.org/TR/wai-aria-1.3/#deletion). Authors *MUST* ensure a `suggestion` does not contain any other children.

Authors *MAY* use [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) or [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) to associate the `suggestion` with related information such as comments, authoring info, and time stamps.

```
<p>
  The best pet is a
  <span role="suggestion">
    <span role="deletion">cat</span>
    <span role="insertion">dog</span>
  </span>
</p>
```

When a suggestion is accepted, authors *SHOULD* remove the `suggestion` role, indicating that the proposed revision has been made. After the `suggestion` role is removed, child [`insertion`](https://www.w3.org/TR/wai-aria-1.3/#insertion) and [`deletion`](https://www.w3.org/TR/wai-aria-1.3/#deletion) elements can either be retained to document the revision or replaced with the revised content.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) |
| Allowed Accessibility Child Roles: | [`insertion`](https://www.w3.org/TR/wai-aria-1.3/#insertion) [`deletion`](https://www.w3.org/TR/wai-aria-1.3/#deletion) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Prohibited States and Properties: | [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) |
| Name From: | prohibited |

#### `superscript` role

One or more superscripted characters. See related [`subscript`](https://www.w3.org/TR/wai-aria-1.3/#subscript).

The `superscript` role is intended to be used only to mark up typographical conventions that have specific meanings; not for typographical presentation for presentation's sake. In general, authors *SHOULD* use this role only if the absence of the superscript would change the meaning of the content.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) |
| Related Concepts: | `<sub>` and `<sup>` in HTML |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Prohibited States and Properties: | [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) |
| Name From: | prohibited |

#### `switch` role

A type of checkbox that represents on/off values, as opposed to checked/unchecked values. See related [`checkbox`](https://www.w3.org/TR/wai-aria-1.3/#checkbox).

The [`aria-checked`](https://www.w3.org/TR/wai-aria-1.3/#aria-checked) [attribute](https://dom.spec.whatwg.org/#concept-attribute) of a `switch` indicates whether the input is on (`true`) or off (`false`). The `mixed` value is invalid, and user agents *MUST* treat a `mixed` value as equivalent to `false` for this role.

Note

A `switch` provides approximately the same functionality as a `checkbox` and toggle `button`, but makes it possible for assistive technologies to present the widget in a fashion consistent with its on-screen appearance.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`checkbox`](https://www.w3.org/TR/wai-aria-1.3/#checkbox) |
| Related Concepts: | [`button`](https://www.w3.org/TR/wai-aria-1.3/#button) |
| Required States and Properties: | [`aria-checked`](https://www.w3.org/TR/wai-aria-1.3/#aria-checked) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.3/#aria-expanded) (state) [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.3/#aria-readonly) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-required`](https://www.w3.org/TR/wai-aria-1.3/#aria-required) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | contents author |
| Accessible Name Required: | True |
| Children Presentational: | True |

#### `tab` role

A grouping label providing a mechanism for selecting the tab content that is to be rendered to the user.

If a [`tabpanel`](https://www.w3.org/TR/wai-aria-1.3/#tabpanel) or item in a [`tabpanel`](https://www.w3.org/TR/wai-aria-1.3/#tabpanel) has focus, the associated `tab` is the currently active tab in the [`tablist`](https://www.w3.org/TR/wai-aria-1.3/#tablist), as defined in [Managing Focus](https://www.w3.org/TR/wai-aria-1.3/#managingfocus). [`tablist`](https://www.w3.org/TR/wai-aria-1.3/#tablist) elements, which contain a set of associated [`tab`](https://www.w3.org/TR/wai-aria-1.3/#tab) elements, are typically placed near a series of [`tabpanel`](https://www.w3.org/TR/wai-aria-1.3/#tabpanel) elements, usually preceding it. See the [ARIA Authoring Practices Guide](https://www.w3.org/WAI/ARIA/apg/) for details on implementing a tab set design pattern.

Authors *MUST* ensure [elements](https://dom.spec.whatwg.org/#concept-element) with [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) [`tab`](https://www.w3.org/TR/wai-aria-1.3/#tab) are [accessibility children](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) of an element with the role [`tablist`](https://www.w3.org/TR/wai-aria-1.3/#tablist).

Authors *MUST* ensure that if a `tab` is active, a corresponding `tabpanel` that represents the active `tab` is rendered.

Authors *SHOULD* associate a `tabpanel` [element](https://dom.spec.whatwg.org/#concept-element) with its [`tab`](https://www.w3.org/TR/wai-aria-1.3/#tab), by using the [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) attribute on the tab to reference the tab panel, and/or by using the [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) attribute on the tab panel to reference the tab.

Authors *SHOULD* ensure the [`tabpanel`](https://www.w3.org/TR/wai-aria-1.3/#tabpanel) associated with the currently active tab is [perceivable](https://www.w3.org/TR/wai-aria-1.3/#dfn-perceivable) to the user.

For a single-selectable [`tablist`](https://www.w3.org/TR/wai-aria-1.3/#tablist), authors *SHOULD* [hide from all users](https://www.w3.org/TR/wai-aria-1.3/#dfn-hide-from-all-users) other `tabpanel` [elements](https://dom.spec.whatwg.org/#concept-element) until the user selects the tab associated with that tabpanel. For a multi-selectable [`tablist`](https://www.w3.org/TR/wai-aria-1.3/#tablist), authors *SHOULD* ensure that the [`tab`](https://www.w3.org/TR/wai-aria-1.3/#tab) for each visible [`tabpanel`](https://www.w3.org/TR/wai-aria-1.3/#tabpanel) has the [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.3/#aria-expanded) [attribute](https://dom.spec.whatwg.org/#concept-attribute) set to `true`, and that the `tabs` associated with the remaining [hidden from all users](https://www.w3.org/TR/wai-aria-1.3/#dfn-hide-from-all-users) `tabpanel` elements have their [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.3/#aria-expanded) attributes set to `false`.

Authors *SHOULD* ensure that a selected tab has its [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected) attribute set to `true`, that inactive tab elements have their [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected) attribute set to `false`, and that the currently selected tab provides a visual indication that it is selected.

In certain conditions, a user agent *MAY* provide an implicit value for [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected) for each [`tab`](https://www.w3.org/TR/wai-aria-1.3/#tab) in a [`tablist`](https://www.w3.org/TR/wai-aria-1.3/#tablist), and if it does, the user agent *MUST* ensure the following conditions are met before providing an implicit value:

- The value of [`aria-multiselectable`](https://www.w3.org/TR/wai-aria-1.3/#aria-multiselectable) on the [`tablist`](https://www.w3.org/TR/wai-aria-1.3/#tablist) is `false` or `undefined`.
- None of the [`tab`](https://www.w3.org/TR/wai-aria-1.3/#tab) elements in the [`tablist`](https://www.w3.org/TR/wai-aria-1.3/#tablist) have an explicitly declared value for [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected) or [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.3/#aria-expanded).

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`sectionhead`](https://www.w3.org/TR/wai-aria-1.3/#sectionhead) [`widget`](https://www.w3.org/TR/wai-aria-1.3/#widget) |
| Required Accessibility Parent Roles: | [`tablist`](https://www.w3.org/TR/wai-aria-1.3/#tablist) |
| Supported States and Properties: | [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.3/#aria-expanded) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.3/#aria-posinset) [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected) [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.3/#aria-setsize) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | contents author |
| Accessible Name Required: | True |
| Children Presentational: | True |
| Implicit Value for Role: | Default for [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected) is `false`. |

#### `table` role

A [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) containing data arranged in rows and columns. See related [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid).

The `table` role is intended for tabular containers which are not interactive. If the tabular container maintains a selection state, provides its own two-dimensional navigation, or allows the user to rearrange or otherwise manipulate its contents or the display thereof, authors *SHOULD* use [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid) or [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid) instead.

Authors *SHOULD* provide an accessible name for a `table`, which can be done with the [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) or [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) attribute. Authors *SHOULD* reference a visible label with [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) if a visible label is present for the `table`.

Authors *SHOULD* prefer the use of the host language's semantics for table whenever possible, such as the `<table>` element in HTML.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) |
| Subclass Roles: | [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid) |
| Base Concept: | `<table>` in HTML |
| Allowed Accessibility Child Roles: | [`caption`](https://www.w3.org/TR/wai-aria-1.3/#caption) [`row`](https://www.w3.org/TR/wai-aria-1.3/#row) [`rowgroup`](https://www.w3.org/TR/wai-aria-1.3/#rowgroup) with [accessibility child](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) [`row`](https://www.w3.org/TR/wai-aria-1.3/#row) |
| Supported States and Properties: | [`aria-colcount`](https://www.w3.org/TR/wai-aria-1.3/#aria-colcount) [`aria-rowcount`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowcount) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |

#### `tablist` role

A list of [`tab`](https://www.w3.org/TR/wai-aria-1.3/#tab) [elements](https://dom.spec.whatwg.org/#concept-element), which are references to [`tabpanel`](https://www.w3.org/TR/wai-aria-1.3/#tabpanel) elements.

To be [keyboard accessible](https://www.w3.org/TR/wai-aria-1.3/#dfn-keyboard-accessible), authors *MUST* manage focus of descendants for all instances of this [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role), as described in [Managing Focus](https://www.w3.org/TR/wai-aria-1.3/#managingfocus).

For a single-selectable [`tablist`](https://www.w3.org/TR/wai-aria-1.3/#tablist), authors *SHOULD* [hide from all users](https://www.w3.org/TR/wai-aria-1.3/#dfn-hide-from-all-users) other `tabpanel` [elements](https://dom.spec.whatwg.org/#concept-element) until the user selects the tab associated with that tabpanel. For a multi-selectable [`tablist`](https://www.w3.org/TR/wai-aria-1.3/#tablist), authors *SHOULD* ensure that the [`tab`](https://www.w3.org/TR/wai-aria-1.3/#tab) for each visible [`tabpanel`](https://www.w3.org/TR/wai-aria-1.3/#tabpanel) has the [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.3/#aria-expanded) [attribute](https://dom.spec.whatwg.org/#concept-attribute) set to `true`, and that the `tabs` associated with the remaining [hidden from all users](https://www.w3.org/TR/wai-aria-1.3/#dfn-hide-from-all-users) `tabpanel` elements have their [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.3/#aria-expanded) attributes set to `false`.

[`tablist`](https://www.w3.org/TR/wai-aria-1.3/#tablist) elements are typically placed near, and usually preceding, a series of [`tabpanel`](https://www.w3.org/TR/wai-aria-1.3/#tabpanel) elements. See the [ARIA Authoring Practices Guide](https://www.w3.org/WAI/ARIA/apg/) for details on implementing a tab set design pattern.

Elements with the role [`tablist`](https://www.w3.org/TR/wai-aria-1.3/#tablist) have an implicit [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.3/#aria-orientation) value of `horizontal`.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`composite`](https://www.w3.org/TR/wai-aria-1.3/#composite) |
| Allowed Accessibility Child Roles: | [`tab`](https://www.w3.org/TR/wai-aria-1.3/#tab) |
| Supported States and Properties: | [`aria-multiselectable`](https://www.w3.org/TR/wai-aria-1.3/#aria-multiselectable) [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.3/#aria-orientation) |
| Inherited States and Properties: | [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.3/#aria-activedescendant) [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |
| Implicit Value for Role: | Default for [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.3/#aria-orientation) is `horizontal`. |

#### `tabpanel` role

A container for the resources associated with a [`tab`](https://www.w3.org/TR/wai-aria-1.3/#tab), where each [`tab`](https://www.w3.org/TR/wai-aria-1.3/#tab) is contained in a [`tablist`](https://www.w3.org/TR/wai-aria-1.3/#tablist).

Authors *MUST* ensure that if a `tab` is active, a corresponding `tabpanel` that represents the active `tab` is rendered.

Authors *SHOULD* associate a `tabpanel` [element](https://dom.spec.whatwg.org/#concept-element) with its [`tab`](https://www.w3.org/TR/wai-aria-1.3/#tab), by using the [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) attribute on the tab to reference the tab panel, and/or by using the [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) attribute on the tab panel to reference the tab.

[`tablist`](https://www.w3.org/TR/wai-aria-1.3/#tablist) elements are typically placed near, and usually preceding, a series of [`tabpanel`](https://www.w3.org/TR/wai-aria-1.3/#tabpanel) elements. See the [ARIA Authoring Practices Guide](https://www.w3.org/WAI/ARIA/apg/) for details on implementing a tab set design pattern.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |
| Accessible Name Required: | True |

#### `term` role

A word or phrase with an optional corresponding definition. See related [`definition`](https://www.w3.org/TR/wai-aria-1.3/#definition).

The `term` role is used to explicitly identify a word or phrase for which a [`definition`](https://www.w3.org/TR/wai-aria-1.3/#definition) has been provided by the author or is expected to be provided by the user. If there is an existing [`definition`](https://www.w3.org/TR/wai-aria-1.3/#definition), or a form or form control to enter a definition, authors *SHOULD* set [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) to point to the related element.

Authors *SHOULD NOT* use the `term` role on interactive elements such as links because doing so could prevent users of [assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) from interacting with those elements.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) |
| Related Concepts: | `<dfn>` in HTML |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Prohibited States and Properties: | [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) |
| Name From: | prohibited |

#### `textbox` role

A type of input that allows free-form text as its value.

If the [`aria-multiline`](https://www.w3.org/TR/wai-aria-1.3/#aria-multiline) [attribute](https://dom.spec.whatwg.org/#concept-attribute) is `true`, the [widget](https://www.w3.org/TR/wai-aria-1.3/#dfn-widget) accepts line breaks within the input, as in an HTML `textarea`. Otherwise, this is a simple text box. The intended use is for languages that do not have a text input [element](https://dom.spec.whatwg.org/#concept-element), or cases in which an element with different [semantics](https://www.w3.org/TR/wai-aria-1.3/#dfn-semantics) is repurposed as a text field.

Authors *MUST* limit the children of a textbox to non-interactive, entirely presentational elements such as icons used to visually convey information that is already exposed in an accessible manner. Examples include:

- an error icon, where the containing textbox has been provided an [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid), [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage), or both attributes;
- an icon of a user silhouette, where the textbox is also visibly labeled or provided an accessible name of "name" or "username"; and
- a graphical status indicator, such as a gauge to represent characters remaining, which represents dynamically updating text available outside of the textbox.

Note

In most user agent implementations, the default behavior of the `ENTER` or `RETURN` key is different between the single-line and multi-line text fields in HTML. When user has focus in a single-line `<input type="text">` element, the keystroke usually submits the form. When user has focus in a multi-line `<textarea>` element, the keystroke inserts a line break. The WAI-ARIA `textbox` role differentiates these types of boxes with the [`aria-multiline`](https://www.w3.org/TR/wai-aria-1.3/#aria-multiline) attribute, so authors are advised to be aware of this distinction when designing the field.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`input`](https://www.w3.org/TR/wai-aria-1.3/#input) |
| Subclass Roles: | [`searchbox`](https://www.w3.org/TR/wai-aria-1.3/#searchbox) |
| Related Concepts: | `<textarea>` in HTML `<input type="text">` in HTML |
| Supported States and Properties: | [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.3/#aria-activedescendant) [`aria-autocomplete`](https://www.w3.org/TR/wai-aria-1.3/#aria-autocomplete) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) [`aria-multiline`](https://www.w3.org/TR/wai-aria-1.3/#aria-multiline) [`aria-placeholder`](https://www.w3.org/TR/wai-aria-1.3/#aria-placeholder) [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.3/#aria-readonly) [`aria-required`](https://www.w3.org/TR/wai-aria-1.3/#aria-required) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |
| Accessible Name Required: | True |

#### `time` role

An element that represents a specific point in time.

Note

At the present time, there are no WAI-ARIA properties corresponding to the `datetime` attribute supported on `<time>` in HTML. The addition of this property will be considered for ARIA version 1.3.

Authors *SHOULD* limit text contents to a valid date- or time-related string, or apply this future `datetime`-equivalent property to the element which has role `time`.

Examples of valid date- or time-related strings as text contents of an element with the `time` role:

- A valid month string: `<span role="time">2019-11</span>`
- A valid date string: `<span role="time">2019-11-18</span>`
- A valid yearless date string: `<span role="time">11-18</span>`
- A valid time string: `<span role="time">09:54:39</span>`
- A valid floating date and time string: `<span role="time">2019-11-18T14:54</span>`
- A valid time-zone offset string: `<span role="time">-08:00</span>`
- A valid global date and time string: `<span role="time">2019-11-18T14:54Z</span>`
- A valid week string: `<span role="time">2019-W47</span>`
- Four or more ASCII digits, at least one of which is not U+0030 DIGIT ZERO (0): `<span role="time">0001</span>`
- A valid duration string: `<span role="time">4h 18m 3s</span>`

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) |
| Related Concepts: | `<time>` in HTML |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Prohibited States and Properties: | [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) |
| Name From: | prohibited |

#### `timer` role

A section of content containing a numerical counter which indicates an amount of elapsed time from a start point, or the time remaining until an end point.

The text contents of the timer [object](https://www.w3.org/TR/wai-aria-1.3/#dfn-object) indicate the current time measurement, and are updated as that amount changes. The timer value is not necessarily machine parsable, but authors *SHOULD* update the text contents at fixed intervals, except when the timer is paused or reaches an end-point.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`status`](https://www.w3.org/TR/wai-aria-1.3/#status) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |

#### `toolbar` role

A collection of commonly used function buttons or controls represented in compact visual form.

The toolbar is often a subset of functions found in a [`menubar`](https://www.w3.org/TR/wai-aria-1.3/#menubar), designed to reduce user effort in using these functions. Authors *MUST* supply a label on each toolbar when the application contains more than one toolbar.

Authors *MAY* manage focus of descendants for all instances of this [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role), as described in [Managing Focus](https://www.w3.org/TR/wai-aria-1.3/#managingfocus).

Elements with the role `toolbar` have an implicit [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.3/#aria-orientation) value of `horizontal`.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`group`](https://www.w3.org/TR/wai-aria-1.3/#group) |
| Related Concepts: | [`menubar`](https://www.w3.org/TR/wai-aria-1.3/#menubar) |
| Supported States and Properties: | [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.3/#aria-orientation) |
| Inherited States and Properties: | [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.3/#aria-activedescendant) [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |
| Implicit Value for Role: | Default for [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.3/#aria-orientation) is `horizontal`. |

#### `tooltip` role

A contextual popup that displays a description for an element.

The `tooltip` typically becomes visible, after a short delay, in response to a mouse hover, or after the [accessibility parent](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-parent) receives keyboard focus. The use of a WAI-ARIA tooltip is a supplement to the normal tooltip behavior of the user agent.

Note

Typical tooltip delays last from one to five seconds.

Authors *SHOULD* ensure that elements with the [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) `tooltip` are referenced through the use of [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) before or at the time the tooltip is displayed.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.3/#section) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Prohibited States and Properties: | [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) |
| Name From: | prohibited |

#### `tree` role

A [`widget`](https://www.w3.org/TR/wai-aria-1.3/#widget) that allows the user to select one or more items from a hierarchically organized collection.

To be [keyboard accessible](https://www.w3.org/TR/wai-aria-1.3/#dfn-keyboard-accessible), authors *MUST* manage focus of descendants for all instances of this [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role), as described in [Managing Focus](https://www.w3.org/TR/wai-aria-1.3/#managingfocus).

Elements with the role `tree` have an implicit [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.3/#aria-orientation) value of `vertical`.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`select`](https://www.w3.org/TR/wai-aria-1.3/#select) |
| Subclass Roles: | [`treegrid`](https://www.w3.org/TR/wai-aria-1.3/#treegrid) |
| Allowed Accessibility Child Roles: | [`treeitem`](https://www.w3.org/TR/wai-aria-1.3/#treeitem) |
| Supported States and Properties: | [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) [`aria-multiselectable`](https://www.w3.org/TR/wai-aria-1.3/#aria-multiselectable) [`aria-required`](https://www.w3.org/TR/wai-aria-1.3/#aria-required) |
| Inherited States and Properties: | [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.3/#aria-activedescendant) [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.3/#aria-orientation) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
| Name From: | author |
| Accessible Name Required: | True |
| Implicit Value for Role: | Default for [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.3/#aria-orientation) is `vertical`. |

#### `treegrid` role

A [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid) whose rows can be expanded and collapsed in the same manner as for a [`tree`](https://www.w3.org/TR/wai-aria-1.3/#tree).

If [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.3/#aria-readonly) is set on an [element](https://dom.spec.whatwg.org/#concept-element) with [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) `treegrid`, [user agents](https://infra.spec.whatwg.org/#user-agent) *MUST* propagate the value to all [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell) elements that are [accessibility descendants](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-descendant) of the `treegrid` and expose the value in the accessibility API. An author *MAY* override the propagated value of [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.3/#aria-readonly) for an individual [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell) element.

When the [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.3/#aria-readonly) attribute is applied to a [focusable](https://www.w3.org/TR/wai-aria-1.3/#dfn-focusable) [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell), it indicates whether the content contained in the [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell) is editable. The [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.3/#aria-readonly) attribute does not represent availability of functions for navigating or manipulating the `treegrid` itself.

In a `treegrid` that provides content editing functions, if the content of a focusable [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell) element is not editable, authors *MAY* set [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.3/#aria-readonly) to `true` on the [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell) element. However, if a `treegrid` presents a collection of elements that do not support [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.3/#aria-readonly), such as a collection of [`link`](https://www.w3.org/TR/wai-aria-1.3/#link) elements, it is not necessary for the author to specify a value for [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.3/#aria-readonly).

To be [keyboard accessible](https://www.w3.org/TR/wai-aria-1.3/#dfn-keyboard-accessible), authors *MUST* manage focus of descendants for all instances of this [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role), as described in [Managing Focus](https://www.w3.org/TR/wai-aria-1.3/#managingfocus).

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`grid`](https://www.w3.org/TR/wai-aria-1.3/#grid) [`tree`](https://www.w3.org/TR/wai-aria-1.3/#tree) |
| Allowed Accessibility Child Roles: | [`caption`](https://www.w3.org/TR/wai-aria-1.3/#caption) [`row`](https://www.w3.org/TR/wai-aria-1.3/#row) [`rowgroup`](https://www.w3.org/TR/wai-aria-1.3/#rowgroup) with [accessibility child](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) [`row`](https://www.w3.org/TR/wai-aria-1.3/#row) |
| Inherited States and Properties: | [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.3/#aria-activedescendant) [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-colcount`](https://www.w3.org/TR/wai-aria-1.3/#aria-colcount) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-multiselectable`](https://www.w3.org/TR/wai-aria-1.3/#aria-multiselectable) [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.3/#aria-orientation) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.3/#aria-readonly) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-required`](https://www.w3.org/TR/wai-aria-1.3/#aria-required) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) [`aria-rowcount`](https://www.w3.org/TR/wai-aria-1.3/#aria-rowcount) |
| Name From: | author |
| Accessible Name Required: | True |

#### `treeitem` role

An item in a [`tree`](https://www.w3.org/TR/wai-aria-1.3/#tree).

A [`treeitem`](https://www.w3.org/TR/wai-aria-1.3/#treeitem) [element](https://dom.spec.whatwg.org/#concept-element) can contain a sub-level group of elements that can be expanded or collapsed. An expandable collection of `treeitem` elements are enclosed in an element with the [`group`](https://www.w3.org/TR/wai-aria-1.3/#group) [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role).

Authors *MUST* ensure [elements](https://dom.spec.whatwg.org/#concept-element) with [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) `treeitem` are [accessibility children](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) of an element with role [`tree`](https://www.w3.org/TR/wai-aria-1.3/#tree) or an element with role [`group`](https://www.w3.org/TR/wai-aria-1.3/#group) that is the [accessibility child](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-child) of an element with role [`treeitem`](https://www.w3.org/TR/wai-aria-1.3/#treeitem).

In certain conditions, a user agent *MAY* provide an implicit value for [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected) for each [`treeitem`](https://www.w3.org/TR/wai-aria-1.3/#treeitem) in a [`tree`](https://www.w3.org/TR/wai-aria-1.3/#tree), and if it does, the user agent *MUST* ensure the following conditions are met before providing an implicit value:

- The value of [`aria-multiselectable`](https://www.w3.org/TR/wai-aria-1.3/#aria-multiselectable) on the [`tree`](https://www.w3.org/TR/wai-aria-1.3/#tree) is `false` or `undefined`.
- None of the [`treeitem`](https://www.w3.org/TR/wai-aria-1.3/#treeitem) elements in the [`tree`](https://www.w3.org/TR/wai-aria-1.3/#tree) have an explicitly declared value for [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected) or [`aria-checked`](https://www.w3.org/TR/wai-aria-1.3/#aria-checked).

If a user agent provides an implicit [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected) value for a [`treeitem`](https://www.w3.org/TR/wai-aria-1.3/#treeitem), the value *SHOULD* be `true` if the [`treeitem`](https://www.w3.org/TR/wai-aria-1.3/#treeitem) has DOM focus or the [`tree`](https://www.w3.org/TR/wai-aria-1.3/#tree) has DOM focus and the [`treeitem`](https://www.w3.org/TR/wai-aria-1.3/#treeitem) is referenced by [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.3/#aria-activedescendant). Otherwise, if a user agent provides an implicit [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected) value for a [`treeitem`](https://www.w3.org/TR/wai-aria-1.3/#treeitem), the value *SHOULD* be `false`.

Authors *MAY* indicate selection for [`treeitem`](https://www.w3.org/TR/wai-aria-1.3/#treeitem) elements using either [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected) or [`aria-checked`](https://www.w3.org/TR/wai-aria-1.3/#aria-checked). Some user interfaces indicate selection with [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected) in single-select trees and with [`aria-checked`](https://www.w3.org/TR/wai-aria-1.3/#aria-checked) in multi-select trees. Authors *SHOULD NOT* specify both [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected) and [`aria-checked`](https://www.w3.org/TR/wai-aria-1.3/#aria-checked) on [`treeitem`](https://www.w3.org/TR/wai-aria-1.3/#treeitem) elements contained by the same [`tree`](https://www.w3.org/TR/wai-aria-1.3/#tree) except in the extremely rare circumstances where all the following conditions are met:

- The meaning and purpose of [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected) is different from the meaning and purpose of [`aria-checked`](https://www.w3.org/TR/wai-aria-1.3/#aria-checked) in the user interface.
- The user interface makes the meaning and purpose of each state apparent.
- The user interface provides a separate method for controlling each state.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`listitem`](https://www.w3.org/TR/wai-aria-1.3/#listitem) [`option`](https://www.w3.org/TR/wai-aria-1.3/#option) |
| Required Accessibility Parent Roles: | [`tree`](https://www.w3.org/TR/wai-aria-1.3/#tree) [`group`](https://www.w3.org/TR/wai-aria-1.3/#group) with [accessibility parent](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-parent) [`treeitem`](https://www.w3.org/TR/wai-aria-1.3/#treeitem) |
| Supported States and Properties: | [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.3/#aria-expanded) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) [`aria-level`](https://www.w3.org/TR/wai-aria-1.3/#aria-level) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-checked`](https://www.w3.org/TR/wai-aria-1.3/#aria-checked) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.3/#aria-posinset) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) [`aria-selected`](https://www.w3.org/TR/wai-aria-1.3/#aria-selected) (state) [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.3/#aria-setsize) |
| Name From: | contents author |
| Accessible Name Required: | True |

#### `widget` abstract role

An interactive component of a graphical user interface (GUI).

Widgets are discrete user interface objects with which the user can interact. Widget [roles](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) map to standard features in [accessibility APIs](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-api). When the user navigates an element assigned any of the non-abstract subclass roles of `widget`, [assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) that typically intercept standard keyboard events *SHOULD* switch to an application browsing mode, and pass keyboard events through to the web application. The intent is to hint to certain [assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology) to switch from normal browsing mode into a mode more appropriate for interacting with a web application; some [user agents](https://infra.spec.whatwg.org/#user-agent) have a browse navigation mode where keys, such as up and down arrows, are used to browse the document, and this native behavior prevents the use of these keys by a web application.

`widget` is an [abstract role](https://www.w3.org/TR/wai-aria-1.3/#isAbstract) used for the ontology. Authors *MUST NOT* use `widget` role in content.

| Characteristic | Value |
| --- | --- |
| Is Abstract: | True |
| Superclass Role: | [`roletype`](https://www.w3.org/TR/wai-aria-1.3/#roletype) |
| Subclass Roles: | [`command`](https://www.w3.org/TR/wai-aria-1.3/#command) [`composite`](https://www.w3.org/TR/wai-aria-1.3/#composite) [`gridcell`](https://www.w3.org/TR/wai-aria-1.3/#gridcell) [`input`](https://www.w3.org/TR/wai-aria-1.3/#input) [`progressbar`](https://www.w3.org/TR/wai-aria-1.3/#progressbar) [`row`](https://www.w3.org/TR/wai-aria-1.3/#row) [`scrollbar`](https://www.w3.org/TR/wai-aria-1.3/#scrollbar) [`separator`](https://www.w3.org/TR/wai-aria-1.3/#separator) [`tab`](https://www.w3.org/TR/wai-aria-1.3/#tab) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |

#### `window` abstract role

A browser or application window.

[Elements](https://dom.spec.whatwg.org/#concept-element) with this [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) have a window-like behavior in a graphical user interface (GUI) context, regardless of whether they are implemented as a native window in the operating system, or merely as a section of the document styled to look like a window.

`window` is an [abstract role](https://www.w3.org/TR/wai-aria-1.3/#isAbstract) used for the ontology. Authors *MUST NOT* use `window` role in content.

Note

In the description of this role, the term "application" does not refer to the [`application`](https://www.w3.org/TR/wai-aria-1.3/#application) role, which specifies specific assistive technology behaviors.

| Characteristic | Value |
| --- | --- |
| Is Abstract: | True |
| Superclass Role: | [`roletype`](https://www.w3.org/TR/wai-aria-1.3/#roletype) |
| Subclass Roles: | [`dialog`](https://www.w3.org/TR/wai-aria-1.3/#dialog) |
| Supported States and Properties: | [`aria-modal`](https://www.w3.org/TR/wai-aria-1.3/#aria-modal) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.3/#aria-atomic) [`aria-braillelabel`](https://www.w3.org/TR/wai-aria-1.3/#aria-braillelabel) [`aria-brailleroledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-brailleroledescription) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.3/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.3/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.3/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) [`aria-description`](https://www.w3.org/TR/wai-aria-1.3/#aria-description) [`aria-details`](https://www.w3.org/TR/wai-aria-1.3/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.3/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.3/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.3/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.3/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.3/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.3/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.3/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.3/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.3/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.3/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.3/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.3/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.3/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.3/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.3/#aria-roledescription) |
