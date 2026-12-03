## 9. Handling Author Errors

### 9.1 Roles

User agents are expected to perform validation of WAI-ARIA [roles](https://www.w3.org/TR/wai-aria-1.3/#dfn-role).

As stated in the [Definition of Roles](https://www.w3.org/TR/wai-aria-1.3/#role_definitions) section, it is considered an authoring error to use [abstract roles](https://www.w3.org/TR/wai-aria-1.3/#abstract_roles) in content. User agents *MUST NOT* map abstract roles via the standard role mechanism of the accessibility API.

If the `role` attribute contains no tokens matching the name of a non-abstract WAI-ARIA role, the user agent *MUST* treat the element as if no [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) had been provided. For example, `<table role="foo">` should be exposed in the same way as `<table>` and `<input type="text" role="structure">` in the same way as `<input type="text">`.

Certain landmark roles require names from authors. In situations where an author has not specified names for these landmarks, it is considered an authoring error. The user agent *MUST* treat such elements as if no [role](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) had been provided. If a valid fallback role had been specified, or if the element had an implicit ARIA role, then user agents would continue to expose that role, instead. Instances of such roles are as follows:

- [`form`](https://www.w3.org/TR/wai-aria-1.3/#form)
- [`region`](https://www.w3.org/TR/wai-aria-1.3/#region)

### 9.2 States and Properties

In general, [user agents](https://infra.spec.whatwg.org/#user-agent) do not do much validation of WAI-ARIA [properties](https://www.w3.org/TR/wai-aria-1.3/#dfn-property). User agents *MAY* do some minor validation on request and enforce things like [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.3/#aria-posinset) being within 1 and [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.3/#aria-setsize), inclusive. User agents are not responsible for logical validation, such as the following:

1. Circular references created by relations, such as specifying that two [elements](https://dom.spec.whatwg.org/#concept-element) own each other.
2. Correct usage with regard to DOM tree structure, such as an [element](https://dom.spec.whatwg.org/#concept-element) being owned by more than one other element.
3. Elements with WAI-ARIA [roles](https://www.w3.org/TR/wai-aria-1.3/#dfn-role) correctly implement the behavior of the specified role. For example, user agents do not verify that an element with a role of [`checkbox`](https://www.w3.org/TR/wai-aria-1.3/#checkbox) actually behaves like a checkbox.
4. Elements that do not correctly observe required child / parent role relationships or that appear elsewhere than in their required parent.
5. Determining whether [`aria-activedescendant`](https://www.w3.org/TR/wai-aria-1.3/#aria-activedescendant) actually points to an [accessibility descendant](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-descendant) of the container widget.
6. Determining implicit values of [`aria-setsize`](https://www.w3.org/TR/wai-aria-1.3/#aria-setsize) and [`aria-posinset`](https://www.w3.org/TR/wai-aria-1.3/#aria-posinset) when they are specified on some but not all the elements of the set.

If the author specifies a non-numeric value for a decimal or integer value type, the user agent *SHOULD* do the following:

- When asked for the string version of the property, return the string if specified by the author.
- When asked for the numeric version:
  - Follow the guidance in the [Fallback values for missing required attributes](https://www.w3.org/TR/wai-aria-1.3/#authorErrorDefaultValuesTable) table below, if applicable.
  - Otherwise, return a fallback value of 0.0 for decimal value types and 0 for integer value types.

If a WAI-ARIA property contains an unknown or disallowed value, the user agent *SHOULD* expose to platform [accessibility APIs](https://www.w3.org/TR/wai-aria-1.3/#dfn-accessibility-api) as follows:

- When exposing as a platform accessibility API attribute, expose the unknown value — do not vet it against possible values.
- When exposing as a platform API Boolean state:
  - For values of "" (empty string), "undefined" or no [attribute](https://dom.spec.whatwg.org/#concept-attribute) present:
    - Follow the guidance in the [Fallback values for missing required attributes](https://www.w3.org/TR/wai-aria-1.3/#authorErrorDefaultValuesTable) table below, if applicable.
    - Otherwise, treat as false.
  - Treat any other value as true.
- Otherwise, ignore the value and treat the property as not present.

Note

In UIA, the user agent might leave the corresponding property set to "unsupported."

User agents *MUST NOT* expose WAI-ARIA attributes that reference unresolved IDs. For example:

- When the state or property has only one ID reference that cannot be resolved, treat as if the state or property is not present.
- When the state or property has a list of ID references, ignore any that can't be resolved. If none in the list can be resolved, treat as if the state or property is not present.

If a required WAI-ARIA attribute for a given role is missing, user agents *SHOULD* process the attribute as if the values given in the following table were provided.

| WAI-ARIA role | Required Attribute | Fallback value |
| --- | --- | --- |
| [`checkbox`](https://www.w3.org/TR/wai-aria-1.3/#checkbox) | [`aria-checked`](https://www.w3.org/TR/wai-aria-1.3/#aria-checked) | `false` |
| [`combobox`](https://www.w3.org/TR/wai-aria-1.3/#combobox) | [`aria-expanded`](https://www.w3.org/TR/wai-aria-1.3/#aria-expanded) | `false` |
| [`heading`](https://www.w3.org/TR/wai-aria-1.3/#heading) | [`aria-level`](https://www.w3.org/TR/wai-aria-1.3/#aria-level) | `2` |
| [`menuitemcheckbox`](https://www.w3.org/TR/wai-aria-1.3/#menuitemcheckbox) | [`aria-checked`](https://www.w3.org/TR/wai-aria-1.3/#aria-checked) | `false` |
| [`menuitemradio`](https://www.w3.org/TR/wai-aria-1.3/#menuitemradio) | [`aria-checked`](https://www.w3.org/TR/wai-aria-1.3/#aria-checked) | `false` |
| [`radio`](https://www.w3.org/TR/wai-aria-1.3/#radio) | [`aria-checked`](https://www.w3.org/TR/wai-aria-1.3/#aria-checked) | `false` |
| [`scrollbar`](https://www.w3.org/TR/wai-aria-1.3/#scrollbar) | [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuenow) | If missing or not a [number](https://www.w3.org/TR/wai-aria-1.3/#valuetype_number),`(aria-valuemax - aria-valuemin) / 2`. If present but less than `aria-valuemin`, the value of `aria-valuemin`. If present but greater than `aria-valuemax`, the value of `aria-valuemax`. |
| [`separator`](https://www.w3.org/TR/wai-aria-1.3/#separator) (if focusable) | [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuenow) | If missing or not a [number](https://www.w3.org/TR/wai-aria-1.3/#valuetype_number),`(aria-valuemax - aria-valuemin) / 2`. If present but less than `aria-valuemin`, the value of `aria-valuemin`. If present but greater than `aria-valuemax`, the value of `aria-valuemax`. |
| [`slider`](https://www.w3.org/TR/wai-aria-1.3/#slider) | [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuenow) | If missing or not a [number](https://www.w3.org/TR/wai-aria-1.3/#valuetype_number),`(aria-valuemax - aria-valuemin) / 2`. If present but less than `aria-valuemin`, the value of `aria-valuemin`. If present but greater than `aria-valuemax`, the value of `aria-valuemax`. |
| [`switch`](https://www.w3.org/TR/wai-aria-1.3/#switch) | [`aria-checked`](https://www.w3.org/TR/wai-aria-1.3/#aria-checked) | `false` |
| [`meter`](https://www.w3.org/TR/wai-aria-1.3/#meter) | [`aria-valuenow`](https://www.w3.org/TR/wai-aria-1.3/#aria-valuenow) | A value matching the implicit or explicitly set `aria-valuemin`. |

Note

Implicit values for non-required states and properties appear in the characteristics table for each role. These are not considered fallback values so are not included here.

### 9.3 Presentational Roles Conflict Resolution

There are a number of ways presentational role conflicts are resolved.

User agents *MUST NOT* expose [elements](https://dom.spec.whatwg.org/#concept-element) having explicit or inherited presentational role in the accessibility tree, with these exceptions:

- If an element is [focusable](https://www.w3.org/TR/wai-aria-1.3/#dfn-focusable), user agents *MUST* ignore the [`none`](https://www.w3.org/TR/wai-aria-1.3/#none)/[`presentation`](https://www.w3.org/TR/wai-aria-1.3/#presentation) role and expose the element with its implicit role, in order to ensure that the element is [operable](https://www.w3.org/TR/wai-aria-1.3/#dfn-operable).
- If an [allowed accessibility child](https://www.w3.org/TR/wai-aria-1.3/#mustContain) has an explicit non-presentational role, user agents *MUST* ignore an inherited presentational role and expose the element with its explicit role. If the action of exposing the explicit role causes the accessibility tree to be malformed, the expected results are undefined.
- If an element has [global](https://www.w3.org/TR/wai-aria-1.3/#dfn-global) WAI-ARIA states or properties, user agents *MUST* ignore the [`none`](https://www.w3.org/TR/wai-aria-1.3/#none)/[`presentation`](https://www.w3.org/TR/wai-aria-1.3/#presentation) role and instead expose the element's implicit role. However, if an element has only non-global, role-specific WAI-ARIA states or properties, the element *MUST NOT* be exposed unless the presentational role is inherited and an explicit non-presentational role is applied.

Note

Some [global](https://www.w3.org/TR/wai-aria-1.3/#dfn-global) WAI-ARIA states and properties are [prohibited](https://www.w3.org/TR/wai-aria-1.3/#dfn-prohibited) on certain roles. These states and properties are still considered global for the purposes of Presentational Role Conflict resolution.

For example, [`aria-describedby`](https://www.w3.org/TR/wai-aria-1.3/#aria-describedby) is a global attribute and would always be applied; [`aria-level`](https://www.w3.org/TR/wai-aria-1.3/#aria-level) is not a global attribute and would therefore only apply if the element was not in a presentational state.

```
<!-- 1. [role="none"] is ignored due to the global aria-describedby property. -->
<h1 role="none" aria-describedby="comment-1"> Sample Content </h1>
<!-- 2. [role="none"] negates both the implicit 'heading' and the non-global aria-level. -->
<h1 role="none" aria-level="2"> Sample Content </h1>
```

Authors *MUST NOT* use [`presentation`](https://www.w3.org/TR/wai-aria-1.3/#presentation) and [`none`](https://www.w3.org/TR/wai-aria-1.3/#none) on elements where user agents will ignore that role because it conflicts with one of the above items.
