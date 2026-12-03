## 9. Handling Author Errors

### 9.1 Roles

User agents are expected to perform validation of WAI-ARIA [roles](https://www.w3.org/TR/wai-aria-1.2/#dfn-role).

As stated in the [Definition of Roles](https://www.w3.org/TR/wai-aria-1.2/#role_definitions) section, it is considered an authoring error to use [abstract roles](https://www.w3.org/TR/wai-aria-1.2/#abstract_roles) in content. User agents *MUST NOT* map abstract roles via the standard role mechanism of the accessibility API.

If the `role` attribute contains no tokens matching the name of a non-abstract WAI-ARIA role, the user agent *MUST* treat the element as if no [role](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) had been provided. For example, `<table role="foo">` should be exposed in the same way as `<table>` and `<input type="text" role="structure">` in the same way as `<input type="text">`.

### 9.2 States and Properties

In general, [user agents](https://www.w3.org/TR/wai-aria-1.2/#dfn-user-agent) do not do much validation of WAI-ARIA [properties](https://www.w3.org/TR/wai-aria-1.2/#dfn-property). User agents *MAY* do some minor validation on request, such as making sure [valid IDs](https://www.w3.org/TR/wai-aria-1.2/#dfn-valid-idref) are specified for WAI-ARIA relations, and enforcing things like [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.2/#aria-posinset) being within 1 and [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.2/#aria-setsize), inclusive. User agents are not responsible for logical validation, such as the following:

1. Circular references created by relations, such as specifying that two [elements](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) own each other.
2. Correct usage with regard to DOM tree structure, such as an [element](https://www.w3.org/TR/wai-aria-1.2/#dfn-element) being owned by more than one other element.
3. Elements with WAI-ARIA [roles](https://www.w3.org/TR/wai-aria-1.2/#dfn-role) correctly implement the behavior of the specified role. For example, user agents do not verify that an element with a role of [`checkbox`](https://www.w3.org/TR/wai-aria-1.2/#checkbox) actually behaves like a checkbox.
4. Elements that do not correctly observe required child / parent role relationships or that appear elsewhere than in their required parent.
5. Determining whether [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.2/#aria-activedescendant) actually points to an [owned](https://www.w3.org/TR/wai-aria-1.2/#dfn-owned-element) element of the container widget.
6. Determining implicit values of [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.2/#aria-setsize) and [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.2/#aria-posinset) when they are specified on some but not all the elements of the set.

If the author specifies a non-numeric value for a decimal or integer value type, the user agent *SHOULD* do the following:

- When asked for the string version of the property, return the string if specified by the author.
- When asked for the numeric version:
  - Follow the guidance in the [Fallback values for missing required attributes](https://www.w3.org/TR/wai-aria-1.2/#authorErrorDefaultValuesTable) table below, if applicable.
  - Otherwise, return a fallback value of 0.0 for decimal value types and 0 for integer value types.

If a WAI-ARIA property contains an unknown or disallowed value, the user agent *SHOULD* expose to platform [accessibility APIs](https://www.w3.org/TR/wai-aria-1.2/#dfn-accessibility-api) as follows:

- When exposing as a platform accessibility API attribute, expose the unknown value — do not vet it against possible values.
- When exposing as a platform API Boolean state:
  - For values of "" (empty string), "undefined" or no [attribute](https://www.w3.org/TR/wai-aria-1.2/#dfn-attribute) present:
    - Follow the guidance in the [Fallback values for missing required attributes](https://www.w3.org/TR/wai-aria-1.2/#authorErrorDefaultValuesTable) table below, if applicable.
    - Otherwise, treat as false.
  - Treat any other value as true.
- Otherwise, ignore the value and treat the property as not present.

Note

In UIA, the user agent might leave the corresponding property set to "unsupported."

User agents *MUST NOT* expose WAI-ARIA attributes that reference unresolved IDs. For example:

- When the state or property has only one ID reference that cannot be resolved, treat as if the state or property is not present.
- When the state or property has a list of ID references, ignore any that can't be resolved. If none in the list can be resolved, treat as if the state or property is not present.

User Agents *MUST NOT* expose [`aria-roledescription`](https://www.w3.org/TR/wai-aria-1.2/#aria-roledescription) when:

- The element it is applied to has an invalid WAI-ARIA role, or
- The element does not have an implicit WAI-ARIA role

If a required WAI-ARIA attribute for a given role is missing, user agents *SHOULD* process the attribute as if the values given in the following table were provided.

| WAI-ARIA role | Required Attribute | Fallback value |
| --- | --- | --- |
| [`checkbox`](https://www.w3.org/TR/wai-aria-1.2/#checkbox) | [`aria-checked`](https://www.w3.org/TR/wai-aria-1.2/#aria-checked) | `false` |
| [`combobox`](https://www.w3.org/TR/wai-aria-1.2/#combobox) | [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) | no mapping |
| [`combobox`](https://www.w3.org/TR/wai-aria-1.2/#combobox) | [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.2/#aria-expanded) | `false` |
| [`heading`](https://www.w3.org/TR/wai-aria-1.2/#heading) | [`aria-level`](https://www.w3.org/TR/wai-aria-1.2/#aria-level) | `2` |
| [`menuitemcheckbox`](https://www.w3.org/TR/wai-aria-1.2/#menuitemcheckbox) | [`aria-checked`](https://www.w3.org/TR/wai-aria-1.2/#aria-checked) | `false` |
| [`menuitemradio`](https://www.w3.org/TR/wai-aria-1.2/#menuitemradio) | [`aria-checked`](https://www.w3.org/TR/wai-aria-1.2/#aria-checked) | `false` |
| [`radio`](https://www.w3.org/TR/wai-aria-1.2/#radio) | [`aria-checked`](https://www.w3.org/TR/wai-aria-1.2/#aria-checked) | `false` |
| [`scrollbar`](https://www.w3.org/TR/wai-aria-1.2/#scrollbar) | [`aria-controls`](https://www.w3.org/TR/wai-aria-1.2/#aria-controls) | no mapping |
| [`scrollbar`](https://www.w3.org/TR/wai-aria-1.2/#scrollbar) | [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuenow) | If missing or not a [number](https://www.w3.org/TR/wai-aria-1.2/#valuetype_number),`(aria-valuemax - aria-valuemin) / 2`. If present but less than `aria-valuemin`, the value of `aria-valuemin`. If present but greater than `aria-valuemax`, the value of `aria-valuemax`. |
| [`separator`](https://www.w3.org/TR/wai-aria-1.2/#separator) (if focusable) | [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuenow) | If missing or not a [number](https://www.w3.org/TR/wai-aria-1.2/#valuetype_number),`(aria-valuemax - aria-valuemin) / 2`. If present but less than `aria-valuemin`, the value of `aria-valuemin`. If present but greater than `aria-valuemax`, the value of `aria-valuemax`. |
| [`slider`](https://www.w3.org/TR/wai-aria-1.2/#slider) | [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuenow) | If missing or not a [number](https://www.w3.org/TR/wai-aria-1.2/#valuetype_number),`(aria-valuemax - aria-valuemin) / 2`. If present but less than `aria-valuemin`, the value of `aria-valuemin`. If present but greater than `aria-valuemax`, the value of `aria-valuemax`. |
| [`switch`](https://www.w3.org/TR/wai-aria-1.2/#switch) | [`aria-checked`](https://www.w3.org/TR/wai-aria-1.2/#aria-checked) | `false` |
| [`meter`](https://www.w3.org/TR/wai-aria-1.2/#meter) | [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.2/#aria-valuenow) | A value matching the implicit or explicitly set `aria-valuemin`. |

Note

Implicit Values for non-required states and properties appear in the characteristics table for each role. These are not considered fallback values so are not included here.
