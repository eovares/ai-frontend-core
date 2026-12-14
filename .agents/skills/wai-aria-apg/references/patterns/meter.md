<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/meter/ -->

# Meter Pattern

## About This Pattern

A [meter](https://www.w3.org/WAI/ARIA/apg/patterns/meter/#meter) is a graphical display of a numeric value that varies within a defined range. For example, a meter could be used to depict a device's current battery percentage or a car's fuel level.

### Note

- A `meter` should not be used to represent a value like the current world population since it does not have a meaningful maximum limit.
- The `meter` should not be used to indicate progress, such as loading or percent completion of a task. To communicate progress, use the [progressbar](https://www.w3.org/WAI/ARIA/apg/patterns/meter/#progressbar) role instead.

## Example

[Meter Example](https://www.w3.org/WAI/ARIA/apg/patterns/meter/examples/meter.html)

## Keyboard Interaction

Not applicable.

## WAI-ARIA Roles, States, and Properties

- The element serving as the meter has a role of [meter](https://www.w3.org/WAI/ARIA/apg/patterns/meter/#meter).
- The meter has [aria-valuenow](https://www.w3.org/WAI/ARIA/apg/patterns/meter/#aria-valuenow) set to a decimal value between `aria-valuemin` and `aria-valuemax` representing the current value of the meter.
- The meter has [aria-valuemin](https://www.w3.org/WAI/ARIA/apg/patterns/meter/#aria-valuemin) set to a decimal value less than `aria-valuemax`.
- The meter has [aria-valuemax](https://www.w3.org/WAI/ARIA/apg/patterns/meter/#aria-valuemax) set to a decimal value greater than `aria-valuemin`.
- Assistive technologies often present `aria-valuenow` as a percentage. If conveying the value of the meter only in terms of a percentage would not be user friendly, the [aria-valuetext](https://www.w3.org/WAI/ARIA/apg/patterns/meter/#aria-valuetext) property is set to a string that makes the meter value understandable. For example, a battery meter value might be conveyed as `aria-valuetext="50% (6 hours) remaining"`.
- If the meter has a visible label, it is referenced by [aria-labelledby](https://www.w3.org/WAI/ARIA/apg/patterns/meter/#aria-labelledby) on the element with role `meter`. Otherwise, the element with role `meter` has a label provided by [aria-label](https://www.w3.org/WAI/ARIA/apg/patterns/meter/#aria-label).

---

## Pattern Examples

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/meter/examples/meter/ -->

### Meter Example

#### About This Example

The following example of a CPU meter demonstrates the [Meter Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/meter-pattern.html).

#### Example

The value of this meter changes every 5 seconds. Use the pause button to stop changes.

##### Central Processing Unit (CPU) Usage

Pause Updates

#### Keyboard Support

Not applicable.

#### Role, Property, State, and Tabindex Attributes

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `meter` |  | `div` | Identifies the element as a `meter`. |
|  | `aria-valuemin="NUMBER"` | `div` | Specifies the minimum value the meter can have. |
|  | `aria-valuemax="NUMBER"` | `div` | Specifies the maximum value the meter can have. |
|  | `aria-valuenow="NUMBER"` | `div` | Specifies the current value of the meter. |
|  | `aria-labelledby` | `div` | Identifies the element that provides the accessible name of the `meter`. |

#### JavaScript and CSS Source Code

- CSS: [meter.css](https://www.w3.org/WAI/ARIA/apg/patterns/meter/css/meter.css)
- JavaScript: [meter.js](https://www.w3.org/WAI/ARIA/apg/patterns/meter/js/meter.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```
