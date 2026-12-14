<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/link/ -->

# Link Pattern

## About This Pattern

A [link](https://www.w3.org/WAI/ARIA/apg/patterns/link/#link) widget provides an interactive reference to a resource. The target resource can be either external or local, i.e., either outside or within the current page or application.

### note

Authors are strongly encouraged to use a native host language link element, such as an HTML `<A>` element with an `href` attribute. As with other WAI-ARIA widget roles, applying the link role to an element will not cause browsers to enhance the element with standard link behaviors, such as navigation to the link target or context menu actions. When using the `link` role, providing these features of the element is the author's responsibility.

## Examples

[Link Examples](https://www.w3.org/WAI/ARIA/apg/patterns/link/examples/link.html): Link widgets constructed from HTML `span` and `img` elements.

## Keyboard Interaction

- `Enter`: Executes the link and moves focus to the link target.
- `Shift` + `F10` (Optional): Opens a context menu for the link.

## WAI-ARIA Roles, States, and Properties

The element containing the link text or graphic has role of [link](https://www.w3.org/WAI/ARIA/apg/patterns/link/#link).

---

## Pattern Examples

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/link/examples/link/ -->

### Link Examples

#### About This Example

The examples below demonstrate three variations of the [Link Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/link-pattern.html). The link pattern is used when it is necessary for elements other than the HTML `a` element to have link behaviors.

**Note:** Use the HTML `a` element to create links whenever possible. Browsers provide valuable functionality for native HTML links, e.g., open the target in a new window and copy the target URL to the system clipboard.

#### Examples

| Number | Description | Link |
| --- | --- | --- |
| 1 | `span` element with text content. | W3C website |
| 2 | `img` element with `alt` attribute. | [Image: W3C Website] |
| 3 | CSS `:before` content property on a `span` element. |  |

#### Keyboard Support

| Key | Function |
| --- | --- |
| `enter` | Activates the link. |

#### Role, Property, State, and Tabindex Attributes

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `link` |  | `span` `img` | Examples 1 and 3: Identifies the `span` element as a `link`. Example 2: Identifies the `img` element as a `link`. |
|  | `tabindex="0"` | `span`, `img` | Includes the link element in the page tab sequence. |
|  | `alt` | `img` | Example 2: Defines the accessible name of the link. |
|  | `aria-label` | `span` | Example 3: Defines the accessible name of the link. |

#### Assistive Technology Support

[Learn how to interpret and use assistive technology support data](https://www.w3.org/WAI/ARIA/about/at-support-tables/at-support-tables.html)

##### Example 1: Link on a `span` Element with Text Content

##### Example 2: Link on an `img` Element with `alt` Attribute

##### Example 3: Link on a `span` Element with CSS `:before` Content Property

#### JavaScript and CSS Source Code

- CSS: [link.css](https://www.w3.org/WAI/ARIA/apg/patterns/link/css/link.css)
- JavaScript: [link.js](https://www.w3.org/WAI/ARIA/apg/patterns/link/js/link.js)

#### HTML Source Code

##### Link 1

To copy the following HTML code, please open it in CodePen.

```

```

##### Link 2

To copy the following HTML code, please open it in CodePen.

```

```

##### Link 3

To copy the following HTML code, please open it in CodePen.

```

```
