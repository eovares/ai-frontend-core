## 3. Conformance

As well as sections marked as non-normative, all authoring guidelines, diagrams, examples, and notes in this specification are non-normative. Everything else in this specification is normative.

The key words *MAY*, *MUST*, *MUST NOT*, *SHOULD*, and *SHOULD NOT* in this document are to be interpreted as described in [BCP 14](https://www.rfc-editor.org/info/bcp14) [[RFC2119](https://www.w3.org/TR/wai-aria-1.3/#bib-rfc2119)] [[RFC8174](https://www.w3.org/TR/wai-aria-1.3/#bib-rfc8174)] when, and only when, they appear in all capitals, as shown here.

The main content of this specification is "normative" and defines requirements that impact conformance claims. Introductory material, appendices, sections marked as "non-normative" and their subsections, diagrams, examples, and notes are "informative" (non-normative). Non-normative material provides advisory information to help interpret the guidelines but does not create requirements that impact a conformance claim.

Normative sections provide requirements that authors, user agents and assistive technologies *MUST* follow for an implementation to conform to this specification.

Non-normative (informative) sections provide information useful to understanding the specification. Such sections may contain examples of recommended practice, but it is not required to follow such recommendations in order to conform to this specification.

### 3.1 Non-interference with the Host Language

WAI-ARIA processing by the [user agent](https://infra.spec.whatwg.org/#user-agent) *MUST NOT* interfere with the normal operation of the built-in features of the host language.

User agents *MAY* alter the mapping of host language features into an [accessibility API](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-api), but the user agent *MUST NOT* alter the DOM in order to remap WAI-ARIA markup into host language features.

### 3.2 All WAI-ARIA in DOM

A conforming [user agent](https://infra.spec.whatwg.org/#user-agent) which implements a document object model that does not conform to the W3C DOM specification *MUST* include the content attribute for role and its [WAI-ARIA role values](https://www.w3.org/TR/wai-aria-1.3/#roles_categorization), as well as the [WAI-ARIA States and Properties](https://www.w3.org/TR/wai-aria-1.3/#states_and_properties) in the DOM as specified by the author, even though processing might affect how the elements are exposed to accessibility APIs. Doing so ensures that each role attribute and all WAI-ARIA states and properties, including their values, are in the document in an unmodified form so other tools, such as assistive technologies, can access them. A conforming W3C DOM meets this criterion.

### 3.3 Assistive Technology Notifications Communicated to Web Applications

[Assistive technologies](https://www.w3.org/TR/wai-aria-1.3/#assistive-technology), such as speech recognition systems and alternate input devices for users with mobility impairments, require the ability to control a web application in a device-independent way. WAI-ARIA [states](https://www.w3.org/TR/wai-aria-1.3/#dfn-state) and [properties](https://www.w3.org/TR/wai-aria-1.3/#dfn-property) reflect the current state of rich internet application components. The ability for assistive technologies to notify web applications of necessary changes is essential because it allows these alternative input solutions to control an application without being dependent on the standard input device which the user is unable to effectively control directly.

User agents *MUST* provide a method to notify the web application when a change occurs to states or properties in the system accessibility API. Likewise, authors *SHOULD* update the web application accordingly when notified of a change request from the user agent or assistive technology.

### 3.4 Conformance Checkers

Any application or script verifying document conformance or validity *SHOULD* include a test for all of the normative author requirements in this specification. If testing for a given requirement, conformance checkers *MUST* issue an error if an author "*MUST*" requirement isn't met, and *MUST* issue a warning if an author "*SHOULD*" requirement isn't met.

### 3.5 Deprecated Requirements

As the technology evolves, sometimes new ways to meet a use case become available, that work better than a feature that was previously defined. But because of existing implementation of the older feature, that feature cannot be removed from the conformance model without rendering formerly conforming content non-conforming. In this case, the older feature is marked as "deprecated". This indicates that the feature is allowed in the conformance model and expected to be supported by user agents, but it is recommended that authors do not use it for new content. In future versions of the specification, if the feature is no longer widely used, the feature could be removed and no longer expected to be supported by user agents.
