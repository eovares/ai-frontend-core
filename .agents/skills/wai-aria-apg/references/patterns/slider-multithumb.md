<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/slider-multithumb/ -->

# Slider (Multi-Thumb) Pattern

## About This Pattern

A multi-thumb slider implements the [Slider Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/slider/slider-pattern.html) but includes two or more thumbs, often on a single rail. Each thumb sets one of the values in a group of related values. For example, in a product search, a two-thumb slider could be used to enable users to set the minimum and maximum price limits for the search. In many two-thumb sliders, the thumbs are not allowed to pass one another, such as when the slider sets the minimum and maximum values for a range. For example, in a price range selector, the maximum value of the thumb that sets the lower end of the range is limited by the current value of the thumb that sets the upper end of the range. Conversely, the minimum value of the upper end thumb is limited by the current value of the lower end thumb. However, in some multi-thumb sliders, each thumb sets a value that does not depend on the other thumb values.

### Warning

Some users of touch-based assistive technologies may experience difficulty utilizing widgets that implement this slider pattern because the gestures their assistive technology provides for operating sliders may not yet generate the necessary output. To change the slider value, touch-based assistive technologies need to respond to user gestures for increasing and decreasing the value by synthesizing key events. This is a new convention that may not be fully implemented by some assistive technologies. Authors should fully test slider widgets using assistive technologies on devices where touch is a primary input mechanism before considering incorporation into production systems.

## Example

[Horizontal Multi-Thumb Slider Example](https://www.w3.org/WAI/ARIA/apg/patterns/slider-multithumb/examples/slider-multithumb.html): Demonstrates a two-thumb slider for picking a price range for a hotel reservation.

## Keyboard Interaction

- Each thumb is in the page tab sequence and has the keyboard interactions described in the [Slider Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/slider/slider-pattern.html#keyboard_interaction).
- The tab order remains constant regardless of thumb value and visual position within the slider. For example, if the value of a thumb changes such that it moves past one of the other thumbs, the tab order does not change.

## WAI-ARIA Roles, States, and Properties

- Each element serving as a focusable slider thumb has role [slider](https://www.w3.org/WAI/ARIA/apg/patterns/slider-multithumb/#slider).
- Each slider element has the [aria-valuenow](https://www.w3.org/WAI/ARIA/apg/patterns/slider-multithumb/#aria-valuenow) property set to a decimal value representing the current value of the slider.
- Each slider element has the [aria-valuemin](https://www.w3.org/WAI/ARIA/apg/patterns/slider-multithumb/#aria-valuemin) property set to a decimal value representing the minimum allowed value of the slider.
- Each slider element has the [aria-valuemax](https://www.w3.org/WAI/ARIA/apg/patterns/slider-multithumb/#aria-valuemax) property set to a decimal value representing the maximum allowed value of the slider.
- When the range (e.g. minimum and/or maximum value) of another slider is dependent on the current value of a slider, the values of [aria-valuemin](https://www.w3.org/WAI/ARIA/apg/patterns/slider-multithumb/#aria-valuemin) or [aria-valuemax](https://www.w3.org/WAI/ARIA/apg/patterns/slider-multithumb/#aria-valuemax) of the dependent sliders are updated when the value changes.
- If a value of `aria-valuenow` is not user-friendly, e.g., the day of the week is represented by a number, the [aria-valuetext](https://www.w3.org/WAI/ARIA/apg/patterns/slider-multithumb/#aria-valuetext) property is set to a string that makes the slider value understandable, e.g., "Monday".
- If a slider has a visible label, it is referenced by [aria-labelledby](https://www.w3.org/WAI/ARIA/apg/patterns/slider-multithumb/#aria-labelledby) on the slider element. Otherwise, the slider element has a label provided by [aria-label](https://www.w3.org/WAI/ARIA/apg/patterns/slider-multithumb/#aria-label).
- If a slider is vertically oriented, it has [aria-orientation](https://www.w3.org/WAI/ARIA/apg/patterns/slider-multithumb/#aria-orientation) set to `vertical`. The default value of `aria-orientation` for a slider is `horizontal`.

---

## Pattern Examples

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/slider-multithumb/examples/slider-multithumb/ -->

### Horizontal Multi-Thumb Slider Example

#### About This Example

##### Warning!

Some users of touch-based assistive technologies may experience difficulty utilizing widgets that implement this slider pattern because the gestures their assistive technology provides for operating sliders may not yet generate the necessary output. To change the slider value, touch-based assistive technologies need to respond to user gestures for increasing and decreasing the value by synthesizing key events. This is a new convention that may not be fully implemented by some assistive technologies. Authors should fully test slider widgets using assistive technologies on devices where touch is a primary input mechanism before considering incorporation into production systems.

The following example of the [Multi-Thumb Slider Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/slider-multithumb-pattern.html) demonstrates an input for setting a pair of values that represent a range. This example enables users to specify a price range for a hotel reservation by moving the two arrows (thumbs) that represent the minimum and maximum price.

Similar examples include:

- [Color Viewer Slider Example](https://www.w3.org/WAI/ARIA/apg/slider/examples/slider-color-viewer.html): Basic horizontal sliders that illustrate setting numeric values for a color picker.
- [Vertical Temperature Slider Example](https://www.w3.org/WAI/ARIA/apg/slider/examples/slider-temperature.html): Demonstrates using `aria-orientation` to specify vertical orientation and `aria-valuetext` to communicate unit of measure for a temperature input.
- [Rating Slider Example](https://www.w3.org/WAI/ARIA/apg/slider/examples/slider-rating.html): Horizontal slider that demonstrates using `aria-valuetext` to communicate current and maximum value of a rating input for a five star rating scale.
- [Media Seek Slider Example](https://www.w3.org/WAI/ARIA/apg/slider/examples/slider-seek.html): Horizontal slider that demonstrates using `aria-valuetext` to communicate current and maximum values of time in media to make the values easy to understand for assistive technology users by converting the total number of seconds to minutes and seconds.

#### Example

##### Hotel Price Range (in USD)

#### Accessibility Features

- The display of the slider's current value remains adjacent to the thumb as the thumb is moved, so people with a small field of view (e.g., due to magnification) can easily see the value while focusing on the thumb as they move it.
- To highlight the interactive nature of the thumb, the focus ring is drawn around the thumb and the value.
- To ensure the borders of the slider rail, thumb and focus ring have sufficient contrast with the background when high contrast settings invert colors, the color of the borders are synchronized with the color of the text content. For example, the color of the focus ring border is set to match the foreground color of high contrast mode text by specifying the CSS `currentcolor` value for the `stroke` property of the inline SVG `rect` element used to draw the focus ring border. To make the background of the `rect` match the high contrast background color, the `fill-opacity` attribute of the `rect` is set to zero. If specific colors were instead used to specify the `stroke` and `fill` properties, those colors would remain the same in high contrast mode, which could lead to insufficient contrast between the rail and the thumb or even make them invisible if their color matched the high contrast mode background. 
 Note: The SVG element needs to have the CSS `forced-color-adjust` property set to `auto` for the `currentcolor` value to be updated in high contrast mode. Some browsers do not use `auto` for the default value.

#### Keyboard Support

| Key | Function |
| --- | --- |
| `Right Arrow` | Increases slider value one step. |
| `Up Arrow` | Increases slider value one step. |
| `Left Arrow` | Decreases slider value one step. |
| `Down Arrow` | Decreases slider value one step. |
| `Page Up` | Increases slider value multiple steps. In this slider, jumps ten steps. |
| `Page Down` | Decreases slider value multiple steps. In this slider, jumps ten steps. |
| `Home` | Sets slider to its minimum value. |
| `End` | Sets slider to its maximum value. |

#### Role, Property, State, and Tabindex Attributes

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `none` |  | `svg` | The use of the `none` role on the SVG element ensures assistive technologies do not interpret the SVG element as an image or some other role. |
| `slider` |  | `g` | Identifies the `img` element as a slider. Set on the movable thumb because it is the operable element that receives focus and represents the slider value. |
|  | `tabindex=0` | `g` | Includes the slider thumb in the page tab sequence. |
|  | `aria-valuemax=NUMBER` | `g` | Specifies the maximum value of the slider. |
|  | `aria-valuemin=NUMBER` | `g` | Specifies the minimum value of the slider. |
|  | `aria-valuenow=NUMBER` | `g` | Indicates the current value of the slider. |
|  | `aria-label=text` | `g` | A label identifying the purpose of the slider, e.g., Hotel Minimum Price. |
|  | `aria-hidden=true` | `g` | Removes the SVG `g` element from the accessibility tree to prevent assistive technologies from presenting it as an image separate from the slider. |

#### JavaScript and CSS Source Code

- CSS: [slider-multithumb.css](https://www.w3.org/WAI/ARIA/apg/patterns/slider-multithumb/css/slider-multithumb.css)
- JavaScript: [slider-multithumb.js](https://www.w3.org/WAI/ARIA/apg/patterns/slider-multithumb/js/slider-multithumb.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```
