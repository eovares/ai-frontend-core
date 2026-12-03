## 5. The Roles Model

This section defines WAI-ARIA [roles](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) and describes their characteristics and properties.

The roles, their characteristics, the states and properties they support, and specification of how they may be used in markup, shall be considered normative.

In order to reflect the content in the DOM, user agents *SHOULD* map the role attribute to the appropriate value in the implemented accessibility API, and user agents *SHOULD* update the mapping when the role attribute changes.

### 5.1 Relationships Between Concepts

The Roles Model uses the following relationships to relate WAI-ARIA roles to each other and to concepts from other specifications, such as HTML.

#### 5.1.1 Superclass Role

The [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) that the current subclassed role extends in the Roles Model. This extension causes all the properties and constraints of the superclass role to propagate to the subclass role. Other than well known stable specifications, inheritance may be restricted to items defined inside this specification, so that external items cannot be changed and affect inherited [classes](https://www.w3.org/TR/wai-aria-1.2/#dfn-class).

#### 5.1.2 Subclass Roles

Informative list of [roles](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) for which this role is the superclass. This is provided to facilitate reading of the specification but adds no new information.

#### 5.1.3 Related Concepts

Informative data about a similar or related idea from other specifications. Concepts that are related are not necessarily identical. Related concepts do not inherit properties from each other. Hence if the definition of one concept changes, the properties, behavior, and definition of its related concept is not affected.

For example, a progress bar is like a status indicator. Therefore, the [`progressbar`](https://www.w3.org/TR/wai-aria-1.2/#progressbar) [widget](https://www.w3.org/TR/wai-aria-1.2/#dfn-widget) has a related concept which includes [`status`](https://www.w3.org/TR/wai-aria-1.2/#status). However, if the definition of [`status`](https://www.w3.org/TR/wai-aria-1.2/#status) is modified, the definition of a [`progressbar`](https://www.w3.org/TR/wai-aria-1.2/#progressbar) is not affected.

#### 5.1.4 Base Concept

Informative data about [objects](https://www.w3.org/TR/wai-aria-1.2/#dfn-object) that are considered prototypes for the [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role). Base concept is similar to type, but without inheritance of limitations and properties. Base concepts are designed as a substitute for inheritance for external concepts. A base concept is like a [related concept](https://www.w3.org/TR/wai-aria-1.2/#relatedConcept) except that the base concept is almost identical to the role definition.

For example, the [`checkbox`](https://www.w3.org/TR/wai-aria-1.2/#checkbox) defined in this document has similar functionality and anticipated behavior to a `<input[type="checkbox"]>` defined in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)]. Therefore, a [`checkbox`](https://www.w3.org/TR/wai-aria-1.2/#checkbox) has an [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] `checkbox` as a `baseConcept`. However, if the original [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] checkbox baseConcept definition is modified, the definition of a [`checkbox`](https://www.w3.org/TR/wai-aria-1.2/#checkbox) in this document will not be affected, because there is no actual inheritance of the respective type.

### 5.2 Characteristics of Roles

Roles are defined and described by their characteristics. Characteristics define the structural function of a role, such as what a role is, concepts behind it, and what instances the role can or must contain. In the case of [widgets](https://www.w3.org/TR/wai-aria-1.2/#dfn-widget) this also includes how it interacts with the [user agent](https://www.w3.org/TR/wai-aria-1.2/#dfn-user-agent) based on mapping to HTML forms. States and properties from WAI-ARIA that are supported by the role are also indicated.

Roles define the following characteristics.

#### 5.2.1 Abstract Roles

- **Values**
  Boolean

Abstract [roles](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) are the foundation upon which all other WAI-ARIA roles are built. Content authors *MUST NOT* use abstract roles because they are not implemented in the API binding. User agents *MUST NOT* map abstract roles to the standard role mechanism of the accessibility API. Abstract roles are provided to help with the following:

1. Organize the Roles Model and provide roles with a meaning in the context of known concepts.
2. Streamline the addition of roles that include necessary features.

#### 5.2.2 Required States and Properties

[States](https://www.w3.org/TR/wai-aria-1.2/#dfn-state) and [properties](https://www.w3.org/TR/wai-aria-1.2/#dfn-property) specifically required for the [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) and subclass roles. Content authors *MUST* provide a non-empty value for required states and properties. Content authors *MUST NOT* use the value `undefined` for required states and properties, unless `undefined` is an explicitly-supported value of that state or property.

When an [object](https://www.w3.org/TR/wai-aria-1.2/#dfn-object) inherits from multiple ancestors and one ancestor indicates that property is supported while another ancestor indicates that it is required, the property is required in the inheriting object.

Note

A host language attribute with the appropriate [implicit WAI-ARIA semantic](https://www.w3.org/TR/wai-aria-1.2/#implicit_semantics) fulfills this requirement.

#### 5.2.3 Supported States and Properties

[States](https://www.w3.org/TR/wai-aria-1.2/#dfn-state) and [properties](https://www.w3.org/TR/wai-aria-1.2/#dfn-property) specifically applicable to the [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) and child roles. Content authors *MAY* provide values for supported states and properties, but need not in cases where default values are sufficient. [User agents](https://www.w3.org/TR/wai-aria-1.2/#dfn-user-agent) *MUST* map all supported states and properties for the role to an accessibility API. If the state or property is undefined and it has a default value for the role, [user agents](https://www.w3.org/TR/wai-aria-1.2/#dfn-user-agent) *SHOULD* expose the default value.

Note

A host language attribute with the appropriate [implicit WAI-ARIA semantic](https://www.w3.org/TR/wai-aria-1.2/#implicit_semantics) fulfills this requirement.

#### 5.2.4 Inherited States and Properties

Informative list of properties that are inherited by a [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) from superclass roles. [States](https://www.w3.org/TR/wai-aria-1.2/#dfn-state) and [properties](https://www.w3.org/TR/wai-aria-1.2/#dfn-property) are inherited from superclass roles in the Roles Model, not from ancestor [elements](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) in the DOM tree. These properties are not explicitly defined on the role, as the inheritance of properties is automatic. This information is provided to facilitate reading of the specification. The set of supported states and properties combined with inherited states and properties forms the full set of states and properties supported by the role.

#### 5.2.5 Prohibited States and Properties

List of states and properties that are prohibited on a [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role). Authors *MUST NOT* specify a prohibited state or property.

Note

A host language attribute with the appropriate [implicit WAI-ARIA semantic](https://www.w3.org/TR/wai-aria-1.2/#implicit_semantics) would also prohibit a state or property in this section.

#### 5.2.6 Required Owned Elements

Any [element](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) that will be [owned](https://www.w3.org/TR/wai-aria-1.2/#dfn-owned-element) by the element with this [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role). For example, an element with the role [`list`](https://www.w3.org/TR/wai-aria-1.2/#list) will own at least one element with the role [`listitem`](https://www.w3.org/TR/wai-aria-1.2/#listitem).

When multiple roles are specified as *required owned elements* for a role, at least one instance of one required [owned](https://www.w3.org/TR/wai-aria-1.2/#dfn-owned-element) element is expected. This specification does *not* require an instance of each of the listed owned roles. For example, a `menu` should have at least one instance of a `menuitem`, `menuitemcheckbox`, *or* `menuitemradio`. The `menu` role does not require one instance of each.

There may be times that required [owned](https://www.w3.org/TR/wai-aria-1.2/#dfn-owned-element) elements are missing, for example, while editing or while loading a data set. When a widget is missing *required owned elements* due to script execution or loading, authors *MUST* mark a containing element with [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) equal to `true`. For example, until a page is fully initialized and complete, an author could mark the document element as busy.

Note

A role that has 'required owned elements' does not imply the reverse relationship. While processing of a role may be incomplete without elements of given roles present as descendants, elements with roles in this list do not always have to be found within elements of the given role. See [required context role](https://www.w3.org/TR/wai-aria-1.2/#scope) for requirements about the context where elements of a given role will be contained.

Note

An element with a [subclass role](https://www.w3.org/TR/wai-aria-1.2/#subclassroles) of the 'required owned element' does not fulfill this requirement. For example, the [`listbox`](https://www.w3.org/TR/wai-aria-1.2/#listbox) role requires ownership of an element using the [`option`](https://www.w3.org/TR/wai-aria-1.2/#option) or [`group`](https://www.w3.org/TR/wai-aria-1.2/#group) role. Although the [`group`](https://www.w3.org/TR/wai-aria-1.2/#group) role is the superclass of [`row`](https://www.w3.org/TR/wai-aria-1.2/#row), adding an [owned](https://www.w3.org/TR/wai-aria-1.2/#dfn-owned-element) element with a role of [`row`](https://www.w3.org/TR/wai-aria-1.2/#row) will not fulfill the requirement that [`listbox`](https://www.w3.org/TR/wai-aria-1.2/#listbox) owns an [`option`](https://www.w3.org/TR/wai-aria-1.2/#option) or a [`group`](https://www.w3.org/TR/wai-aria-1.2/#group).

Note

An element with the appropriate [implicit WAI-ARIA semantic](https://www.w3.org/TR/wai-aria-1.2/#implicit_semantics) fulfills this requirement.

#### 5.2.7 Required Context Role

The required context role defines the owning container where this [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) is allowed. If a role has a required context, authors *MUST* ensure that an element with the role is contained inside (or [owned](https://www.w3.org/TR/wai-aria-1.2/#dfn-owned-element) by) an element with the required context role. For example, an element with role `listitem` is only meaningful when contained inside (or [owned](https://www.w3.org/TR/wai-aria-1.2/#dfn-owned-element) by) an element with role `list`.

Note

A role that has 'required context role' does not imply the reverse relationship. While an element with the given role needs to appear within an element of the listed role(s) in order to be meaningful, elements of the listed roles do not always need descendant elements of the given role in order to be meaningful. See [required owned elements](https://www.w3.org/TR/wai-aria-1.2/#mustContain) for requirements about elements that require presence of a given descendant to be processed properly.

Note

An element with the appropriate [implicit WAI-ARIA semantic](https://www.w3.org/TR/wai-aria-1.2/#implicit_semantics) fulfills this requirement.

#### 5.2.8 Accessible Name Calculation

- **Values**
  One of the following values: author: name comes from values provided by the author in explicit markup features such as the [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) attribute, the [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) attribute, or the host language labeling mechanism, such as the `alt` or `title` attributes in HTML, with HTML `title` attribute having the lowest precedence for specifying a text alternative. contents: name comes from the text value of the [element](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) [node](https://www.w3.org/TR/wai-aria-1.2/#dfn-node). Although this may be allowed in addition to "author" in some [roles](https://www.w3.org/TR/wai-aria-1.2/#dfn-role), this is used in content only if higher priority "author" features are not provided. Priority is defined by the [accessible name and description computation](https://www.w3.org/TR/accname-1.2/#mapping_additional_nd_te) algorithm [[ACCNAME-1.2](https://www.w3.org/TR/wai-aria-1.2/#bib-accname-1.2)]. prohibited: the element does not support name from author. Authors *MUST NOT* use the [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) or [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) attributes to name the element.

##### 5.2.8.1 Name Computation

[Name Computation](https://www.w3.org/TR/accname-1.2/#mapping_additional_nd_name) is defined in the Accessible Name and Description specification.

##### 5.2.8.2 Description Computation

[Description Computation](https://www.w3.org/TR/accname-1.2/#mapping_additional_nd_description) is defined in the Accessible Name and Description specification.

##### 5.2.8.3 Accessible Name and Description Computation

[Accessible Name and Description Computation](https://www.w3.org/TR/accname-1.2/#mapping_additional_nd_te) is defined in the Accessible Name and Description specification.

##### 5.2.8.4 Roles Supporting Name from Author

- [`alert`](https://www.w3.org/TR/wai-aria-1.2/#alert)
- [`alertdialog`](https://www.w3.org/TR/wai-aria-1.2/#alertdialog) (name required)
- [`application`](https://www.w3.org/TR/wai-aria-1.2/#application) (name required)
- [`article`](https://www.w3.org/TR/wai-aria-1.2/#article)
- [`banner`](https://www.w3.org/TR/wai-aria-1.2/#banner)
- [`blockquote`](https://www.w3.org/TR/wai-aria-1.2/#blockquote)
- [`button`](https://www.w3.org/TR/wai-aria-1.2/#button) (name required)
- [`cell`](https://www.w3.org/TR/wai-aria-1.2/#cell)
- [`checkbox`](https://www.w3.org/TR/wai-aria-1.2/#checkbox) (name required)
- [`columnheader`](https://www.w3.org/TR/wai-aria-1.2/#columnheader) (name required)
- [`combobox`](https://www.w3.org/TR/wai-aria-1.2/#combobox) (name required)
- [`command`](https://www.w3.org/TR/wai-aria-1.2/#command)
- [`complementary`](https://www.w3.org/TR/wai-aria-1.2/#complementary)
- [`composite`](https://www.w3.org/TR/wai-aria-1.2/#composite)
- [`contentinfo`](https://www.w3.org/TR/wai-aria-1.2/#contentinfo)
- [`definition`](https://www.w3.org/TR/wai-aria-1.2/#definition)
- [`dialog`](https://www.w3.org/TR/wai-aria-1.2/#dialog) (name required)
- [`directory`](https://www.w3.org/TR/wai-aria-1.2/#directory)
- [`document`](https://www.w3.org/TR/wai-aria-1.2/#document)
- [`feed`](https://www.w3.org/TR/wai-aria-1.2/#feed)
- [`figure`](https://www.w3.org/TR/wai-aria-1.2/#figure)
- [`form`](https://www.w3.org/TR/wai-aria-1.2/#form)
- [`grid`](https://www.w3.org/TR/wai-aria-1.2/#grid) (name required)
- [`gridcell`](https://www.w3.org/TR/wai-aria-1.2/#gridcell)
- [`group`](https://www.w3.org/TR/wai-aria-1.2/#group)
- [`heading`](https://www.w3.org/TR/wai-aria-1.2/#heading) (name required)
- [`img`](https://www.w3.org/TR/wai-aria-1.2/#img) (name required)
- [`input`](https://www.w3.org/TR/wai-aria-1.2/#input)
- [`landmark`](https://www.w3.org/TR/wai-aria-1.2/#landmark)
- [`link`](https://www.w3.org/TR/wai-aria-1.2/#link) (name required)
- [`list`](https://www.w3.org/TR/wai-aria-1.2/#list)
- [`listbox`](https://www.w3.org/TR/wai-aria-1.2/#listbox) (name required)
- [`listitem`](https://www.w3.org/TR/wai-aria-1.2/#listitem)
- [`log`](https://www.w3.org/TR/wai-aria-1.2/#log)
- [`main`](https://www.w3.org/TR/wai-aria-1.2/#main)
- [`marquee`](https://www.w3.org/TR/wai-aria-1.2/#marquee) (name required)
- [`math`](https://www.w3.org/TR/wai-aria-1.2/#math)
- [`meter`](https://www.w3.org/TR/wai-aria-1.2/#meter) (name required)
- [`menu`](https://www.w3.org/TR/wai-aria-1.2/#menu)
- [`menubar`](https://www.w3.org/TR/wai-aria-1.2/#menubar)
- [`menuitem`](https://www.w3.org/TR/wai-aria-1.2/#menuitem) (name required)
- [`menuitemcheckbox`](https://www.w3.org/TR/wai-aria-1.2/#menuitemcheckbox) (name required)
- [`menuitemradio`](https://www.w3.org/TR/wai-aria-1.2/#menuitemradio) (name required)
- [`navigation`](https://www.w3.org/TR/wai-aria-1.2/#navigation)
- [`note`](https://www.w3.org/TR/wai-aria-1.2/#note)
- [`option`](https://www.w3.org/TR/wai-aria-1.2/#option) (name required)
- [`progressbar`](https://www.w3.org/TR/wai-aria-1.2/#progressbar) (name required)
- [`radio`](https://www.w3.org/TR/wai-aria-1.2/#radio) (name required)
- [`radiogroup`](https://www.w3.org/TR/wai-aria-1.2/#radiogroup) (name required)
- [`range`](https://www.w3.org/TR/wai-aria-1.2/#range)
- [`region`](https://www.w3.org/TR/wai-aria-1.2/#region) (name required)
- [`row`](https://www.w3.org/TR/wai-aria-1.2/#row)
- [`rowgroup`](https://www.w3.org/TR/wai-aria-1.2/#rowgroup)
- [`rowheader`](https://www.w3.org/TR/wai-aria-1.2/#rowheader) (name required)
- [`scrollbar`](https://www.w3.org/TR/wai-aria-1.2/#scrollbar)
- [`search`](https://www.w3.org/TR/wai-aria-1.2/#search)
- [`searchbox`](https://www.w3.org/TR/wai-aria-1.2/#searchbox) (name required)
- [`sectionhead`](https://www.w3.org/TR/wai-aria-1.2/#sectionhead)
- [`select`](https://www.w3.org/TR/wai-aria-1.2/#select)
- [`separator`](https://www.w3.org/TR/wai-aria-1.2/#separator)
- [`slider`](https://www.w3.org/TR/wai-aria-1.2/#slider) (name required)
- [`spinbutton`](https://www.w3.org/TR/wai-aria-1.2/#spinbutton) (name required)
- [`status`](https://www.w3.org/TR/wai-aria-1.2/#status)
- [`switch`](https://www.w3.org/TR/wai-aria-1.2/#switch) (name required)
- [`tab`](https://www.w3.org/TR/wai-aria-1.2/#tab)
- [`table`](https://www.w3.org/TR/wai-aria-1.2/#table) (name required)
- [`tablist`](https://www.w3.org/TR/wai-aria-1.2/#tablist)
- [`tabpanel`](https://www.w3.org/TR/wai-aria-1.2/#tabpanel) (name required)
- [`term`](https://www.w3.org/TR/wai-aria-1.2/#term)
- [`textbox`](https://www.w3.org/TR/wai-aria-1.2/#textbox) (name required)
- [`time`](https://www.w3.org/TR/wai-aria-1.2/#time)
- [`timer`](https://www.w3.org/TR/wai-aria-1.2/#timer)
- [`toolbar`](https://www.w3.org/TR/wai-aria-1.2/#toolbar)
- [`tooltip`](https://www.w3.org/TR/wai-aria-1.2/#tooltip) (name required)
- [`tree`](https://www.w3.org/TR/wai-aria-1.2/#tree) (name required)
- [`treegrid`](https://www.w3.org/TR/wai-aria-1.2/#treegrid) (name required)
- [`treeitem`](https://www.w3.org/TR/wai-aria-1.2/#treeitem) (name required)
- [`window`](https://www.w3.org/TR/wai-aria-1.2/#window)

##### 5.2.8.5 Roles Supporting Name from Content

- [`button`](https://www.w3.org/TR/wai-aria-1.2/#button) (name required)
- [`cell`](https://www.w3.org/TR/wai-aria-1.2/#cell)
- [`checkbox`](https://www.w3.org/TR/wai-aria-1.2/#checkbox) (name required)
- [`columnheader`](https://www.w3.org/TR/wai-aria-1.2/#columnheader) (name required)
- [`gridcell`](https://www.w3.org/TR/wai-aria-1.2/#gridcell)
- [`heading`](https://www.w3.org/TR/wai-aria-1.2/#heading) (name required)
- [`link`](https://www.w3.org/TR/wai-aria-1.2/#link) (name required)
- [`menuitem`](https://www.w3.org/TR/wai-aria-1.2/#menuitem) (name required)
- [`menuitemcheckbox`](https://www.w3.org/TR/wai-aria-1.2/#menuitemcheckbox) (name required)
- [`menuitemradio`](https://www.w3.org/TR/wai-aria-1.2/#menuitemradio) (name required)
- [`option`](https://www.w3.org/TR/wai-aria-1.2/#option) (name required)
- [`radio`](https://www.w3.org/TR/wai-aria-1.2/#radio) (name required)
- [`row`](https://www.w3.org/TR/wai-aria-1.2/#row)
- [`rowheader`](https://www.w3.org/TR/wai-aria-1.2/#rowheader) (name required)
- [`sectionhead`](https://www.w3.org/TR/wai-aria-1.2/#sectionhead)
- [`switch`](https://www.w3.org/TR/wai-aria-1.2/#switch) (name required)
- [`tab`](https://www.w3.org/TR/wai-aria-1.2/#tab)
- [`tooltip`](https://www.w3.org/TR/wai-aria-1.2/#tooltip) (name required)
- [`treeitem`](https://www.w3.org/TR/wai-aria-1.2/#treeitem) (name required)

##### 5.2.8.6 Roles which cannot be named (Name prohibited)

- [`caption`](https://www.w3.org/TR/wai-aria-1.2/#caption)
- [`code`](https://www.w3.org/TR/wai-aria-1.2/#code)
- [`deletion`](https://www.w3.org/TR/wai-aria-1.2/#deletion)
- [`emphasis`](https://www.w3.org/TR/wai-aria-1.2/#emphasis)
- [`generic`](https://www.w3.org/TR/wai-aria-1.2/#generic)
- [`insertion`](https://www.w3.org/TR/wai-aria-1.2/#insertion)
- [`paragraph`](https://www.w3.org/TR/wai-aria-1.2/#paragraph)
- [`presentation`](https://www.w3.org/TR/wai-aria-1.2/#presentation)
- [`strong`](https://www.w3.org/TR/wai-aria-1.2/#strong)
- [`subscript`](https://www.w3.org/TR/wai-aria-1.2/#subscript)
- [`superscript`](https://www.w3.org/TR/wai-aria-1.2/#superscript)

#### 5.2.9 Presentational Children

- **Values**
  Boolean (`true` | `false`)

The DOM descendants are presentational. [User agents](https://www.w3.org/TR/wai-aria-1.2/#dfn-user-agent) *SHOULD NOT* expose descendants of this [element](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) through the platform [accessibility API](https://www.w3.org/TR/wai-aria-1.2/#dfn-accessibility-api). If [user agents](https://www.w3.org/TR/wai-aria-1.2/#dfn-user-agent) do not hide the descendant nodes, some information may be read twice.

#### 5.2.10 Implicit Value for Role

Many states and properties have default values. Occasionally, the default value when used on a given role should be different from the usual default. Roles that require a state or property to have a non-standard default value indicate this in the "Implicit Value for Role". This is expressed in the form "Default for `state or property name` is `new default value`". Roles that define this have the new default value for the state or property if the author does not provide an explicit value.

### 5.3 Categorization of Roles

To support the current user scenario, this specification categorizes [roles](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) that define user interface [widgets](https://www.w3.org/TR/wai-aria-1.2/#dfn-widget) (sliders, tree controls, etc.) and those that define page structure (sections, navigation, etc.). Note that some assistive technologies provide special modes of interaction for regions marked with role `application` or `document`.

A visual description of the relationships among roles is available in the [ARIA 1.2 Class Diagram](https://www.w3.org/WAI/ARIA/1.2/class-diagram/).

Roles are categorized as follows:

1. [Abstract Roles](https://www.w3.org/TR/wai-aria-1.2/#abstract_roles)
2. [Widget Roles](https://www.w3.org/TR/wai-aria-1.2/#widget_roles)
3. [Document Structure Roles](https://www.w3.org/TR/wai-aria-1.2/#document_structure_roles)
4. [Landmark Roles](https://www.w3.org/TR/wai-aria-1.2/#landmark_roles)
5. [Live Region Roles](https://www.w3.org/TR/wai-aria-1.2/#live_region_roles)
6. [Window Roles](https://www.w3.org/TR/wai-aria-1.2/#window_roles)

#### 5.3.1 Abstract Roles

The following [roles](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) are used to support the WAI-ARIA Roles Model for the purpose of defining general role concepts.

Abstract roles are used for the ontology. Authors *MUST NOT* use abstract roles in content.

- [`command`](https://www.w3.org/TR/wai-aria-1.2/#command)
- [`composite`](https://www.w3.org/TR/wai-aria-1.2/#composite)
- [`input`](https://www.w3.org/TR/wai-aria-1.2/#input)
- [`landmark`](https://www.w3.org/TR/wai-aria-1.2/#landmark)
- [`range`](https://www.w3.org/TR/wai-aria-1.2/#range)
- [`roletype`](https://www.w3.org/TR/wai-aria-1.2/#roletype)
- [`section`](https://www.w3.org/TR/wai-aria-1.2/#section)
- [`sectionhead`](https://www.w3.org/TR/wai-aria-1.2/#sectionhead)
- [`select`](https://www.w3.org/TR/wai-aria-1.2/#select)
- [`structure`](https://www.w3.org/TR/wai-aria-1.2/#structure)
- [`widget`](https://www.w3.org/TR/wai-aria-1.2/#widget)
- [`window`](https://www.w3.org/TR/wai-aria-1.2/#window)

#### 5.3.2 Widget Roles

The following roles act as standalone user interface widgets or as part of larger, composite widgets.

- [`button`](https://www.w3.org/TR/wai-aria-1.2/#button)
- [`checkbox`](https://www.w3.org/TR/wai-aria-1.2/#checkbox)
- [`gridcell`](https://www.w3.org/TR/wai-aria-1.2/#gridcell)
- [`link`](https://www.w3.org/TR/wai-aria-1.2/#link)
- [`menuitem`](https://www.w3.org/TR/wai-aria-1.2/#menuitem)
- [`menuitemcheckbox`](https://www.w3.org/TR/wai-aria-1.2/#menuitemcheckbox)
- [`menuitemradio`](https://www.w3.org/TR/wai-aria-1.2/#menuitemradio)
- [`option`](https://www.w3.org/TR/wai-aria-1.2/#option)
- [`progressbar`](https://www.w3.org/TR/wai-aria-1.2/#progressbar)
- [`radio`](https://www.w3.org/TR/wai-aria-1.2/#radio)
- [`scrollbar`](https://www.w3.org/TR/wai-aria-1.2/#scrollbar)
- [`searchbox`](https://www.w3.org/TR/wai-aria-1.2/#searchbox)
- [`separator`](https://www.w3.org/TR/wai-aria-1.2/#separator) (when focusable)
- [`slider`](https://www.w3.org/TR/wai-aria-1.2/#slider)
- [`spinbutton`](https://www.w3.org/TR/wai-aria-1.2/#spinbutton)
- [`switch`](https://www.w3.org/TR/wai-aria-1.2/#switch)
- [`tab`](https://www.w3.org/TR/wai-aria-1.2/#tab)
- [`tabpanel`](https://www.w3.org/TR/wai-aria-1.2/#tabpanel)
- [`textbox`](https://www.w3.org/TR/wai-aria-1.2/#textbox)
- [`treeitem`](https://www.w3.org/TR/wai-aria-1.2/#treeitem)

The following roles act as composite user interface widgets. These roles typically act as containers that manage other, contained widgets.

- [`combobox`](https://www.w3.org/TR/wai-aria-1.2/#combobox)
- [`grid`](https://www.w3.org/TR/wai-aria-1.2/#grid)
- [`listbox`](https://www.w3.org/TR/wai-aria-1.2/#listbox)
- [`menu`](https://www.w3.org/TR/wai-aria-1.2/#menu)
- [`menubar`](https://www.w3.org/TR/wai-aria-1.2/#menubar)
- [`radiogroup`](https://www.w3.org/TR/wai-aria-1.2/#radiogroup)
- [`tablist`](https://www.w3.org/TR/wai-aria-1.2/#tablist)
- [`tree`](https://www.w3.org/TR/wai-aria-1.2/#tree)
- [`treegrid`](https://www.w3.org/TR/wai-aria-1.2/#treegrid)

#### 5.3.3 Document Structure Roles

The following [roles](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) describe structures that organize content in a page. Document structures are not usually interactive.

- [`application`](https://www.w3.org/TR/wai-aria-1.2/#application)
- [`article`](https://www.w3.org/TR/wai-aria-1.2/#article)
- [`blockquote`](https://www.w3.org/TR/wai-aria-1.2/#blockquote)
- [`caption`](https://www.w3.org/TR/wai-aria-1.2/#caption)
- [`cell`](https://www.w3.org/TR/wai-aria-1.2/#cell)
- [`columnheader`](https://www.w3.org/TR/wai-aria-1.2/#columnheader)
- [`definition`](https://www.w3.org/TR/wai-aria-1.2/#definition)
- [`deletion`](https://www.w3.org/TR/wai-aria-1.2/#deletion)
- [`directory`](https://www.w3.org/TR/wai-aria-1.2/#directory)
- [`document`](https://www.w3.org/TR/wai-aria-1.2/#document)
- [`emphasis`](https://www.w3.org/TR/wai-aria-1.2/#emphasis)
- [`feed`](https://www.w3.org/TR/wai-aria-1.2/#feed)
- [`figure`](https://www.w3.org/TR/wai-aria-1.2/#figure)
- [`generic`](https://www.w3.org/TR/wai-aria-1.2/#generic)
- [`group`](https://www.w3.org/TR/wai-aria-1.2/#group)
- [`heading`](https://www.w3.org/TR/wai-aria-1.2/#heading)
- [`img`](https://www.w3.org/TR/wai-aria-1.2/#img)
- [`insertion`](https://www.w3.org/TR/wai-aria-1.2/#insertion)
- [`list`](https://www.w3.org/TR/wai-aria-1.2/#list)
- [`listitem`](https://www.w3.org/TR/wai-aria-1.2/#listitem)
- [`math`](https://www.w3.org/TR/wai-aria-1.2/#math)
- [`meter`](https://www.w3.org/TR/wai-aria-1.2/#meter)
- [`none`](https://www.w3.org/TR/wai-aria-1.2/#none)
- [`note`](https://www.w3.org/TR/wai-aria-1.2/#note)
- [`paragraph`](https://www.w3.org/TR/wai-aria-1.2/#paragraph)
- [`presentation`](https://www.w3.org/TR/wai-aria-1.2/#presentation)
- [`row`](https://www.w3.org/TR/wai-aria-1.2/#row)
- [`rowgroup`](https://www.w3.org/TR/wai-aria-1.2/#rowgroup)
- [`rowheader`](https://www.w3.org/TR/wai-aria-1.2/#rowheader)
- [`separator`](https://www.w3.org/TR/wai-aria-1.2/#separator) (when not focusable)
- [`strong`](https://www.w3.org/TR/wai-aria-1.2/#strong)
- [`subscript`](https://www.w3.org/TR/wai-aria-1.2/#subscript)
- [`superscript`](https://www.w3.org/TR/wai-aria-1.2/#superscript)
- [`table`](https://www.w3.org/TR/wai-aria-1.2/#table)
- [`term`](https://www.w3.org/TR/wai-aria-1.2/#term)
- [`time`](https://www.w3.org/TR/wai-aria-1.2/#time)
- [`toolbar`](https://www.w3.org/TR/wai-aria-1.2/#toolbar)
- [`tooltip`](https://www.w3.org/TR/wai-aria-1.2/#tooltip)

#### 5.3.4 Landmark Roles

The following [roles](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) are regions of the page intended as navigational [landmarks](https://www.w3.org/TR/wai-aria-1.2/#dfn-landmark). All of these roles inherit from the `landmark` base type and all are imported from the [Role Attribute](https://www.w3.org/TR/role-attribute/#s_role_module_attributes) [[ROLE-ATTRIBUTE](https://www.w3.org/TR/wai-aria-1.2/#bib-role-attribute)]. The roles are included here in order to make them clearly part of the WAI-ARIA Roles Model.

- [`banner`](https://www.w3.org/TR/wai-aria-1.2/#banner)
- [`complementary`](https://www.w3.org/TR/wai-aria-1.2/#complementary)
- [`contentinfo`](https://www.w3.org/TR/wai-aria-1.2/#contentinfo)
- [`form`](https://www.w3.org/TR/wai-aria-1.2/#form)
- [`main`](https://www.w3.org/TR/wai-aria-1.2/#main)
- [`navigation`](https://www.w3.org/TR/wai-aria-1.2/#navigation)
- [`region`](https://www.w3.org/TR/wai-aria-1.2/#region)
- [`search`](https://www.w3.org/TR/wai-aria-1.2/#search)

#### 5.3.5 Live Region Roles

The following [roles](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) are [live regions](https://www.w3.org/TR/wai-aria-1.2/#dfn-live-region) and may be modified by [live region attributes](https://www.w3.org/TR/wai-aria-1.2/#attrs_liveregions).

- [`alert`](https://www.w3.org/TR/wai-aria-1.2/#alert)
- [`log`](https://www.w3.org/TR/wai-aria-1.2/#log)
- [`marquee`](https://www.w3.org/TR/wai-aria-1.2/#marquee)
- [`status`](https://www.w3.org/TR/wai-aria-1.2/#status)
- [`timer`](https://www.w3.org/TR/wai-aria-1.2/#timer)

#### 5.3.6 Window Roles

The following [roles](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) act as windows within the browser or application.

- [`alertdialog`](https://www.w3.org/TR/wai-aria-1.2/#alertdialog)
- [`dialog`](https://www.w3.org/TR/wai-aria-1.2/#dialog)

### 5.4 Definition of Roles

Below is an alphabetical list of WAI-ARIA [roles](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) to be used by authors.

Abstract roles are used for the ontology. Authors *MUST NOT* use abstract roles in content.

- **[`alert`](https://www.w3.org/TR/wai-aria-1.2/#alert)**
  A type of [live region](https://www.w3.org/TR/wai-aria-1.2/#dfn-live-region) with important, and usually time-sensitive, information. See related [`alertdialog`](https://www.w3.org/TR/wai-aria-1.2/#alertdialog) and [`status`](https://www.w3.org/TR/wai-aria-1.2/#status).
- **[`alertdialog`](https://www.w3.org/TR/wai-aria-1.2/#alertdialog)**
  A type of dialog that contains an alert message, where initial focus goes to an [element](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) within the dialog. See related [`alert`](https://www.w3.org/TR/wai-aria-1.2/#alert) and [`dialog`](https://www.w3.org/TR/wai-aria-1.2/#dialog).
- **[`application`](https://www.w3.org/TR/wai-aria-1.2/#application)**
  A [`structure`](https://www.w3.org/TR/wai-aria-1.2/#structure) containing one or more focusable elements requiring user input, such as keyboard or gesture events, that do not follow a standard interaction pattern supported by a [`widget`](https://www.w3.org/TR/wai-aria-1.2/#widget) role.
- **[`article`](https://www.w3.org/TR/wai-aria-1.2/#article)**
  A section of a page that consists of a composition that forms an independent part of a document, page, or site.
- **[`banner`](https://www.w3.org/TR/wai-aria-1.2/#banner)**
  A [`landmark`](https://www.w3.org/TR/wai-aria-1.2/#landmark) that contains mostly site-oriented content, rather than page-specific content.
- **[`blockquote`](https://www.w3.org/TR/wai-aria-1.2/#blockquote)**
  A section of content that is quoted from another source.
- **[`button`](https://www.w3.org/TR/wai-aria-1.2/#button)**
  An input that allows for user-triggered actions when clicked or pressed. See related [`link`](https://www.w3.org/TR/wai-aria-1.2/#link).
- **[`caption`](https://www.w3.org/TR/wai-aria-1.2/#caption)**
  Visible content that names, and may also describe, a [`figure`](https://www.w3.org/TR/wai-aria-1.2/#figure), [`table`](https://www.w3.org/TR/wai-aria-1.2/#table), [`grid`](https://www.w3.org/TR/wai-aria-1.2/#grid), or [`treegrid`](https://www.w3.org/TR/wai-aria-1.2/#treegrid).
- **[`cell`](https://www.w3.org/TR/wai-aria-1.2/#cell)**
  A cell in a tabular container. See related [`gridcell`](https://www.w3.org/TR/wai-aria-1.2/#gridcell).
- **[`checkbox`](https://www.w3.org/TR/wai-aria-1.2/#checkbox)**
  A checkable input that has three possible values: `true`, `false`, or `mixed`.
- **[`code`](https://www.w3.org/TR/wai-aria-1.2/#code)**
  A section whose content represents a fragment of computer code.
- **[`columnheader`](https://www.w3.org/TR/wai-aria-1.2/#columnheader)**
  A cell containing header information for a column.
- **[`combobox`](https://www.w3.org/TR/wai-aria-1.2/#combobox)**
  An [`input`](https://www.w3.org/TR/wai-aria-1.2/#input) that controls another element, such as a [`listbox`](https://www.w3.org/TR/wai-aria-1.2/#listbox) or [`grid`](https://www.w3.org/TR/wai-aria-1.2/#grid), that can dynamically pop up to help the user set the value of the [`input`](https://www.w3.org/TR/wai-aria-1.2/#input).
- **[`command`](https://www.w3.org/TR/wai-aria-1.2/#command)**
  A form of widget that performs an action but does not receive input data.
- **[`complementary`](https://www.w3.org/TR/wai-aria-1.2/#complementary)**
  A [`landmark`](https://www.w3.org/TR/wai-aria-1.2/#landmark) that is designed to be complementary to the main content at a similar level in the DOM hierarchy, but remaining meaningful when separated from the main content.
- **[`composite`](https://www.w3.org/TR/wai-aria-1.2/#composite)**
  A [widget](https://www.w3.org/TR/wai-aria-1.2/#dfn-widget) that may contain navigable descendants or [owned](https://www.w3.org/TR/wai-aria-1.2/#dfn-owned-element) children.
- **[`contentinfo`](https://www.w3.org/TR/wai-aria-1.2/#contentinfo)**
  A [`landmark`](https://www.w3.org/TR/wai-aria-1.2/#landmark) that contains information about the parent document.
- **[`definition`](https://www.w3.org/TR/wai-aria-1.2/#definition)**
  A definition of a term or concept. See related [`term`](https://www.w3.org/TR/wai-aria-1.2/#term).
- **[`deletion`](https://www.w3.org/TR/wai-aria-1.2/#deletion)**
  A deletion contains content that is marked as removed or content that is being suggested for removal. See related [`insertion`](https://www.w3.org/TR/wai-aria-1.2/#insertion).
- **[`dialog`](https://www.w3.org/TR/wai-aria-1.2/#dialog)**
  A dialog is a descendant window of the primary window of a web application. For HTML pages, the primary application window is the entire web document, i.e., the `body` element.
- **[`directory`](https://www.w3.org/TR/wai-aria-1.2/#directory)**
  [Deprecated in ARIA 1.2] A list of references to members of a group, such as a static table of contents.
- **[`document`](https://www.w3.org/TR/wai-aria-1.2/#document)**
  An [element](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) containing content that [assistive technology](https://www.w3.org/TR/wai-aria-1.2/#dfn-assistive-technology) users may want to browse in a reading mode.
- **[`emphasis`](https://www.w3.org/TR/wai-aria-1.2/#emphasis)**
  One or more emphasized characters. See related [`strong`](https://www.w3.org/TR/wai-aria-1.2/#strong).
- **[`feed`](https://www.w3.org/TR/wai-aria-1.2/#feed)**
  A scrollable [`list`](https://www.w3.org/TR/wai-aria-1.2/#list) of [`articles`](https://www.w3.org/TR/wai-aria-1.2/#article) where scrolling may cause [`articles`](https://www.w3.org/TR/wai-aria-1.2/#article) to be added to or removed from either end of the list.
- **[`figure`](https://www.w3.org/TR/wai-aria-1.2/#figure)**
  A perceivable [`section`](https://www.w3.org/TR/wai-aria-1.2/#section) of content that typically contains a [graphical document](https://www.w3.org/TR/wai-aria-1.2/#dfn-graphical-document), images, code snippets, or example text. The parts of a `figure` *MAY* be user-navigable.
- **[`form`](https://www.w3.org/TR/wai-aria-1.2/#form)**
  A [`landmark`](https://www.w3.org/TR/wai-aria-1.2/#landmark) region that contains a collection of items and objects that, as a whole, combine to create a form. See related [`search`](https://www.w3.org/TR/wai-aria-1.2/#search).
- **[`generic`](https://www.w3.org/TR/wai-aria-1.2/#generic)**
  A nameless container [element](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) that has no semantic meaning on its own.
- **[`grid`](https://www.w3.org/TR/wai-aria-1.2/#grid)**
  A composite [`widget`](https://www.w3.org/TR/wai-aria-1.2/#widget) containing a collection of one or more rows with one or more cells where some or all cells in the grid are focusable by using methods of two-dimensional navigation, such as directional arrow keys.
- **[`gridcell`](https://www.w3.org/TR/wai-aria-1.2/#gridcell)**
  A [`cell`](https://www.w3.org/TR/wai-aria-1.2/#cell) in a [`grid`](https://www.w3.org/TR/wai-aria-1.2/#grid) or [`treegrid`](https://www.w3.org/TR/wai-aria-1.2/#treegrid).
- **[`group`](https://www.w3.org/TR/wai-aria-1.2/#group)**
  A set of user interface [objects](https://www.w3.org/TR/wai-aria-1.2/#dfn-object) that is not intended to be included in a page summary or table of contents by [assistive technologies](https://www.w3.org/TR/wai-aria-1.2/#dfn-assistive-technology).
- **[`heading`](https://www.w3.org/TR/wai-aria-1.2/#heading)**
  A heading for a section of the page.
- **[`img`](https://www.w3.org/TR/wai-aria-1.2/#img)**
  A container for a collection of [elements](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) that form an image.
- **[`input`](https://www.w3.org/TR/wai-aria-1.2/#input)**
  A generic type of [widget](https://www.w3.org/TR/wai-aria-1.2/#dfn-widget) that allows user input.
- **[`insertion`](https://www.w3.org/TR/wai-aria-1.2/#insertion)**
  An insertion contains content that is marked as added or content that is being suggested for addition. See related [`deletion`](https://www.w3.org/TR/wai-aria-1.2/#deletion).
- **[`landmark`](https://www.w3.org/TR/wai-aria-1.2/#landmark)**
  A perceivable [`section`](https://www.w3.org/TR/wai-aria-1.2/#section) containing content that is relevant to a specific, author-specified purpose and sufficiently important that users will likely want to be able to navigate to the section easily and to have it listed in a summary of the page. Such a page summary could be generated dynamically by a user agent or assistive technology.
- **[`link`](https://www.w3.org/TR/wai-aria-1.2/#link)**
  An interactive reference to an internal or external resource that, when activated, causes the user agent to navigate to that resource. See related [`button`](https://www.w3.org/TR/wai-aria-1.2/#button).
- **[`list`](https://www.w3.org/TR/wai-aria-1.2/#list)**
  A [`section`](https://www.w3.org/TR/wai-aria-1.2/#section) containing [`listitem`](https://www.w3.org/TR/wai-aria-1.2/#listitem) elements. See related [`listbox`](https://www.w3.org/TR/wai-aria-1.2/#listbox).
- **[`listbox`](https://www.w3.org/TR/wai-aria-1.2/#listbox)**
  A [widget](https://www.w3.org/TR/wai-aria-1.2/#dfn-widget) that allows the user to select one or more items from a list of choices. See related [`combobox`](https://www.w3.org/TR/wai-aria-1.2/#combobox) and [`list`](https://www.w3.org/TR/wai-aria-1.2/#list).
- **[`listitem`](https://www.w3.org/TR/wai-aria-1.2/#listitem)**
  A single item in a list or directory.
- **[`log`](https://www.w3.org/TR/wai-aria-1.2/#log)**
  A type of [live region](https://www.w3.org/TR/wai-aria-1.2/#dfn-live-region) where new information is added in meaningful order and old information may disappear. See related [`marquee`](https://www.w3.org/TR/wai-aria-1.2/#marquee).
- **[`main`](https://www.w3.org/TR/wai-aria-1.2/#main)**
  A [`landmark`](https://www.w3.org/TR/wai-aria-1.2/#landmark) containing the main content of a document.
- **[`marquee`](https://www.w3.org/TR/wai-aria-1.2/#marquee)**
  A type of [live region](https://www.w3.org/TR/wai-aria-1.2/#dfn-live-region) where non-essential information changes frequently. See related [`log`](https://www.w3.org/TR/wai-aria-1.2/#log).
- **[`math`](https://www.w3.org/TR/wai-aria-1.2/#math)**
  Content that represents a mathematical expression.
- **[`meter`](https://www.w3.org/TR/wai-aria-1.2/#meter)**
  An [element](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) that represents a scalar measurement within a known range, or a fractional value. See related [`progressbar`](https://www.w3.org/TR/wai-aria-1.2/#progressbar).
- **[`menu`](https://www.w3.org/TR/wai-aria-1.2/#menu)**
  A type of [widget](https://www.w3.org/TR/wai-aria-1.2/#dfn-widget) that offers a list of choices to the user.
- **[`menubar`](https://www.w3.org/TR/wai-aria-1.2/#menubar)**
  A presentation of [`menu`](https://www.w3.org/TR/wai-aria-1.2/#menu) that usually remains visible and is usually presented horizontally.
- **[`menuitem`](https://www.w3.org/TR/wai-aria-1.2/#menuitem)**
  An option in a set of choices contained by a [`menu`](https://www.w3.org/TR/wai-aria-1.2/#menu) or [`menubar`](https://www.w3.org/TR/wai-aria-1.2/#menubar).
- **[`menuitemcheckbox`](https://www.w3.org/TR/wai-aria-1.2/#menuitemcheckbox)**
  A [`menuitem`](https://www.w3.org/TR/wai-aria-1.2/#menuitem) with a checkable state whose possible values are `true`, `false`, or `mixed`.
- **[`menuitemradio`](https://www.w3.org/TR/wai-aria-1.2/#menuitemradio)**
  A checkable [`menuitem`](https://www.w3.org/TR/wai-aria-1.2/#menuitem) in a set of elements with the same role, only one of which can be checked at a time.
- **[`navigation`](https://www.w3.org/TR/wai-aria-1.2/#navigation)**
  A [`landmark`](https://www.w3.org/TR/wai-aria-1.2/#landmark) containing a collection of navigational [elements](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) (usually links) for navigating the document or related documents.
- **[`none`](https://www.w3.org/TR/wai-aria-1.2/#none)**
  An [element](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) whose implicit native role semantics will not be mapped to the [accessibility API](https://www.w3.org/TR/wai-aria-1.2/#dfn-accessibility-api). See synonym [`presentation`](https://www.w3.org/TR/wai-aria-1.2/#presentation).
- **[`note`](https://www.w3.org/TR/wai-aria-1.2/#note)**
  A section whose content is parenthetic or ancillary to the main content of the resource.
- **[`option`](https://www.w3.org/TR/wai-aria-1.2/#option)**
  A selectable item in a [`listbox`](https://www.w3.org/TR/wai-aria-1.2/#listbox).
- **[`paragraph`](https://www.w3.org/TR/wai-aria-1.2/#paragraph)**
  A paragraph of content.
- **[`presentation`](https://www.w3.org/TR/wai-aria-1.2/#presentation)**
  An [element](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) whose implicit native role semantics will not be mapped to the [accessibility API](https://www.w3.org/TR/wai-aria-1.2/#dfn-accessibility-api). See synonym [`none`](https://www.w3.org/TR/wai-aria-1.2/#none).
- **[`progressbar`](https://www.w3.org/TR/wai-aria-1.2/#progressbar)**
  An [element](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) that displays the progress status for tasks that take a long time.
- **[`radio`](https://www.w3.org/TR/wai-aria-1.2/#radio)**
  A checkable input in a group of elements with the same role, only one of which can be checked at a time.
- **[`radiogroup`](https://www.w3.org/TR/wai-aria-1.2/#radiogroup)**
  A group of [`radio`](https://www.w3.org/TR/wai-aria-1.2/#radio) buttons.
- **[`range`](https://www.w3.org/TR/wai-aria-1.2/#range)**
  An element representing a range of values.
- **[`region`](https://www.w3.org/TR/wai-aria-1.2/#region)**
  A [`landmark`](https://www.w3.org/TR/wai-aria-1.2/#landmark) containing content that is relevant to a specific, author-specified purpose and sufficiently important that users will likely want to be able to navigate to the section easily and to have it listed in a summary of the page. Such a page summary could be generated dynamically by a user agent or assistive technology.
- **[`roletype`](https://www.w3.org/TR/wai-aria-1.2/#roletype)**
  The base [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) from which all other roles inherit.
- **[`row`](https://www.w3.org/TR/wai-aria-1.2/#row)**
  A row of cells in a tabular container.
- **[`rowgroup`](https://www.w3.org/TR/wai-aria-1.2/#rowgroup)**
  A structure containing one or more row elements in a tabular container.
- **[`rowheader`](https://www.w3.org/TR/wai-aria-1.2/#rowheader)**
  A cell containing header information for a row.
- **[`scrollbar`](https://www.w3.org/TR/wai-aria-1.2/#scrollbar)**
  A graphical object that controls the scrolling of content within a viewing area, regardless of whether the content is fully displayed within the viewing area.
- **[`search`](https://www.w3.org/TR/wai-aria-1.2/#search)**
  A [`landmark`](https://www.w3.org/TR/wai-aria-1.2/#landmark) region that contains a collection of items and objects that, as a whole, combine to create a search facility. See related [`form`](https://www.w3.org/TR/wai-aria-1.2/#form) and [`searchbox`](https://www.w3.org/TR/wai-aria-1.2/#searchbox).
- **[`searchbox`](https://www.w3.org/TR/wai-aria-1.2/#searchbox)**
  A type of textbox intended for specifying search criteria. See related [`textbox`](https://www.w3.org/TR/wai-aria-1.2/#textbox) and [`search`](https://www.w3.org/TR/wai-aria-1.2/#search).
- **[`section`](https://www.w3.org/TR/wai-aria-1.2/#section)**
  A renderable structural containment unit in a document or application.
- **[`sectionhead`](https://www.w3.org/TR/wai-aria-1.2/#sectionhead)**
  A structure that labels or summarizes the topic of its related section.
- **[`select`](https://www.w3.org/TR/wai-aria-1.2/#select)**
  A form widget that allows the user to make selections from a set of choices.
- **[`separator`](https://www.w3.org/TR/wai-aria-1.2/#separator)**
  A divider that separates and distinguishes sections of content or groups of menuitems.
- **[`slider`](https://www.w3.org/TR/wai-aria-1.2/#slider)**
  An input where the user selects a value from within a given range.
- **[`spinbutton`](https://www.w3.org/TR/wai-aria-1.2/#spinbutton)**
  A form of [`range`](https://www.w3.org/TR/wai-aria-1.2/#range) that expects the user to select from among discrete choices.
- **[`status`](https://www.w3.org/TR/wai-aria-1.2/#status)**
  A type of [live region](https://www.w3.org/TR/wai-aria-1.2/#dfn-live-region) whose content is advisory information for the user but is not important enough to justify an [`alert`](https://www.w3.org/TR/wai-aria-1.2/#alert), often but not necessarily presented as a status bar.
- **[`strong`](https://www.w3.org/TR/wai-aria-1.2/#strong)**
  Content that is important, serious, or urgent. See related [`emphasis`](https://www.w3.org/TR/wai-aria-1.2/#emphasis).
- **[`structure`](https://www.w3.org/TR/wai-aria-1.2/#structure)**
  A document structural [element](https://www.w3.org/TR/wai-aria-1.2/#dfn-element).
- **[`subscript`](https://www.w3.org/TR/wai-aria-1.2/#subscript)**
  One or more subscripted characters. See related [`superscript`](https://www.w3.org/TR/wai-aria-1.2/#superscript).
- **[`superscript`](https://www.w3.org/TR/wai-aria-1.2/#superscript)**
  One or more superscripted characters. See related [`superscript`](https://www.w3.org/TR/wai-aria-1.2/#superscript).
- **[`switch`](https://www.w3.org/TR/wai-aria-1.2/#switch)**
  A type of checkbox that represents on/off values, as opposed to checked/unchecked values. See related [`checkbox`](https://www.w3.org/TR/wai-aria-1.2/#checkbox).
- **[`tab`](https://www.w3.org/TR/wai-aria-1.2/#tab)**
  A grouping label providing a mechanism for selecting the tab content that is to be rendered to the user.
- **[`table`](https://www.w3.org/TR/wai-aria-1.2/#table)**
  A [`section`](https://www.w3.org/TR/wai-aria-1.2/#section) containing data arranged in rows and columns. See related [`grid`](https://www.w3.org/TR/wai-aria-1.2/#grid).
- **[`tablist`](https://www.w3.org/TR/wai-aria-1.2/#tablist)**
  A list of [`tab`](https://www.w3.org/TR/wai-aria-1.2/#tab) [elements](https://www.w3.org/TR/wai-aria-1.2/#dfn-element), which are references to [`tabpanel`](https://www.w3.org/TR/wai-aria-1.2/#tabpanel) elements.
- **[`tabpanel`](https://www.w3.org/TR/wai-aria-1.2/#tabpanel)**
  A container for the resources associated with a [`tab`](https://www.w3.org/TR/wai-aria-1.2/#tab), where each [`tab`](https://www.w3.org/TR/wai-aria-1.2/#tab) is contained in a [`tablist`](https://www.w3.org/TR/wai-aria-1.2/#tablist).
- **[`term`](https://www.w3.org/TR/wai-aria-1.2/#term)**
  A word or phrase with a corresponding definition. See related [`definition`](https://www.w3.org/TR/wai-aria-1.2/#definition).
- **[`textbox`](https://www.w3.org/TR/wai-aria-1.2/#textbox)**
  A type of input that allows free-form text as its value.
- **[`time`](https://www.w3.org/TR/wai-aria-1.2/#time)**
  An element that represents a specific point in time.
- **[`timer`](https://www.w3.org/TR/wai-aria-1.2/#timer)**
  A type of [live region](https://www.w3.org/TR/wai-aria-1.2/#dfn-live-region) containing a numerical counter which indicates an amount of elapsed time from a start point, or the time remaining until an end point.
- **[`toolbar`](https://www.w3.org/TR/wai-aria-1.2/#toolbar)**
  A collection of commonly used function buttons or controls represented in compact visual form.
- **[`tooltip`](https://www.w3.org/TR/wai-aria-1.2/#tooltip)**
  A contextual popup that displays a description for an element.
- **[`tree`](https://www.w3.org/TR/wai-aria-1.2/#tree)**
  A [`widget`](https://www.w3.org/TR/wai-aria-1.2/#widget) that allows the user to select one or more items from a hierarchically organized collection.
- **[`treegrid`](https://www.w3.org/TR/wai-aria-1.2/#treegrid)**
  A [`grid`](https://www.w3.org/TR/wai-aria-1.2/#grid) whose rows can be expanded and collapsed in the same manner as for a [`tree`](https://www.w3.org/TR/wai-aria-1.2/#tree).
- **[`treeitem`](https://www.w3.org/TR/wai-aria-1.2/#treeitem)**
  An option item of a [`tree`](https://www.w3.org/TR/wai-aria-1.2/#tree). This is an [element](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) within a tree that may be expanded or collapsed if it contains a sub-level group of tree item elements.
- **[`widget`](https://www.w3.org/TR/wai-aria-1.2/#widget)**
  An interactive component of a graphical user interface (GUI).
- **[`window`](https://www.w3.org/TR/wai-aria-1.2/#window)**
  A browser or application window.

#### `alert` role

A type of [live region](https://www.w3.org/TR/wai-aria-1.2/#dfn-live-region) with important, and usually time-sensitive, information. See related [`alertdialog`](https://www.w3.org/TR/wai-aria-1.2/#alertdialog) and [`status`](https://www.w3.org/TR/wai-aria-1.2/#status).

Alerts are used to convey messages that may be immediately important to users. In the case of audio warnings, alerts provide an accessible alternative for hearing-impaired users. The `alert` [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) is applied to the element containing the alert message. An `alert` is a specialized form of the [`status`](https://www.w3.org/TR/wai-aria-1.2/#status) role, which is processed as an atomic [live region](https://www.w3.org/TR/wai-aria-1.2/#dfn-live-region).

Alerts are assertive live regions, which means they cause immediate notification for assistive technology users. If the operating system allows, the [user agent](https://www.w3.org/TR/wai-aria-1.2/#dfn-user-agent) *SHOULD* fire a system alert [event](https://www.w3.org/TR/wai-aria-1.2/#dfn-event) through the accessibility API when the WAI-ARIA alert is created.

Neither authors nor user agents are required to set or manage focus to an alert in order for it to be processed. Since alerts are not required to receive focus, authors *SHOULD NOT* require users to close an alert. If an author desires focus to move to a message when it is conveyed, the author *SHOULD* use [`alertdialog`](https://www.w3.org/TR/wai-aria-1.2/#alertdialog) instead of `alert`.

Elements with the role `alert` have an implicit [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) value of `assertive`, and an implicit [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) value of `true`.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.2/#section) |
| Subclass Roles: | [`alertdialog`](https://www.w3.org/TR/wai-aria-1.2/#alertdialog) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |
| Implicit Value for Role: | Default for [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) is `assertive`. Default for [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) is `true`. |

#### `alertdialog` role

A type of dialog that contains an alert message, where initial focus goes to an [element](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) within the dialog. See related [`alert`](https://www.w3.org/TR/wai-aria-1.2/#alert) and [`dialog`](https://www.w3.org/TR/wai-aria-1.2/#dialog).

Alert dialogs are used to convey messages to alert the user. The `alertdialog` [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) goes on the node containing both the alert message and the rest of the dialog. Content authors *SHOULD* make alert dialogs modal by ensuring that, while the `alertdialog` is shown, keyboard and mouse interactions only operate within the dialog. See [`aria-modal`](https://www.w3.org/TR/wai-aria-1.2/#aria-modal).

Unlike [`alert`](https://www.w3.org/TR/wai-aria-1.2/#alert), `alertdialog` can receive a response from the user. For example, to confirm that the user understands the alert being generated. When the alert dialog is displayed, authors *SHOULD* set focus to an active element within the alert dialog, such as a form control or confirmation button. The [user agent](https://www.w3.org/TR/wai-aria-1.2/#dfn-user-agent) *SHOULD* fire a system alert [event](https://www.w3.org/TR/wai-aria-1.2/#dfn-event) through the accessibility API when the alert is created, provided one is specified by the intended [accessibility API](https://www.w3.org/TR/wai-aria-1.2/#dfn-accessibility-api).

Authors *SHOULD* use [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) on an `alertdialog` to reference the alert message element in the dialog. If they do not, an [assistive technology](https://www.w3.org/TR/wai-aria-1.2/#dfn-assistive-technology) can resort to its internal recovery mechanism to determine the contents of the alert message.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`alert`](https://www.w3.org/TR/wai-aria-1.2/#alert) [`dialog`](https://www.w3.org/TR/wai-aria-1.2/#dialog) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-modal`](https://www.w3.org/TR/wai-aria-1.2/#aria-modal) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |
| Accessible Name Required: | True |

#### `application` role

A [`structure`](https://www.w3.org/TR/wai-aria-1.2/#structure) containing one or more focusable elements requiring user input, such as keyboard or gesture events, that do not follow a standard interaction pattern supported by a [`widget`](https://www.w3.org/TR/wai-aria-1.2/#widget) role.

Some [user agents](https://www.w3.org/TR/wai-aria-1.2/#dfn-user-agent) and [assistive technologies](https://www.w3.org/TR/wai-aria-1.2/#dfn-assistive-technology) have a browse mode where standard input events, such as up and down arrow key events, are intercepted and used to control a reading cursor. This browse mode behavior prevents elements that do not have a [`widget`](https://www.w3.org/TR/wai-aria-1.2/#widget) role from receiving and using such keyboard and gesture events to provide interactive functionality.

When there is a need to create an element with an interaction model that is not supported by any of the WAI-ARIA [`widget`](https://www.w3.org/TR/wai-aria-1.2/#widget) roles, authors *MAY* give that element role `application`. And, when a user navigates into an element with role `application`, [assistive technologies](https://www.w3.org/TR/wai-aria-1.2/#dfn-assistive-technology) that intercept standard input events *SHOULD* switch to a mode that passes most or all standard input events through to the web application.

For example, a presentation slide editor uses arrow keys to change the positions of textbox and image elements on the slide. There are not any WAI-ARIA [`widget`](https://www.w3.org/TR/wai-aria-1.2/#widget) roles that correspond to such an interaction model so an author could give the slide container role `application`, an [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) of "Slide Editor", and use [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) to provide instructions.

Because only the focusable elements contained in an `application` element are accessible to users of some assistive technologies, authors *MUST* use one of the following techniques to ensure all non-decorative static text or image content inside an application is accessible:

1. Associate the content with a focusable element using [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) or [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby).
2. Place the content in a focusable element that has role [`document`](https://www.w3.org/TR/wai-aria-1.2/#document) or [`article`](https://www.w3.org/TR/wai-aria-1.2/#article).
3. Manage focus of [owned](https://www.w3.org/TR/wai-aria-1.2/#dfn-owned-element) elements as described in [Managing Focus](https://www.w3.org/TR/wai-aria-1.2/#managingfocus), updating the value of [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) to reference the [element](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) containing the focused content.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`structure`](https://www.w3.org/TR/wai-aria-1.2/#structure) |
| Supported States and Properties: | [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.2/#aria-expanded) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |
| Accessible Name Required: | True |

#### `article` role

A section of a page that consists of a composition that forms an independent part of a document, page, or site.

An article is not a navigational [landmark](https://www.w3.org/TR/wai-aria-1.2/#dfn-landmark), but may be nested to form a discussion where assistive technologies could pay attention to article nesting to assist the user in following the discussion. An article could be a forum post, a magazine or newspaper article, a web log entry, a user-submitted comment, or any other independent item of content. It is *independent* in that its contents could stand alone, for example in syndication. However, the [element](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) is still associated with its ancestors; for instance, contact information that applies to a parent body element still covers the article as well. When nesting articles, the child articles represent content that is related to the content of the parent article. For instance, a web log entry on a site that accepts user-submitted comments could represent the comments as articles nested within the article for the web log entry. Author, heading, date, or other information associated with an article does not apply to nested articles.

When the user navigates to an element assigned the role of `article`, [assistive technologies](https://www.w3.org/TR/wai-aria-1.2/#dfn-assistive-technology) that typically intercept standard keyboard events *SHOULD* switch to document browsing mode, as opposed to passing keyboard events through to the web application. Assistive technologies *MAY* provide a feature allowing the user to navigate the hierarchy of any nested `article` elements.

When an `article` is in the context of a [`feed`](https://www.w3.org/TR/wai-aria-1.2/#feed), the author *MAY* specify values for [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.2/#aria-posinset) and [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.2/#aria-setsize).

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`document`](https://www.w3.org/TR/wai-aria-1.2/#document) |
| Related Concepts: | `<article>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] |
| Supported States and Properties: | [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.2/#aria-posinset) [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.2/#aria-setsize) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |

#### `banner` role

A [`landmark`](https://www.w3.org/TR/wai-aria-1.2/#landmark) that contains mostly site-oriented content, rather than page-specific content.

Site-oriented content typically includes things such as the logo or identity of the site sponsor, and a site-specific search tool. A banner usually appears at the top of the page and typically spans the full width.

User agents *SHOULD* treat elements with the role of `banner` as navigational [landmarks](https://www.w3.org/TR/wai-aria-1.2/#dfn-landmark).

Within any [`document`](https://www.w3.org/TR/wai-aria-1.2/#document) or [`application`](https://www.w3.org/TR/wai-aria-1.2/#application), the author *SHOULD* mark no more than one [element](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) with the `banner` [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role).

Note

Because `document` and `application` elements can be nested in the DOM, they may have multiple `banner` elements as DOM descendants, assuming each of those is associated with different document nodes, either by a DOM nesting (e.g., [`document`](https://www.w3.org/TR/wai-aria-1.2/#document) within [`document`](https://www.w3.org/TR/wai-aria-1.2/#document)) or by use of the [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [attribute](https://www.w3.org/TR/wai-aria-1.2/#dfn-attribute).

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`landmark`](https://www.w3.org/TR/wai-aria-1.2/#landmark) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |

#### `blockquote` role

A section of content that is quoted from another source.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.2/#section) |
| Related Concepts: | `<blockquote>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |

#### `button` role

An input that allows for user-triggered actions when clicked or pressed. See related [`link`](https://www.w3.org/TR/wai-aria-1.2/#link).

Buttons are mostly used for discrete actions. Standardizing the appearance of buttons enhances the user's recognition of the [widgets](https://www.w3.org/TR/wai-aria-1.2/#dfn-widget) as buttons and allows for a more compact display in toolbars.

Buttons support the optional [attribute](https://www.w3.org/TR/wai-aria-1.2/#dfn-attribute) [`aria-pressed`](https://www.w3.org/TR/wai-aria-1.2/#aria-pressed). Buttons with a non-empty [`aria-pressed`](https://www.w3.org/TR/wai-aria-1.2/#aria-pressed) attribute are toggle buttons. When [`aria-pressed`](https://www.w3.org/TR/wai-aria-1.2/#aria-pressed) is `true` the button is in a "pressed" [state](https://www.w3.org/TR/wai-aria-1.2/#dfn-state), when [`aria-pressed`](https://www.w3.org/TR/wai-aria-1.2/#aria-pressed) is `false` it is not pressed. If the attribute is not present, the button is a simple command button.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`command`](https://www.w3.org/TR/wai-aria-1.2/#command) |
| Base Concept: | `<button>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] |
| Related Concepts: | [`link`](https://www.w3.org/TR/wai-aria-1.2/#link) |
| Supported States and Properties: | [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.2/#aria-expanded) [`aria-pressed`](https://www.w3.org/TR/wai-aria-1.2/#aria-pressed) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | contents author |
| Accessible Name Required: | True |
| Children Presentational: | True |

#### `caption` role

Visible content that names, and may also describe, a [`figure`](https://www.w3.org/TR/wai-aria-1.2/#figure), [`table`](https://www.w3.org/TR/wai-aria-1.2/#table), [`grid`](https://www.w3.org/TR/wai-aria-1.2/#grid), or [`treegrid`](https://www.w3.org/TR/wai-aria-1.2/#treegrid).

When using `caption` authors *SHOULD* ensure:

- The `caption` is a direct child of a [`figure`](https://www.w3.org/TR/wai-aria-1.2/#figure), [`table`](https://www.w3.org/TR/wai-aria-1.2/#table), [`grid`](https://www.w3.org/TR/wai-aria-1.2/#grid), or [`treegrid`](https://www.w3.org/TR/wai-aria-1.2/#treegrid).
- The `caption` is the first child of a [`table`](https://www.w3.org/TR/wai-aria-1.2/#table), [`grid`](https://www.w3.org/TR/wai-aria-1.2/#grid), or [`treegrid`](https://www.w3.org/TR/wai-aria-1.2/#treegrid).
- The `caption` is the first or last child of a [`figure`](https://www.w3.org/TR/wai-aria-1.2/#figure).

Authors *SHOULD* set [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) on the parent `figure`, `table`, `grid`, or [`treegrid`](https://www.w3.org/TR/wai-aria-1.2/#treegrid) to reference the element with role `caption`. However, if a `caption` contains content that serves as both a name and description for its parent, authors *MAY* instead set [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) to reference an element within the `caption` that contains a concise name, and set [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) to reference an element within the `caption` that contains the descriptive content.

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

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.2/#section) |
| Related Concepts: | `<caption>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] `<figcaption>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] |
| Required Context Role: | [`figure`](https://www.w3.org/TR/wai-aria-1.2/#figure) [`grid`](https://www.w3.org/TR/wai-aria-1.2/#grid) [`table`](https://www.w3.org/TR/wai-aria-1.2/#table) [`treegrid`](https://www.w3.org/TR/wai-aria-1.2/#treegrid) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Prohibited States and Properties: | [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) |
| Name From: | prohibited |

#### `cell` role

A cell in a tabular container. See related [`gridcell`](https://www.w3.org/TR/wai-aria-1.2/#gridcell).

Authors *MUST* ensure [elements](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) with [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) cell are contained in, or owned by, an element with the [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) [`row`](https://www.w3.org/TR/wai-aria-1.2/#row).

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.2/#section) |
| Subclass Roles: | [`columnheader`](https://www.w3.org/TR/wai-aria-1.2/#columnheader) [`gridcell`](https://www.w3.org/TR/wai-aria-1.2/#gridcell) [`rowheader`](https://www.w3.org/TR/wai-aria-1.2/#rowheader) |
| Base Concept: | `<td>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] |
| Required Context Role: | [`row`](https://www.w3.org/TR/wai-aria-1.2/#row) |
| Supported States and Properties: | [`aria-colindex`](https://www.w3.org/TR/wai-aria-1.2/#aria-colindex) [`aria-colspan`](https://www.w3.org/TR/wai-aria-1.2/#aria-colspan) [`aria-rowindex`](https://www.w3.org/TR/wai-aria-1.2/#aria-rowindex) [`aria-rowspan`](https://www.w3.org/TR/wai-aria-1.2/#aria-rowspan) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | contents author |

#### `checkbox` role

A checkable input that has three possible values: `true`, `false`, or `mixed`.

The [`aria-checked`](https://www.w3.org/TR/wai-aria-1.2/#aria-checked) [attribute](https://www.w3.org/TR/wai-aria-1.2/#dfn-attribute) of a `checkbox` indicates whether the input is checked (`true`), unchecked (`false`), or represents a group of [elements](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) that have a mixture of checked and unchecked values (`mixed`). Many checkboxes do not use the `mixed` value, and thus are effectively boolean checkboxes.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`input`](https://www.w3.org/TR/wai-aria-1.2/#input) |
| Subclass Roles: | [`switch`](https://www.w3.org/TR/wai-aria-1.2/#switch) |
| Related Concepts: | `<input[type="checkbox"]>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] [`option`](https://www.w3.org/TR/wai-aria-1.2/#option) |
| Required States and Properties: | [`aria-checked`](https://www.w3.org/TR/wai-aria-1.2/#aria-checked) |
| Supported States and Properties: | [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.2/#aria-expanded) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.2/#aria-readonly) [`aria-required`](https://www.w3.org/TR/wai-aria-1.2/#aria-required) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | contents author |
| Accessible Name Required: | True |
| Children Presentational: | True |

#### `code` role

A section whose content represents a fragment of computer code.

The primary purpose of the code role is to inform assistive technologies that the content is computer code and thus may require special presentation, in particular with respect to synthesized speech. More specifically, screen readers and other tools which provide text-to-speech presentation of content *SHOULD* prefer full punctuation verbosity to ensure common symbols (e.g. "-") are spoken.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.2/#section) |
| Related Concepts: | `<code>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Prohibited States and Properties: | [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) |
| Name From: | prohibited |

#### `columnheader` role

A cell containing header information for a column.

`columnheader` can be used as a column header in a table or grid. It could also be used in a pie chart to show a similar [relationship](https://www.w3.org/TR/wai-aria-1.2/#dfn-relationship) in the data.

The `columnheader` establishes a relationship between it and all cells in the corresponding column. It is the structural equivalent to an HTML `th` [element](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) with a column scope.

Authors *MUST* ensure [elements](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) with [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) `columnheader` are contained in, or [owned](https://www.w3.org/TR/wai-aria-1.2/#dfn-owned-element) by, an element with the role [`row`](https://www.w3.org/TR/wai-aria-1.2/#row).

Applying the [`aria-selected`](https://www.w3.org/TR/wai-aria-1.2/#aria-selected) state on a columnheader *MUST* not cause the user agent to automatically propagate the [`aria-selected`](https://www.w3.org/TR/wai-aria-1.2/#aria-selected) state to all the cells in the corresponding column. An author *MAY* choose to propagate selection in this manner depending on the specific application.

While the `columnheader` role can be used in both interactive grids and non-interactive tables, the use of [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.2/#aria-readonly) and [`aria-required`](https://www.w3.org/TR/wai-aria-1.2/#aria-required) is only applicable to interactive elements. Therefore, authors *SHOULD NOT* use [`aria-required`](https://www.w3.org/TR/wai-aria-1.2/#aria-required) or [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.2/#aria-readonly) in a `columnheader` that descends from a [`table`](https://www.w3.org/TR/wai-aria-1.2/#table), and user agents *SHOULD NOT* expose either property to [assistive technologies](https://www.w3.org/TR/wai-aria-1.2/#dfn-assistive-technology) unless the `columnheader` descends from a [`grid`](https://www.w3.org/TR/wai-aria-1.2/#grid).

Note

Because cells are organized into rows, there is not a single container element for the column. The column is the set of [`gridcell`](https://www.w3.org/TR/wai-aria-1.2/#gridcell) elements in a particular position within their respective [`row`](https://www.w3.org/TR/wai-aria-1.2/#row) containers.

Note: Usage of aria-disabled

While [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) is currently supported on [`columnheader`](https://www.w3.org/TR/wai-aria-1.2/#columnheader), in a future version the working group plans to prohibit its use on elements with role [`columnheader`](https://www.w3.org/TR/wai-aria-1.2/#columnheader) except when the element is in the context of a [`grid`](https://www.w3.org/TR/wai-aria-1.2/#grid) or [`treegrid`](https://www.w3.org/TR/wai-aria-1.2/#treegrid).

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`cell`](https://www.w3.org/TR/wai-aria-1.2/#cell) [`gridcell`](https://www.w3.org/TR/wai-aria-1.2/#gridcell) [`sectionhead`](https://www.w3.org/TR/wai-aria-1.2/#sectionhead) |
| Base Concept: | `<th[scope="col"]>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] |
| Required Context Role: | [`row`](https://www.w3.org/TR/wai-aria-1.2/#row) |
| Supported States and Properties: | [`aria-sort`](https://www.w3.org/TR/wai-aria-1.2/#aria-sort) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-colindex`](https://www.w3.org/TR/wai-aria-1.2/#aria-colindex) [`aria-colspan`](https://www.w3.org/TR/wai-aria-1.2/#aria-colspan) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.2/#aria-expanded) (state) [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.2/#aria-readonly) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-required`](https://www.w3.org/TR/wai-aria-1.2/#aria-required) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) [`aria-rowindex`](https://www.w3.org/TR/wai-aria-1.2/#aria-rowindex) [`aria-rowspan`](https://www.w3.org/TR/wai-aria-1.2/#aria-rowspan) [`aria-selected`](https://www.w3.org/TR/wai-aria-1.2/#aria-selected) (state) |
| Name From: | contents author |
| Accessible Name Required: | True |

#### `combobox` role

An [`input`](https://www.w3.org/TR/wai-aria-1.2/#input) that controls another element, such as a [`listbox`](https://www.w3.org/TR/wai-aria-1.2/#listbox) or [`grid`](https://www.w3.org/TR/wai-aria-1.2/#grid), that can dynamically pop up to help the user set the value of the [`input`](https://www.w3.org/TR/wai-aria-1.2/#input).

Editor's note: Major Changes to combobox role in ARIA 1.2

The Guidance for [`combobox`](https://www.w3.org/TR/wai-aria-1.2/#combobox) has changed significantly in ARIA 1.2 due to problems with implementation of the previous patterns. Authors and developers of User Agents, Assistive Technologies, and Conformance Checkers are advised to review this section carefully to understand the changes. Explanation of the changes is available in the [ARIA repository wiki](https://github.com/w3c/aria/wiki/Resolving-ARIA-1.1-Combobox-Issues).

A `combobox` functionally combines a named input field with the ability to assist value selection via a supplementary popup element. A `combobox` input *MAY* be either a single-line text field that supports editing and typing or an element that only displays the current value of the `combobox`. If the `combobox` supports text input and provides autocompletion behavior as described in [`aria-autocomplete`](https://www.w3.org/TR/wai-aria-1.2/#aria-autocomplete), authors *MUST* set [`aria-autocomplete`](https://www.w3.org/TR/wai-aria-1.2/#aria-autocomplete) on the `combobox` element to the value that corresponds to the provided behavior.

Typically, the initial state of a `combobox` is collapsed. In the collapsed state, only the `combobox` element and a separate, optional popup control [`button`](https://www.w3.org/TR/wai-aria-1.2/#button) are visible. A `combobox` is said to be expanded when both the `combobox` element showing its current value and its associated popup element are visible. Authors *MUST* set [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.2/#aria-expanded) to `true` on an element with role `combobox` when it is expanded and `false` when it is collapsed.

Authors *MUST* ensure the popup element associated with a `combobox` has a role of [`listbox`](https://www.w3.org/TR/wai-aria-1.2/#listbox), [`tree`](https://www.w3.org/TR/wai-aria-1.2/#tree), [`grid`](https://www.w3.org/TR/wai-aria-1.2/#grid), or [`dialog`](https://www.w3.org/TR/wai-aria-1.2/#dialog). Authors *MUST* set [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) on a `combobox` element to a value that refers to the `combobox` popup element.

Elements with the role `combobox` have an implicit [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) value of `listbox`. If the `combobox` popup element has a role other than [`listbox`](https://www.w3.org/TR/wai-aria-1.2/#listbox), authors *MUST* specify a value for [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) that corresponds to the role of its popup.

If the user interface includes an additional icon that allows the visibility of the popup to be controlled via pointer and touch events, authors *SHOULD* ensure that element has role [`button`](https://www.w3.org/TR/wai-aria-1.2/#button), that it is focusable but not included in the page `Tab` sequence, and that it is not a descendant of the element with role `combobox`. In addition, to be keyboard accessible, authors *SHOULD* provide keyboard mechanisms for moving focus between the `combobox` element and elements contained in the popup. For example, one common convention is that `Down Arrow` moves focus from the input to the first focusable descendant of the popup element. If the popup element supports [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant), in lieu of moving focus, such keyboard mechanisms can control the value of [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) on the `combobox` element. When a descendant of the popup element is active, authors *MAY* set [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) on the `combobox` to a value that refers to the active element within the popup while focus remains on the `combobox` element.

User agents *MUST* expose the value of elements with role `combobox` to [assistive technologies](https://www.w3.org/TR/wai-aria-1.2/#dfn-assistive-technology). The value of a `combobox` is represented by one of the following:

- If the `combobox` element is a host language element that provides a value, such as an HTML `input` element, the value of the combobox is the value of that element.
- Otherwise, the value of the `combobox` is represented by its descendant elements and can be determined using the same method used to compute the name of a [`button`](https://www.w3.org/TR/wai-aria-1.2/#button) from its descendant content.

```
    <label for="tag_combo">Tag</label>
  <input type="text" id="tag_combo"
      role="combobox" aria-autocomplete="list"
      aria-haspopup="listbox" aria-expanded="true"
      aria-controls="popup_listbox" aria-activedescendant="selected_option">
<ul role="listbox" id="popup_listbox">
   <li role="option">Zebra</li>
   <li role="option" id="selected_option">Zoom</li>
</ul>
```

Editor's note: Validity changes combobox for ARIA 1.2

Please review the following carefully. As a result of these changes a combobox following the ARIA 1.1 combobox specification will no longer conform with the ARIA specification.

Note

The structural requirements for `combobox` defined by this version of the specification are different from the requirements defined by ARIA 1.0 and ARIA 1.1:

- The ARIA 1.0 specification required the input element with the `combobox` role to be a single-line text field and reference the popup element with [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) instead of [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls).
- The ARIA 1.1 specification, which was not broadly supported by assistive technologies, required the `combobox` to be a non-focusable element with two required owned elements -- a focusable [`textbox`](https://www.w3.org/TR/wai-aria-1.2/#textbox) and a popup element controlled by the [`textbox`](https://www.w3.org/TR/wai-aria-1.2/#textbox).
- The changes introduced in ARIA 1.2 improve interoperability with assistive technologies and enable authors to create presentations of combobox that more closely imitate a native HTML `select` element.

The features and behaviors of combobox implementations vary widely. Consequently, there are many important authoring considerations. See the [WAI-ARIA Authoring Practices](https://www.w3.org/WAI/ARIA/apg/) for additional details on implementing combobox design patterns.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`input`](https://www.w3.org/TR/wai-aria-1.2/#input) |
| Related Concepts: | `<select>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] |
| Required States and Properties: | [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.2/#aria-expanded) |
| Supported States and Properties: | [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) [`aria-autocomplete`](https://www.w3.org/TR/wai-aria-1.2/#aria-autocomplete) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.2/#aria-readonly) [`aria-required`](https://www.w3.org/TR/wai-aria-1.2/#aria-required) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |
| Accessible Name Required: | True |
| Implicit Value for Role: | Default for [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) is `listbox`. |

#### `command` role

A form of widget that performs an action but does not receive input data.

Note

`command` is an abstract role used for the ontology. Authors should not use this role in content.

| Characteristic | Value |
| --- | --- |
| Is Abstract: | True |
| Superclass Role: | [`widget`](https://www.w3.org/TR/wai-aria-1.2/#widget) |
| Subclass Roles: | [`button`](https://www.w3.org/TR/wai-aria-1.2/#button) [`link`](https://www.w3.org/TR/wai-aria-1.2/#link) [`menuitem`](https://www.w3.org/TR/wai-aria-1.2/#menuitem) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |

#### `complementary` role

A [`landmark`](https://www.w3.org/TR/wai-aria-1.2/#landmark) that is designed to be complementary to the main content at a similar level in the DOM hierarchy, but remaining meaningful when separated from the main content.

There are various types of content that would appropriately have this [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role). For example, in the case of a portal, this may include but not be limited to show times, current weather, related articles, or stocks to watch. The complementary role indicates that contained content is relevant to the main content. If the complementary content is completely separable from the main content, it may be appropriate to use a more general role.

User agents *SHOULD* treat elements with the role of `complementary` as navigational [landmarks](https://www.w3.org/TR/wai-aria-1.2/#dfn-landmark).

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`landmark`](https://www.w3.org/TR/wai-aria-1.2/#landmark) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |

#### `composite` role

A [widget](https://www.w3.org/TR/wai-aria-1.2/#dfn-widget) that may contain navigable descendants or [owned](https://www.w3.org/TR/wai-aria-1.2/#dfn-owned-element) children.

Authors *SHOULD* ensure that a composite widget exists as a single navigation stop within the larger navigation system of the web page. Once the composite widget has focus, authors *SHOULD* provide a separate navigation mechanism for users to navigate to [elements](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) that are descendants or owned children of the composite element.

Note

`composite` is an abstract role used for the ontology. Authors should not use this role in content.

| Characteristic | Value |
| --- | --- |
| Is Abstract: | True |
| Superclass Role: | [`widget`](https://www.w3.org/TR/wai-aria-1.2/#widget) |
| Subclass Roles: | [`grid`](https://www.w3.org/TR/wai-aria-1.2/#grid) [`select`](https://www.w3.org/TR/wai-aria-1.2/#select) [`spinbutton`](https://www.w3.org/TR/wai-aria-1.2/#spinbutton) [`tablist`](https://www.w3.org/TR/wai-aria-1.2/#tablist) |
| Supported States and Properties: | [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |

#### `contentinfo` role

A [`landmark`](https://www.w3.org/TR/wai-aria-1.2/#landmark) that contains information about the parent document.

Examples of information included in this region of the page are copyrights and links to privacy statements.

User agents *SHOULD* treat elements with the role of `contentinfo` as navigational [landmarks](https://www.w3.org/TR/wai-aria-1.2/#dfn-landmark).

Within any [`document`](https://www.w3.org/TR/wai-aria-1.2/#document) or [`application`](https://www.w3.org/TR/wai-aria-1.2/#application), the author *SHOULD* mark no more than one [element](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) with the `contentinfo` role.

Note

Because `document` and `application` elements can be nested in the DOM, they may have multiple `contentinfo` elements as DOM descendants, assuming each of those is associated with different document nodes, either by a DOM nesting (e.g., [`document`](https://www.w3.org/TR/wai-aria-1.2/#document) within [`document`](https://www.w3.org/TR/wai-aria-1.2/#document)) or by use of the [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) attribute.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`landmark`](https://www.w3.org/TR/wai-aria-1.2/#landmark) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |

#### `definition` role

A definition of a term or concept. See related [`term`](https://www.w3.org/TR/wai-aria-1.2/#term).

Authors *SHOULD* identify the [element](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) being defined by giving that element a role of [`term`](https://www.w3.org/TR/wai-aria-1.2/#term) and referencing it with the [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [attribute](https://www.w3.org/TR/wai-aria-1.2/#dfn-attribute) or by making the element with role [`term`](https://www.w3.org/TR/wai-aria-1.2/#term) a descendant of the element with role `definition`.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.2/#section) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |

#### `deletion` role

A deletion contains content that is marked as removed or content that is being suggested for removal. See related [`insertion`](https://www.w3.org/TR/wai-aria-1.2/#insertion).

Deletions are typically used to either mark differences between two versions of content or to designate content suggested for removal in scenarios where multiple people are revising content.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.2/#section) |
| Related Concepts: | `<del>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Prohibited States and Properties: | [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) |
| Name From: | prohibited |

#### `dialog` role

A dialog is a descendant window of the primary window of a web application. For HTML pages, the primary application window is the entire web document, i.e., the `body` element.

Dialogs are most often used to prompt the user to enter or respond to information. A dialog that is designed to interrupt workflow is usually modal. See related [`alertdialog`](https://www.w3.org/TR/wai-aria-1.2/#alertdialog).

Authors *MUST* provide an accessible name for a dialog, which can be done with the [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) or [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) attribute.

Authors *SHOULD* ensure that all dialogs (both modal and non-modal) have at least one focusable descendant element. Authors *SHOULD* focus an element in the modal dialog when it is displayed, and authors *SHOULD* manage focus of modal dialogs.

Note

In the description of this role, the term "web application" does not refer to the [`application`](https://www.w3.org/TR/wai-aria-1.2/#application) role, which specifies specific assistive technology behaviors.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`window`](https://www.w3.org/TR/wai-aria-1.2/#window) |
| Subclass Roles: | [`alertdialog`](https://www.w3.org/TR/wai-aria-1.2/#alertdialog) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-modal`](https://www.w3.org/TR/wai-aria-1.2/#aria-modal) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |
| Accessible Name Required: | True |

#### `directory` role

[Deprecated in ARIA 1.2] A list of references to members of a group, such as a static table of contents.

Note

As exposed by accessibility APIs, the `directory` [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) is essentially equivalent to the `list` [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role). So, using `directory` does not provide any additional benefits to assistive technology users. Authors are advised to treat `directory` as deprecated and to use `list`, or a host language's equivalent semantics instead.

A `directory` is a static table of contents, whether linked or unlinked. This includes tables of contents built with lists, including nested lists. Dynamic tables of contents, however, might use a [`tree`](https://www.w3.org/TR/wai-aria-1.2/#tree) role instead.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`list`](https://www.w3.org/TR/wai-aria-1.2/#list) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |

#### `document` role

An [element](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) containing content that [assistive technology](https://www.w3.org/TR/wai-aria-1.2/#dfn-assistive-technology) users may want to browse in a reading mode.

When [user agent](https://www.w3.org/TR/wai-aria-1.2/#dfn-user-agent) focus moves to an element assigned the role of `document`, [assistive technologies](https://www.w3.org/TR/wai-aria-1.2/#dfn-assistive-technology) having a reading mode for browsing static content *MAY* switch to that reading mode and intercept standard input events, such as Up or Down arrow keyboard events, to control the reading cursor.

Because [assistive technologies](https://www.w3.org/TR/wai-aria-1.2/#dfn-assistive-technology) that have a reading mode default to that mode for all elements except for those with either a [`widget`](https://www.w3.org/TR/wai-aria-1.2/#widget) or [`application`](https://www.w3.org/TR/wai-aria-1.2/#application) role, the only circumstance where the `document` role is useful for changing assistive technology behavior is when the element with role `document` is a focusable child element of a [`widget`](https://www.w3.org/TR/wai-aria-1.2/#widget) or [`application`](https://www.w3.org/TR/wai-aria-1.2/#application). For example, given an [`application`](https://www.w3.org/TR/wai-aria-1.2/#application) element which contains some static rich text, the author can apply role `document` to the element containing the text and give it a `tabindex` of `0`. When a screen reader user presses the Tab key and places focus on the `document` element, the user will be able to read the text with the screen reader's reading cursor.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`structure`](https://www.w3.org/TR/wai-aria-1.2/#structure) |
| Subclass Roles: | [`article`](https://www.w3.org/TR/wai-aria-1.2/#article) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |
| Accessible Name Required: | False |

#### `emphasis` role

One or more emphasized characters. See related [`strong`](https://www.w3.org/TR/wai-aria-1.2/#strong).

The purpose of the `emphasis` role is to stress or emphasize content. It is not for communicating changes in typographical presentation that do not impact the meaning of the content. Authors *SHOULD* use the `emphasis` role only if its absence would change the meaning of the content.

The `emphasis` role is not intended to convey importance; for that purpose, the [`strong`](https://www.w3.org/TR/wai-aria-1.2/#strong) role is more appropriate.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.2/#section) |
| Related Concepts: | `<em>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Prohibited States and Properties: | [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) |
| Name From: | prohibited |

#### `feed` role

A scrollable [`list`](https://www.w3.org/TR/wai-aria-1.2/#list) of [`articles`](https://www.w3.org/TR/wai-aria-1.2/#article) where scrolling may cause [`articles`](https://www.w3.org/TR/wai-aria-1.2/#article) to be added to or removed from either end of the list.

A `feed` enables users of [assistive technologies](https://www.w3.org/TR/wai-aria-1.2/#dfn-assistive-technology) that have a document browse mode, such as screen readers, to use the browse mode reading cursor to both read and scroll through a stream of rich content that may continue scrolling infinitely by loading more content as the user reads. In a `feed`, [assistive technologies](https://www.w3.org/TR/wai-aria-1.2/#dfn-assistive-technology) provide a web application with signals of the user's reading cursor movement by moving [user agent](https://www.w3.org/TR/wai-aria-1.2/#dfn-user-agent) focus, enabling the application to both add new content and visually position content as the user browses the page. The `feed` also lets authors inform assistive technologies when additions and removals are occurring so assistive technologies can more reliably update their reading view without disrupting reading or degrading performance.

For example, a `feed` could be used to present a stream of news stories where each [`article`](https://www.w3.org/TR/wai-aria-1.2/#article) contains a story with text, links, images, and comments as well as widgets for sharing and commenting. As a screen reader user reads and interacts with each story and moves the screen reader reading cursor from story to story, each story scrolls into view and, as needed, new stories are loaded.

A `feed` is a container element whose children have role [`article`](https://www.w3.org/TR/wai-aria-1.2/#article). When [`articles`](https://www.w3.org/TR/wai-aria-1.2/#article) are added or removed from either or both ends of a `feed`, authors *SHOULD* set [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) to `true` on the `feed` element before the changes are made and set it to `false` after the changes are complete. Authors *SHOULD* avoid inserting or removing [`articles`](https://www.w3.org/TR/wai-aria-1.2/#article) in the middle of a `feed`. These requirements help [assistive technologies](https://www.w3.org/TR/wai-aria-1.2/#dfn-assistive-technology) gracefully respond to changes in the `feed` content that occur simultaneously with user commands to move the reading cursor within the `feed`.

Authors *SHOULD* make each [`article`](https://www.w3.org/TR/wai-aria-1.2/#article) in a `feed` focusable and ensure that the application scrolls an [`article`](https://www.w3.org/TR/wai-aria-1.2/#article) into view when [user agent](https://www.w3.org/TR/wai-aria-1.2/#dfn-user-agent) focus is set on the [`article`](https://www.w3.org/TR/wai-aria-1.2/#article) or one of its descendant elements. For example, in HTML, each [`article`](https://www.w3.org/TR/wai-aria-1.2/#article) element should have a `tabindex` value of either `-1` or `0`.

When an [assistive technology](https://www.w3.org/TR/wai-aria-1.2/#dfn-assistive-technology) reading cursor moves from one [`article`](https://www.w3.org/TR/wai-aria-1.2/#article) to another, [assistive technologies](https://www.w3.org/TR/wai-aria-1.2/#dfn-assistive-technology) *SHOULD* set user agent focus on the [`article`](https://www.w3.org/TR/wai-aria-1.2/#article) that contains the reading cursor. If the reading cursor lands on a focusable element inside the [`article`](https://www.w3.org/TR/wai-aria-1.2/#article), the assistive technology *MAY* set focus on that element in lieu of setting focus on the containing [`article`](https://www.w3.org/TR/wai-aria-1.2/#article).

Because the ability to scroll to another [`article`](https://www.w3.org/TR/wai-aria-1.2/#article) with an [assistive technology](https://www.w3.org/TR/wai-aria-1.2/#dfn-assistive-technology) reading cursor depends on the presence of another [`article`](https://www.w3.org/TR/wai-aria-1.2/#article) in the page, authors *SHOULD* attempt to load additional [`articles`](https://www.w3.org/TR/wai-aria-1.2/#article) before [user agent](https://www.w3.org/TR/wai-aria-1.2/#dfn-user-agent) focus reaches an [`article`](https://www.w3.org/TR/wai-aria-1.2/#article) at either end of the set of [`articles`](https://www.w3.org/TR/wai-aria-1.2/#article) that has been loaded. Alternatively, authors *MAY* include an [`article`](https://www.w3.org/TR/wai-aria-1.2/#article) at either or both ends of the loaded set of [`articles`](https://www.w3.org/TR/wai-aria-1.2/#article) that includes an element, such as a [`button`](https://www.w3.org/TR/wai-aria-1.2/#button), that lets the user request more [`articles`](https://www.w3.org/TR/wai-aria-1.2/#article) to be loaded.

In addition to providing a brief label, authors *MAY* apply [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) to [`article`](https://www.w3.org/TR/wai-aria-1.2/#article) elements in a `feed` to suggest to screen readers which elements to speak after the label when users navigate by [`article`](https://www.w3.org/TR/wai-aria-1.2/#article). Screen readers *MAY* provide users with a way to quickly scan `feed` content by speaking both the label and [accessible description](https://www.w3.org/TR/wai-aria-1.2/#dfn-accessible-description) when navigating by [`article`](https://www.w3.org/TR/wai-aria-1.2/#article), enabling the user to ignore repetitive or less important elements, such as embedded interaction widgets, that the author has left out of the description.

Authors *SHOULD* provide keyboard commands for moving focus among [`articles`](https://www.w3.org/TR/wai-aria-1.2/#article) in a `feed` so users who do not utilize an assistive technology that provides [`article`](https://www.w3.org/TR/wai-aria-1.2/#article) navigation features can use the keyboard to navigate the `feed`.

If the number of articles available in a `feed` supply is static, authors *MAY* specify [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.2/#aria-setsize) on [`article`](https://www.w3.org/TR/wai-aria-1.2/#article) elements in that `feed`. However, if the total number is extremely large, indefinite, or changes often, authors *MAY* set [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.2/#aria-setsize) to `-1` to communicate the unknown size of the set.

See the [WAI-ARIA Authoring Practices](https://www.w3.org/WAI/ARIA/apg/) for additional details on implementing a feed design pattern.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`list`](https://www.w3.org/TR/wai-aria-1.2/#list) |
| Required Owned Elements: | [`article`](https://www.w3.org/TR/wai-aria-1.2/#article) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |
| Accessible Name Required: | False |

#### `figure` role

A perceivable [`section`](https://www.w3.org/TR/wai-aria-1.2/#section) of content that typically contains a [graphical document](https://www.w3.org/TR/wai-aria-1.2/#dfn-graphical-document), images, code snippets, or example text. The parts of a `figure` *MAY* be user-navigable.

Authors *SHOULD* provide a reference to the `figure` from the main text, but the `figure` need not be displayed at the same location as the referencing element. Authors *MAY* reference text serving as a caption using [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby). Authors *MAY* provide a label using [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) or *MAY* reference text serving as a label using [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby).

[Assistive technologies](https://www.w3.org/TR/wai-aria-1.2/#dfn-assistive-technology) *SHOULD* enable users to quickly navigate to figures. Mainstream [user agents](https://www.w3.org/TR/wai-aria-1.2/#dfn-user-agent) *MAY* enable users to quickly navigate to figures.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.2/#section) |
| Related Concepts: | `<figure>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |
| Accessible Name Required: | False |

#### `form` role

A [`landmark`](https://www.w3.org/TR/wai-aria-1.2/#landmark) region that contains a collection of items and objects that, as a whole, combine to create a form. See related [`search`](https://www.w3.org/TR/wai-aria-1.2/#search).

A form may contain a mix of host language form controls, scripted controls, and hyperlinks. Authors are reminded to use native host language semantics to create form controls whenever possible. If the purpose of a form is to submit search criteria, authors *SHOULD* use the [`search`](https://www.w3.org/TR/wai-aria-1.2/#search) role instead of the generic `form` role.

Authors *MUST* give each element with role `form` a brief label that describes the purpose of the form. Authors *SHOULD* reference a visible label with [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) if a visible label is present. Authors *SHOULD* include the label inside of a heading whenever possible. The heading *MAY* be an instance of the standard host language heading element or an instance of an element with role [`heading`](https://www.w3.org/TR/wai-aria-1.2/#heading).

If an author uses a script to submit a form based on a user action that would otherwise not trigger an `onsubmit` event (for example, a form submission triggered by the user changing a form element's value), the author *SHOULD* provide the user with advance notification of the behavior.

User agents *SHOULD* treat elements with the role of `form` as navigational [landmarks](https://www.w3.org/TR/wai-aria-1.2/#dfn-landmark).

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`landmark`](https://www.w3.org/TR/wai-aria-1.2/#landmark) |
| Base Concept: | `<form>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |
| Accessible Name Required: | true |

#### `generic` role

A nameless container [element](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) that has no semantic meaning on its own.

The `generic` role is intended for use as the implicit role of generic elements in host languages (such as HTML `div` or `span`), so is primarily for implementors of user agents. Authors *SHOULD NOT* use this role in content. Authors *MAY* use [`presentation`](https://www.w3.org/TR/wai-aria-1.2/#presentation) or [`none`](https://www.w3.org/TR/wai-aria-1.2/#none) to remove implicit accessibility semantics, or a semantic container role such as [`group`](https://www.w3.org/TR/wai-aria-1.2/#group) to semantically group descendants in a named container.

Like an element with role [`presentation`](https://www.w3.org/TR/wai-aria-1.2/#presentation), an element with role `generic` can provide a limited number of accessible states and properties for its descendants, such as [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) attributes. However, unlike elements with role [`presentation`](https://www.w3.org/TR/wai-aria-1.2/#presentation), `generic` elements are exposed in [accessibility APIs](https://www.w3.org/TR/wai-aria-1.2/#dfn-accessibility-api) so that assistive technologies can gather certain properties such as layout and bounds.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`structure`](https://www.w3.org/TR/wai-aria-1.2/#structure) |
| Related Concepts: | [HTML `div`](https://html.spec.whatwg.org/multipage/grouping-content.html#the-div-element), [HTML `span`](https://html.spec.whatwg.org/multipage/text-level-semantics.html#the-span-element) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) |
| Prohibited States and Properties: | [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | prohibited |

#### `grid` role

A composite [`widget`](https://www.w3.org/TR/wai-aria-1.2/#widget) containing a collection of one or more rows with one or more cells where some or all cells in the grid are focusable by using methods of two-dimensional navigation, such as directional arrow keys.

The `grid` role does not imply a specific visual, e.g., tabular, presentation. It describes [relationships](https://www.w3.org/TR/wai-aria-1.2/#dfn-relationship) among [elements](https://www.w3.org/TR/wai-aria-1.2/#dfn-element). It may be used for purposes as simple as grouping a collection of checkboxes or navigation links or as complex as creating a full-featured spreadsheet application.

The cell elements of a `grid` have role [`gridcell`](https://www.w3.org/TR/wai-aria-1.2/#gridcell). Authors *MAY* designate a cell as a row or column header by using either the [`rowheader`](https://www.w3.org/TR/wai-aria-1.2/#rowheader) or [`columnheader`](https://www.w3.org/TR/wai-aria-1.2/#columnheader) [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) in lieu of the [`gridcell`](https://www.w3.org/TR/wai-aria-1.2/#gridcell) role. Authors *MUST* ensure elements with role [`gridcell`](https://www.w3.org/TR/wai-aria-1.2/#gridcell), [`columnheader`](https://www.w3.org/TR/wai-aria-1.2/#columnheader), or [`rowheader`](https://www.w3.org/TR/wai-aria-1.2/#rowheader) are [owned](https://www.w3.org/TR/wai-aria-1.2/#dfn-owned-element) by elements with role [`row`](https://www.w3.org/TR/wai-aria-1.2/#row), which are in turn owned by an element with role [`rowgroup`](https://www.w3.org/TR/wai-aria-1.2/#rowgroup), or `grid`.

To be [keyboard accessible](https://www.w3.org/TR/wai-aria-1.2/#dfn-keyboard-accessible), authors *SHOULD* manage focus of descendants of a `grid` as described in [Managing Focus](https://www.w3.org/TR/wai-aria-1.2/#managingfocus). When a user is navigating the `grid` content with a keyboard, authors *SHOULD* set focus as follows:

- If a [`gridcell`](https://www.w3.org/TR/wai-aria-1.2/#gridcell) contains a single interactive [`widget`](https://www.w3.org/TR/wai-aria-1.2/#widget) that will not consume arrow key presses when it receives focus, such as a [`checkbox`](https://www.w3.org/TR/wai-aria-1.2/#checkbox), [`button`](https://www.w3.org/TR/wai-aria-1.2/#button), or [`link`](https://www.w3.org/TR/wai-aria-1.2/#link), authors *MAY* set focus on the interactive element contained in that cell. This allows the contained widget to be directly operable.
- Otherwise, authors *SHOULD* ensure the element that receives focus is a [`gridcell`](https://www.w3.org/TR/wai-aria-1.2/#gridcell), [`rowheader`](https://www.w3.org/TR/wai-aria-1.2/#rowheader), or [`columnheader`](https://www.w3.org/TR/wai-aria-1.2/#columnheader) element.

Authors *SHOULD* provide a mechanism for changing to an interaction or edit mode that allows users to navigate and interact with content contained inside a focusable cell if that focusable cell contains any of the following:

- a widget that requires arrow keys to operate, e.g., a [`combobox`](https://www.w3.org/TR/wai-aria-1.2/#combobox) or [`radiogroup`](https://www.w3.org/TR/wai-aria-1.2/#radiogroup)
- multiple interactive elements
- editable content

For example, if a cell in a spreadsheet contains a [`combobox`](https://www.w3.org/TR/wai-aria-1.2/#combobox) or editable text, the `Enter` key might be used to activate a cell interaction or editing mode when that cell has focus so the directional arrow keys can be used to operate the contained [`combobox`](https://www.w3.org/TR/wai-aria-1.2/#combobox) or [`textbox`](https://www.w3.org/TR/wai-aria-1.2/#textbox). Depending on the implementation, pressing `Enter` again, `Tab`, `Escape`, or another key may switch the application back to the grid navigation mode.

Authors *MAY* use a [`gridcell`](https://www.w3.org/TR/wai-aria-1.2/#gridcell) to display the result of a formula, which could be editable by the user. In a spreadsheet application, for example, a [`gridcell`](https://www.w3.org/TR/wai-aria-1.2/#gridcell) may show a value calculated from a formula until the user activates the [`gridcell`](https://www.w3.org/TR/wai-aria-1.2/#gridcell) for editing when a [`textbox`](https://www.w3.org/TR/wai-aria-1.2/#textbox) appears in the [`gridcell`](https://www.w3.org/TR/wai-aria-1.2/#gridcell) containing the formula in an editable state.

If [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.2/#aria-readonly) is set on an element with role `grid`, [user agents](https://www.w3.org/TR/wai-aria-1.2/#dfn-user-agent) *MUST* propagate the value to all [`gridcell`](https://www.w3.org/TR/wai-aria-1.2/#gridcell) elements [owned](https://www.w3.org/TR/wai-aria-1.2/#dfn-owned-element) by the `grid` and expose the value in the accessibility API. An author *MAY* override the propagated value of [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.2/#aria-readonly) for an individual [`gridcell`](https://www.w3.org/TR/wai-aria-1.2/#gridcell) element.

In a `grid` that provides cell content editing functions, if the content of a focusable [`gridcell`](https://www.w3.org/TR/wai-aria-1.2/#gridcell) element is not editable, authors *MAY* set [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.2/#aria-readonly) to `true` on the `gridcell` element. However, the value of [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.2/#aria-readonly), whether specified for a `grid` or individual cells, only indicates whether the content contained in cells is editable. It does not represent availability of functions for navigating or manipulating the `grid` itself.

An unspecified value for [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.2/#aria-readonly) does not imply that a `grid` or a [`gridcell`](https://www.w3.org/TR/wai-aria-1.2/#gridcell) contains editable content. For example, if a `grid` presents a collection of elements that are not editable, such as a collection of [`link`](https://www.w3.org/TR/wai-aria-1.2/#link) elements representing dates in a datepicker, it is not necessary for the author to specify a value for [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.2/#aria-readonly).

Authors *MAY* indicate that a focusable [`gridcell`](https://www.w3.org/TR/wai-aria-1.2/#gridcell) is selectable as the object of an action with the [`aria-selected`](https://www.w3.org/TR/wai-aria-1.2/#aria-selected) attribute. If the `grid` allows multiple [`gridcell`](https://www.w3.org/TR/wai-aria-1.2/#gridcell)s to be selected, the author *SHOULD* set [`aria-multiselectable`](https://www.w3.org/TR/wai-aria-1.2/#aria-multiselectable) to `true` on the element with role `grid`.

Since WAI-ARIA can augment an element of the host language, a `grid` can reuse the elements and attributes of a native table, such as an HTML `table` element. For example, if an author applies the `grid` role to an HTML `table` element, the author does not need to apply the [`row`](https://www.w3.org/TR/wai-aria-1.2/#row) and [`gridcell`](https://www.w3.org/TR/wai-aria-1.2/#gridcell) roles to the descendant HTML `tr` and `td` elements because the [user agent](https://www.w3.org/TR/wai-aria-1.2/#dfn-user-agent) will automatically make the appropriate translations. When the author is reusing a native host language table element and needs a [`gridcell`](https://www.w3.org/TR/wai-aria-1.2/#gridcell) element to span multiple rows or columns, the author *SHOULD* apply the appropriate host language attributes instead of WAI-ARIA [`aria-rowspan`](https://www.w3.org/TR/wai-aria-1.2/#aria-rowspan) or [`aria-colspan`](https://www.w3.org/TR/wai-aria-1.2/#aria-colspan) properties.

See the [WAI-ARIA Authoring Practices](https://www.w3.org/WAI/ARIA/apg/) for additional details on implementing grid design patterns.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`composite`](https://www.w3.org/TR/wai-aria-1.2/#composite) [`table`](https://www.w3.org/TR/wai-aria-1.2/#table) |
| Subclass Roles: | [`treegrid`](https://www.w3.org/TR/wai-aria-1.2/#treegrid) |
| Base Concept: | `<table>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] |
| Required Owned Elements: | [`row`](https://www.w3.org/TR/wai-aria-1.2/#row) [`rowgroup`](https://www.w3.org/TR/wai-aria-1.2/#rowgroup) → [`row`](https://www.w3.org/TR/wai-aria-1.2/#row) |
| Supported States and Properties: | [`aria-multiselectable`](https://www.w3.org/TR/wai-aria-1.2/#aria-multiselectable) [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.2/#aria-readonly) |
| Inherited States and Properties: | [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-colcount`](https://www.w3.org/TR/wai-aria-1.2/#aria-colcount) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) [`aria-rowcount`](https://www.w3.org/TR/wai-aria-1.2/#aria-rowcount) |
| Name From: | author |
| Accessible Name Required: | True |

#### `gridcell` role

A [`cell`](https://www.w3.org/TR/wai-aria-1.2/#cell) in a [`grid`](https://www.w3.org/TR/wai-aria-1.2/#grid) or [`treegrid`](https://www.w3.org/TR/wai-aria-1.2/#treegrid).

A `gridcell` may be focusable, editable, and selectable. A `gridcell` may have [relationships](https://www.w3.org/TR/wai-aria-1.2/#dfn-relationship) such as [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) to address the application of functional relationships.

If an author intends a `gridcell` to have a row header, column header, or both, and if the relevant headers cannot be determined from the DOM structure, authors *SHOULD* explicitly indicate which header cells are relevant to the `gridcell` by applying [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) on the `gridcell` and referencing [elements](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) with [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) [`rowheader`](https://www.w3.org/TR/wai-aria-1.2/#rowheader) or [`columnheader`](https://www.w3.org/TR/wai-aria-1.2/#columnheader).

In a [`treegrid`](https://www.w3.org/TR/wai-aria-1.2/#treegrid), authors *MAY* define a `gridcell` as expandable by using the [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.2/#aria-expanded) attribute. If the [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.2/#aria-expanded) attribute is provided, it applies only to the individual cell. It is not a proxy for the container [`row`](https://www.w3.org/TR/wai-aria-1.2/#row), which also can be expanded. The main use case for providing this attribute on a `gridcell` is pivot table behavior.

Authors *MUST* ensure [elements](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) with [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) gridcell are contained in, or [owned](https://www.w3.org/TR/wai-aria-1.2/#dfn-owned-element) by, an element with the [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) [`row`](https://www.w3.org/TR/wai-aria-1.2/#row).

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`cell`](https://www.w3.org/TR/wai-aria-1.2/#cell) [`widget`](https://www.w3.org/TR/wai-aria-1.2/#widget) |
| Subclass Roles: | [`columnheader`](https://www.w3.org/TR/wai-aria-1.2/#columnheader) [`rowheader`](https://www.w3.org/TR/wai-aria-1.2/#rowheader) |
| Base Concept: | `<td>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] |
| Required Context Role: | [`row`](https://www.w3.org/TR/wai-aria-1.2/#row) |
| Supported States and Properties: | [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.2/#aria-expanded) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.2/#aria-readonly) [`aria-required`](https://www.w3.org/TR/wai-aria-1.2/#aria-required) [`aria-selected`](https://www.w3.org/TR/wai-aria-1.2/#aria-selected) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-colindex`](https://www.w3.org/TR/wai-aria-1.2/#aria-colindex) [`aria-colspan`](https://www.w3.org/TR/wai-aria-1.2/#aria-colspan) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) [`aria-rowindex`](https://www.w3.org/TR/wai-aria-1.2/#aria-rowindex) [`aria-rowspan`](https://www.w3.org/TR/wai-aria-1.2/#aria-rowspan) |
| Name From: | contents author |

#### `group` role

A set of user interface [objects](https://www.w3.org/TR/wai-aria-1.2/#dfn-object) that is not intended to be included in a page summary or table of contents by [assistive technologies](https://www.w3.org/TR/wai-aria-1.2/#dfn-assistive-technology).

Contrast with [`region`](https://www.w3.org/TR/wai-aria-1.2/#region), which is a grouping of user interface objects that will be included in a page summary or table of contents.

Authors *SHOULD* use a `group` to form a logical collection of items in a [widget](https://www.w3.org/TR/wai-aria-1.2/#dfn-widget), such as children in a tree widget forming a collection of siblings in a hierarchy. However, when a `group` is used in the context of a [`listbox`](https://www.w3.org/TR/wai-aria-1.2/#listbox), authors *MUST* limit its children to [`option`](https://www.w3.org/TR/wai-aria-1.2/#option) elements. Therefore, proper handling of `group` by authors and assistive technologies is determined by the context in which it is provided.

Authors *MAY* nest `group` elements. If a section is significant enough to warrant inclusion in the web page's table of contents, the author *SHOULD* assign it a [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) of [`region`](https://www.w3.org/TR/wai-aria-1.2/#region) or a [standard landmark role](https://www.w3.org/TR/wai-aria-1.2/#landmark_roles).

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.2/#section) |
| Subclass Roles: | [`row`](https://www.w3.org/TR/wai-aria-1.2/#row) [`select`](https://www.w3.org/TR/wai-aria-1.2/#select) [`toolbar`](https://www.w3.org/TR/wai-aria-1.2/#toolbar) |
| Related Concepts: | `<fieldset>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] |
| Supported States and Properties: | [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |

#### `heading` role

A heading for a section of the page.

To ensure elements with a role of `heading` are organized into a logical outline, authors *MUST* use the [`aria-level`](https://www.w3.org/TR/wai-aria-1.2/#aria-level) attribute to indicate the proper nesting level.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`sectionhead`](https://www.w3.org/TR/wai-aria-1.2/#sectionhead) |
| Related Concepts: | `<h1>`, `<h2>`, `<h3>`, `<h4>`, `<h5>`, and `<h6>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] |
| Required States and Properties: | [`aria-level`](https://www.w3.org/TR/wai-aria-1.2/#aria-level) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | contents author |
| Accessible Name Required: | True |

#### `img` role

A container for a collection of [elements](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) that form an image.

An `img` can contain captions and descriptive text, as well as multiple image files that when viewed together give the impression of a single image. An `img` represents a single graphic within a document, whether or not it is formed by a collection of drawing [objects](https://www.w3.org/TR/wai-aria-1.2/#dfn-object). In order for elements with a [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) of `img` to be [perceivable](https://www.w3.org/TR/wai-aria-1.2/#dfn-perceivable), authors *MUST* provide a label using the [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) or [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) attribute.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.2/#section) |
| Related Concepts: | `<img>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |
| Accessible Name Required: | True |
| Children Presentational: | True |

#### `input` role

A generic type of [widget](https://www.w3.org/TR/wai-aria-1.2/#dfn-widget) that allows user input.

| Characteristic | Value |
| --- | --- |
| Is Abstract: | True |
| Superclass Role: | [`widget`](https://www.w3.org/TR/wai-aria-1.2/#widget) |
| Subclass Roles: | [`checkbox`](https://www.w3.org/TR/wai-aria-1.2/#checkbox) [`combobox`](https://www.w3.org/TR/wai-aria-1.2/#combobox) [`option`](https://www.w3.org/TR/wai-aria-1.2/#option) [`radio`](https://www.w3.org/TR/wai-aria-1.2/#radio) [`slider`](https://www.w3.org/TR/wai-aria-1.2/#slider) [`spinbutton`](https://www.w3.org/TR/wai-aria-1.2/#spinbutton) [`textbox`](https://www.w3.org/TR/wai-aria-1.2/#textbox) |
| Supported States and Properties: | [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |

#### `insertion` role

An insertion contains content that is marked as added or content that is being suggested for addition. See related [`deletion`](https://www.w3.org/TR/wai-aria-1.2/#deletion).

Insertions are typically used to either mark differences between two versions of content or to designate content suggested for addition in scenarios where multiple people are revising content.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.2/#section) |
| Related Concepts: | `<ins>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Prohibited States and Properties: | [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) |
| Name From: | prohibited |

#### `landmark` role

A perceivable [`section`](https://www.w3.org/TR/wai-aria-1.2/#section) containing content that is relevant to a specific, author-specified purpose and sufficiently important that users will likely want to be able to navigate to the section easily and to have it listed in a summary of the page. Such a page summary could be generated dynamically by a user agent or assistive technology.

Authors designate the purpose of the content by assigning a role that is a subclass of the landmark role and, when needed, by providing a brief, descriptive label.

Elements with a role that is a subclass of the landmark role are known as landmark regions or navigational landmark regions. [Assistive technologies](https://www.w3.org/TR/wai-aria-1.2/#dfn-assistive-technology) *SHOULD* enable users to quickly navigate to landmark regions. Mainstream [user agents](https://www.w3.org/TR/wai-aria-1.2/#dfn-user-agent) *MAY* enable users to quickly navigate to landmark regions.

Note

`landmark` is an abstract role used for the ontology. Authors should not use this role in content.

| Characteristic | Value |
| --- | --- |
| Is Abstract: | True |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.2/#section) |
| Subclass Roles: | [`banner`](https://www.w3.org/TR/wai-aria-1.2/#banner) [`complementary`](https://www.w3.org/TR/wai-aria-1.2/#complementary) [`contentinfo`](https://www.w3.org/TR/wai-aria-1.2/#contentinfo) [`form`](https://www.w3.org/TR/wai-aria-1.2/#form) [`main`](https://www.w3.org/TR/wai-aria-1.2/#main) [`navigation`](https://www.w3.org/TR/wai-aria-1.2/#navigation) [`region`](https://www.w3.org/TR/wai-aria-1.2/#region) [`search`](https://www.w3.org/TR/wai-aria-1.2/#search) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |
| Accessible Name Required: | False |

#### `link` role

An interactive reference to an internal or external resource that, when activated, causes the user agent to navigate to that resource. See related [`button`](https://www.w3.org/TR/wai-aria-1.2/#button).

If this is a native link in the host language (such as an HTML anchor with an `href` value), activating the link causes the [user agent](https://www.w3.org/TR/wai-aria-1.2/#dfn-user-agent) to navigate to that resource. If this is a simulated link, the web application author is responsible for managing navigation.

Note

If pressing the link triggers an action but does not change browser focus or page location, authors are advised to consider using the [`button`](https://www.w3.org/TR/wai-aria-1.2/#button) role instead of the `link` role.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`command`](https://www.w3.org/TR/wai-aria-1.2/#command) |
| Related Concepts: | `<a>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] `<link>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] |
| Supported States and Properties: | [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.2/#aria-expanded) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | contents author |
| Accessible Name Required: | True |

#### `list` role

A [`section`](https://www.w3.org/TR/wai-aria-1.2/#section) containing [`listitem`](https://www.w3.org/TR/wai-aria-1.2/#listitem) elements. See related [`listbox`](https://www.w3.org/TR/wai-aria-1.2/#listbox).

Lists contain children whose [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) is [`listitem`](https://www.w3.org/TR/wai-aria-1.2/#listitem).

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.2/#section) |
| Subclass Roles: | [`directory`](https://www.w3.org/TR/wai-aria-1.2/#directory) [`feed`](https://www.w3.org/TR/wai-aria-1.2/#feed) |
| Base Concept: | `<ol>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] `<ul>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] |
| Required Owned Elements: | [`listitem`](https://www.w3.org/TR/wai-aria-1.2/#listitem) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |

#### `listbox` role

A [widget](https://www.w3.org/TR/wai-aria-1.2/#dfn-widget) that allows the user to select one or more items from a list of choices. See related [`combobox`](https://www.w3.org/TR/wai-aria-1.2/#combobox) and [`list`](https://www.w3.org/TR/wai-aria-1.2/#list).

Items within the list are static and, unlike standard HTML `select` [elements](https://www.w3.org/TR/wai-aria-1.2/#dfn-element), may contain images. List boxes contain children whose [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) is [`option`](https://www.w3.org/TR/wai-aria-1.2/#option) or elements whose [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) is [`group`](https://www.w3.org/TR/wai-aria-1.2/#group) which in turn contains children whose [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) is [`option`](https://www.w3.org/TR/wai-aria-1.2/#option).

To be [keyboard accessible](https://www.w3.org/TR/wai-aria-1.2/#dfn-keyboard-accessible), authors *SHOULD* manage focus of [`option`](https://www.w3.org/TR/wai-aria-1.2/#option) descendants for all instances of this [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role), as described in [Managing Focus](https://www.w3.org/TR/wai-aria-1.2/#managingfocus).

Elements with the role `listbox` have an implicit [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.2/#aria-orientation) value of `vertical`.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`select`](https://www.w3.org/TR/wai-aria-1.2/#select) |
| Related Concepts: | [`list`](https://www.w3.org/TR/wai-aria-1.2/#list) `<select>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] |
| Required Owned Elements: | [`group`](https://www.w3.org/TR/wai-aria-1.2/#group) → [`option`](https://www.w3.org/TR/wai-aria-1.2/#option) [`option`](https://www.w3.org/TR/wai-aria-1.2/#option) |
| Supported States and Properties: | [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.2/#aria-expanded) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) [`aria-multiselectable`](https://www.w3.org/TR/wai-aria-1.2/#aria-multiselectable) [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.2/#aria-readonly) [`aria-required`](https://www.w3.org/TR/wai-aria-1.2/#aria-required) |
| Inherited States and Properties: | [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.2/#aria-orientation) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |
| Accessible Name Required: | True |
| Implicit Value for Role: | Default for [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.2/#aria-orientation) is `vertical`. |

#### `listitem` role

A single item in a list or directory.

Authors *MUST* ensure [elements](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) whose [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) is `listitem` are contained in, or [owned](https://www.w3.org/TR/wai-aria-1.2/#dfn-owned-element) by, an [element](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) whose [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) is [`list`](https://www.w3.org/TR/wai-aria-1.2/#list).

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.2/#section) |
| Subclass Roles: | [`treeitem`](https://www.w3.org/TR/wai-aria-1.2/#treeitem) |
| Base Concept: | `<li>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] |
| Required Context Role: | [`directory`](https://www.w3.org/TR/wai-aria-1.2/#directory) [`list`](https://www.w3.org/TR/wai-aria-1.2/#list) |
| Supported States and Properties: | [`aria-level`](https://www.w3.org/TR/wai-aria-1.2/#aria-level) [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.2/#aria-posinset) [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.2/#aria-setsize) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |

#### `log` role

A type of [live region](https://www.w3.org/TR/wai-aria-1.2/#dfn-live-region) where new information is added in meaningful order and old information may disappear. See related [`marquee`](https://www.w3.org/TR/wai-aria-1.2/#marquee).

Examples include chat logs, messaging history, game log, or an error log. In contrast to other live regions, in this [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) there is a [relationship](https://www.w3.org/TR/wai-aria-1.2/#dfn-relationship) between the arrival of new items in the log and the reading order. The log contains a meaningful sequence and new information is added only to the end of the log, not at arbitrary points.

Elements with the role `log` have an implicit [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) value of `polite`.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.2/#section) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |
| Implicit Value for Role: | Default for [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) is `polite`. |

#### `main` role

A [`landmark`](https://www.w3.org/TR/wai-aria-1.2/#landmark) containing the main content of a document.

This marks the content that is directly related to or expands upon the central topic of the document. The `main` [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) is a non-obtrusive alternative for "skip to main content" links, where the navigation option to go to the main content (or other [landmarks](https://www.w3.org/TR/wai-aria-1.2/#dfn-landmark)) is provided by the [user agent](https://www.w3.org/TR/wai-aria-1.2/#dfn-user-agent) through a dialog or by [assistive technologies](https://www.w3.org/TR/wai-aria-1.2/#dfn-assistive-technology).

User agents *SHOULD* treat elements with the role of `main` as navigational landmarks.

Within any [`document`](https://www.w3.org/TR/wai-aria-1.2/#document) or [`application`](https://www.w3.org/TR/wai-aria-1.2/#application), the author *SHOULD* mark no more than one [element](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) with the `main` role.

Note

Because `document` and `application` elements can be nested in the DOM, they may have multiple `main` elements as DOM descendants, assuming each of those is associated with different document nodes, either by a DOM nesting (e.g., [`document`](https://www.w3.org/TR/wai-aria-1.2/#document) within [`document`](https://www.w3.org/TR/wai-aria-1.2/#document)) or by use of the [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) attribute.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`landmark`](https://www.w3.org/TR/wai-aria-1.2/#landmark) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |

#### `marquee` role

A type of [live region](https://www.w3.org/TR/wai-aria-1.2/#dfn-live-region) where non-essential information changes frequently. See related [`log`](https://www.w3.org/TR/wai-aria-1.2/#log).

Common usages of `marquee` include stock tickers and ad banners. The primary difference between a `marquee` and a [`log`](https://www.w3.org/TR/wai-aria-1.2/#log) is that logs usually have a meaningful order or sequence of important content changes.

Elements with the role `marquee` have an implicit [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) value of `off`.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.2/#section) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |
| Accessible Name Required: | True |

#### `math` role

Content that represents a mathematical expression.

Content with the role `math` is intended to be marked up in an accessible format such as [MathML](https://www.w3.org/TR/MathML3/) [[MathML3](https://www.w3.org/TR/wai-aria-1.2/#bib-mathml3)], or with another type of textual representation such as TeX or LaTeX, which can be converted to an accessible format by native browser implementations or a polyfill library.

While it is not ideal to use an image of a mathematical expression, there exists a significant amount of legacy content where images are used to represent mathematical expressions. Authors *SHOULD* ensure that images of math are labeled by text that describes the mathematical expression as it might be spoken.

Note

Browsers that support native implementations of MathML are able to provide a more robust, accessible math experience than can be accomplished with plain text approximations of math. Some rendering engines have close integration with screen readers that allow spacial touch exploration of the formula and refreshable braille display output in the [Nemeth Braille](https://www.w3.org/TR/wai-aria-1.2/#dfn-nemeth-braille) format. This level of integration is not supported with images of mathematical formulas, even if the author provides a plain text approximation.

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
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.2/#section) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |
| Children Presentational: | False |

#### `meter` role

An [element](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) that represents a scalar measurement within a known range, or a fractional value. See related [`progressbar`](https://www.w3.org/TR/wai-aria-1.2/#progressbar).

Authors *MAY* set [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemin) and [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemax) to indicate the minimum and maximum values for the `meter`. Otherwise, their implicit values follow the same rules as `<input[type="range"]>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)]:

- If `aria-valuemin` is missing or not a [number](https://www.w3.org/TR/wai-aria-1.2/#valuetype_number), it defaults to 0 (zero).
- If `aria-valuemax` is missing or not a [number](https://www.w3.org/TR/wai-aria-1.2/#valuetype_number), it defaults to 100.

The value of [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuenow) *MUST NOT* fall below or exceed the computed values of `aria-valuemin` and `aria-valuemax`, respectively.

Authors *SHOULD NOT* use the `meter` role to indicate progress; the [`progressbar`](https://www.w3.org/TR/wai-aria-1.2/#progressbar) role exists to address that need.

Note

Presently, there are no WAI-ARIA properties corresponding to the `low`, `optimum`, and `high` attributes supported on the `<meter>` element in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)]. The addition of these properties will be considered for ARIA version 1.3.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`range`](https://www.w3.org/TR/wai-aria-1.2/#range) |
| Related Concepts: | `<meter>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] |
| Required States and Properties: | [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuenow) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemax) [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemin) [`aria-valuetext`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuetext) |
| Name From: | author |
| Accessible Name Required: | True |
| Children Presentational: | True |
| Implicit Value for Role: | Default for [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemin) is `0`. Default for [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemax) is `100`. |

#### `menu` role

A type of [widget](https://www.w3.org/TR/wai-aria-1.2/#dfn-widget) that offers a list of choices to the user.

A menu is often a list of common actions or functions that the user can invoke. The `menu` [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) is appropriate when a list of menu items is presented in a manner similar to a menu on a desktop application.

To be [keyboard accessible](https://www.w3.org/TR/wai-aria-1.2/#dfn-keyboard-accessible), authors *SHOULD* manage focus of descendants for all instances of this [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role), as described in [Managing Focus](https://www.w3.org/TR/wai-aria-1.2/#managingfocus).

Elements with the role `menu` have an implicit [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.2/#aria-orientation) value of `vertical`.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`select`](https://www.w3.org/TR/wai-aria-1.2/#select) |
| Subclass Roles: | [`menubar`](https://www.w3.org/TR/wai-aria-1.2/#menubar) |
| Related Concepts: | [`list`](https://www.w3.org/TR/wai-aria-1.2/#list) |
| Required Owned Elements: | [`group`](https://www.w3.org/TR/wai-aria-1.2/#group) → [`menuitem`](https://www.w3.org/TR/wai-aria-1.2/#menuitem) [`group`](https://www.w3.org/TR/wai-aria-1.2/#group) → [`menuitemradio`](https://www.w3.org/TR/wai-aria-1.2/#menuitemradio) [`group`](https://www.w3.org/TR/wai-aria-1.2/#group) → [`menuitemcheckbox`](https://www.w3.org/TR/wai-aria-1.2/#menuitemcheckbox) [`menuitem`](https://www.w3.org/TR/wai-aria-1.2/#menuitem) [`menuitemcheckbox`](https://www.w3.org/TR/wai-aria-1.2/#menuitemcheckbox) [`menuitemradio`](https://www.w3.org/TR/wai-aria-1.2/#menuitemradio) |
| Inherited States and Properties: | [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.2/#aria-orientation) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |
| Implicit Value for Role: | Default for [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.2/#aria-orientation) is `vertical`. |

#### `menubar` role

A presentation of [`menu`](https://www.w3.org/TR/wai-aria-1.2/#menu) that usually remains visible and is usually presented horizontally.

The `menubar` [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) is used to create a menu bar similar to those found in Windows, Mac, and Gnome desktop applications. A menu bar is used to create a consistent set of frequently used commands. Authors *SHOULD* ensure that `menubar` interaction is similar to the typical menu bar interaction in a desktop graphical user interface.

To be [keyboard accessible](https://www.w3.org/TR/wai-aria-1.2/#dfn-keyboard-accessible), authors *SHOULD* manage focus of descendants for all instances of this [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role), as described in [Managing Focus](https://www.w3.org/TR/wai-aria-1.2/#managingfocus).

Elements with the role `menubar` have an implicit [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.2/#aria-orientation) value of `horizontal`.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`menu`](https://www.w3.org/TR/wai-aria-1.2/#menu) |
| Related Concepts: | [`toolbar`](https://www.w3.org/TR/wai-aria-1.2/#toolbar) |
| Required Owned Elements: | [`group`](https://www.w3.org/TR/wai-aria-1.2/#group) → [`menuitem`](https://www.w3.org/TR/wai-aria-1.2/#menuitem) [`group`](https://www.w3.org/TR/wai-aria-1.2/#group) → [`menuitemradio`](https://www.w3.org/TR/wai-aria-1.2/#menuitemradio) [`group`](https://www.w3.org/TR/wai-aria-1.2/#group) → [`menuitemcheckbox`](https://www.w3.org/TR/wai-aria-1.2/#menuitemcheckbox) [`menuitem`](https://www.w3.org/TR/wai-aria-1.2/#menuitem) [`menuitemcheckbox`](https://www.w3.org/TR/wai-aria-1.2/#menuitemcheckbox) [`menuitemradio`](https://www.w3.org/TR/wai-aria-1.2/#menuitemradio) |
| Inherited States and Properties: | [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.2/#aria-orientation) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |
| Implicit Value for Role: | Default for [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.2/#aria-orientation) is `horizontal`. |

#### `menuitem` role

An option in a set of choices contained by a [`menu`](https://www.w3.org/TR/wai-aria-1.2/#menu) or [`menubar`](https://www.w3.org/TR/wai-aria-1.2/#menubar).

Authors *MAY* disable a menu item with the [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) attribute. If the menu item has its [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) attribute set to `true`, it indicates that the menu item may be used to launch a sub-level menu, and authors *SHOULD* display a new sub-level menu when the menu item is activated.

In order to identify that they are related [widgets](https://www.w3.org/TR/wai-aria-1.2/#dfn-widget), authors *MUST* ensure that menu items are [owned](https://www.w3.org/TR/wai-aria-1.2/#dfn-owned-element) by an element with role [`menu`](https://www.w3.org/TR/wai-aria-1.2/#menu) or [`menubar`](https://www.w3.org/TR/wai-aria-1.2/#menubar). Authors *MAY* separate menu items into sets by use of a [`separator`](https://www.w3.org/TR/wai-aria-1.2/#separator) or an element with an equivalent role from the native markup language.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`command`](https://www.w3.org/TR/wai-aria-1.2/#command) |
| Subclass Roles: | [`menuitemcheckbox`](https://www.w3.org/TR/wai-aria-1.2/#menuitemcheckbox) |
| Related Concepts: | [`listitem`](https://www.w3.org/TR/wai-aria-1.2/#listitem) [`option`](https://www.w3.org/TR/wai-aria-1.2/#option) |
| Required Context Role: | [`group`](https://www.w3.org/TR/wai-aria-1.2/#group) [`menu`](https://www.w3.org/TR/wai-aria-1.2/#menu) [`menubar`](https://www.w3.org/TR/wai-aria-1.2/#menubar) |
| Supported States and Properties: | [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.2/#aria-expanded) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.2/#aria-posinset) [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.2/#aria-setsize) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | contents author |
| Accessible Name Required: | True |

#### `menuitemcheckbox` role

A [`menuitem`](https://www.w3.org/TR/wai-aria-1.2/#menuitem) with a checkable state whose possible values are `true`, `false`, or `mixed`.

The [`aria-checked`](https://www.w3.org/TR/wai-aria-1.2/#aria-checked) [attribute](https://www.w3.org/TR/wai-aria-1.2/#dfn-attribute) of a `menuitemcheckbox` indicates whether the menu item is checked (`true`), unchecked (`false`), or represents a sub-level menu of other menu items that have a mixture of checked and unchecked values (`mixed`).

In order to identify that they are related [widgets](https://www.w3.org/TR/wai-aria-1.2/#dfn-widget), authors *MUST* ensure that menu item checkboxes are [owned](https://www.w3.org/TR/wai-aria-1.2/#dfn-owned-element) by an element with role [`menu`](https://www.w3.org/TR/wai-aria-1.2/#menu) or [`menubar`](https://www.w3.org/TR/wai-aria-1.2/#menubar). Authors *MAY* separate menu items into sets by use of a [`separator`](https://www.w3.org/TR/wai-aria-1.2/#separator) or an element with an equivalent role from the native markup language.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`menuitem`](https://www.w3.org/TR/wai-aria-1.2/#menuitem) |
| Subclass Roles: | [`menuitemradio`](https://www.w3.org/TR/wai-aria-1.2/#menuitemradio) |
| Related Concepts: | [`menuitem`](https://www.w3.org/TR/wai-aria-1.2/#menuitem) |
| Required Context Role: | [`group`](https://www.w3.org/TR/wai-aria-1.2/#group) [`menu`](https://www.w3.org/TR/wai-aria-1.2/#menu) [`menubar`](https://www.w3.org/TR/wai-aria-1.2/#menubar) |
| Required States and Properties: | [`aria-checked`](https://www.w3.org/TR/wai-aria-1.2/#aria-checked) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.2/#aria-expanded) (state) [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.2/#aria-posinset) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.2/#aria-setsize) |
| Name From: | contents author |
| Accessible Name Required: | True |
| Children Presentational: | True |

#### `menuitemradio` role

A checkable [`menuitem`](https://www.w3.org/TR/wai-aria-1.2/#menuitem) in a set of elements with the same role, only one of which can be checked at a time.

Authors *SHOULD* enforce that only one `menuitemradio` in a group can be checked at the same time. When one item in the group is checked, the previously checked item becomes unchecked (its [`aria-checked`](https://www.w3.org/TR/wai-aria-1.2/#aria-checked) [attribute](https://www.w3.org/TR/wai-aria-1.2/#dfn-attribute) becomes `false`).

In order to identify that they are related [widgets](https://www.w3.org/TR/wai-aria-1.2/#dfn-widget), authors *MUST* ensure that menu item radios are [owned](https://www.w3.org/TR/wai-aria-1.2/#dfn-owned-element) by an element with role [`menu`](https://www.w3.org/TR/wai-aria-1.2/#menu) or [`menubar`](https://www.w3.org/TR/wai-aria-1.2/#menubar), or by a role [`group`](https://www.w3.org/TR/wai-aria-1.2/#group) which itself is [owned](https://www.w3.org/TR/wai-aria-1.2/#dfn-owned-element) by an element with role [`menu`](https://www.w3.org/TR/wai-aria-1.2/#menu) or [`menubar`](https://www.w3.org/TR/wai-aria-1.2/#menubar).

If a [`menu`](https://www.w3.org/TR/wai-aria-1.2/#menu) or [`menubar`](https://www.w3.org/TR/wai-aria-1.2/#menubar) contains more than one group of `menuitemradio` elements, or if the menu contains one group and other, unrelated menu items, authors *SHOULD* contain each set of related `menuitemradio` elements in an element using the [`group`](https://www.w3.org/TR/wai-aria-1.2/#group) role. Authors *MAY* also delimit the group from other menu items with an element using the [`separator`](https://www.w3.org/TR/wai-aria-1.2/#separator) role, or an element with an equivalent role from the native markup language.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`menuitemcheckbox`](https://www.w3.org/TR/wai-aria-1.2/#menuitemcheckbox) |
| Related Concepts: | [`menuitem`](https://www.w3.org/TR/wai-aria-1.2/#menuitem) |
| Required Context Role: | [`group`](https://www.w3.org/TR/wai-aria-1.2/#group) [`menu`](https://www.w3.org/TR/wai-aria-1.2/#menu) [`menubar`](https://www.w3.org/TR/wai-aria-1.2/#menubar) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-checked`](https://www.w3.org/TR/wai-aria-1.2/#aria-checked) (state) **(required)** [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.2/#aria-expanded) (state) [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.2/#aria-posinset) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.2/#aria-setsize) |
| Name From: | contents author |
| Accessible Name Required: | True |
| Children Presentational: | True |

#### `navigation` role

A [`landmark`](https://www.w3.org/TR/wai-aria-1.2/#landmark) containing a collection of navigational [elements](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) (usually links) for navigating the document or related documents.

User agents *SHOULD* treat elements with the role of `navigation` as navigational [landmarks](https://www.w3.org/TR/wai-aria-1.2/#dfn-landmark).

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`landmark`](https://www.w3.org/TR/wai-aria-1.2/#landmark) |
| Related Concepts: | `<nav>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |

#### `none` role

An [element](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) whose implicit native role semantics will not be mapped to the [accessibility API](https://www.w3.org/TR/wai-aria-1.2/#dfn-accessibility-api). See synonym [`presentation`](https://www.w3.org/TR/wai-aria-1.2/#presentation).

Note

### Note regarding the ARIA 1.1 `none` role.

In ARIA 1.1, the working group introduced `none` as a synonym to the [`presentation`](https://www.w3.org/TR/wai-aria-1.2/#presentation) role, due to author confusion surrounding the intended meaning of the word "presentation" or "presentational." Many individuals erroneously consider `role="presentation"` to be synonymous with `aria-hidden="true"`, and we believe `role="none"` conveys the actual meaning more unambiguously.

#### `note` role

A section whose content is parenthetic or ancillary to the main content of the resource.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.2/#section) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |

#### `option` role

A selectable item in a [`listbox`](https://www.w3.org/TR/wai-aria-1.2/#listbox).

Authors *MUST* ensure [elements](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) with [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) `option` are contained in, or [owned](https://www.w3.org/TR/wai-aria-1.2/#dfn-owned-element) by, an element with the [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) [`listbox`](https://www.w3.org/TR/wai-aria-1.2/#listbox) or [`group`](https://www.w3.org/TR/wai-aria-1.2/#group) within a `listbox`. Options not associated with a [`listbox`](https://www.w3.org/TR/wai-aria-1.2/#listbox) might not be correctly mapped to an [accessibility API](https://www.w3.org/TR/wai-aria-1.2/#dfn-accessibility-api).

Elements with the role `option` have an implicit [`aria-selected`](https://www.w3.org/TR/wai-aria-1.2/#aria-selected) value of `false`.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`input`](https://www.w3.org/TR/wai-aria-1.2/#input) |
| Subclass Roles: | [`treeitem`](https://www.w3.org/TR/wai-aria-1.2/#treeitem) |
| Base Concept: | `<option>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] |
| Related Concepts: | [`listitem`](https://www.w3.org/TR/wai-aria-1.2/#listitem) |
| Required Context Role: | [`group`](https://www.w3.org/TR/wai-aria-1.2/#group) [`listbox`](https://www.w3.org/TR/wai-aria-1.2/#listbox) |
| Required States and Properties: | [`aria-selected`](https://www.w3.org/TR/wai-aria-1.2/#aria-selected) |
| Supported States and Properties: | [`aria-checked`](https://www.w3.org/TR/wai-aria-1.2/#aria-checked) [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.2/#aria-posinset) [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.2/#aria-setsize) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | contents author |
| Accessible Name Required: | True |
| Children Presentational: | True |
| Implicit Value for Role: | Default for [`aria-selected`](https://www.w3.org/TR/wai-aria-1.2/#aria-selected) is `false`. |

#### `paragraph` role

A paragraph of content.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.2/#section) |
| Related Concepts: | `<p>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Prohibited States and Properties: | [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) |
| Name From: | prohibited |

#### `presentation` role

An [element](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) whose implicit native role semantics will not be mapped to the [accessibility API](https://www.w3.org/TR/wai-aria-1.2/#dfn-accessibility-api). See synonym [`none`](https://www.w3.org/TR/wai-aria-1.2/#none).

Note

### Note regarding the ARIA 1.1 [`none`](https://www.w3.org/TR/wai-aria-1.2/#none) role.

In ARIA 1.1, the working group introduced [`none`](https://www.w3.org/TR/wai-aria-1.2/#none) as a synonym to the `presentation` role, due to author confusion surrounding the intended meaning of the word "presentation" or "presentational." Many individuals erroneously consider `role="presentation"` to be synonymous with `aria-hidden="true"`, and we believe `role="none"` conveys the actual meaning more unambiguously.

Until implementations include sufficient support for `role="none"`, web authors are advised to use the `presentation` role alone `role="presentation"` or redundantly as a fallback to the [`none`](https://www.w3.org/TR/wai-aria-1.2/#none) role `role="none presentation"`.

The intended use is when an element is used to change the look of the page but does not have all the functional, interactive, or structural relevance implied by the element type, or may be used to provide for an accessible fallback in older browsers that do not support WAI-ARIA.

Example use cases:

- An element whose content is completely presentational (like a spacer image, decorative graphic, or clearing element);
- An image that is in a container with the [`img`](https://www.w3.org/TR/wai-aria-1.2/#img) [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) and where the full text alternative is available and is marked up with [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) and (if needed) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby);
- An element used as an additional markup "hook" for CSS; or
- A layout table and/or any of its associated rows, cells, etc.

For any element with a role of presentation and which is not focusable, the user agent *MUST NOT* expose the implicit native semantics of the element (the role and its states and properties) to accessibility APIs. However, the user agent *MUST* expose content and descendant elements that do not have an explicit or inherited role of presentation. Thus, the `presentation` role causes a given element to be treated as having no role or to be removed from the accessibility tree, but does not cause the content contained within the element to be removed from the accessibility tree.

For example, according to an accessibility API, the following markup elements would appear to have identical role semantics (no role) and identical content.

```
<!-- 1. [role="presentation"] negates the implicit 'heading' role semantics but does not affect the contents. -->
<h1 role="presentation"> Sample Content </h1>

<!-- 2. There is no implicit role for span, so only the contents are exposed. -->
<span> Sample Content </span>

<!-- 3. Depending on styling and other factors, this role declaration is redundant in some implementations. -->
<span role="presentation"> Sample Content </span>

<!-- 4. In all cases, the element contents are exposed to accessibility APIs without any implied role semantics. -->
<!-- <> --> Sample Content <!-- </> -->
```

The `presentation` role is used on an element that has implicit native semantics, meaning that there is a default accessibility API role for the element. Some elements are only complete when additional descendant elements are provided. For example, in HTML, table elements (matching the [`table`](https://www.w3.org/TR/wai-aria-1.2/#table) role) require `tr` descendants (the [`row`](https://www.w3.org/TR/wai-aria-1.2/#row) [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role)), which in turn require `th` or `td` children (the [`cell`](https://www.w3.org/TR/wai-aria-1.2/#cell), [`columnheader`](https://www.w3.org/TR/wai-aria-1.2/#columnheader), [`rowheader`](https://www.w3.org/TR/wai-aria-1.2/#rowheader) roles). Similarly, lists require list item children. The descendant elements that complete the semantics of an element are described in WAI-ARIA as [required owned elements](https://www.w3.org/TR/wai-aria-1.2/#mustContain).

When an explicit or inherited role of `presentation` is applied to an element with the implicit semantic of a WAI-ARIA role that has [required owned elements](https://www.w3.org/TR/wai-aria-1.2/#mustContain), in addition to the element with the explicit role of `presentation`, the user agent *MUST* apply an inherited role of presentation to any owned elements that do not have an explicit role defined. Also, when an explicit or inherited role of presentation is applied to a host language element which has required children as defined by the host language specification, in addition to the element with the explicit role of presentation, the user agent *MUST* apply an inherited role of presentation to any required children that do not have an explicit role defined.

In HTML, the `<img>` [element](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) is treated as a single entity regardless of the type of image file. Consequently, using `role="presentation"` or `role="none"` on an HTML `img` is equivalent to using `aria-hidden="true"`. In order to make the image contents accessible, authors can embed the object using an `<object>` or `<iframe>` [element](https://www.w3.org/TR/wai-aria-1.2/#dfn-element), or use inline SVG code, and follow the accessibility guidelines for the image content.

For any element with an explicit or inherited role of presentation and which is not focusable, user agents *MUST* ignore role-specific WAI-ARIA states and properties for that element. For example, in HTML, a `ul` or `ol` element with a role of `presentation` will have the implicit native semantics of its `li` elements removed because the [`list`](https://www.w3.org/TR/wai-aria-1.2/#list) role to which the `ul` or `ol` corresponds has a [required owned element](https://www.w3.org/TR/wai-aria-1.2/#mustContain) of [`listitem`](https://www.w3.org/TR/wai-aria-1.2/#listitem). Likewise, the implicit native semantics of an HTML `table` element's `thead`/`tbody`/`tfoot`/`tr`/`th`/`td` descendants will also be removed, because the HTML specification indicates that these are required structural descendants of the `table` element.

Note

Only the implicit native semantics of elements that correspond to WAI-ARIA [required owned elements](https://www.w3.org/TR/wai-aria-1.2/#mustContain) are removed. All other content remains intact, including nested tables or lists, unless those elements also have an explicit role of `presentation` applied.

For example, according to an accessibility API, the following markup elements would appear to have identical role semantics (no roles) and identical content.

```
<!-- 1. [role="presentation"] negates the implicit 'list' and 'listitem' role semantics but does not affect the contents. -->
<ul role="presentation">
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

There are other WAI-ARIA roles with required children for which this situation is applicable (e.g., radiogroups and listboxes), but tables and lists are the most common real-world cases in which the presentation inheritance is likely to apply.

For any element with an explicit or inherited role of `presentation`, user agents *MUST* apply an inherited role of `presentation` to all host-language-specific labeling elements for the presentational element. For example, a `table` element with a role of `presentation` will have the implicit native semantics of its `caption` element removed, because the caption is merely a label for the presentational table.

Authors *SHOULD NOT* provide meaningful alternative text (for example, use `alt=""` in HTML) when the `presentation` role is applied to an image.

In the following code sample, the containing [`img`](https://www.w3.org/TR/wai-aria-1.2/#img) and is appropriately labeled by the caption paragraph. In this example the `img` element can be marked as presentation because the role and the text alternatives are provided by the containing element.

```
<div role="img" aria-labelledby="caption">
  <img src="example.png" role="presentation" alt="">
  <p id="caption">A visible text caption labeling the image.</p>
</div>
```

In the following code sample, because the anchor (HTML `a` element) is acting as the treeitem, the list item (HTML `li` element) is assigned an explicit WAI-ARIA role of presentation to override the user agent's implicit native semantics for list items.

```
<ul role="tree">
  <li role="presentation">
	<a role="treeitem" aria-expanded="true">An expanded tree node</a>
  </li>
  …
</ul>
```

#### Presentational Roles Conflict Resolution

There are a number of ways presentational role conflicts are resolved.

User agents *MUST NOT* expose [elements](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) having explicit or inherited presentational role in the accessibility tree, with these exceptions:

- If an element is focusable, or otherwise interactive, user agents *MUST* ignore the `presentation` role and expose the element with its implicit role, in order to ensure that the element is [operable](https://www.w3.org/TR/wai-aria-1.2/#dfn-operable).
- If a [required owned element](https://www.w3.org/TR/wai-aria-1.2/#mustContain) has an explicit non-presentational role, user agents *MUST* ignore an inherited presentational role and expose the element with its explicit role. If the action of exposing the explicit role causes the accessibility tree to be malformed, the expected results are undefined.
- If an element has global WAI-ARIA states or properties, user agents *MUST* ignore the `presentation` role and expose the element with its implicit role. However, if an element has only non-global, role-specific WAI-ARIA states or properties, the element *MUST NOT* be exposed unless the presentational role is inherited and an explicit non-presentational role is applied.

For example, [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) is a global attribute and would always be applied; [`aria-level`](https://www.w3.org/TR/wai-aria-1.2/#aria-level) is not a global attribute and would therefore only apply if the element was not in a presentational state.

```
<!-- 1. [role="presentation"] is ignored due to the global aria-describedby property. -->
<h1 role="presentation" aria-describedby="comment-1"> Sample Content </h1>
<!-- 2. [role="presentation"] negates both the implicit 'heading' and the non-global aria-level. -->
<h1 role="presentation" aria-level="2"> Sample Content </h1>
```

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`structure`](https://www.w3.org/TR/wai-aria-1.2/#structure) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Prohibited States and Properties: | [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) |
| Name From: | prohibited |

#### `progressbar` role

An [element](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) that displays the progress status for tasks that take a long time.

A progressbar indicates that the user's request has been received and the application is making progress toward completing the requested action.

Authors *MAY* set [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemin) and [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemax) to indicate the minimum and maximum progress indicator values. Otherwise, their implicit values follow the same rules as `<input[type="range"]>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)]:

- If `aria-valuemin` is missing or not a [number](https://www.w3.org/TR/wai-aria-1.2/#valuetype_number), it defaults to 0 (zero).
- If `aria-valuemax` is missing or not a [number](https://www.w3.org/TR/wai-aria-1.2/#valuetype_number), it defaults to 100.

The author *SHOULD* supply a value for [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuenow) unless the value is indeterminate, in which case the author *SHOULD* omit the [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuenow) attribute. Authors *SHOULD* update this value when the visual progress indicator is updated. If the `progressbar` is describing the loading progress of a particular region of a page, the author *SHOULD* use [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) to point to the status, and set the [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) attribute to `true` on the region until it is finished loading. It is not possible for the user to alter the value of a `progressbar` because it is always read-only.

Note

Assistive technologies generally will render the value of [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuenow) as a percent of a range between the value of [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemin) and [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemax), unless [`aria-valuetext`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuetext) is specified.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`range`](https://www.w3.org/TR/wai-aria-1.2/#range) [`widget`](https://www.w3.org/TR/wai-aria-1.2/#widget) |
| Related Concepts: | [`status`](https://www.w3.org/TR/wai-aria-1.2/#status) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemax) [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemin) [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuenow) [`aria-valuetext`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuetext) |
| Name From: | author |
| Accessible Name Required: | True |
| Children Presentational: | True |
| Implicit Value for Role: | Default for [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemin) is `0`. Default for [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemax) is `100`. |

#### `radio` role

A checkable input in a group of elements with the same role, only one of which can be checked at a time.

Authors *SHOULD* ensure that [elements](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) with role `radio` are explicitly grouped in order to indicate which ones affect the same value. This is achieved by enclosing the radio elements in an element with role [`radiogroup`](https://www.w3.org/TR/wai-aria-1.2/#radiogroup). If it is not possible to make the radio buttons DOM children of the [`radiogroup`](https://www.w3.org/TR/wai-aria-1.2/#radiogroup), authors *SHOULD* use the [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [attribute](https://www.w3.org/TR/wai-aria-1.2/#dfn-attribute) on the [`radiogroup`](https://www.w3.org/TR/wai-aria-1.2/#radiogroup) element to indicate the [relationship](https://www.w3.org/TR/wai-aria-1.2/#dfn-relationship) to its children.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`input`](https://www.w3.org/TR/wai-aria-1.2/#input) |
| Related Concepts: | `<input[type="radio"]>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] |
| Required States and Properties: | [`aria-checked`](https://www.w3.org/TR/wai-aria-1.2/#aria-checked) |
| Supported States and Properties: | [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.2/#aria-posinset) [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.2/#aria-setsize) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | contents author |
| Accessible Name Required: | True |
| Children Presentational: | True |

#### `radiogroup` role

A group of [`radio`](https://www.w3.org/TR/wai-aria-1.2/#radio) buttons.

A `radiogroup` is a type of [`select`](https://www.w3.org/TR/wai-aria-1.2/#select) list that can only have a single entry checked at any one time. Authors *SHOULD* enforce that only one radio button in a group can be checked at the same time. When one item in the group is checked, the previously checked item becomes unchecked (its [`aria-checked`](https://www.w3.org/TR/wai-aria-1.2/#aria-checked) [attribute](https://www.w3.org/TR/wai-aria-1.2/#dfn-attribute) becomes `false`).

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`select`](https://www.w3.org/TR/wai-aria-1.2/#select) |
| Related Concepts: | [`list`](https://www.w3.org/TR/wai-aria-1.2/#list) |
| Required Owned Elements: | [`radio`](https://www.w3.org/TR/wai-aria-1.2/#radio) |
| Supported States and Properties: | [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.2/#aria-readonly) [`aria-required`](https://www.w3.org/TR/wai-aria-1.2/#aria-required) |
| Inherited States and Properties: | [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.2/#aria-orientation) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |
| Accessible Name Required: | True |

#### `range` role

An element representing a range of values.

Note

`range` is an abstract role used for the ontology. Authors should not use this role in content.

| Characteristic | Value |
| --- | --- |
| Is Abstract: | True |
| Superclass Role: | [`structure`](https://www.w3.org/TR/wai-aria-1.2/#structure) |
| Subclass Roles: | [`meter`](https://www.w3.org/TR/wai-aria-1.2/#meter) [`progressbar`](https://www.w3.org/TR/wai-aria-1.2/#progressbar) [`scrollbar`](https://www.w3.org/TR/wai-aria-1.2/#scrollbar) [`slider`](https://www.w3.org/TR/wai-aria-1.2/#slider) [`spinbutton`](https://www.w3.org/TR/wai-aria-1.2/#spinbutton) |
| Supported States and Properties: | [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemax) [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemin) [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuenow) [`aria-valuetext`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuetext) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |

#### `region` role

A [`landmark`](https://www.w3.org/TR/wai-aria-1.2/#landmark) containing content that is relevant to a specific, author-specified purpose and sufficiently important that users will likely want to be able to navigate to the section easily and to have it listed in a summary of the page. Such a page summary could be generated dynamically by a user agent or assistive technology.

Authors *SHOULD* limit use of the region role to sections containing content with a purpose that is not accurately described by one of the other [`landmark`](https://www.w3.org/TR/wai-aria-1.2/#landmark) roles, such as [`main`](https://www.w3.org/TR/wai-aria-1.2/#main), [`complementary`](https://www.w3.org/TR/wai-aria-1.2/#complementary), or [`navigation`](https://www.w3.org/TR/wai-aria-1.2/#navigation).

Authors *MUST* give each element with role region a brief label that describes the purpose of the content in the region. Authors *SHOULD* reference a visible label with [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) if a visible label is present. Authors *SHOULD* include the label inside of a heading whenever possible. The heading *MAY* be an instance of the standard host language heading element or an instance of an element with role [`heading`](https://www.w3.org/TR/wai-aria-1.2/#heading).

[Assistive technologies](https://www.w3.org/TR/wai-aria-1.2/#dfn-assistive-technology) *SHOULD* enable users to quickly navigate to elements with role region. Mainstream [user agents](https://www.w3.org/TR/wai-aria-1.2/#dfn-user-agent) *MAY* enable users to quickly navigate to elements with role region.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`landmark`](https://www.w3.org/TR/wai-aria-1.2/#landmark) |
| Related Concepts: | `<section>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |
| Accessible Name Required: | True |

#### `roletype` role

The base [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) from which all other roles inherit.

Properties of this role describe the structural and functional purpose of [objects](https://www.w3.org/TR/wai-aria-1.2/#dfn-object) that are assigned this role. A role is a concept that can be used to understand and operate instances.

Note

`roletype` is an abstract role used for the ontology. Authors should not use this role in content.

| Characteristic | Value |
| --- | --- |
| Is Abstract: | True |
| Subclass Roles: | [`structure`](https://www.w3.org/TR/wai-aria-1.2/#structure) [`widget`](https://www.w3.org/TR/wai-aria-1.2/#widget) [`window`](https://www.w3.org/TR/wai-aria-1.2/#window) |
| Supported States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy (state)`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current (state)`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled (state)`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (Global use deprecated in ARIA 1.2) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) (Global use deprecated in ARIA 1.2) [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed (state)`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) (Global use deprecated in ARIA 1.2) [`aria-hidden (state)`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) [`aria-invalid (state)`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (Global use deprecated in ARIA 1.2) [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) (Except where prohibited) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) (Except where prohibited) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | n/a |

#### `row` role

A row of cells in a tabular container.

Rows contain [`cell`](https://www.w3.org/TR/wai-aria-1.2/#cell) or [`gridcell`](https://www.w3.org/TR/wai-aria-1.2/#gridcell) [elements](https://www.w3.org/TR/wai-aria-1.2/#dfn-element), and thus serve to organize a [`table`](https://www.w3.org/TR/wai-aria-1.2/#table), [`grid`](https://www.w3.org/TR/wai-aria-1.2/#grid), or [`treegrid`](https://www.w3.org/TR/wai-aria-1.2/#treegrid).

While the row role can be used in a [`table`](https://www.w3.org/TR/wai-aria-1.2/#table), [`grid`](https://www.w3.org/TR/wai-aria-1.2/#grid), or [`treegrid`](https://www.w3.org/TR/wai-aria-1.2/#treegrid), the semantics of [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.2/#aria-expanded), [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.2/#aria-posinset), [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.2/#aria-setsize), and [`aria-level`](https://www.w3.org/TR/wai-aria-1.2/#aria-level) are only applicable to the hierarchical structure of an interactive tree grid. Therefore, authors *MUST NOT* apply [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.2/#aria-expanded), [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.2/#aria-posinset), [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.2/#aria-setsize), and [`aria-level`](https://www.w3.org/TR/wai-aria-1.2/#aria-level) to a [`row`](https://www.w3.org/TR/wai-aria-1.2/#row) that descends from a [`table`](https://www.w3.org/TR/wai-aria-1.2/#table) or [`grid`](https://www.w3.org/TR/wai-aria-1.2/#grid), and user agents *SHOULD NOT* expose any of these four properties to assistive technologies unless the [`row`](https://www.w3.org/TR/wai-aria-1.2/#row) descends from a [`treegrid`](https://www.w3.org/TR/wai-aria-1.2/#treegrid).

Authors *MUST* ensure [elements](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) with [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) `row` are contained in, or [owned](https://www.w3.org/TR/wai-aria-1.2/#dfn-owned-element) by, an element with the role [`table`](https://www.w3.org/TR/wai-aria-1.2/#table), [`grid`](https://www.w3.org/TR/wai-aria-1.2/#grid), [`rowgroup`](https://www.w3.org/TR/wai-aria-1.2/#rowgroup), or [`treegrid`](https://www.w3.org/TR/wai-aria-1.2/#treegrid).

Note: Usage of aria-disabled

While [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) is currently supported on [`row`](https://www.w3.org/TR/wai-aria-1.2/#row), in a future version the working group plans to prohibit its on elements with role [`row`](https://www.w3.org/TR/wai-aria-1.2/#row) except when the element is in the context of a [`grid`](https://www.w3.org/TR/wai-aria-1.2/#grid) or [`treegrid`](https://www.w3.org/TR/wai-aria-1.2/#treegrid).

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`group`](https://www.w3.org/TR/wai-aria-1.2/#group) [`widget`](https://www.w3.org/TR/wai-aria-1.2/#widget) |
| Base Concept: | `<tr>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] |
| Required Context Role: | [`grid`](https://www.w3.org/TR/wai-aria-1.2/#grid) [`rowgroup`](https://www.w3.org/TR/wai-aria-1.2/#rowgroup) [`table`](https://www.w3.org/TR/wai-aria-1.2/#table) [`treegrid`](https://www.w3.org/TR/wai-aria-1.2/#treegrid) |
| Required Owned Elements: | [`cell`](https://www.w3.org/TR/wai-aria-1.2/#cell) [`columnheader`](https://www.w3.org/TR/wai-aria-1.2/#columnheader) [`gridcell`](https://www.w3.org/TR/wai-aria-1.2/#gridcell) [`rowheader`](https://www.w3.org/TR/wai-aria-1.2/#rowheader) |
| Supported States and Properties: | [`aria-colindex`](https://www.w3.org/TR/wai-aria-1.2/#aria-colindex) [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.2/#aria-expanded) [`aria-level`](https://www.w3.org/TR/wai-aria-1.2/#aria-level) [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.2/#aria-posinset) [`aria-rowindex`](https://www.w3.org/TR/wai-aria-1.2/#aria-rowindex) [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.2/#aria-setsize) [`aria-selected`](https://www.w3.org/TR/wai-aria-1.2/#aria-selected) |
| Inherited States and Properties: | [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | contents author |

#### `rowgroup` role

A structure containing one or more row elements in a tabular container.

The `rowgroup` role establishes a [relationship](https://www.w3.org/TR/wai-aria-1.2/#dfn-relationship) between [owned](https://www.w3.org/TR/wai-aria-1.2/#dfn-owned-element) [`row`](https://www.w3.org/TR/wai-aria-1.2/#row) elements. It is a structural equivalent to the `thead`, `tfoot`, and `tbody` elements in an HTML `table` [element](https://www.w3.org/TR/wai-aria-1.2/#dfn-element).

Authors *MUST* ensure [elements](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) with [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) `rowgroup` are contained in, or [owned](https://www.w3.org/TR/wai-aria-1.2/#dfn-owned-element) by, an element with the role [`grid`](https://www.w3.org/TR/wai-aria-1.2/#grid), [`table`](https://www.w3.org/TR/wai-aria-1.2/#table), or [`treegrid`](https://www.w3.org/TR/wai-aria-1.2/#treegrid).

Note

The `rowgroup` role exists, in part, to support role symmetry in HTML, and allows for the propagation of presentation inheritance on HTML `table` elements with an explicit `presentation` role applied.

Note

This role does not differentiate between types of row groups (e.g., `thead` vs. `tbody`), but an issue has been raised for WAI-ARIA 2.0.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`structure`](https://www.w3.org/TR/wai-aria-1.2/#structure) |
| Base Concept: | `<tbody>`, `<tfoot>` and `<thead>`in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] |
| Required Context Role: | [`grid`](https://www.w3.org/TR/wai-aria-1.2/#grid) [`table`](https://www.w3.org/TR/wai-aria-1.2/#table) [`treegrid`](https://www.w3.org/TR/wai-aria-1.2/#treegrid) |
| Required Owned Elements: | [`row`](https://www.w3.org/TR/wai-aria-1.2/#row) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |

#### `rowheader` role

A cell containing header information for a row.

The [`rowheader`](https://www.w3.org/TR/wai-aria-1.2/#rowheader) role can be used to identify a cell as a header for a row in a [`table`](https://www.w3.org/TR/wai-aria-1.2/#table), [`grid`](https://www.w3.org/TR/wai-aria-1.2/#grid), or [`treegrid`](https://www.w3.org/TR/wai-aria-1.2/#treegrid). The rowheader establishes a [relationship](https://www.w3.org/TR/wai-aria-1.2/#dfn-relationship) between it and all cells in the corresponding row. It is a structural equivalent to setting `scope="row"` on an HTML `th` [element](https://www.w3.org/TR/wai-aria-1.2/#dfn-element).

Authors *MUST* ensure [elements](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) with [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) `rowheader` are contained in, or [owned](https://www.w3.org/TR/wai-aria-1.2/#dfn-owned-element) by, an element with the role [`row`](https://www.w3.org/TR/wai-aria-1.2/#row).

Applying the [`aria-selected`](https://www.w3.org/TR/wai-aria-1.2/#aria-selected) state on a rowheader *MUST NOT* cause the user agent to automatically propagate the [`aria-selected`](https://www.w3.org/TR/wai-aria-1.2/#aria-selected) state to all the cells in the corresponding row. An author *MAY* choose to propagate selection in this manner depending on the specific application.

While the `rowheader` role can be used in both interactive grids and non-interactive tables, the use of [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.2/#aria-expanded), [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.2/#aria-readonly), and [`aria-required`](https://www.w3.org/TR/wai-aria-1.2/#aria-required) is only applicable to interactive elements. Therefore, authors *SHOULD NOT* use [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.2/#aria-expanded), [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.2/#aria-readonly), or [`aria-required`](https://www.w3.org/TR/wai-aria-1.2/#aria-required) in a `rowheader` that descends from a [`table`](https://www.w3.org/TR/wai-aria-1.2/#table), and user agents *SHOULD NOT* expose these properties to [assistive technologies](https://www.w3.org/TR/wai-aria-1.2/#dfn-assistive-technology) unless the `rowheader` descends from a [`grid`](https://www.w3.org/TR/wai-aria-1.2/#grid) or [`treegrid`](https://www.w3.org/TR/wai-aria-1.2/#treegrid).

Note: Usage of aria-disabled

While [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) is currently supported on [`rowheader`](https://www.w3.org/TR/wai-aria-1.2/#rowheader), in a future version the working group plans to prohibit its use on elements with role [`rowheader`](https://www.w3.org/TR/wai-aria-1.2/#rowheader) except when the element is in the context of a [`grid`](https://www.w3.org/TR/wai-aria-1.2/#grid) or [`treegrid`](https://www.w3.org/TR/wai-aria-1.2/#treegrid).

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`cell`](https://www.w3.org/TR/wai-aria-1.2/#cell) [`gridcell`](https://www.w3.org/TR/wai-aria-1.2/#gridcell) [`sectionhead`](https://www.w3.org/TR/wai-aria-1.2/#sectionhead) |
| Base Concept: | `<th[scope="row"]>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] |
| Required Context Role: | [`row`](https://www.w3.org/TR/wai-aria-1.2/#row) |
| Supported States and Properties: | [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.2/#aria-expanded) [`aria-sort`](https://www.w3.org/TR/wai-aria-1.2/#aria-sort) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-colindex`](https://www.w3.org/TR/wai-aria-1.2/#aria-colindex) [`aria-colspan`](https://www.w3.org/TR/wai-aria-1.2/#aria-colspan) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.2/#aria-readonly) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-required`](https://www.w3.org/TR/wai-aria-1.2/#aria-required) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) [`aria-rowindex`](https://www.w3.org/TR/wai-aria-1.2/#aria-rowindex) [`aria-rowspan`](https://www.w3.org/TR/wai-aria-1.2/#aria-rowspan) [`aria-selected`](https://www.w3.org/TR/wai-aria-1.2/#aria-selected) (state) |
| Name From: | contents author |
| Accessible Name Required: | True |

#### `scrollbar` role

A graphical object that controls the scrolling of content within a viewing area, regardless of whether the content is fully displayed within the viewing area.

A scrollbar represents the current value and range of possible values via the size of the scrollbar and position of the thumb with respect to the visible range of the orientation (horizontal or vertical) it controls. Its orientation represents the orientation of the scrollbar and the scrolling effect on the viewing area controlled by the scrollbar. It is typically possible to add or subtract to the current value by using directional keys such as arrow keys.

Authors *MUST* set the [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) attribute on the scrollbar element to reference the scrollable area it controls.

Authors *MAY* set [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemin) and [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemax) to indicate the minimum and maximum thumb position. Otherwise, their implicit values follow the same rules as `<input[type="range"]>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)]:

- If `aria-valuemin` is missing or not a [number](https://www.w3.org/TR/wai-aria-1.2/#valuetype_number), it defaults to 0 (zero).
- If `aria-valuemax` is missing or not a [number](https://www.w3.org/TR/wai-aria-1.2/#valuetype_number), it defaults to 100.

Authors *MUST* set the [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuenow) attribute to indicate the current thumb position. If aria-valuenow is missing or has an unexpected value, browsers *MAY* implement the repair techniques specified in the [section describing handling author errors in states and properties](https://www.w3.org/TR/wai-aria-1.2/#authorErrorDefaultValuesTable), which are equivalent to the repair techniques for `<input[type="range"]>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)].

Elements with the role `scrollbar` have an implicit [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.2/#aria-orientation) value of `vertical`.

Note

Assistive technologies generally will render the value of [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuenow) as a percent of a range between the value of [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemin) and [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemax), unless [`aria-valuetext`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuetext) is specified. It is best to set the values for [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemin), [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemax), and [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuenow) in a manner that is appropriate for this calculation.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`range`](https://www.w3.org/TR/wai-aria-1.2/#range) [`widget`](https://www.w3.org/TR/wai-aria-1.2/#widget) |
| Required States and Properties: | [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuenow) |
| Supported States and Properties: | [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.2/#aria-orientation) [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemax) [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemin) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) [`aria-valuetext`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuetext) |
| Name From: | author |
| Accessible Name Required: | False |
| Children Presentational: | True |
| Implicit Value for Role: | Default for [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.2/#aria-orientation) is `vertical`. Default for [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemin) is `0`. Default for [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemax) is `100`. |

#### `search` role

A [`landmark`](https://www.w3.org/TR/wai-aria-1.2/#landmark) region that contains a collection of items and objects that, as a whole, combine to create a search facility. See related [`form`](https://www.w3.org/TR/wai-aria-1.2/#form) and [`searchbox`](https://www.w3.org/TR/wai-aria-1.2/#searchbox).

A search region may be a mix of host language form controls, scripted controls, and hyperlinks.

User agents *SHOULD* treat elements with the role of `search` as navigational [landmarks](https://www.w3.org/TR/wai-aria-1.2/#dfn-landmark).

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`landmark`](https://www.w3.org/TR/wai-aria-1.2/#landmark) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |

#### `searchbox` role

A type of textbox intended for specifying search criteria. See related [`textbox`](https://www.w3.org/TR/wai-aria-1.2/#textbox) and [`search`](https://www.w3.org/TR/wai-aria-1.2/#search).

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`textbox`](https://www.w3.org/TR/wai-aria-1.2/#textbox) |
| Base Concept: | `<input[type="search"]>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] |
| Inherited States and Properties: | [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-autocomplete`](https://www.w3.org/TR/wai-aria-1.2/#aria-autocomplete) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-multiline`](https://www.w3.org/TR/wai-aria-1.2/#aria-multiline) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-placeholder`](https://www.w3.org/TR/wai-aria-1.2/#aria-placeholder) [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.2/#aria-readonly) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-required`](https://www.w3.org/TR/wai-aria-1.2/#aria-required) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |
| Accessible Name Required: | True |

#### `section` role

A renderable structural containment unit in a document or application.

Note

`section` is an abstract role used for the ontology. Authors should not use this role in content.

| Characteristic | Value |
| --- | --- |
| Is Abstract: | True |
| Superclass Role: | [`structure`](https://www.w3.org/TR/wai-aria-1.2/#structure) |
| Subclass Roles: | [`alert`](https://www.w3.org/TR/wai-aria-1.2/#alert) [`blockquote`](https://www.w3.org/TR/wai-aria-1.2/#blockquote) [`caption`](https://www.w3.org/TR/wai-aria-1.2/#caption) [`cell`](https://www.w3.org/TR/wai-aria-1.2/#cell) [`code`](https://www.w3.org/TR/wai-aria-1.2/#code) [`definition`](https://www.w3.org/TR/wai-aria-1.2/#definition) [`deletion`](https://www.w3.org/TR/wai-aria-1.2/#deletion) [`emphasis`](https://www.w3.org/TR/wai-aria-1.2/#emphasis) [`figure`](https://www.w3.org/TR/wai-aria-1.2/#figure) [`group`](https://www.w3.org/TR/wai-aria-1.2/#group) [`img`](https://www.w3.org/TR/wai-aria-1.2/#img) [`insertion`](https://www.w3.org/TR/wai-aria-1.2/#insertion) [`landmark`](https://www.w3.org/TR/wai-aria-1.2/#landmark) [`list`](https://www.w3.org/TR/wai-aria-1.2/#list) [`listitem`](https://www.w3.org/TR/wai-aria-1.2/#listitem) [`log`](https://www.w3.org/TR/wai-aria-1.2/#log) [`marquee`](https://www.w3.org/TR/wai-aria-1.2/#marquee) [`math`](https://www.w3.org/TR/wai-aria-1.2/#math) [`note`](https://www.w3.org/TR/wai-aria-1.2/#note) [`paragraph`](https://www.w3.org/TR/wai-aria-1.2/#paragraph) [`status`](https://www.w3.org/TR/wai-aria-1.2/#status) [`strong`](https://www.w3.org/TR/wai-aria-1.2/#strong) [`subscript`](https://www.w3.org/TR/wai-aria-1.2/#subscript) [`superscript`](https://www.w3.org/TR/wai-aria-1.2/#superscript) [`table`](https://www.w3.org/TR/wai-aria-1.2/#table) [`tabpanel`](https://www.w3.org/TR/wai-aria-1.2/#tabpanel) [`term`](https://www.w3.org/TR/wai-aria-1.2/#term) [`time`](https://www.w3.org/TR/wai-aria-1.2/#time) [`tooltip`](https://www.w3.org/TR/wai-aria-1.2/#tooltip) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | n/a |

#### `sectionhead` role

A structure that labels or summarizes the topic of its related section.

Note

`sectionhead` is an abstract role used for the ontology. Authors should not use this role in content.

| Characteristic | Value |
| --- | --- |
| Is Abstract: | True |
| Superclass Role: | [`structure`](https://www.w3.org/TR/wai-aria-1.2/#structure) |
| Subclass Roles: | [`columnheader`](https://www.w3.org/TR/wai-aria-1.2/#columnheader) [`heading`](https://www.w3.org/TR/wai-aria-1.2/#heading) [`rowheader`](https://www.w3.org/TR/wai-aria-1.2/#rowheader) [`tab`](https://www.w3.org/TR/wai-aria-1.2/#tab) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | contents author |

#### `select` role

A form widget that allows the user to make selections from a set of choices.

Note

`select` is an abstract role used for the ontology. Authors should not use this role in content.

| Characteristic | Value |
| --- | --- |
| Is Abstract: | True |
| Superclass Role: | [`composite`](https://www.w3.org/TR/wai-aria-1.2/#composite) [`group`](https://www.w3.org/TR/wai-aria-1.2/#group) |
| Subclass Roles: | [`listbox`](https://www.w3.org/TR/wai-aria-1.2/#listbox) [`menu`](https://www.w3.org/TR/wai-aria-1.2/#menu) [`radiogroup`](https://www.w3.org/TR/wai-aria-1.2/#radiogroup) [`tree`](https://www.w3.org/TR/wai-aria-1.2/#tree) |
| Supported States and Properties: | [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.2/#aria-orientation) |
| Inherited States and Properties: | [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |

#### `separator` role

A divider that separates and distinguishes sections of content or groups of menuitems.

There are two types of separators: a static [`structure`](https://www.w3.org/TR/wai-aria-1.2/#structure) that provides only a visible boundary and a focusable, interactive [`widget`](https://www.w3.org/TR/wai-aria-1.2/#widget) that is also moveable. If a `separator` is not focusable, it is revealed to [assistive technologies](https://www.w3.org/TR/wai-aria-1.2/#dfn-assistive-technology) as a static structural element. For example, a static `separator` can be used to help visually divide two groups of menu items in a menu or to provide a horizontal rule between two sections of a page.

Authors *MAY* make a `separator` focusable to create a [`widget`](https://www.w3.org/TR/wai-aria-1.2/#widget) that both provides a visible boundary between two sections of content and enables the user to change the relative size of the sections by changing the position of the `separator`. A variable `separator` widget can be moved continuously within a range, whereas a fixed `separator` widget supports only two discrete positions. Typically, a fixed `separator` widget is used to toggle one of the sections between expanded and collapsed states.

If the `separator` is focusable, authors *MUST* set the value of [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuenow) to a [number](https://www.w3.org/TR/wai-aria-1.2/#valuetype_number) reflecting the current position of the `separator` and update that value when it changes. Authors *SHOULD* also provide the value of [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemin) if it is not `0` and the value of [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemax) if it is not `100`. If missing or not a number, the implicit values of these attributes are as follows:

- The implicit value of `aria-valuemin` is `0`.
- The implicit value of `aria-valuemax` is `100`.

In applications where there is more than one focusable `separator`, authors *SHOULD* provide an accessible name for each one.

Elements with the role `separator` have an implicit [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.2/#aria-orientation) value of `horizontal`.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`structure`](https://www.w3.org/TR/wai-aria-1.2/#structure) (if not focusable) [`widget`](https://www.w3.org/TR/wai-aria-1.2/#widget) (if focusable) |
| Related Concepts: | `<hr>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] |
| Required States and Properties: | [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuenow) (if focusable) |
| Supported States and Properties: | [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (if focusable) [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.2/#aria-orientation) [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemax) (if focusable) [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemin) (if focusable) [`aria-valuetext`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuetext) (if focusable) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |
| Children Presentational: | True |
| Implicit Value for Role: | Default for [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.2/#aria-orientation) is `horizontal`. Default for [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemin) is `0`. Default for [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemax) is `100`. |

#### `slider` role

An input where the user selects a value from within a given range.

A slider represents the current value and range of possible values via the size of the slider and position of the thumb. It is typically possible to add or subtract to the value by using directional keys such as arrow keys.

Authors *MAY* set the [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemin) and [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemax) attributes. Otherwise, their implicit values follow the same rules as `<input[type="range"]>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)]:

- If `aria-valuemin` is missing or not a [number](https://www.w3.org/TR/wai-aria-1.2/#valuetype_number), it defaults to 0 (zero).
- If `aria-valuemax` is missing or not a [number](https://www.w3.org/TR/wai-aria-1.2/#valuetype_number), it defaults to 100.

Authors *MUST* set the [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuenow) attribute. If aria-valuenow is missing or has an unexpected value, browsers *MAY* implement the repair techniques specified in the [section describing handling author errors in states and properties](https://www.w3.org/TR/wai-aria-1.2/#authorErrorDefaultValuesTable), which are equivalent to the repair techniques for `<input[type="range"]>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)].

Elements with the role `slider` have an implicit [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.2/#aria-orientation) value of `horizontal`.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`input`](https://www.w3.org/TR/wai-aria-1.2/#input) [`range`](https://www.w3.org/TR/wai-aria-1.2/#range) |
| Required States and Properties: | [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuenow) |
| Supported States and Properties: | [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.2/#aria-orientation) [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.2/#aria-readonly) [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemax) [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemin) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) [`aria-valuetext`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuetext) |
| Name From: | author |
| Accessible Name Required: | True |
| Children Presentational: | True |
| Implicit Value for Role: | Default for [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.2/#aria-orientation) is `horizontal`. Default for [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemin) is `0`. Default for [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemax) is `100`. |

#### `spinbutton` role

A form of [`range`](https://www.w3.org/TR/wai-aria-1.2/#range) that expects the user to select from among discrete choices.

A `spinbutton` typically allows users to change its displayed value by activating increment and decrement buttons that step through a set of allowed values. Some implementations display the value in an text field that allows editing and typing but typically limits input in ways that help prevent invalid values.

Although a `spinbutton` is similar in appearance to many presentations of `select`, it is advisable to use `spinbutton` when working with known ranges (especially in the case of large ranges) as opposed to distinct options. For example, a `spinbutton` representing a range from 1 to 1,000,000 would provide much better performance than a `select` [widget](https://www.w3.org/TR/wai-aria-1.2/#dfn-widget) representing the same values.

Authors *MAY* create a `spinbutton` with children or owned elements, but *MUST* limit those elements to a [`textbox`](https://www.w3.org/TR/wai-aria-1.2/#textbox) and/or two [`buttons`](https://www.w3.org/TR/wai-aria-1.2/#button). Alternatively, authors *MAY* apply the [`spinbutton`](https://www.w3.org/TR/wai-aria-1.2/#spinbutton) role to a text input and create sibling buttons to support the increment and decrement functions.

To be [keyboard accessible](https://www.w3.org/TR/wai-aria-1.2/#dfn-keyboard-accessible), authors *SHOULD* manage focus of descendants for all instances of this [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role), as described in [Managing Focus](https://www.w3.org/TR/wai-aria-1.2/#managingfocus). When a `spinbutton` receives focus, authors *SHOULD* ensure focus is placed on the [`textbox`](https://www.w3.org/TR/wai-aria-1.2/#textbox) element if one is present, and on the `spinbutton` itself otherwise. Authors *SHOULD* also ensure the `up` and `down` arrows on a keyboard perform the increment and decrement functions and that the increment and decrement [`button`](https://www.w3.org/TR/wai-aria-1.2/#button) elements are *NOT* included in the primary navigation ring, e.g., the Tab ring in HTML.

Authors *SHOULD* set the [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuenow) attribute when the [`spinbutton`](https://www.w3.org/TR/wai-aria-1.2/#spinbutton) has a value. Authors *SHOULD* set the [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemin) attribute when there is a minimum value, and the [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemax) attribute when there is a maximum value.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`composite`](https://www.w3.org/TR/wai-aria-1.2/#composite) [`input`](https://www.w3.org/TR/wai-aria-1.2/#input) [`range`](https://www.w3.org/TR/wai-aria-1.2/#range) |
| Supported States and Properties: | [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.2/#aria-readonly) [`aria-required`](https://www.w3.org/TR/wai-aria-1.2/#aria-required) [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemax) [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemin) [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuenow) [`aria-valuetext`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuetext) |
| Inherited States and Properties: | [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |
| Accessible Name Required: | True |
| Implicit Value for Role: | Default for [`aria-valuemin`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemin) is that there is no minimum value. Default for [`aria-valuemax`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuemax) is that there is no maximum value. Default for [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuenow) is `0` |

#### `status` role

A type of [live region](https://www.w3.org/TR/wai-aria-1.2/#dfn-live-region) whose content is advisory information for the user but is not important enough to justify an [`alert`](https://www.w3.org/TR/wai-aria-1.2/#alert), often but not necessarily presented as a status bar.

Authors *SHOULD* ensure an element with role `status` does not receive focus as a result of change in status.

Status is a form of [live region](https://www.w3.org/TR/wai-aria-1.2/#dfn-live-region). If another part of the page controls what appears in the status, authors *SHOULD* make the [relationship](https://www.w3.org/TR/wai-aria-1.2/#dfn-relationship) explicit with the [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [attribute](https://www.w3.org/TR/wai-aria-1.2/#dfn-attribute).

[Assistive technologies](https://www.w3.org/TR/wai-aria-1.2/#dfn-assistive-technology) *MAY* reserve some cells of a Braille display to render the status.

Elements with the role `status` have an implicit [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) value of `polite` and an implicit [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) value of `true`.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.2/#section) |
| Subclass Roles: | [`timer`](https://www.w3.org/TR/wai-aria-1.2/#timer) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |
| Implicit Value for Role: | Default for [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) is `polite`. Default for [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) is `true`. |

#### `strong` role

Content that is important, serious, or urgent. See related [`emphasis`](https://www.w3.org/TR/wai-aria-1.2/#emphasis).

The purpose of the `strong` role is to communicate strong importance, seriousness, or urgency. It is not for communicating changes in typographical presentation that are not important to the meaning of the content. Authors *SHOULD* use the `strong` role only if its absence would change the meaning of the content.

The `strong` role is not intended to convey stress or emphasis; for that purpose, the [`emphasis`](https://www.w3.org/TR/wai-aria-1.2/#emphasis) role is more appropriate.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.2/#section) |
| Related Concepts: | `<strong>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Prohibited States and Properties: | [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) |
| Name From: | prohibited |

#### `structure` role

A document structural [element](https://www.w3.org/TR/wai-aria-1.2/#dfn-element).

[Roles](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) for document structure support the accessibility of dynamic web content by helping [assistive technologies](https://www.w3.org/TR/wai-aria-1.2/#dfn-assistive-technology) determine active content versus static document content. Structural roles by themselves do not all map to [accessibility APIs](https://www.w3.org/TR/wai-aria-1.2/#dfn-accessibility-api), but are used to create [widget](https://www.w3.org/TR/wai-aria-1.2/#dfn-widget) roles or assist content adaptation for assistive technologies.

Note

`structure` is an abstract role used for the ontology. Authors should not use this role in content.

| Characteristic | Value |
| --- | --- |
| Is Abstract: | True |
| Superclass Role: | [`roletype`](https://www.w3.org/TR/wai-aria-1.2/#roletype) |
| Subclass Roles: | [`application`](https://www.w3.org/TR/wai-aria-1.2/#application) [`document`](https://www.w3.org/TR/wai-aria-1.2/#document) [`generic`](https://www.w3.org/TR/wai-aria-1.2/#generic) [`presentation`](https://www.w3.org/TR/wai-aria-1.2/#presentation) [`range`](https://www.w3.org/TR/wai-aria-1.2/#range) [`rowgroup`](https://www.w3.org/TR/wai-aria-1.2/#rowgroup) [`section`](https://www.w3.org/TR/wai-aria-1.2/#section) [`sectionhead`](https://www.w3.org/TR/wai-aria-1.2/#sectionhead) [`separator`](https://www.w3.org/TR/wai-aria-1.2/#separator) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | n/a |

#### `subscript` role

One or more subscripted characters. See related [`superscript`](https://www.w3.org/TR/wai-aria-1.2/#superscript).

The `subscript` role is intended to be used only to mark up typographical conventions that have specific meanings; not for typographical presentation for presentation's sake. In general, authors *SHOULD* use this role only if the absence of the subscript would change the meaning of the content.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.2/#section) |
| Related Concepts: | `<sub>` and `<sup>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Prohibited States and Properties: | [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) |
| Name From: | prohibited |

#### `superscript` role

One or more superscripted characters. See related [`superscript`](https://www.w3.org/TR/wai-aria-1.2/#superscript).

The `superscript` role is intended to be used only to mark up typographical conventions that have specific meanings; not for typographical presentation for presentation's sake. In general, authors *SHOULD* use this role only if the absence of the superscript would change the meaning of the content.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.2/#section) |
| Related Concepts: | `<sub>` and `<sup>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Prohibited States and Properties: | [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) |
| Name From: | prohibited |

#### `switch` role

A type of checkbox that represents on/off values, as opposed to checked/unchecked values. See related [`checkbox`](https://www.w3.org/TR/wai-aria-1.2/#checkbox).

The [`aria-checked`](https://www.w3.org/TR/wai-aria-1.2/#aria-checked) [attribute](https://www.w3.org/TR/wai-aria-1.2/#dfn-attribute) of a `switch` indicates whether the input is on (`true`) or off (`false`). The `mixed` value is invalid, and user agents *MUST* treat a `mixed` value as equivalent to `false` for this role.

Note

A `switch` provides approximately the same functionality as a `checkbox` and toggle `button`, but makes it possible for assistive technologies to present the widget in a fashion consistent with its on-screen appearance.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`checkbox`](https://www.w3.org/TR/wai-aria-1.2/#checkbox) |
| Related Concepts: | [`button`](https://www.w3.org/TR/wai-aria-1.2/#button) |
| Required States and Properties: | [`aria-checked`](https://www.w3.org/TR/wai-aria-1.2/#aria-checked) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.2/#aria-expanded) (state) [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.2/#aria-readonly) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-required`](https://www.w3.org/TR/wai-aria-1.2/#aria-required) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | contents author |
| Accessible Name Required: | True |
| Children Presentational: | True |

#### `tab` role

A grouping label providing a mechanism for selecting the tab content that is to be rendered to the user.

If a [`tabpanel`](https://www.w3.org/TR/wai-aria-1.2/#tabpanel) or item in a [`tabpanel`](https://www.w3.org/TR/wai-aria-1.2/#tabpanel) has focus, the associated `tab` is the currently active tab in the [`tablist`](https://www.w3.org/TR/wai-aria-1.2/#tablist), as defined in [Managing Focus](https://www.w3.org/TR/wai-aria-1.2/#managingfocus). [`tablist`](https://www.w3.org/TR/wai-aria-1.2/#tablist) elements, which contain a set of associated [`tab`](https://www.w3.org/TR/wai-aria-1.2/#tab) elements, are typically placed near a series of [`tabpanel`](https://www.w3.org/TR/wai-aria-1.2/#tabpanel) elements, usually preceding it. See the [WAI-ARIA Authoring Practices](https://www.w3.org/WAI/ARIA/apg/) for details on implementing a tab set design pattern.

Authors *MUST* ensure [elements](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) with [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) [`tab`](https://www.w3.org/TR/wai-aria-1.2/#tab) are contained in, or [owned](https://www.w3.org/TR/wai-aria-1.2/#dfn-owned-element) by, an element with the role [`tablist`](https://www.w3.org/TR/wai-aria-1.2/#tablist).

Authors *SHOULD* ensure the [`tabpanel`](https://www.w3.org/TR/wai-aria-1.2/#tabpanel) associated with the currently active tab is [perceivable](https://www.w3.org/TR/wai-aria-1.2/#dfn-perceivable) to the user.

For a single-selectable [`tablist`](https://www.w3.org/TR/wai-aria-1.2/#tablist), authors *SHOULD* hide other `tabpanel` [elements](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) from the user until the user selects the tab associated with that tabpanel. For a multi-selectable [`tablist`](https://www.w3.org/TR/wai-aria-1.2/#tablist), authors *SHOULD* ensure that the [`tab`](https://www.w3.org/TR/wai-aria-1.2/#tab) for each visible [`tabpanel`](https://www.w3.org/TR/wai-aria-1.2/#tabpanel) has the [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.2/#aria-expanded) [attribute](https://www.w3.org/TR/wai-aria-1.2/#dfn-attribute) set to `true`, and that the `tabs` associated with the remaining hidden `tabpanel` elements have their [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.2/#aria-expanded) attributes set to `false`.

In either case, authors *SHOULD* ensure that a selected tab has its [`aria-selected`](https://www.w3.org/TR/wai-aria-1.2/#aria-selected) attribute set to `true`, that inactive tab elements have their [`aria-selected`](https://www.w3.org/TR/wai-aria-1.2/#aria-selected) attribute set to `false`, and that the currently selected tab provides a visual indication that it is selected. In the absence of an [`aria-selected`](https://www.w3.org/TR/wai-aria-1.2/#aria-selected) attribute on the current tab, [user agents](https://www.w3.org/TR/wai-aria-1.2/#dfn-user-agent) *SHOULD* indicate to [assistive technologies](https://www.w3.org/TR/wai-aria-1.2/#dfn-assistive-technology) through the platform [accessibility API](https://www.w3.org/TR/wai-aria-1.2/#dfn-accessibility-api) that the currently focused tab is selected.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`sectionhead`](https://www.w3.org/TR/wai-aria-1.2/#sectionhead) [`widget`](https://www.w3.org/TR/wai-aria-1.2/#widget) |
| Required Context Role: | [`tablist`](https://www.w3.org/TR/wai-aria-1.2/#tablist) |
| Supported States and Properties: | [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.2/#aria-expanded) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.2/#aria-posinset) [`aria-selected`](https://www.w3.org/TR/wai-aria-1.2/#aria-selected) [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.2/#aria-setsize) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | contents author |
| Children Presentational: | True |
| Implicit Value for Role: | Default for [`aria-selected`](https://www.w3.org/TR/wai-aria-1.2/#aria-selected) is `false`. |

#### `table` role

A [`section`](https://www.w3.org/TR/wai-aria-1.2/#section) containing data arranged in rows and columns. See related [`grid`](https://www.w3.org/TR/wai-aria-1.2/#grid).

The `table` role is intended for tabular containers which are not interactive. If the tabular container maintains a selection state, provides its own two-dimensional navigation, or allows the user to rearrange or otherwise manipulate its contents or the display thereof, authors *SHOULD* use [`grid`](https://www.w3.org/TR/wai-aria-1.2/#grid) or [`treegrid`](https://www.w3.org/TR/wai-aria-1.2/#treegrid) instead.

Authors *SHOULD* prefer the use of the host language's semantics for table whenever possible, such as the `<table>` element in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)].

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.2/#section) |
| Subclass Roles: | [`grid`](https://www.w3.org/TR/wai-aria-1.2/#grid) |
| Base Concept: | `<table>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] |
| Required Owned Elements: | [`row`](https://www.w3.org/TR/wai-aria-1.2/#row) [`rowgroup`](https://www.w3.org/TR/wai-aria-1.2/#rowgroup) → [`row`](https://www.w3.org/TR/wai-aria-1.2/#row) |
| Supported States and Properties: | [`aria-colcount`](https://www.w3.org/TR/wai-aria-1.2/#aria-colcount) [`aria-rowcount`](https://www.w3.org/TR/wai-aria-1.2/#aria-rowcount) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |
| Accessible Name Required: | True |

#### `tablist` role

A list of [`tab`](https://www.w3.org/TR/wai-aria-1.2/#tab) [elements](https://www.w3.org/TR/wai-aria-1.2/#dfn-element), which are references to [`tabpanel`](https://www.w3.org/TR/wai-aria-1.2/#tabpanel) elements.

To be [keyboard accessible](https://www.w3.org/TR/wai-aria-1.2/#dfn-keyboard-accessible), authors *SHOULD* manage focus of descendants for all instances of this [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role), as described in [Managing Focus](https://www.w3.org/TR/wai-aria-1.2/#managingfocus).

For a single-selectable `tablist`, authors *SHOULD* hide other `tabpanel` [elements](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) from the user until the user selects the tab associated with that tabpanel. For a multi-selectable [`tablist`](https://www.w3.org/TR/wai-aria-1.2/#tablist), authors *SHOULD* ensure each visible [`tabpanel`](https://www.w3.org/TR/wai-aria-1.2/#tabpanel) has its [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.2/#aria-expanded) [attribute](https://www.w3.org/TR/wai-aria-1.2/#dfn-attribute) set to `true`, and that the remaining hidden `tabpanel` elements have their [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.2/#aria-expanded) attributes set to `false`.

[`tablist`](https://www.w3.org/TR/wai-aria-1.2/#tablist) elements are typically placed near usually preceding, a series of [`tabpanel`](https://www.w3.org/TR/wai-aria-1.2/#tabpanel) elements. See the [WAI-ARIA Authoring Practices](https://www.w3.org/WAI/ARIA/apg/) for details on implementing a tab set design pattern.

Elements with the role [`tablist`](https://www.w3.org/TR/wai-aria-1.2/#tablist) have an implicit [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.2/#aria-orientation) value of `horizontal`.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`composite`](https://www.w3.org/TR/wai-aria-1.2/#composite) |
| Required Owned Elements: | [`tab`](https://www.w3.org/TR/wai-aria-1.2/#tab) |
| Supported States and Properties: | [`aria-multiselectable`](https://www.w3.org/TR/wai-aria-1.2/#aria-multiselectable) [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.2/#aria-orientation) |
| Inherited States and Properties: | [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |
| Implicit Value for Role: | Default for [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.2/#aria-orientation) is `horizontal`. |

#### `tabpanel` role

A container for the resources associated with a [`tab`](https://www.w3.org/TR/wai-aria-1.2/#tab), where each [`tab`](https://www.w3.org/TR/wai-aria-1.2/#tab) is contained in a [`tablist`](https://www.w3.org/TR/wai-aria-1.2/#tablist).

Authors *SHOULD* associate a `tabpanel` [element](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) with its [`tab`](https://www.w3.org/TR/wai-aria-1.2/#tab), either by using the [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) attribute on the tab to reference the tab panel, or by using the [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) attribute on the tab panel to reference the tab.

[`tablist`](https://www.w3.org/TR/wai-aria-1.2/#tablist) elements are typically placed near, usually preceding, a series of [`tabpanel`](https://www.w3.org/TR/wai-aria-1.2/#tabpanel) elements. See the [WAI-ARIA Authoring Practices](https://www.w3.org/WAI/ARIA/apg/) for details on implementing a tab set design pattern.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.2/#section) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |
| Accessible Name Required: | True |

#### `term` role

A word or phrase with a corresponding definition. See related [`definition`](https://www.w3.org/TR/wai-aria-1.2/#definition).

The `term` role is used to explicitly identify a word or phrase for which a [`definition`](https://www.w3.org/TR/wai-aria-1.2/#definition) has been provided by the author or is expected to be provided by the user.

Authors *SHOULD NOT* use the `term` role on interactive elements such as links because doing so could prevent users of [assistive technologies](https://www.w3.org/TR/wai-aria-1.2/#dfn-assistive-technology) from interacting with those elements.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.2/#section) |
| Related Concepts: | `<dfn>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |

#### `textbox` role

A type of input that allows free-form text as its value.

If the [`aria-multiline`](https://www.w3.org/TR/wai-aria-1.2/#aria-multiline) [attribute](https://www.w3.org/TR/wai-aria-1.2/#dfn-attribute) is `true`, the [widget](https://www.w3.org/TR/wai-aria-1.2/#dfn-widget) accepts line breaks within the input, as in an HTML `textarea`. Otherwise, this is a simple text box. The intended use is for languages that do not have a text input [element](https://www.w3.org/TR/wai-aria-1.2/#dfn-element), or cases in which an element with different [semantics](https://www.w3.org/TR/wai-aria-1.2/#dfn-semantics) is repurposed as a text field.

Note

In most user agent implementations, the default behavior of the `ENTER` or `RETURN` key is different between the single-line and multi-line text fields in HTML. When user has focus in a single-line `<input type="text">` element, the keystroke usually submits the form. When user has focus in a multi-line `<textarea>` element, the keystroke inserts a line break. The WAI-ARIA `textbox` role differentiates these types of boxes with the [`aria-multiline`](https://www.w3.org/TR/wai-aria-1.2/#aria-multiline) attribute, so authors are advised to be aware of this distinction when designing the field.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`input`](https://www.w3.org/TR/wai-aria-1.2/#input) |
| Subclass Roles: | [`searchbox`](https://www.w3.org/TR/wai-aria-1.2/#searchbox) |
| Related Concepts: | `<textarea>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] `<input[type="text"]>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] |
| Supported States and Properties: | [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) [`aria-autocomplete`](https://www.w3.org/TR/wai-aria-1.2/#aria-autocomplete) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) [`aria-multiline`](https://www.w3.org/TR/wai-aria-1.2/#aria-multiline) [`aria-placeholder`](https://www.w3.org/TR/wai-aria-1.2/#aria-placeholder) [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.2/#aria-readonly) [`aria-required`](https://www.w3.org/TR/wai-aria-1.2/#aria-required) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |
| Accessible Name Required: | True |

#### `time` role

An element that represents a specific point in time.

Note

At the present time, there are no WAI-ARIA properties corresponding to the `datetime` attribute supported on `<time>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)]. The addition of this property will be considered for ARIA version 1.3.

Authors *SHOULD* limit text contents to a valid date- or time-related string, or apply this future `datetime`-equivalent property to the element which has role `time`.

Examples of valid date- or time-related strings as text contents of an element with the `time` role:

- A valid month string: `2019-11`
- A valid date string: `2019-11-18`
- A valid yearless date string: `11-18`
- A valid time string: `09:54:39`
- A valid floating date and time string: `2019-11-18T14:54`
- A valid time-zone offset string: `-08:00`
- A valid global date and time string: `2019-11-18T14:54Z`
- A valid week string: `2019-W47`
- Four or more ASCII digits, at least one of which is not U+0030 DIGIT ZERO (0): `0001`
- A valid duration string: `4h 18m 3s`

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.2/#section) |
| Related Concepts: | `<time>` in [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)] |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |

#### `timer` role

A type of [live region](https://www.w3.org/TR/wai-aria-1.2/#dfn-live-region) containing a numerical counter which indicates an amount of elapsed time from a start point, or the time remaining until an end point.

The text contents of the timer [object](https://www.w3.org/TR/wai-aria-1.2/#dfn-object) indicate the current time measurement, and are updated as that amount changes. The timer value is not necessarily machine parsable, but authors *SHOULD* update the text contents at fixed intervals, except when the timer is paused or reaches an end-point.

Elements with the role `timer` have an implicit [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) value of `off`.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`status`](https://www.w3.org/TR/wai-aria-1.2/#status) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |

#### `toolbar` role

A collection of commonly used function buttons or controls represented in compact visual form.

The toolbar is often a subset of functions found in a [`menubar`](https://www.w3.org/TR/wai-aria-1.2/#menubar), designed to reduce user effort in using these functions. Authors *MUST* supply a label on each toolbar when the application contains more than one toolbar.

Authors *MAY* manage focus of descendants for all instances of this [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role), as described in [Managing Focus](https://www.w3.org/TR/wai-aria-1.2/#managingfocus).

Elements with the role `toolbar` have an implicit [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.2/#aria-orientation) value of `horizontal`.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`group`](https://www.w3.org/TR/wai-aria-1.2/#group) |
| Related Concepts: | [`menubar`](https://www.w3.org/TR/wai-aria-1.2/#menubar) |
| Supported States and Properties: | [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.2/#aria-orientation) |
| Inherited States and Properties: | [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |
| Implicit Value for Role: | Default for [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.2/#aria-orientation) is `horizontal`. |

#### `tooltip` role

A contextual popup that displays a description for an element.

The `tooltip` typically becomes visible, after a short delay, in response to a mouse hover, or after the owning element receives keyboard focus. The use of a WAI-ARIA tooltip is a supplement to the normal tooltip behavior of the user agent.

Note

Typical tooltip delays last from one to five seconds.

Authors *SHOULD* ensure that elements with the [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) `tooltip` are referenced through the use of [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) before or at the time the tooltip is displayed.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`section`](https://www.w3.org/TR/wai-aria-1.2/#section) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | contents author |
| Accessible Name Required: | True |

#### `tree` role

A [`widget`](https://www.w3.org/TR/wai-aria-1.2/#widget) that allows the user to select one or more items from a hierarchically organized collection.

To be [keyboard accessible](https://www.w3.org/TR/wai-aria-1.2/#dfn-keyboard-accessible), authors *SHOULD* manage focus of descendants for all instances of this [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role), as described in [Managing Focus](https://www.w3.org/TR/wai-aria-1.2/#managingfocus).

Elements with the role `tree` have an implicit [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.2/#aria-orientation) value of `vertical`.

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`select`](https://www.w3.org/TR/wai-aria-1.2/#select) |
| Subclass Roles: | [`treegrid`](https://www.w3.org/TR/wai-aria-1.2/#treegrid) |
| Required Owned Elements: | [`group`](https://www.w3.org/TR/wai-aria-1.2/#group) → [`treeitem`](https://www.w3.org/TR/wai-aria-1.2/#treeitem) [`treeitem`](https://www.w3.org/TR/wai-aria-1.2/#treeitem) |
| Supported States and Properties: | [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) [`aria-multiselectable`](https://www.w3.org/TR/wai-aria-1.2/#aria-multiselectable) [`aria-required`](https://www.w3.org/TR/wai-aria-1.2/#aria-required) |
| Inherited States and Properties: | [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.2/#aria-orientation) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |
| Accessible Name Required: | True |
| Implicit Value for Role: | Default for [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.2/#aria-orientation) is `vertical`. |

#### `treegrid` role

A [`grid`](https://www.w3.org/TR/wai-aria-1.2/#grid) whose rows can be expanded and collapsed in the same manner as for a [`tree`](https://www.w3.org/TR/wai-aria-1.2/#tree).

If [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.2/#aria-readonly) is set on an [element](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) with [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) `treegrid`, [user agents](https://www.w3.org/TR/wai-aria-1.2/#dfn-user-agent) *MUST* propagate the value to all [`gridcell`](https://www.w3.org/TR/wai-aria-1.2/#gridcell) elements owned by the `treegrid` and expose the value in the accessibility API. An author *MAY* override the propagated value of [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.2/#aria-readonly) for an individual [`gridcell`](https://www.w3.org/TR/wai-aria-1.2/#gridcell) element.

When the [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.2/#aria-readonly) attribute is applied to a focusable [`gridcell`](https://www.w3.org/TR/wai-aria-1.2/#gridcell), it indicates whether the content contained in the [`gridcell`](https://www.w3.org/TR/wai-aria-1.2/#gridcell) is editable. The [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.2/#aria-readonly) attribute does not represent availability of functions for navigating or manipulating the `treegrid` itself.

In a `treegrid` that provides content editing functions, if the content of a focusable [`gridcell`](https://www.w3.org/TR/wai-aria-1.2/#gridcell) element is not editable, authors *MAY* set [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.2/#aria-readonly) to `true` on the [`gridcell`](https://www.w3.org/TR/wai-aria-1.2/#gridcell) element. However, if a `treegrid` presents a collection of elements that do not support [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.2/#aria-readonly), such as a collection of [`link`](https://www.w3.org/TR/wai-aria-1.2/#link) elements, it is not necessary for the author to specify a value for [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.2/#aria-readonly).

To be [keyboard accessible](https://www.w3.org/TR/wai-aria-1.2/#dfn-keyboard-accessible), authors *SHOULD* manage focus of descendants for all instances of this [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role), as described in [Managing Focus](https://www.w3.org/TR/wai-aria-1.2/#managingfocus).

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`grid`](https://www.w3.org/TR/wai-aria-1.2/#grid) [`tree`](https://www.w3.org/TR/wai-aria-1.2/#tree) |
| Required Owned Elements: | [`row`](https://www.w3.org/TR/wai-aria-1.2/#row) [`rowgroup`](https://www.w3.org/TR/wai-aria-1.2/#rowgroup) → [`row`](https://www.w3.org/TR/wai-aria-1.2/#row) |
| Inherited States and Properties: | [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-colcount`](https://www.w3.org/TR/wai-aria-1.2/#aria-colcount) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-multiselectable`](https://www.w3.org/TR/wai-aria-1.2/#aria-multiselectable) [`aria-orientation`](https://www.w3.org/TR/wai-aria-1.2/#aria-orientation) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-readonly`](https://www.w3.org/TR/wai-aria-1.2/#aria-readonly) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-required`](https://www.w3.org/TR/wai-aria-1.2/#aria-required) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) [`aria-rowcount`](https://www.w3.org/TR/wai-aria-1.2/#aria-rowcount) |
| Name From: | author |
| Accessible Name Required: | True |

#### `treeitem` role

An option item of a [`tree`](https://www.w3.org/TR/wai-aria-1.2/#tree). This is an [element](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) within a tree that may be expanded or collapsed if it contains a sub-level group of tree item elements.

A collection of `treeitem` elements to be expanded and collapsed are enclosed in an element with the [`group`](https://www.w3.org/TR/wai-aria-1.2/#group) [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role).

Authors *MUST* ensure [elements](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) with [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) `treeitem` are contained in, or [owned](https://www.w3.org/TR/wai-aria-1.2/#dfn-owned-element) by, an element with the role [`group`](https://www.w3.org/TR/wai-aria-1.2/#group) or [`tree`](https://www.w3.org/TR/wai-aria-1.2/#tree).

| Characteristic | Value |
| --- | --- |
| Superclass Role: | [`listitem`](https://www.w3.org/TR/wai-aria-1.2/#listitem) [`option`](https://www.w3.org/TR/wai-aria-1.2/#option) |
| Required Context Role: | [`group`](https://www.w3.org/TR/wai-aria-1.2/#group) [`tree`](https://www.w3.org/TR/wai-aria-1.2/#tree) |
| Supported States and Properties: | [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.2/#aria-expanded) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-checked`](https://www.w3.org/TR/wai-aria-1.2/#aria-checked) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-level`](https://www.w3.org/TR/wai-aria-1.2/#aria-level) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.2/#aria-posinset) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) [`aria-selected`](https://www.w3.org/TR/wai-aria-1.2/#aria-selected) (state) **(required)** [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.2/#aria-setsize) |
| Name From: | contents author |
| Accessible Name Required: | True |

#### `widget` role

An interactive component of a graphical user interface (GUI).

Widgets are discrete user interface objects with which the user can interact. Widget [roles](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) map to standard features in [accessibility APIs](https://www.w3.org/TR/wai-aria-1.2/#dfn-accessibility-api). When the user navigates an element assigned any of the non-abstract subclass roles of `widget`, [assistive technologies](https://www.w3.org/TR/wai-aria-1.2/#dfn-assistive-technology) that typically intercept standard keyboard events *SHOULD* switch to an application browsing mode, and pass keyboard events through to the web application. The intent is to hint to certain [assistive technologies](https://www.w3.org/TR/wai-aria-1.2/#dfn-assistive-technology) to switch from normal browsing mode into a mode more appropriate for interacting with a web application; some [user agents](https://www.w3.org/TR/wai-aria-1.2/#dfn-user-agent) have a browse navigation mode where keys, such as up and down arrows, are used to browse the document, and this native behavior prevents the use of these keys by a web application.

Note

`widget` is an abstract role used for the ontology. Authors should not use this role in content.

| Characteristic | Value |
| --- | --- |
| Is Abstract: | True |
| Superclass Role: | [`roletype`](https://www.w3.org/TR/wai-aria-1.2/#roletype) |
| Subclass Roles: | [`command`](https://www.w3.org/TR/wai-aria-1.2/#command) [`composite`](https://www.w3.org/TR/wai-aria-1.2/#composite) [`gridcell`](https://www.w3.org/TR/wai-aria-1.2/#gridcell) [`input`](https://www.w3.org/TR/wai-aria-1.2/#input) [`progressbar`](https://www.w3.org/TR/wai-aria-1.2/#progressbar) [`row`](https://www.w3.org/TR/wai-aria-1.2/#row) [`scrollbar`](https://www.w3.org/TR/wai-aria-1.2/#scrollbar) [`separator`](https://www.w3.org/TR/wai-aria-1.2/#separator) [`tab`](https://www.w3.org/TR/wai-aria-1.2/#tab) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | n/a |

#### `window` role

A browser or application window.

[Elements](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) with this [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) have a window-like behavior in a graphical user interface (GUI) context, regardless of whether they are implemented as a native window in the operating system, or merely as a section of the document styled to look like a window.

Note

In the description of this role, the term "application" does not refer to the [`application`](https://www.w3.org/TR/wai-aria-1.2/#application) role, which specifies specific assistive technology behaviors.

Note

`window` is an abstract role used for the ontology. Authors should not use this role in content.

| Characteristic | Value |
| --- | --- |
| Is Abstract: | True |
| Superclass Role: | [`roletype`](https://www.w3.org/TR/wai-aria-1.2/#roletype) |
| Subclass Roles: | [`dialog`](https://www.w3.org/TR/wai-aria-1.2/#dialog) |
| Supported States and Properties: | [`aria-modal`](https://www.w3.org/TR/wai-aria-1.2/#aria-modal) |
| Inherited States and Properties: | [`aria-atomic`](https://www.w3.org/TR/wai-aria-1.2/#aria-atomic) [`aria-busy`](https://www.w3.org/TR/wai-aria-1.2/#aria-busy) (state) [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) [`aria-current`](https://www.w3.org/TR/wai-aria-1.2/#aria-current) (state) [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.2/#aria-describedby) [`aria-details`](https://www.w3.org/TR/wai-aria-1.2/#aria-details) [`aria-disabled`](https://www.w3.org/TR/wai-aria-1.2/#aria-disabled) (state) **(deprecated on this role in ARIA 1.2)** [`aria-dropeffect`](https://www.w3.org/TR/wai-aria-1.2/#aria-dropeffect) [`aria-errormessage`](https://www.w3.org/TR/wai-aria-1.2/#aria-errormessage) **(deprecated on this role in ARIA 1.2)** [`aria-flowto`](https://www.w3.org/TR/wai-aria-1.2/#aria-flowto) [`aria-grabbed`](https://www.w3.org/TR/wai-aria-1.2/#aria-grabbed) (state) [`aria-haspopup`](https://www.w3.org/TR/wai-aria-1.2/#aria-haspopup) **(deprecated on this role in ARIA 1.2)** [`aria-hidden`](https://www.w3.org/TR/wai-aria-1.2/#aria-hidden) (state) [`aria-invalid`](https://www.w3.org/TR/wai-aria-1.2/#aria-invalid) (state) **(deprecated on this role in ARIA 1.2)** [`aria-keyshortcuts`](https://www.w3.org/TR/wai-aria-1.2/#aria-keyshortcuts) [`aria-label`](https://www.w3.org/TR/wai-aria-1.2/#aria-label) [`aria-labelledby`](https://www.w3.org/TR/wai-aria-1.2/#aria-labelledby) [`aria-live`](https://www.w3.org/TR/wai-aria-1.2/#aria-live) [`aria-owns`](https://www.w3.org/TR/wai-aria-1.2/#aria-owns) [`aria-relevant`](https://www.w3.org/TR/wai-aria-1.2/#aria-relevant) [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) |
| Name From: | author |
