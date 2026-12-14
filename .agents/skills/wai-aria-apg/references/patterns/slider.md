<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/slider/ -->

# Slider Pattern

## About This Pattern

A slider is an input where the user selects a value from within a given range. Sliders typically have a slider thumb that can be moved along a bar, rail, or track to change the value of the slider.

### Warning

Some users of touch-based assistive technologies may experience difficulty utilizing widgets that implement this slider pattern because the gestures their assistive technology provides for operating sliders may not yet generate the necessary output. To change the slider value, touch-based assistive technologies need to respond to user gestures for increasing and decreasing the value by synthesizing key events. This is a new convention that may not be fully implemented by some assistive technologies. Authors should fully test slider widgets using assistive technologies on devices where touch is a primary input mechanism before considering incorporation into production systems.

## Examples

- [Color Viewer Slider Example](https://www.w3.org/WAI/ARIA/apg/patterns/slider/examples/slider-color-viewer.html): Basic horizontal sliders that illustrate setting numeric values for a color picker.
- [Vertical Temperature Slider Example](https://www.w3.org/WAI/ARIA/apg/patterns/slider/examples/slider-temperature.html): Demonstrates using `aria-orientation` to specify vertical orientation and `aria-valuetext` to communicate unit of measure for a temperature input.
- [Rating Slider Example](https://www.w3.org/WAI/ARIA/apg/patterns/slider/examples/slider-rating.html): Horizontal slider that demonstrates using `aria-valuetext` to make it easy for assistive technology users to understand the meaning of the current value chosen on a ten-point satisfaction scale.
- [Media Seek Slider Example](https://www.w3.org/WAI/ARIA/apg/patterns/slider/examples/slider-seek.html): Horizontal slider that demonstrates using `aria-valuetext` to communicate current and maximum values of time in media to make the values easy to understand for assistive technology users by converting the total number of seconds to minutes and seconds.

## Keyboard Interaction

- `Right Arrow`: Increase the value of the slider by one step.
- `Up Arrow`: Increase the value of the slider by one step.
- `Left Arrow`: Decrease the value of the slider by one step.
- `Down Arrow`: Decrease the value of the slider by one step.
- `Home`: Set the slider to the first allowed value in its range.
- `End`: Set the slider to the last allowed value in its range.
- `Page Up` (Optional): Increase the slider value by an amount larger than the step change made by `Up Arrow`.
- `Page Down` (Optional): Decrease the slider value by an amount larger than the step change made by `Down Arrow`.

### Note

1. Focus is placed on the slider (the visual object that the mouse user would move, also known as the thumb.
2. In some circumstances, reversing the direction of the value change for the keys specified above, e.g., having `Up Arrow` decrease the value, could create a more intuitive experience.

## WAI-ARIA Roles, States, and Properties

- The element serving as the focusable slider control has role [slider](https://www.w3.org/WAI/ARIA/apg/patterns/slider/#slider).
- The slider element has the [aria-valuenow](https://www.w3.org/WAI/ARIA/apg/patterns/slider/#aria-valuenow) property set to a decimal value representing the current value of the slider.
- The slider element has the [aria-valuemin](https://www.w3.org/WAI/ARIA/apg/patterns/slider/#aria-valuemin) property set to a decimal value representing the minimum allowed value of the slider.
- The slider element has the [aria-valuemax](https://www.w3.org/WAI/ARIA/apg/patterns/slider/#aria-valuemax) property set to a decimal value representing the maximum allowed value of the slider.
- If the value of `aria-valuenow` is not user-friendly, e.g., the day of the week is represented by a number, the [aria-valuetext](https://www.w3.org/WAI/ARIA/apg/patterns/slider/#aria-valuetext) property is set to a string that makes the slider value understandable, e.g., "Monday".
- If the slider has a visible label, it is referenced by [aria-labelledby](https://www.w3.org/WAI/ARIA/apg/patterns/slider/#aria-labelledby) on the slider element. Otherwise, the slider element has a label provided by [aria-label](https://www.w3.org/WAI/ARIA/apg/patterns/slider/#aria-label).
- If the slider is vertically oriented, it has [aria-orientation](https://www.w3.org/WAI/ARIA/apg/patterns/slider/#aria-orientation) set to `vertical`. The default value of `aria-orientation` for a slider is `horizontal`.

---

## Pattern Examples

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/slider/examples/slider-color-viewer/ -->

### Color Viewer Slider Example

#### About This Example

##### Warning!

Some users of touch-based assistive technologies may experience difficulty utilizing widgets that implement this slider pattern because the gestures their assistive technology provides for operating sliders may not yet generate the necessary output. To change the slider value, touch-based assistive technologies need to respond to user gestures for increasing and decreasing the value by synthesizing key events. This is a new convention that may not be fully implemented by some assistive technologies. Authors should fully test slider widgets using assistive technologies on devices where touch is a primary input mechanism before considering incorporation into production systems.

Following is an example of a color viewer that demonstrates the [Slider Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/slider-pattern.html). Change the background of the color view box by adjusting the sliders for red, green, and blue values. The HEX and RGB values of the chosen color are displayed by the color view box.

Similar examples include:

- [Vertical Temperature Slider Example](https://www.w3.org/WAI/ARIA/apg/patterns/slider/slider-temperature.html): Demonstrates using `aria-orientation` to specify vertical orientation and `aria-valuetext` to communicate unit of measure for a temperature input.
- [Rating Slider Example](https://www.w3.org/WAI/ARIA/apg/patterns/slider/slider-rating.html): Horizontal slider that demonstrates using `aria-valuetext` to make it easy for assistive technology users to understand the meaning of the current value chosen on a ten-point satisfaction scale.
- [Media Seek Slider Example](https://www.w3.org/WAI/ARIA/apg/patterns/slider/slider-seek.html): Horizontal slider that demonstrates using `aria-valuetext` to communicate current and maximum values of time in media to make the values easy to understand for assistive technology users by converting the total number of seconds to minutes and seconds.
- [Horizontal Multi-Thumb Slider Example](https://www.w3.org/WAI/ARIA/apg/slider-multithumb/examples/slider-multithumb.html): Demonstrates using sliders with two thumbs to provide inputs for numeric ranges, such as for searching in a price range.

#### Example

##### Color Viewer

Red

Green

Blue

###### Color View Box

Color (HEX): Color (RGB):

#### Accessibility Features

- To help assistive technology users understand that the color viewer is made of a group of three sliders, the sliders are wrapped in a `group` labeled by the heading that labels the color viewer.
- The placement of the slider value above the thumb makes it easier for users with low vision to see the current value while dragging the thumb.
- To highlight the interactive nature of the thumb, the focus ring is drawn around the thumb and the value.
- To ensure the borders of the slider rail, thumb and focus ring have sufficient contrast with the background when high contrast settings invert colors, the CSS `currentcolor` value for the `stroke` property is used for the SVG `rect` elements to synchronize the border color with text content. If specific colors were used to specify the `stroke` property, the color of these elements would remain the same in high contrast mode, which could lead to insufficient contrast between them and their background or even make them invisible if their color were to match the high contrast mode background. NOTE: The SVG elements need to be inline to use `currentcolor`.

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
| `group` |  | `div` | Identifies the `div` as a group. The group and its accessible name inform assistive technology users that the three sliders are related to one another and serve the purpose of choosing a color. |
|  | `aria-labelledby="IDREF"` | `div` | Refers to the heading element that provides the accessible name for the group. |
| `slider` |  | `div` | Identifies the element as a slider. Set on the `div` that represents the movable thumb because it is the operable element that controls the slider value. |
|  | `tabindex="0"` | `div` | Includes the slider thumb in the page tab sequence. |
|  | `aria-valuemax="255"` | `div` | Specifies the maximum value of the slider. |
|  | `aria-valuemin="0"` | `div` | Specifies the minimum value of the slider. |
|  | `aria-valuenow="NUMBER"` | `div` | Indicates the current value of the slider. |
|  | `aria-labelledby="IDREF"` | `div` | Refers to the element containing the name of the slider. |
|  | `aria-hidden="true"` | `svg` | Removes the SVG elements from the accessibility tree. Some assistive technologies will describe the SVG elements, unless they are explicitly hidden. |

#### Assistive Technology Support

[Learn how to interpret and use assistive technology support data](https://www.w3.org/WAI/ARIA/about/at-support-tables/at-support-tables.html)

#### JavaScript and CSS Source Code

- CSS: [slider-color-viewer.css](https://www.w3.org/WAI/ARIA/apg/patterns/slider/css/slider-color-viewer.css)
- JavaScript: [slider-color-viewer.js](https://www.w3.org/WAI/ARIA/apg/patterns/slider/js/slider-color-viewer.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/slider/examples/slider-rating/ -->

### Rating Slider Example

#### About This Example

##### Warning!

Some users of touch-based assistive technologies may experience difficulty utilizing widgets that implement this slider pattern because the gestures their assistive technology provides for operating sliders may not yet generate the necessary output. To change the slider value, touch-based assistive technologies need to respond to user gestures for increasing and decreasing the value by synthesizing key events. This is a new convention that may not be fully implemented by some assistive technologies. Authors should fully test slider widgets using assistive technologies on devices where touch is a primary input mechanism before considering incorporation into production systems.

Following is an example of a rating input that demonstrates the [Slider Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/slider-pattern.html). This rating widget employs a slider because it enables users to choose from ten rating values, which is a relatively large number of choices for users to navigate. For inputs with seven or fewer choices, another pattern that could be used is radio group as demonstrated by the [Rating Radio Group Example](https://www.w3.org/WAI/ARIA/apg/radio/examples/radio-rating.html). However, when there are more than seven choices, other patterns provide additional keyboard commands that significantly increase efficiency for users who rely on keyboard navigation to perceive options and make a selection. These include [slider](https://www.w3.org/WAI/ARIA/apg/patterns/slider-pattern.html), [spin button](https://www.w3.org/WAI/ARIA/apg/spinbutton/spinbutton-pattern.html), [combobox](https://www.w3.org/WAI/ARIA/apg/combobox/combobox-pattern.html), and [listbox](https://www.w3.org/WAI/ARIA/apg/listbox/listbox-pattern.html).

Similar examples include:

- [Rating Radio Group Example](https://www.w3.org/WAI/ARIA/apg/radio/examples/radio-rating.html): Radio group that provides input for a five star rating scale.
- [Color Viewer Slider Example](https://www.w3.org/WAI/ARIA/apg/patterns/slider/slider-color-viewer.html): Basic horizontal sliders that illustrate setting numeric values for a color picker.
- [Vertical Temperature Slider Example](https://www.w3.org/WAI/ARIA/apg/patterns/slider/slider-temperature.html): Demonstrates using `aria-orientation` to specify vertical orientation and `aria-valuetext` to communicate unit of measure for a temperature input.
- [Media Seek Slider Example](https://www.w3.org/WAI/ARIA/apg/patterns/slider/slider-seek.html): Horizontal slider that demonstrates using `aria-valuetext` to communicate current and maximum values of time in media to make the values easy to understand for assistive technology users by converting the total number of seconds to minutes and seconds.
- [Horizontal Multi-Thumb Slider Example](https://www.w3.org/WAI/ARIA/apg/slider-multithumb/examples/slider-multithumb.html): Demonstrates using sliders with two thumbs to provide inputs for numeric ranges, such as for searching in a price range.

#### Example

Rate your satisfaction with the service you received

#### Accessibility Features

- To ensure assistive technology users correctly understand the meaning of the current value, this example uses the [aria-valuetext](https://www.w3.org/WAI/ARIA/apg/patterns/slider/examples/slider-rating/#aria-valuetext) property to communicate the current value, maximum value, and the meaning of the maximum value (Extremely Satisfied). However, since repeating the maximum value every time the slider value changes is potentially distracting, the maximum value is included in `aria-valuetext` only when the slider is initialized and when the thumb loses keyboard focus.
- To highlight the interactive nature of the satisfaction rating, a focus ring appears around the group of rating options when the slider has focus and a rating value has not yet been set.
- To ensure the borders of the rating values and focus ring have sufficient contrast with the background when high contrast settings invert colors, the color of the borders is synchronized with the color of the text content using a CSS media query selector (e.g. `@media (forced-colors: active)`) . For example, the color of the rating value borders is set to match the link foreground color of high contrast mode text by specifying the CSS `canvas` and `linkText` values for the `stroke` and `fill` properties of each inline SVG `rect` and `text` element. If specific colors were used to specify the `stroke` and `fill` properties, the color of these elements would remain the same in high contrast mode, which could lead to insufficient contrast between them and their background or even make them invisible if their color were to match the high contrast mode background. 
 Note: The SVG element needs to have the CSS `forced-color-adjust` property set to the value `auto` for the `currentcolor` value to be updated in high contrast modes. Some browsers do not use `auto` for the default value.

#### Keyboard Support

| Key | Function |
| --- | --- |
| `Right Arrow` | Increases slider by one rating step. |
| `Up Arrow` | Increases slider by one rating step. |
| `Left Arrow` | Decreases slider by one rating step. |
| `Down Arrow` | Decreases slider by one rating step. |
| `Page Up` | Increases slider value multiple steps. In this slider, by two rating steps. |
| `Page Down` | Decreases slider value multiple steps. In this slider, by two rating steps. |
| `Home` | Sets slider to its minimum value, extremely dissatisfied. |
| `End` | Sets slider to its maximum value, extremely satisfied. |

#### Role, Property, State, and Tabindex Attributes

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `slider` |  | `div` | Identifies the element as a slider. Set on the `div` that represents the movable thumb because it is the operable element that controls the slider value. |
|  | `tabindex="0"` | `div` | Includes the slider thumb in the page tab sequence. |
|  | `aria-valuemax="10"` | `div` | Specifies the maximum value of the slider. |
|  | `aria-valuemin="0"` | `div` | Specifies the minimum value of the slider. NOTE: 0 indicates a rating value has not yet been set. |
|  | `aria-valuenow="NUMBER"` | `div` | Indicates the current value of the slider. |
|  | `aria-valuetext="STRING"` | `div` | A string that provides a user-friendly name for the current value. When the value is `0`, `1`, or `10`, provides the name of the value. When initialized and when the slider loses focus, the string also includes the number of rating values and the meaning of the maximum value, e.g., seven out of 10 where 10 is extremely satisfied. |
|  | `aria-labelledby="ID_REFERENCE"` | `div` | Refers to the element containing the name of the slider. |
|  | `aria-hidden="true"` | `svg` | Removes the SVG elements from the accessibility tree to prevent assistive technologies from presenting them as elements separate from the slider. |

#### JavaScript and CSS Source Code

- CSS: [slider-rating.css](https://www.w3.org/WAI/ARIA/apg/patterns/slider/css/slider-rating.css)
- JavaScript: [slider-rating.js](https://www.w3.org/WAI/ARIA/apg/patterns/slider/js/slider-rating.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/slider/examples/slider-seek/ -->

### Media Seek Slider Example

#### About This Example

##### Warning!

Some users of touch-based assistive technologies may experience difficulty utilizing widgets that implement this slider pattern because the gestures their assistive technology provides for operating sliders may not yet generate the necessary output. To change the slider value, touch-based assistive technologies need to respond to user gestures for increasing and decreasing the value by synthesizing key events. This is a new convention that may not be fully implemented by some assistive technologies. Authors should fully test slider widgets using assistive technologies on devices where touch is a primary input mechanism before considering incorporation into production systems.

The following example of the [Slider Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/slider-pattern.html) illustrates a seek control that could be used to move the current play position in an audio or video media player. The example demonstrates how to use `aria-valuetext` to provide assistive technology users with meaningful names for numeric values. In this case, the value of the control is the position in seconds. For example, if the play position were 4 minutes and 3 seconds from the start, the slider value is 243. If `aria-valuetext` were not used, assistive technology users would be told that the position is 243, which is significantly more difficult to comprehend than 4 minutes, 3 seconds. So, the code converts the slider value to a string that communicates the position in minutes and seconds and provides that value via `aria-valuetext`.

Similar examples include:

- [Color Viewer Slider Example](https://www.w3.org/WAI/ARIA/apg/patterns/slider/slider-color-viewer.html): Basic horizontal sliders that illustrate setting numeric values for a color picker.
- [Vertical Temperature Slider Example](https://www.w3.org/WAI/ARIA/apg/patterns/slider/slider-temperature.html): Demonstrates using `aria-orientation` to specify vertical orientation and `aria-valuetext` to communicate unit of measure for a temperature input.
- [Rating Slider Example](https://www.w3.org/WAI/ARIA/apg/patterns/slider/slider-rating.html): Horizontal slider that demonstrates using `aria-valuetext` to make it easy for assistive technology users to understand the meaning of the current value chosen on a ten-point satisfaction scale.
- [Horizontal Multi-Thumb Slider Example](https://www.w3.org/WAI/ARIA/apg/slider-multithumb/examples/slider-multithumb.html): Demonstrates using sliders with two thumbs to provide inputs for numeric ranges, such as for searching in a price range.

#### Example

Seek

#### Accessibility Features

- To ensure assistive technology users correctly perceive the maximum slider value, this example uses the `aria-valuetext` property to communicate both the current and maximum values. However, since repeating the maximum value every time the slider value changes is potentially distracting, the maximum value is included in `aria-valuetext` only when the slider is initialized and when the thumb loses keyboard focus.
- The display of the slider's current value remains adjacent to the thumb as the thumb is moved, so people with a small field of view (e.g., due to magnification) can easily see the value while focusing on the thumb as they move it.
- To ensure the borders of the slider rail, thumb and focus ring have sufficient contrast with the background when high contrast settings invert colors, the color of the borders are synchronized with the color of the text content. For example, the color of the focus ring border is set to match the foreground color of high contrast mode text by specifying the CSS `currentcolor` value for the `stroke` property of the inline SVG `rect` element used to draw the focus ring border. To make the background of the `rect` match the high contrast background color, the `fill-opacity` attribute of the `rect` is set to zero. If specific colors were instead used to specify the `stroke` and `fill` properties, those colors would remain the same in high contrast mode, which could lead to insufficient contrast between the rail and the thumb or even make them invisible if their color matched the high contrast mode background. 
 Note: The SVG element needs to have the CSS `forced-color-adjust` property set to `auto` for the `currentcolor` value to be updated in high contrast mode. Some browsers do not use `auto` for the default value.

#### Keyboard Support

| Key | Function |
| --- | --- |
| `Right Arrow` | Increases slider value one step. |
| `Up Arrow` | Increases slider value one step. |
| `Left Arrow` | Decreases slider value one step. |
| `Down Arrow` | Decreases slider value one step. |
| `Page Up` | Increases slider value 15 steps. |
| `Page Down` | Decreases slider value 15 steps. |
| `Home` | Sets slider to its minimum value. |
| `End` | Sets slider to its maximum value. |

#### Role, Property, State, and Tabindex Attributes

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `none` |  | `svg` | The use of the `none` role on the SVG element ensures assistive technologies do not interpret the SVG element as an image or some other role. |
| `slider` |  | `g` | Identifies the element as a slider. Set on the `g` element that represents as the movable thumb because it is the operable element that represents the slider value. |
|  | `tabindex="0"` | `g` | Includes the slider thumb in the page tab sequence. |
|  | `aria-valuemax="NUMBER"` | `g` | Specifies a numeric value that is the maximum value the slider can have. |
|  | `aria-valuemin="NUMBER"` | `g` | Specifies a numeric value that is the minimum value the slider can have. |
|  | `aria-valuenow="NUMBER"` | `g` | A numeric value that is the current value of the slider. |
|  | `aria-valuetext="STRING"` | `g` | A string value that provides a user-friendly name for the current value of the slider. In this example, it is the value converted to minutes and seconds. Additionally includes the maximum value in minutes when the slider is initialized and when the thumb receives keyboard focus. Note: To prevent unnecessary screen reader verbosity, the maximum value is not included when the value changes. |
|  | `aria-labelledby="IDREF"` | `g` | Refers to the element containing the name (e.g. label) of the slider. |
|  | `aria-hidden="true"` | `rect` | Removes the SVG `rect` element from the accessibility tree to prevent assistive technologies from presenting it as an image separate from the slider. |

#### Assistive Technology Support

[Learn how to interpret and use assistive technology support data](https://www.w3.org/WAI/ARIA/about/at-support-tables/at-support-tables.html)

#### JavaScript and CSS Source Code

- CSS: [slider-seek.css](https://www.w3.org/WAI/ARIA/apg/patterns/slider/css/slider-seek.css)
- JavaScript: [slider-seek.js](https://www.w3.org/WAI/ARIA/apg/patterns/slider/js/slider-seek.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/slider/examples/slider-temperature/ -->

### Vertical Temperature Slider Example

#### About This Example

##### Warning!

Some users of touch-based assistive technologies may experience difficulty utilizing widgets that implement this slider pattern because the gestures their assistive technology provides for operating sliders may not yet generate the necessary output. To change the slider value, touch-based assistive technologies need to respond to user gestures for increasing and decreasing the value by synthesizing key events. This is a new convention that may not be fully implemented by some assistive technologies. Authors should fully test slider widgets using assistive technologies on devices where touch is a primary input mechanism before considering incorporation into production systems.

The following example is a vertically oriented temperature control that implements the [Slider Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/slider-pattern.html). The slider illustrates use of `aria-orientation` to specify vertical orientation and use of `aria-valuetext` to convey unit of measure for numeric values to assistive technology users by appending degrees Celsius to the current value.

Similar examples include:

- [Color Viewer Slider Example](https://www.w3.org/WAI/ARIA/apg/patterns/slider/slider-color-viewer.html): Basic horizontal sliders that illustrate setting numeric values for a color picker.
- [Rating Slider Example](https://www.w3.org/WAI/ARIA/apg/patterns/slider/slider-rating.html): Horizontal slider that demonstrates using `aria-valuetext` to make it easy for assistive technology users to understand the meaning of the current value chosen on a ten-point satisfaction scale.
- [Media Seek Slider Example](https://www.w3.org/WAI/ARIA/apg/patterns/slider/slider-seek.html): Horizontal slider that demonstrates using `aria-valuetext` to communicate current and maximum values of time in media to make the values easy to understand for assistive technology users by converting the total number of seconds to minutes and seconds.
- [Horizontal Multi-Thumb Slider Example](https://www.w3.org/WAI/ARIA/apg/slider-multithumb/examples/slider-multithumb.html): Demonstrates using sliders with two thumbs to provide inputs for numeric ranges, such as for searching in a price range.

#### Example

Temperature

#### Accessibility Features

- The display of the slider's current value remains adjacent to the thumb as the thumb is moved, so people with a small field of view (e.g., due to magnification) can easily see the value while focusing on the thumb as they move it.
- To ensure the borders of the slider rail, thumb and focus ring have sufficient contrast with the background when high contrast settings invert colors, the color of the borders are synchronized with the color of the text content. For example, the color of the focus ring border is set to match the foreground color of high contrast mode text by specifying the CSS `currentcolor` value for the `stroke` property of the inline SVG `rect` element used to draw the focus ring border. To make the background of the `rect` match the high contrast background color, the `fill-opacity` attribute of the `rect` is set to zero. If specific colors were instead used to specify the `stroke` and `fill` properties, those colors would remain the same in high contrast mode, which could lead to insufficient contrast between the rail and the thumb or even make them invisible if their color matched the high contrast mode background. 
 Note: The SVG element needs to have the CSS `forced-color-adjust` property set to `auto` for the `currentcolor` value to be updated in high contrast mode. Some browsers do not use `auto` for the default value.

#### Keyboard Support

| Key | Function |
| --- | --- |
| `Right Arrow` | Increases slider value one step. |
| `Up Arrow` | Increases slider value one step. |
| `Left Arrow` | Decreases slider value one step. |
| `Down Arrow` | Decreases slider value one step. |
| `Page Up` | Increases temperature slider value multiple steps. In this slider, jumps twenty steps (e.g. 2°C). |
| `Page Down` | Decreases temperature slider value multiple steps. In this slider, jumps twenty steps (e.g. 2°C). |
| `Home` | Sets slider to its minimum value. |
| `End` | Sets slider to its maximum value. |

#### Role, Property, State, and Tabindex Attributes

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `none` |  | `svg` | ensures assistive technologies do not present the SVG element as an image or any other type of meaningful element. |
| `slider` |  | `g` | Identifies the element as a slider. Set on the `g` element that represents the movable thumb because it is the operable element that receives focus and conveys the value. |
|  | `tabindex="0"` | `g` | Includes the slider thumb in the page tab sequence. |
|  | `aria-orientation` | `g` | Indicates the slider is vertically oriented. |
|  | `aria-valuemax="NUMBER"` | `g` | Specifies the numeric value that is the maximum allowed value of the slider. |
|  | `aria-valuemin="NUMBER"` | `g` | Specifies the numeric value that is the minimum allowed value of the slider. |
|  | `aria-valuenow="NUMBER"` | `g` | A numeric value that is the current value of the slider. |
|  | `aria-valuetext="STRING"` | `g` | Provides a more user-friendly name for the current value of the slider by combining the current value with the string degrees Celsius. |
|  | `aria-labelledby="IDREF"` | `g` | Refers to the element containing the name (e.g. label) of the slider. |
|  | `aria-hidden="true"` | `rect` | Removes the SVG `rect` element from the accessibility tree to prevent screen readers from presenting it as a meaningful image. |

#### Assistive Technology Support

[Learn how to interpret and use assistive technology support data](https://www.w3.org/WAI/ARIA/about/at-support-tables/at-support-tables.html)

#### JavaScript and CSS Source Code

- CSS: [slider-temperature.css](https://www.w3.org/WAI/ARIA/apg/patterns/slider/css/slider-temperature.css)
- JavaScript: [slider-temperature.js](https://www.w3.org/WAI/ARIA/apg/patterns/slider/js/slider-temperature.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```
