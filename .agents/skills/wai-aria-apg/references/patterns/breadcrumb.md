<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/breadcrumb/ -->

# Breadcrumb Pattern

## About This Pattern

A breadcrumb trail consists of a list of links to the parent pages of the current page in hierarchical order. It helps users find their place within a website or web application. Breadcrumbs are often placed horizontally before a page's main content.

## Example

[Breadcrumb design pattern example](https://www.w3.org/WAI/ARIA/apg/patterns/breadcrumb/examples/breadcrumb.html)

## Keyboard Interaction

Not applicable.

## WAI-ARIA Roles, States, and Properties

- Breadcrumb trail is contained within a navigation landmark region.
- The landmark region is labelled via [aria-label](https://www.w3.org/WAI/ARIA/apg/patterns/breadcrumb/#aria-label) or [aria-labelledby](https://www.w3.org/WAI/ARIA/apg/patterns/breadcrumb/#aria-labelledby).
- The link to the current page has [aria-current](https://www.w3.org/WAI/ARIA/apg/patterns/breadcrumb/#aria-current) set to `page`. If the element representing the current page is not a link, aria-current is optional.

---

## Pattern Examples

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/breadcrumb/examples/breadcrumb/ -->

### Breadcrumb Example

#### About This Example

The following example demonstrates the [Breadcrumb Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/breadcrumb-pattern.html).

#### Example

[WAI-ARIA Authoring Practices Guide (APG)](https://www.w3.org/WAI/ARIA/apg-home.html) [Patterns](https://www.w3.org/WAI/ARIA/apg/patterns.html) [Breadcrumb Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/breadcrumb-pattern.html) [Breadcrumb Example](https://www.w3.org/WAI/ARIA/apg/patterns/breadcrumb/breadcrumb.html)

#### Accessibility Features

- The set of links is structured using an ordered list .
- A `nav` element labeled Breadcrumb identifies the structure as a breadcrumb trail and makes it a navigation landmark so that it is easy to locate.
- To prevent screen reader announcement of the visual separators between links, they are added via CSS:
  - The separators are part of the visual presentation that signifies the breadcrumb trail, which is already semantically represented by the `nav` element with its label of Breadcrumb. So, using a display technique that is not represented in the accessibility tree used by screen readers prevents redundant and potentially distracting verbosity.
  - Each link has a border on one side that is skewed with the CSS’ `transform` property so it resembles a slash.

#### Keyboard Support

No keyboard interaction needed.

#### Role, Property, State, and Tabindex Attributes

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
|  | `aria-label=Breadcrumb` | `nav` | Provides a label that describes the type of navigation provided in the `nav` element. |
|  | `aria-current=page` | `a` | Applied to the last link in the set to indicate that it represents the current page. |

#### JavaScript and CSS Source Code

- CSS: [breadcrumb.css](https://www.w3.org/WAI/ARIA/apg/patterns/breadcrumb/css/breadcrumb.css)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```
