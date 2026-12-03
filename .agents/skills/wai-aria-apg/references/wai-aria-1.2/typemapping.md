## A. Mapping WAI-ARIA Value types to languages

*This section is non-normative.*

Note

The HTML column of the table below is advisory. Guidance on use of WAI-ARIA state and properties in HTML is provided in [Allowed ARIA roles, states and properties](https://www.w3.org/TR/html-aria/#document-conformance-requirements-for-use-of-aria-attributes-in-html) ([[HTML-ARIA](https://www.w3.org/TR/wai-aria-1.2/#bib-html-aria)].

Note

The suggested mappings for true/false values in HTML use [Keyword and enumerated attributes](https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#keywords-and-enumerated-attributes) with allowed values of `true` and `false`, instead of using the HTML boolean value type.

The table below provides recommended mappings between WAI-ARIA state and property types and attribute types from [[HTML](https://www.w3.org/TR/wai-aria-1.2/#bib-html)], [XML Schema Datatypes](https://www.w3.org/TR/xmlschema11-2/) [[XMLSCHEMA11-2](https://www.w3.org/TR/wai-aria-1.2/#bib-xmlschema11-2)], [[SVG2](https://www.w3.org/TR/wai-aria-1.2/#bib-svg2)], and SGML.

Languages not listed below might have appropriate value types defined in the language. If they do not, we recommend XML Schema Datatypes for general purpose XML languages. Documents using DTDs instead of schemas will not be able to validate automatically and require additional processing on WAI-ARIA attributes.

| WAI-ARIA type | HTML | XML Schema |
| --- | --- | --- |
| true/false | [Keyword and enumerated attributes](https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#keywords-and-enumerated-attributes) with allowed values of "true" and "false" | [boolean](https://www.w3.org/TR/xmlschema11-2/#boolean) |
| true/false/undefined | [Keyword and enumerated attributes](https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#keywords-and-enumerated-attributes) with allowed values of `true`, `false`, and `undefined` | [NMTOKEN](https://www.w3.org/TR/xmlschema11-2/#NMTOKEN) with an [enumeration constraint](https://www.w3.org/TR/xmlschema11-2/#NMTOKEN) allowing values of `true`, `false`, and `undefined` |
| tristate | [Keyword and enumerated attributes](https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#keywords-and-enumerated-attributes) with allowed values of "true", "false", and "mixed" | [NMTOKEN](https://www.w3.org/TR/xmlschema11-2/#NMTOKEN) with an [enumeration constraint](https://www.w3.org/TR/xmlschema11-2/#NMTOKEN) allowing values of "true", "false", and "mixed" |
| number | [Floating-point numbers](https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#floating-point-numbers) | [decimal](https://www.w3.org/TR/xmlschema11-2/#decimal) |
| integer | [Non-negative integer](https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#floating-point-numbers) | [integer](https://www.w3.org/TR/xmlschema11-2/#integer) |
| token | [Keyword and enumerated attributes](https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#keywords-and-enumerated-attributes) | [NMTOKEN](https://www.w3.org/TR/xmlschema11-2/#NMTOKEN) with an [enumeration constraint](https://www.w3.org/TR/xmlschema11-2/#NMTOKEN) allowing values listed in the state or property definition |
| token list | [Space-separated tokens](https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#space-separated-tokens) | [NMTOKENS](https://www.w3.org/TR/xmlschema11-2/#NMTOKENS) with an [enumeration constraint](https://www.w3.org/TR/xmlschema11-2/#NMTOKEN) allowing values listed in the state or property definition |
| ID reference | The value of a defined [id attribute](https://html.spec.whatwg.org/multipage/dom.html#the-id-attribute) on another element | [IDREF](https://www.w3.org/TR/xmlschema11-2/#IDREF) |
| ID reference list | The value of one or more defined [id attributes](https://html.spec.whatwg.org/multipage/dom.html#the-id-attribute) on other element(s), represented as [Space-separated tokens](https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#space-separated-tokens) | [IDREFS](https://www.w3.org/TR/xmlschema11-2/#IDREFS) |
| string | No value constraints | [string](https://www.w3.org/TR/xmlschema11-2/#string) |
