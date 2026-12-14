<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/carousel/ -->

# Carousel (Slide Show or Image Rotator) Pattern

## About This Pattern

A carousel presents a set of items, referred to as slides, by sequentially displaying a subset of one or more slides. Typically, one slide is displayed at a time, and users can activate a next or previous slide control that hides the current slide and "rotates" the next or previous slide into view. In some implementations, rotation automatically starts when the page loads, and it may also automatically stop once all the slides have been displayed. While a slide may contain any type of content, image carousels where each slide contains nothing more than a single image are common.

Ensuring all users can easily control and are not adversely affected by slide rotation is an essential aspect of making carousels accessible. For instance, the screen reader experience can be confusing and disorienting if slides that are not visible on screen are incorrectly hidden, e.g., displayed off-screen. Similarly, if slides rotate automatically and a screen reader user is not aware of the rotation, the user may read an element on slide 1, execute the screen reader command for next element, and, instead of hearing the next element on slide 1, hear an element from slide 2 without any knowledge that the element just announced is from an entirely new context.

Features needed to provide sufficient rotation control include:

- Buttons for displaying the previous and next slides.
- Optionally, a control, or group of controls, for choosing a specific slide to display. For example, slide picker controls can be marked up as tabs in a tablist with the slide represented by a tabpanel element.
- If the carousel can automatically rotate, it also:
  - Has a button for stopping and restarting rotation. This is particularly important for supporting assistive technologies operating in a mode that does not move either keyboard focus or the mouse.
  - Stops rotating when keyboard focus enters the carousel. It does not restart unless the user explicitly requests it to do so.
  - Stops rotating whenever the mouse is hovering over the carousel.

## Examples

- [Auto-Rotating Image Carousel with Buttons for Slide Control:](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/examples/carousel-1-prev-next.html) A basic image carousel that demonstrates the accessibility features necessary for carousels that rotate automatically on page load and also enables users to choose which slide is displayed with buttons for previous and next slide.
- [Auto-Rotating Image Carousel with Tabs for Slide Control:](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/examples/carousel-2-tablist.html) An image carousel that demonstrates accessibility features necessary for carousels that rotate automatically on page load and also enables users to choose which slide is displayed with a set of tabs.

## Terms

The following terms are used to describe components of a carousel.

- **Slide**
  A single content container within a set of content containers that hold the content to be presented by the carousel.
- **Rotation Control**
  An interactive element that stops and starts automatic slide rotation.
- **Next Slide Control**
  An interactive element, often styled as an arrow, that displays the next slide in the rotation sequence.
- **Previous Slide Control**
  An interactive element, often styled as an arrow, that displays the previous slide in the rotation sequence.
- **Slide Picker Controls**
  A group of elements, often styled as small dots, that enable the user to pick a specific slide in the rotation sequence to display.

## Keyboard Interaction

- If the carousel has an auto-rotate feature, automatic slide rotation stops when any element in the carousel receives keyboard focus. It does not resume unless the user activates the rotation control.
- `Tab` and `Shift` + `Tab`: Move focus through the interactive elements of the carousel as specified by the page tab sequence -- scripting for `Tab` is not necessary.
- Button elements implement the keyboard interaction defined in the [button pattern](https://www.w3.org/WAI/ARIA/apg/patterns/button/button-pattern.html). Note: Activating the rotation control, next slide, and previous slide do not move focus, so users may easily repetitively activate them as many times as desired.
- If present, the rotation control is the first element in the `Tab` sequence inside the carousel. It is essential that it precede the rotating content so it can be easily located.
- If tab elements are used for slide picker controls, they implement the keyboard interaction defined in the [Tabs Pattern.](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/tabs-pattern.html)

## WAI-ARIA Roles, States, and Properties

This section describes the element composition for three styles of carousels:

- Basic: Has rotation, previous slide, and next slide controls but no slide picker controls.
- Tabbed: Has basic controls plus a single tab stop for slide picker controls implemented using the [tabs pattern.](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/tabs-pattern.html)
- Grouped: Has basic controls plus a series of tab stops in a group of slide picker controls where each control implements the [button pattern.](https://www.w3.org/WAI/ARIA/apg/patterns/button/button-pattern.html) Because each slide selector button adds an element to the page tab sequence, this style is the least friendly for keyboard users.

### Basic carousel elements

- A carousel container element that encompasses all components of the carousel, including both carousel controls and slides, has either role [region](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/#region) or role [group.](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/#group) The most appropriate role for the carousel container depends on the information architecture of the page. See the [Landmark Regions Practice](https://www.w3.org/WAI/ARIA/apg/practices/landmark-regions/landmark-regions-practice.html) to determine whether the carousel warrants being designated as a landmark region.
- The carousel container has the [aria-roledescription](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/#aria-roledescription) property set to `carousel`.
- If the carousel has a visible label, its accessible label is provided by the property [aria-labelledby](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/#aria-labelledby) on the carousel container set to the ID of the element containing the visible label. Otherwise, an accessible label is provided by the property [aria-label](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/#aria-label) set on the carousel container. Note that since the `aria-roledescription` is set to "carousel", the label does not contain the word "carousel".
- The rotation control, next slide control, and previous slide control are either native button elements (recommended) or implement the [button pattern](https://www.w3.org/WAI/ARIA/apg/patterns/button/button-pattern.html).
- The rotation control has an accessible label provided by either its inner text or [aria-label](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/#aria-label). The label changes to match the action the button will perform, e.g., "Stop slide rotation" or "Start slide rotation". A label that changes when the button is activated clearly communicates both that slide content can change automatically and when it is doing so. Note that since the label changes, the rotation control does not have any states, e.g., `aria-pressed`, specified.
- Each slide container has role [group](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/#group) with the property [aria-roledescription](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/#aria-roledescription) set to `slide`.
- Each slide has an accessible name:
  - If a slide has a visible label, its accessible label is provided by the property [aria-labelledby](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/#aria-labelledby) on the slide container set to the ID of the element containing the visible label.
  - Otherwise, an accessible label is provided by the property [aria-label](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/#aria-label) set on the slide container.
  - If unique names that identify the slide content are not available, a number and set size can serve as a meaningful alternative, e.g., "3 of 10". Note: Normally, including set position and size information in an accessible name is not appropriate. An exception is helpful in this implementation because group elements do not support [aria-setsize](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/#aria-setsize) or [aria-posinset](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/#aria-posinset). The tabbed carousel implementation pattern does not have this limitation.
  - Note that since the `aria-roledescription` is set to "slide", the label does not contain the word "slide."
- Optionally, an element wrapping the set of slide elements has [aria-atomic](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/#aria-atomic) set to `false` and [aria-live](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/#aria-live) set to:
  - `off`: if the carousel is automatically rotating.
  - `polite`: if the carousel is **NOT** automatically rotating.

### Tabbed Carousel Elements

The structure of a tabbed carousel is the same as a basic carousel except that:

- Each slide container has role [tabpanel](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/#tabpanel) in lieu of `group`, and it does not have the `aria-roledescription` property.
- It has slide picker controls implemented using the [tabs pattern](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/tabs-pattern.html) where:
  - Each control is a `tab` element, so activating a tab displays the slide associated with that tab.
  - The accessible name of each `tab` indicates which slide it will display by including the name or number of the slide, e.g., "Slide 3". Slide names are preferable if each slide has a unique name.
  - The set of controls is grouped in a `tablist` element with an accessible name provided by the value of [aria-label](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/#aria-label) that identifies the purpose of the tabs, e.g., "Choose slide to display."
  - The `tab`, `tablist`, and `tabpanel` implement the properties specified in the [tabs pattern](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/tabs-pattern.html).

### Grouped Carousel Elements

A grouped carousel has the same structure as a basic carousel, but it also includes slide picker controls where:

- The set of slide picker controls is contained in an element with role [group](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/#group).
- The group containing the picker controls has an accessible label provided by the value of [aria-label](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/#aria-label) that identifies the purpose of the controls, e.g., "Choose slide to display."
- Each picker control is a native button element (recommended) or implements the [button pattern.](https://www.w3.org/WAI/ARIA/apg/patterns/button/button-pattern.html)
- The accessible name of each picker button matches the name of the slide it displays. One technique for accomplishing this is to set [aria-labelledby](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/#aria-labelledby) to a value that references the slide `group` element.
- The picker button representing the currently displayed slide has the property [aria-disabled](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/#aria-disabled) set to `true`. Note: `aria-disabled` is preferable to the HTML `disabled` attribute because this is a circumstance where screen reader users benefit from the disabled button being included in the page `Tab` sequence.

---

## Pattern Examples

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/carousel/examples/carousel-1-prev-next/ -->

### Auto-Rotating Image Carousel Example with Buttons for Slide Control

#### About This Example

The following example implementation of the [Carousel Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/carousel-pattern.html) demonstrates features of the pattern that are essential to accessibility for carousels that automatically start rotating when the page loads. For instance, rotation stops when users either move focus into the carousel or hover the mouse over carousel content, and users can manually control which slide is displayed with previous and next slide buttons. The accessibility features section that follows the example describes these features in detail.

Similar examples include:

- [Auto-Rotating Image Carousel with Tabs for Slide Control:](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/carousel-2-tablist.html) An image carousel that demonstrates accessibility features necessary for carousels that rotate automatically on page load and also enables users to choose which slide is displayed with a set of tabs.

#### Example Options

Carousel View and Behavior Options Display controls and captions outside of image This option is more accessible than rendering controls and captions within the image, because controls are easier to perceive and captions are easier to read without rotating images behind them. Pause auto-rotation on load ([reload needed](javascript:history.go(0))) This option controls whether the carousel is paused or playing on page load. The paused option improves accessibility for users with visual impairments and people who are distracted or confused by auto-rotation, but allows users to start auto-rotation using the start/stop button. Note: If the user has chosen reduced motion in system settings, auto-rotation will always be paused on load. Disable auto-rotation This option improves accessibility for users with visual impairments and people who are distracted or confused by auto-rotation by disabling the auto-rotation feature and removing the start/stop button from the user interface. Users can use the previous and next buttons to manually navigate through the slides.

#### Example

[[Image: Walking Tour in Amsterdam]](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/examples/carousel-1-prev-next/#)

##### [Dynamic Europe: Amsterdam, Prague, Berlin](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/examples/carousel-1-prev-next/#)

7 pm Tuesday, March 3, on TV

[[Image: Land's End in Cornwall]](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/examples/carousel-1-prev-next/#)

##### [Travel to Southwest England and Paris](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/examples/carousel-1-prev-next/#)

Sept. 14 to Sept. 24 or 27

[[Image: Mom and daughter play Daniel Tiger game on notebook computer.]](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/examples/carousel-1-prev-next/#)

##### [Great Children's Programming on Public TV](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/examples/carousel-1-prev-next/#)

[[Image: A man in a suit and fedora and a woman with coiffed hair look sternly into the camera.]](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/examples/carousel-1-prev-next/#)

##### [Foyle’s War Revisited](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/examples/carousel-1-prev-next/#)

8 pm Sunday, March 8, on TV: Sneak peek at the final season.

[[Image: British flag with WILL-TV host David Thiel.]](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/examples/carousel-1-prev-next/#)

##### [Great Britain Vote: 7 pm Sat.](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/examples/carousel-1-prev-next/#)

[[Image: Mid-American Gardener panelists on the set]](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/examples/carousel-1-prev-next/#)

##### [Mid-American Gardener: Thursdays at 7 pm](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/examples/carousel-1-prev-next/#)

Watch the latest episodes.

#### Accessibility Features

##### Controlling Automatic Slide Rotation

Users can stop and start slide rotation, which is an essential aspect of accessibility of the carousel for a variety of people with disabilities. People with low vision or a cognitive disability that affects visual processing or reading benefit from being able to control slide rotation so they have sufficient time to explore slide content. Similarly, since screen reader users cannot perceive automatic rotation, it can make reading the page confusing and disorienting. For example, when slides are automatically rotating, a screen reader user may read an element on slide one, execute a screen reader command to read the next element, and, instead of hearing the next element on slide one, hear an element from slide 2 without any knowledge that the element just announced is from an entirely new context.

This example includes the following features for giving users control over slide rotation:

- If operating system preferences have been set for reduced motion or disabling animations, the auto-rotation is initially paused.
- Hovering the mouse over any carousel content pauses automatic rotation. Automatic rotation resumes when the mouse moves away from the carousel unless another condition, such as keyboard focus, that prevents rotation has been triggered.
- Moving keyboard focus to any of the carousel content, including the next and previous slide elements, pauses automatic rotation. Automatic rotation resumes when keyboard focus moves out of the carousel content unless another condition, such as mouse hover, that prevents rotation has been triggered.
- The carousel also contains a rotation control button that can stop and start automatic rotation.
  - The rotation control button is the first element in the screen reader reading order.
  - The rotation control button is always visible so it is available to all users whether they are interacting via a mouse, keyboard, assistive technology, or touch.
  - If the carousel is rotating, the button's accessible name is "Stop Automatic Slide Show", informing screen reader users that the slides are changing in addition to providing a way to stop the changes.
  - If the carousel is not rotating, the accessible name of the button is "Start Automatic Slide Show".
  - If a user activates the rotation control button to start rotation it is assumed the user wants auto-rotation to start immediately, so focus and/or hover states within the carousel for pausing rotation are ignored. The rotation will only stop if the rotation control button is activated again.
- The example includes an option to completely disable automatic slide rotation. When this option is selected the start/stop button is not rendered and the slides can only be rotated through activation of the next and previous buttons.

##### Color Contrast of Text and Rotation Controls

In the view of this carousel where the controls and captions are displayed inside the image, background images could cause color contrast for the controls and text to become insufficient. However, this view includes the following features to prevent this potential problem and ensure it meets WCAG 2.1 color contrast requirements:

- When the rotation control, next slide, and previous slide buttons are rendered within the image, the buttons have foreground and background colors that meet WCAG 2.1 color contrast requirements. In addition, the focus styling uses SVG images that make the focus indicator highly visible when a control receives keyboard focus.
- The transparency of the caption area is decreased so the caption text meets the WCAG 2.1 color contrast requirements.

One way to avoid the color contrast issues caused by displaying controls and text within the images is to position the controls outside the image. Displaying the controls and text on a solid background makes it easier to control color contrast. One of the view options provides an example of this technique.

##### Screen Reader Announcement of Slide Changes

When automatic rotation is turned off, the carousel slide content is included in a live region. This makes it easier for screen reader users to scan through the carousel slides. When screen reader users activate the next or previous slide button, the new slide content is announced, giving users immediate feedback that helps them determine whether or not to interact with the content. Very importantly, if automatic rotation is turned on, the live region is disabled. If it were not, the page would become unusable as announcements of the continuously changing content constantly interrupt anything else the user is reading.

#### Keyboard Support

##### Rotation Control Button

| Key | Function |
| --- | --- |
| `Tab` | Moves focus through interactive elements in the carousel. Rotation control, previous slide, and next slide buttons precede the slide content in the `Tab` sequence. |
| `Enter` or `Space` | Toggle the auto rotation of slides in the carousel. |

##### Next and Previous Slide Buttons

| Key | Function |
| --- | --- |
| `Enter` `Space` | Display next or previous slide in the carousel. |

#### Role, Property, State, and Tabindex Attributes

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `region` |  | `section` | Role `region` is implied for any `section` element that has an accessible name. Defines the carousel and its controls as a landmark region. |
|  | `aria-roledescription="carousel"` | `section` | Informs assistive technologies to identify the element as a "carousel" rather than a "region." Affects how the assistive technology renders the role but does not affect functionality, such as commands for navigating to landmark regions. NOTE: The `aria-roledescription` value is defined using the language of the page and should be localized by the author. |
|  | `aria-label="Highlighted television shows"` | `section` | Provides a label that describes the content in the carousel region. |
|  | `aria-live="off"` | `div.carousel-items` | Applied to a `div` element that contains all the slides. Identifies the container element as a live region that is in the "off" state, meaning assistive technology users are not informed about changes to the region. The live region is off when the carousel is automatically rotating. |
|  | `aria-live="polite"` | `div.carousel-items` | Applied to a `div` element that contains all the slides. Identifies the container element as a live region in the "polite" state, meaning assistive technology users are informed about changes to the region at the next available opportunity. This causes screen readers to automatically announce the content of slides when the next and previous slide buttons are activated. |
| `group` |  | `div.carousel-item` | Applied to each of the elements that contains the content of a single slide. Enables assistive technology users to perceive the boundaries of a slide. |
|  | `aria-roledescription="slide"` | `div.carousel-item` | Informs assistive technologies to identify the element as a "slide" rather than a "group." Affects how the assistive technology renders the role but does not remove any assistive technology functions related to `group` elements. NOTE: The `aria-roledescription` value is defined using the language of the page and should be localized by the author. |
|  | `aria-label="N of 6"` | `div.carousel-item` | Provides each slide with a distinct label that helps the user understand which of the 6 slides is displayed. Note: Normally, including set position and size information in an accessible name is not appropriate. An exception is helpful in this implementation because group elements do not support `aria-setsize` or `aria-posinset`. |
|  | `aria-label="LABEL_STRING"` | `button` | Defines the accessible name for the pause auto-rotation button and the next and previous slide buttons. |
|  | `aria-controls="IDREF"` | `button` | Identifies the content on the page that the button controls. Refers to the `div` that contains all the slides. |

#### JavaScript and CSS Source Code

- CSS: [carousel-prev-next.css](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/css/carousel-prev-next.css)
- JavaScript: [carousel-prev-next.js](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/js/carousel-prev-next.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/carousel/examples/carousel-2-tablist/ -->

### Auto-Rotating Image Carousel with Tabs for Slide Control Example

#### About This Example

The following example implementation of the [Carousel Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/carousel-pattern.html) demonstrates features of the pattern that are essential to accessibility for carousels that automatically start rotating when the page loads. This example also illustrates how to use the [tabs pattern](https://www.w3.org/WAI/ARIA/apg/tabs/tabs-pattern.html) to provide users with a way to skip slides in the sequence by directly choosing which one to view. Navigation among slides is provided by a series of circular buttons that function as tabs and are rendered over the rotating slides. Automatic rotation stops when users move focus to any control or link in the carousel or hover the mouse over carousel content. The accessibility features section that follows the example describes these aspects of the design in detail.

Similar examples include:

- [Auto-Rotating Image Carousel with Buttons for Slide Control:](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/carousel-1-prev-next.html) A basic image carousel that demonstrates the accessibility features necessary for carousels that rotate automatically on page load and also enables users to choose which slide is displayed with buttons for previous and next slide.

#### Example Options

Carousel View and Behavior Options Display controls and captions outside of image This option is more accessible than rendering controls and captions within the image, because controls are easier to perceive and captions are easier to read without rotating images behind them. Pause auto-rotation on load ([reload needed](javascript:history.go(0))) This option controls whether the carousel is paused or playing on page load. The paused option improves accessibility for users with visual impairments and people who are distracted or confused by auto-rotation, but allows users to start auto-rotation using the start/stop button. Note: If the user has chosen reduced motion in system settings, auto-rotation will always be paused on load. Disable auto-rotation This option improves accessibility for users with visual impairments and people who are distracted or confused by auto-rotation by disabling the auto-rotation feature and removing the start/stop button from the user interface. Users can use the tablist to manually navigate through the slides.

#### Example

[[Image: Walking Tour in Amsterdam]](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/examples/carousel-2-tablist/#)

##### [Dynamic Europe: Amsterdam, Prague, Berlin](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/examples/carousel-2-tablist/#)

7 pm Tuesday, March 3, on TV

[[Image: Land's End in Cornwall]](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/examples/carousel-2-tablist/#)

##### [Travel to Southwest England and Paris](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/examples/carousel-2-tablist/#)

Sept. 14 to Sept. 24 or 27

[[Image: Mom and daughter play Daniel Tiger game on notebook computer.]](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/examples/carousel-2-tablist/#!)

##### [Great Children's Programming on Public TV](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/examples/carousel-2-tablist/#)

[[Image: A man in a suit and fedora and a woman with coiffed hair look sternly into the camera.]](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/examples/carousel-2-tablist/#)

##### [Foyle’s War Revisited](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/examples/carousel-2-tablist/#)

8 pm Sunday, March 8, on TV: Sneak peek at the final season.

[[Image: British flag with WILL-TV host David Thiel.]](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/examples/carousel-2-tablist/#)

##### [Great Britain Vote: 7 pm Sat.](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/examples/carousel-2-tablist/#)

[[Image: Mid-American Gardener panelists on the set]](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/examples/carousel-2-tablist/#)

##### [Mid-American Gardener: Thursdays at 7 pm](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/examples/carousel-2-tablist/#)

Watch the latest episodes.

#### Accessibility Features

##### Controlling Automatic Slide Rotation

Users can stop and start slide rotation, which is an essential aspect of accessibility of the carousel for a variety of people with disabilities. People with low vision or a cognitive disability that affects visual processing or reading benefit from being able to control slide rotation so they have sufficient time to explore slide content. Similarly, since screen reader users cannot perceive automatic rotation, it can make reading the page confusing and disorienting. For example, when slides are automatically rotating, a screen reader user may read an element on slide one, execute a screen reader command to read the next element, and, instead of hearing the next element on slide one, hear an element from slide 2 without any knowledge that the element just announced is from an entirely new context.

This example includes the following features for giving users control over slide rotation:

- If operating system preferences have been set for reduced motion or disabling animations, the auto-rotation is initially paused.
- Hovering the mouse over any carousel content pauses automatic rotation. Automatic rotation resumes when the mouse moves away from the carousel unless another condition that prevents rotation, such as keyboard focus, has been triggered.
- Moving keyboard focus to any of the carousel content, including the tab elements, pauses automatic rotation. Automatic rotation only resumes if the user explicitly activates the Play button.
- The carousel also contains a rotation control button that can stop and start automatic rotation.
  - The rotation control button is the first element in the screen reader reading order.
  - The rotation control button is always visible so it is available to all users whether they are interacting via a mouse, keyboard, assistive technology, or touch.
  - If the carousel is rotating, the button's accessible name is Stop Automatic Slide Show, informing screen reader users that the slides are changing in addition to providing a way to stop the changes.
  - If the carousel is not rotating, the accessible name of the button is Start Automatic Slide Show.
  - If a user activates the rotation control button to start rotation it is assumed the user wants auto-rotation to start immediately and focus or hover states within the carousel are ignored.. The rotation will only stop if the button is activated again,
- The example includes an option to completely disable automatic slide rotation. When this option is selected the start/stop button is not rendered and slides can only be rotated through activation of the tab controls.

##### Color Contrast of Text and Rotation Controls

In the view of this carousel where the controls and captions are displayed inside the image, background images could cause color contrast for the controls and text to become insufficient. However, this view includes the following features to prevent this potential problem and ensure it meets WCAG 2.1 color contrast requirements:

- When the tabs controlling the rendering of slides are inside the image, the tabs have foreground and background colors that meet WCAG 2.1 color contrast requirements. In addition, the focus styling uses SVG images that make the focus indicator highly visible when a control receives keyboard focus.
- The transparency of the caption area is decreased so the caption text meets the WCAG 2.1 color contrast requirements.

One way to avoid the color contrast issues of controls and text inside the image is to move them to outside the image. Moving the controls and text to a solid background makes it easier for the author to control color contrast and for the user to perceive them. An example of this technique is one of the view options.

##### Focus Styling of the Tablist and Tabs

- When a tab receives focus, the entire tab list is also highlighted with a border as an affordance that indicates to users that arrow keys are used to navigate among controls in the group.
- The CSS border width used for focus styling is changed from 0 to 2 pixels when the control receives focus to support visibility of focus when operating system high contrast options are enabled.

##### Screen Reader Announcement of Slide Changes

When automatic rotation is turned off, the carousel slide content is included in a live region. This makes it easier for screen reader users to scan through the carousel slides. When screen reader users activate a new tab, the new slide content is announced, giving users immediate feedback that helps them determine whether or not to interact with the content. Very importantly, if automatic rotation is turned on, the live region is disabled. If it were not, the page would become unusable as announcements of the continuously changing content constantly interrupt anything else the user is reading.

Note that making a tab panel live is not recommended for typical tabs. In the carousel use case, where the primary intent is quick, light-weight scanning of content, the live region is used to simulate the type of experience that non-screen reader users have with auto-rotation.

#### Keyboard Support

##### Rotation Control Button

| Key | Function |
| --- | --- |
| `Tab` | Moves focus through interactive elements in the carousel. Rotation control button and tab list precede the slide content in the `Tab` sequence. |
| `Enter` or `Space` | Toggle automatic rotation of slides in the carousel. |

##### Tabs

| Key | Function |
| --- | --- |
| `Tab` | When focus moves into the `tablist`, places focus on the active `tab` element. Each slide in the carousel is controlled by a `tab`. When the tab list contains the focus, moves focus to the next element in the `tab` sequence, which is a link in the currently shown slide. |
| `Right Arrow` | Moves focus to the next tab. If focus is on the last tab, moves focus to the first tab. Shows the slide associated with the newly focused tab. |
| `Left Arrow` | Moves focus to the previous tab. If focus is on the first tab, moves focus to the last tab. Shows the slide associated with the newly focused tab. |
| `Home` | Moves focus to the first tab and shows the first slide. |
| `End` | Moves focus to the last tab and shows the last slide. |

#### Role, Property, State, and Tabindex Attributes

##### Rotation Control

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
|  | `aria-label` | `button` | The accessible name changes to reflect the action the button will perform: If automatic rotation is Paused, the label is "Start automatic slide show". If the carousel is rotating automatically, the label is "Stop automatic slide show". |

##### Tabs

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| Implied role of `region` |  | `section` | Role `region` is implied for any `section` element that has an accessible name. Defines the carousel and its controls as a landmark region. |
|  | `aria-roledescription="carousel"` | `section` | Informs assistive technologies to identify the element as a "carousel" rather than as a "region". Affects how assistive technologies render the role but does not affect functionality, such as commands for navigating to landmark regions. NOTE: The `aria-roledescription` value is defined using the language of the page and should be localized by the author. |
|  | `aria-label="Highlighted television shows"` | `section` | Provides a label that describes the content in the carousel region. |
|  | `aria-live="off"` | `div.carousel-items` | Applied to a `div` element that contains all the slides. Identifies the container as a live region that is in the "off" state, meaning assistive technology users are not automatically informed of changes to the region. The live region is off when the carousel is automatically rotating. |
|  | `aria-live="polite"` | `div.carousel-items` | Applied to a `div` element that contains all the slides. Identifies the container element as a live region in the "polite" state, meaning assistive technology users are informed of changes to the region at the next available opportunity. This causes screen readers to automatically announce the content of a slide when its associated tab is activated. |
| `tablist` |  | `div` | Indicates that the element serves as a container for a set of tabs. |
|  | `aria-label="Slides"` | `div` | Provides an accessible name for the tablist. |
| `tab` |  | `button` | Indicates the element serves as a tab control. When focused, it is automatically activated, causing its associated `tabpanel` (i.e. slide) to be displayed. |
|  | `aria-label="Slide X"` | `button` | Provides an accessible name for the tab. |
|  | `aria-selected="true"` | `button` | Indicates the tab control is activated and its associated panel is displayed. Set when a tab receives focus. |
|  | `aria-selected="false"` | `button` | Indicates the tab control is not active and its associated panel is **NOT** displayed. Set for all tab elements in the tab set except the for the tab associated with the currently displayed slide. |
|  | `tabindex="-1"` | `button` | Removes the element from the page `Tab` sequence. Set when a tab is not selected so that only the selected tab is in the page `Tab` sequence. Since the tab element is an HTML `button`, the tabindex attribute is removed when a tab is selected (activated) rather than setting `tabindex="0"`. This approach to managing focus is described in the section on [Managing Focus Within Components Using a Roving tabindex](https://www.w3.org/WAI/ARIA/practices/keyboard-interface/keyboard-interface-practice.html#kbd_roving_tabindex). |
|  | `aria-controls="IDREF"` | `button` | Refers to the `tabpanel` element associated with the tab. |
| `tabpanel` |  | `div` | Indicates the element serves as a `tabpanel` that is controlled by its associated tab element. Is hidden unless its associated `tab` control is activated. |
|  | `aria-roledescription="slide"` | `div` | Informs assistive technologies to identify the element as a "slide" rather than as a "tabpanel". Affects how assistive technologies render the role but does not affect assistive technology functionality. NOTE: The `aria-roledescription` value is defined using the language of the page and should be localized by the author. |
|  | `aria-label="X of Y"` | `div` | Provides an accessible name for the tab panel (slide) that indicates what position the slide is in the set of slides. When combined with the `aria-roledescription`, a screen reader could announce a tab panel as a slide with its position, e.g., "Slide 1 of 6". |

#### JavaScript and CSS Source Code

- CSS: [carousel-tablist.css](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/css/carousel-tablist.css)
- JavaScript: [carousel-tablist.js](https://www.w3.org/WAI/ARIA/apg/patterns/carousel/js/carousel-tablist.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```
