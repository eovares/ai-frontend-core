## 3. Conformance

The main content of Accessible Rich Internet Applications is [normative](https://www.w3.org/TR/wai-aria-1.2/#dfn-normative) and defines requirements that impact conformance claims. Introductory material, appendices, sections marked as "non-normative" and their subsections, diagrams, examples, and notes are [informative](https://www.w3.org/TR/wai-aria-1.2/#dfn-informative) (non-normative). Non-normative material provides advisory information to help interpret the guidelines but does not create requirements that impact a conformance claim.

Normative sections provide requirements that [user agents](https://www.w3.org/TR/wai-aria-1.2/#dfn-user-agent) must follow for an implementation to conform to this specification. The keywords **MUST**, **MUST NOT**, **REQUIRED**, **SHALL**, **SHALL NOT**, **SHOULD**, **RECOMMENDED**, **MAY**, and **OPTIONAL** in this document are to be interpreted as described in [Keywords for use in RFCs to indicate requirement levels](http://www.rfc-editor.org/rfc/rfc2119.txt) [[RFC2119](https://www.w3.org/TR/wai-aria-1.2/#bib-rfc2119)]. RFC-2119 keywords are formatted in uppercase and contained in an element with `class="rfc2119"`. When the keywords shown above are used, but do not share this format, they do not convey formal information in the RFC 2119 sense, and are merely explanatory, i.e., informative. As much as possible, such usages are avoided in this specification.

Normative sections provide requirements that authors, user agents and assistive technologies *MUST* follow for an implementation to conform to this specification.

Non-normative (informative) sections provide information useful to understanding the specification. Such sections may contain examples of recommended practice, but it is not required to follow such recommendations in order to conform to this specification.

### 3.1 Non-interference with the Host Language

WAI-ARIA processing by the [user agent](https://www.w3.org/TR/wai-aria-1.2/#dfn-user-agent) *MUST NOT* interfere with the normal operation of the built-in features of the host language.

If a CSS selector includes a WAI-ARIA attribute (e.g., `input[aria-invalid="true"]`), user agents *MUST* update the visual display of any elements matching (or no longer matching) the selector any time the attribute is added/changed/removed in the DOM. The user agent *MAY* alter the mapping of the host language features into an [accessibility API](https://www.w3.org/TR/wai-aria-1.2/#dfn-accessibility-api), but the user agent *MUST NOT* alter the DOM in order to remap WAI-ARIA markup into host language features.

### 3.2 All WAI-ARIA in DOM

A conforming [user agent](https://www.w3.org/TR/wai-aria-1.2/#dfn-user-agent) which implements a document object model that does not conform to the W3C DOM specification *MUST* include the content attribute for role and its [WAI-ARIA role values](https://www.w3.org/TR/wai-aria-1.2/#roles_categorization), as well as the [WAI-ARIA States and Properties](https://www.w3.org/TR/wai-aria-1.2/#states_and_properties) in the DOM as specified by the author, even though processing may affect how the elements are exposed to accessibility APIs. Doing so ensures that each role attribute and all WAI-ARIA states and properties, including their values, are in the document in an unmodified form so other tools, such as assistive technologies, can access them. A conforming W3C DOM meets this criterion.

### 3.3 Assistive Technology Notifications Communicated to Web Applications

[Assistive technologies](https://www.w3.org/TR/wai-aria-1.2/#dfn-assistive-technology), such as speech recognition systems and alternate input devices for users with mobility impairments, require the ability to control a web application in a device-independent way. WAI-ARIA [states](https://www.w3.org/TR/wai-aria-1.2/#dfn-state) and [properties](https://www.w3.org/TR/wai-aria-1.2/#dfn-property) reflect the current state of rich internet application components. The ability for assistive technologies to notify web applications of necessary changes is essential because it allows these alternative input solutions to control an application without being dependent on the standard input device which the user is unable to effectively control directly.

User agents *MUST* provide a method to notify the web application when a change occurs to states or properties in the system accessibility API. Likewise, web application authors *SHOULD* update the web application accordingly when notified of a change request from the user agent or assistive technology.

Note

Many state and properties can be changed by assistive technologies through existing accessibility APIs by responding to a default action event. For example, the [`aria-selected`](https://www.w3.org/TR/wai-aria-1.2/#aria-selected) state of a [`tab`](https://www.w3.org/TR/wai-aria-1.2/#tab) in a [`tabpanel`](https://www.w3.org/TR/wai-aria-1.2/#tabpanel) can be changed by triggering the default action on the element.

### 3.4 Conformance Checkers

Any application or script verifying document conformance or validity *SHOULD* include a test for all of the [normative](https://www.w3.org/TR/wai-aria-1.2/#dfn-normative) author requirements in this specification. If testing for a given requirement, conformance checkers *MUST* issue an error if an author "*MUST*" requirement isn't met, and *MUST* issue a warning if an author "*SHOULD*" requirement isn't met.

### 3.5 Deprecated Requirements

As the technology evolves, sometimes new ways to meet a use case become available, that work better than a feature that was previously defined. But because of existing implementation of the older feature, that feature cannot be removed from the conformance model without rendering formerly conforming content non-conforming. In this case, the older feature is marked as "deprecated". This indicates that the feature is allowed in the conformance model and expected to be supported by user agents, but it is recommended that authors do not use it for new content. In future versions of the specification, if the feature is no longer widely used, the feature could be removed and no longer expected to be supported by user agents.
