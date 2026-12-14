<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/accordion/ -->

# Accordion Pattern (Sections With Show/Hide Functionality)

## About This Pattern

An accordion is a vertically stacked set of interactive headings that each contain a title, content snippet, or thumbnail representing a section of content. The headings function as controls that enable users to reveal or hide their associated sections of content. Accordions are commonly used to reduce the need to scroll when presenting multiple sections of content on a single page.

Terms for understanding accordions include:

- **Accordion Header:**
  Label for or thumbnail representing a section of content that also serves as a control for showing, and in some implementations, hiding the section of content.
- **Accordion Panel:**
  Section of content associated with an accordion header.

In some accordions, there are additional elements that are always visible adjacent to the accordion header. For instance, a menubutton may accompany each accordion header to provide access to actions that apply to that section. And, in some cases, a snippet of the hidden content may also be visually persistent.

## Example

[Accordion Example](https://www.w3.org/WAI/ARIA/apg/patterns/accordion/examples/accordion.html): demonstrates using an accordion to divide a form into three expandable sections.

## Keyboard Interaction

- `Enter` or `Space`:
  - When focus is on the accordion header for a collapsed panel, expands the associated panel. If the implementation allows only one panel to be expanded, and if another panel is expanded, collapses that panel.
  - When focus is on the accordion header for an expanded panel, collapses the panel if the implementation supports collapsing. Some implementations require one panel to be expanded at all times and allow only one panel to be expanded; so, they do not support a collapse function.
- `Tab`: Moves focus to the next focusable element; all focusable elements in the accordion are included in the page `Tab` sequence.
- `Shift` + `Tab`: Moves focus to the previous focusable element; all focusable elements in the accordion are included in the page `Tab` sequence.

## WAI-ARIA Roles, States, and Properties

- The title of each accordion header is contained in an element with role [button](https://www.w3.org/WAI/ARIA/apg/patterns/accordion/#button).
- Each accordion header `button` is wrapped in an element with role [heading](https://www.w3.org/WAI/ARIA/apg/patterns/accordion/#heading) that has a value set for [aria-level](https://www.w3.org/WAI/ARIA/apg/patterns/accordion/#aria-level) that is appropriate for the information architecture of the page.
  - If the native host language has an element with an implicit `heading` and `aria-level`, such as an HTML heading tag, a native host language element may be used.
  - The `button` element is the only element inside the `heading` element. That is, if there are other visually persistent elements, they are not included inside the `heading` element.
- If the accordion panel associated with an accordion header is visible, the header `button` element has [aria-expanded](https://www.w3.org/WAI/ARIA/apg/patterns/accordion/#aria-expanded) set to `true`. If the panel is not visible, [aria-expanded](https://www.w3.org/WAI/ARIA/apg/patterns/accordion/#aria-expanded) is set to `false`.
- The accordion header `button` element has [aria-controls](https://www.w3.org/WAI/ARIA/apg/patterns/accordion/#aria-controls) set to the ID of the element containing the accordion panel content.
- If the accordion panel associated with an accordion header is visible, and if the accordion does not permit the panel to be collapsed, the header `button` element has [aria-disabled](https://www.w3.org/WAI/ARIA/apg/patterns/accordion/#aria-disabled) set to `true`.
- Optionally, each element that serves as a container for panel content has role [region](https://www.w3.org/WAI/ARIA/apg/patterns/accordion/#region) and [aria-labelledby](https://www.w3.org/WAI/ARIA/apg/patterns/accordion/#aria-labelledby) with a value that refers to the button that controls display of the panel.
  - Avoid using the `region` role in circumstances that create landmark region proliferation, e.g., in an accordion that contains more than approximately 6 panels that can be expanded at the same time.
  - Role `region` is especially helpful to the perception of structure by screen reader users when panels contain heading elements or a nested accordion.

---

## Pattern Examples

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/accordion/examples/accordion/ -->

### Accordion Example

#### About This Example

The below example section contains a simple personal information input form divided into 3 sections that demonstrates the [Accordion Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/accordion-pattern.html).

#### Example

##### Personal Information

Name*: Email*: Phone: Extension: Country: City/Province:

##### Billing Address

Address 1: Address 2: City: State: Zip Code:

##### Shipping Address

Address 1: Address 2: City: State: Zip Code:

#### Keyboard Support

| Key | Function |
| --- | --- |
| `Space` or `Enter` | When focus is on the accordion header of a collapsed section, expands the section. |
| `Tab` | Moves focus to the next focusable element. All focusable elements in the accordion are included in the page `Tab` sequence. |
| `Shift` + `Tab` | Moves focus to the previous focusable element. All focusable elements in the accordion are included in the page `Tab` sequence. |

#### Role, Property, State, and Tabindex Attributes

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
|  |  | `h3` | Element that serves as an accordion header. Each accordion header element contains a button that controls the visibility of its content panel. The example uses heading level 3 so it fits correctly within the outline of the page; the example is contained in a section titled with a level 2 heading. |
|  | `aria-expanded="true"` | `button` | Set to `true` when the Accordion panel is expanded, otherwise set to `false`. |
|  | `aria-controls="ID"` | `button` | Points to the ID of the panel which the header controls. |
| `region` |  | `div` | Creates a landmark region that contains the currently expanded accordion panel. |
|  | `aria-labelledby="IDREF"` | `div` | Defines the accessible name for the `region` element. References the accordion header button that expands and collapses the region. `region` elements are required to have an accessible name to be identified as a landmark. |

#### Assistive Technology Support

[Learn how to interpret and use assistive technology support data](https://www.w3.org/WAI/ARIA/about/at-support-tables/at-support-tables.html)

#### JavaScript and CSS Source Code

- CSS: [accordion.css](https://www.w3.org/WAI/ARIA/apg/patterns/accordion/css/accordion.css)
- JavaScript: [accordion.js](https://www.w3.org/WAI/ARIA/apg/patterns/accordion/js/accordion.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```
