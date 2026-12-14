<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/ -->

# Disclosure (Show/Hide) Pattern

## About This Pattern

A disclosure is a widget that enables content to be either collapsed (hidden) or expanded (visible). It has two elements: a disclosure [button](https://www.w3.org/WAI/ARIA/apg/patterns/button/button-pattern.html) and a section of content whose visibility is controlled by the button. When the controlled content is hidden, the button is often styled as a typical push button with a right-pointing arrow or triangle to hint that activating the button will display additional content. When the content is visible, the arrow or triangle typically points down.

## Examples

- [Disclosure (Show/Hide) of Image Description](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-image-description.html)
- [Disclosure (Show/Hide) of Answers to Frequently Asked Questions](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-faq.html)
- [Disclosure (Show/Hide) Navigation Menu](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation.html)
- [Disclosure (Show/Hide) Navigation Menu with Top-Level Links](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation-hybrid.html)
- [Disclosure (Show/Hide) Card](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-card.html)

## Keyboard Interaction

When the disclosure control has focus:

- `Enter`: activates the disclosure control and toggles the visibility of the disclosure content.
- `Space`: activates the disclosure control and toggles the visibility of the disclosure content.

## WAI-ARIA Roles, States, and Properties

- The element that shows and hides the content has role [button](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/#button).
- When the content is visible, the element with role `button` has [aria-expanded](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/#aria-expanded) set to `true`. When the content area is hidden, it is set to `false`.
- Optionally, the element with role `button` has a value specified for [aria-controls](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/#aria-controls) that refers to the element that contains all the content that is shown or hidden.

---

## Pattern Examples

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-card/ -->

### Example Disclosure (Show/Hide) Card

#### About This Example

The following example demonstrates using the [Disclosure Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure-pattern.html) to create an expandable card.

Authors sometimes want to display a summary of content in a collapsed disclosure that includes content that is more rich or complex than a plain text summary. In addition, they may want to enable users of pointing devices to toggle the expanded state by clicking anywhere within the visible boundaries of the collapsed summary. Authors may assume these goals can be achieved by nesting the entire rich summary within a disclosure button. However, doing so can:

- Make the accessible label of the disclosure button cumbersome, inaccurate, or disorienting.
- Result in invalid HTML, since [the `<button>` element](https://html.spec.whatwg.org/multipage/form-elements.html#:~:text=Content%20model%3A,tabindex%20attribute%20specified.) only permits phrasing content.

The following example avoids these problems by modifying the structure of the basic disclosure pattern. Instead of having the entire summary contained within a button that controls a separate details container, it nests the expand and collapse disclosure button within an article element that presents a card. When the card is collapsed, it presents a rich summary and the disclosure button. When the card is expanded, its content also includes the additional details content. This structure allows the summary to include headings, links, or any other type of rich content while also enabling the disclosure button to have a concise, understandable accessible name. Finally, some light JavaScript makes the entire card clickable, so its pointer interactions are similar to the summary of a basic disclosure.

Similar examples include:

- [Example Disclosure (Show/Hide) for Answers to Frequently Asked Questions](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/disclosure-faq.html)
- [Example Disclosure (Show/Hide) for an Image Description](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/disclosure-image-description.html)
- [Example Disclosure Navigation Menu](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/disclosure-navigation.html)
- [Example Disclosure Navigation Menu with Top-Level Links](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/disclosure-navigation-hybrid.html)

#### Example

##### Musical Education Conference

1. Symphonic Structure: Form, Function, and Feeling Ludwig van Beethoven 7 AM in Theater an der Wien Details Beethoven invites you to uncover the architectural principles that make a composition — or a curriculum — sing. He compares [symphonic form](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-card/#) to effective educational frameworks, emphasizing how recurring motifs and variations foster retention, engagement, and deep emotional resonance. He asserts that structure should never constrain passion; rather, it channels it into something truly enduring. Blending musical theory with pedagogical insight, Beethoven encourages educators to embrace contrast, conflict, and resolution in their lesson planning. Just as the second movement of a symphony can be a quiet reflection following a turbulent first, so too should pacing and emotional cadence be considered in designing impactful learning experiences. Session registration I’d like a transcript of this session Book a seat
2. Folk Futures: Tradition in the Classroom Antonín Dvořák 8 AM in Rudolfinum Hall Details Dvořák explores the power of cultural roots in modern music education, drawing from his own deep connection to the folk melodies of Bohemia. He demonstrates how incorporating [regional traditions](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-card/#) into teaching not only diversifies students’ musical vocabulary, but fosters a sense of identity and continuity across generations. Through examples from his own works, he illustrates how authenticity can coexist with innovation. Attendees will learn strategies to weave traditional forms into contemporary curricula, using rhythm, language, and storytelling as tools of engagement. Dvořák makes the case that honoring heritage doesn’t mean resisting progress—instead, it provides a vibrant foundation on which students can build their own musical voices. Session registration I’d like a transcript of this session Book a seat
3. Playful Dissonance: Teaching with Wit and Wonder Francis Poulenc 9 AM in Église Saint-Roch Details Poulenc brings charm and surprise to the spotlight, making a compelling case for [humor as pedagogy](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-card/#). Through anecdotes, musical excerpts, and sly asides, he reveals how wit and whimsy can disarm resistance and unlock creativity in learners of all ages. He shows that even dissonance, when playfully framed, becomes an invitation rather than a disruption. This session challenges the notion that music education must be rigid or overly serious. Poulenc encourages instructors to embrace imperfection, joy, and even contradiction in their teaching. The result? A classroom atmosphere that not only nurtures skill but sparks lifelong curiosity and delight. Session registration I’d like a transcript of this session Book a seat

#### Accessibility Features

- To form an accessible name that is brief but sufficiently descriptive, the “Details” button uses [`aria-labelledby`](https://w3c.github.io/aria/#aria-labelledby) to combine the card’s heading with the text “Details”.
- To help people with visual impairments identify the disclosure card as interactive and make it easier to perceive that interacting with the card will expand or collapse additional content:
  - When a pointer hovers over the card:
    - The card area gains a thin gray border.
    - The “Details” button gains an underline.
    - The chevron icon enlarges slightly.
    - The text and icon color of the “Details” button change from gray to black.
  - When the “Details” button receives keyboard focus:
    - The entire card gains a blue outline, giving the illusion that the card itself is “focused”.
    - The “Details” button gains an underline.
    - The chevron icon enlarges slightly.
    - The text and icon color of the “Details” button change from gray to blue.
    - The card continues to react to hover events by “stacking” the thin gray border alongside the blue outline, reinforcing that the entire card remains clickable in both its collapsed and expanded states.
  - The “Details” button is accompanied by an encircled chevron icon which points in a direction matching its `aria-expanded` state:
    - Downward when the disclosure is collapsed, indicating that activating it will expand the card.
    - Upward when the disclosure is expanded, indicating that activating it will collapse the card.
- To create a logical and predictable keyboard experience for multimodal users, when any location within the card is clicked by a pointer, keyboard focus is programmatically placed on the “Details” button as if the user had activated it explicitly.
- If the user’s click operation triggers a text selection within the card (i.e., highlight), the disclosure’s toggling behavior is suppressed to avoid interference.
- If the user’s click operation targets a focusable element nested within the card (e.g., a link, form control, or button) or a clickable `<label>`, the disclosure’s toggling behavior is suppressed to avoid interference.
- When forced colors are enabled, [system color keywords](https://www.w3.org/TR/css-color-4/#css-system-colors) are used to ensure visibility and sufficient contrast for the card’s content and interactive states.
- Animation is suppressed for users who have indicated a preference for reduced motion or high contrast.
- Voice control users can toggle a disclosure card by speaking an activation command such as Click Folk Futures: Tradition in the Classroom details.
- The content of each card is contained within an HTML [`<article>`](https://w3c.github.io/aria/#article) element that is labeled by the heading element within the card. This gives each card the [`article`](https://w3c.github.io/aria/#article) role, which enables screen reader users to perceive the boundaries of each card and easily move their reading cursor to the next or previous card. The article element is preferable to the section element because section elements would create ARIA [landmark](https://w3c.github.io/aria/#dfn-landmark) regions, and excessive use of landmark regions diminishes their utility.

#### Keyboard Support

| Key | Function |
| --- | --- |
| `Tab` | Moves keyboard focus to the disclosure button. |
| `Space` or `Enter` | Activates the disclosure button, which toggles the expanded/collapsed state of the card. |

#### Role, Property, State, and Tabindex Attributes

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
|  | `aria-controls="ID_REFERENCE"` | `button` | Identifies the element controlled by the disclosure button. |
|  | `aria-expanded="false"` | `button` | Indicates that the container controlled by the disclosure button is *hidden*. CSS attribute selectors (e.g. `[aria-expanded="false"]`) are used to synchronize the visual states with the value of the `aria-expanded` attribute. |
|  | `aria-expanded="true"` | `button` | Indicates that the container controlled by the disclosure button is *visible*. CSS attribute selectors (e.g. `[aria-expanded="true"]`) are used to synchronize the visual states with the value of the `aria-expanded` attribute. |
| `article` |  | `article` | This does not have to be declared in the code because it is implicit in the HTML article element. Enables screen reader users to perceive the boundaries of each card and easily move a reading cursor from card to card. |

#### JavaScript and CSS Source Code

- CSS: [disclosure-card.css](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/css/disclosure-card.css)
- JavaScript: [disclosure-card.js](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/js/disclosure-card.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-faq/ -->

### Example Disclosure (Show/Hide) for Answers to Frequently Asked Questions

#### About This Example

The following example demonstrates using the [Disclosure Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure-pattern.html) to create a set of frequently asked questions where the answers may be independently shown or hidden.

Similar examples include:

- [Example Disclosure (Show/Hide) for an Image Description](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/disclosure-image-description.html)
- [Example Disclosure Navigation Menu](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/disclosure-navigation.html)
- [Example Disclosure Navigation Menu with Top-Level Links](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/disclosure-navigation-hybrid.html)
- [Disclosure (Show/Hide) Card](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/disclosure-card.html)

#### Example

##### Parking FAQs

- What do I do if I have a permit for an assigned lot, but can't find a space there? Park at the nearest available parking meter without paying the meter and call 999-999-9999 to report the problem. We will note and approve your alternate location and will investigate the cause of the shortage in your assigned facility.
- What do I do if I lose my permit or if my permit is stolen? You should come to the Parking office and report the loss. There is a fee to replace your lost permit. However, if your permit was stolen, a copy of a police report needs to be submitted along with a stolen parking permit form for a fee replacement exemption.
- Is there free parking on holidays? All facilities are restricted from 2:00 am - 6:00 am on all days. No exceptions are made for any holiday or recess except those officially listed as a Holidays in the calendar. Please note: 24-hour rental spaces, 24-hour rental lots, and disabled parking is enforced at all times.
- Do all parking facilities have the same enforcement rules? Some parking facility restrictions differ from others. Be sure to take note of the signs at each lot entrance.

#### Accessibility Features

- The semantic structure of the FAQ list is conveyed with native `ul` and `li` elements. To ensure the list structure is communicated to assistive technologies, a `button` element containing the question and a `div` element containing answer are children of an `li` element. NOTE: The `button` actions are used to hide and show the `div` element with the answer.
- To help people with visual impairments identify the disclosure as interactive and make it easier to perceive that clicking either the disclosure button or its label changes the expanded state, when a pointer hovers over the button or its label, the background color changes, a border appears, and the cursor changes to a pointer.
- Because transparent borders are visible on some systems with operating system high contrast settings enabled, transparency cannot be used to create a visual difference between the element that is focused and other elements. Instead of using transparency, the focused element has a thicker border and less padding. When an element receives focus, its border changes from 0 to 2 pixels and padding is reduced by 2 pixels. When an element loses focus, its border changes from 2 pixels to 0 and padding is increased by 2 pixels.
- To ensure the inline SVG arrow graphics in the CSS have sufficient contrast with the background when high contrast settings invert colors, the color of the arrows are synchronized with the color of the text content. For example, the color of the arrow is set to match the foreground color of high contrast mode text by specifying the CSS `currentcolor` value for the `stroke` and `fill` properties of the `polygon` elements used to draw the arrows. If specific colors were instead used to specify the `polygon` properties, those colors would remain the same in high contrast mode, which could lead to insufficient contrast between the arrows and the background or even make the arrows invisible if the color matched the high contrast mode background. 
 Note: The SVG element needs to have the CSS `forced-color-adjust` property set to `auto` for the `currentcolor` value to be updated in high contrast mode. Some browsers do not use `auto` for the default value.

#### Keyboard Support

| Key | Function |
| --- | --- |
| `Tab` | Moves keyboard focus to the disclosure button. |
| `Space` or `Enter` | Activates the disclosure button, which toggles the visibility of the answer to the question. |

#### Role, Property, State, and Tabindex Attributes

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
|  | `aria-controls="ID_REFERENCE"` | `button` | Identifies the element controlled by the disclosure button. |
|  | `aria-expanded="false"` | `button` | Indicates that the container controlled by the disclosure button is *hidden*. CSS attribute selectors (e.g. `[aria-expanded="false"]`) are used to synchronize the visual states with the value of the `aria-expanded` attribute. The visual indicator of the show/hide state is created using CSS `:before` pseudo element and `content` property so the image is reliably rendered in high contrast mode of operating systems and browsers. |
|  | `aria-expanded="true"` | `button` | Indicates that the container controlled by the disclosure button is *visible*. CSS attribute selectors (e.g. `[aria-expanded="true"]`) are used to synchronize the visual states with the value of the `aria-expanded` attribute. The visual indicator of the show/hide state is created using CSS `:before` pseudo element and `content` property so the image is reliably rendered in high contrast mode of operating systems and browsers. |

#### Assistive Technology Support

[Learn how to interpret and use assistive technology support data](https://www.w3.org/WAI/ARIA/about/at-support-tables/at-support-tables.html)

#### JavaScript and CSS Source Code

- CSS: [disclosure-faq.css](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/css/disclosure-faq.css)
- JavaScript: [disclosureButton.js](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/js/disclosure-button.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-image-description/ -->

### Example Disclosure (Show/Hide) for Image Description

#### About This Example

The following example demonstrates using the [Disclosure Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure-pattern.html) to provide a way of revealing a table of data that complements an image.

Similar examples include:

- [Example Disclosure (Show/Hide) for Answers to Frequently Asked Questions](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/disclosure-faq.html)
- [Example Disclosure Navigation Menu](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/disclosure-navigation.html)
- [Example Disclosure Navigation Menu with Top-Level Links](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/disclosure-navigation-hybrid.html)
- [Disclosure (Show/Hide) Card](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/disclosure-card.html)

#### Example

[Image: Charles Minard's 1869 chart showing the number of men in Napoleon’s 1812 Russian campaign army, their movements, as well as the temperature they encountered on the return path.]

Figurative Map of the successive losses in men of the French Army in the Russian campaign 1812-1813. Drawn by Mr. Minard, Inspector General of Bridges and Roads in retirement. Paris, 20 November 1869.

The numbers of men present are represented by the widths of the colored zones in a rate of one millimeter for ten thousand men; these are also written beside the zones. Red designates men moving into Russia, black those on retreat.

The information used for drawing the map were taken from the works of Messrs. Thiers, de Ségur, de Fezensac, de Chambray and the unpublished diary of Jacob, pharmacist of the Army since 28 October.

In order to facilitate the judgement of the eye regarding the diminution of the army, I supposed that the troops under Prince Jèrôme and under Marshal Davoust, who were sent to Minsk and Mobilow and who rejoined near Orscha and Witebsk, had always marched with the army.

**Note: A French translation from Wikipedia.**

Data Table for Minard's Chart

##### Data for Charles Minard's Chart of Napoleon's Invasion of Russia

| Location | Approximate Date | Size of Army | Temperature C | Temperature F | Direction |
| --- | --- | --- | --- | --- | --- |
| Kowno River | June 24th | 442,000 | na | na | Advance |
| Wilna | June 30th | 400,000 | na | na | Advance |
| Witebsk | na | 175,000 | na | na | Advance |
| Smolensk | August 16th | 145,000 | na | na | Advance |
| Chjat | na | 127,000 | na | na | Advance |
| Mojaisk | September 7th | 100,000 | na | na | Advance |
| Moscow | September 14th | 100,000 | na | na | Advance |
| Malo-jarosewli | October 18th | 96,000 | 0 | 32 | Retreat |
| Mojaisk | October 24th | 87,000 | 0 | 32 | Retreat |
| Wirma | na | 55,000 | na | na | Retreat |
| Smolensk | November 14th | 37,000 | -26 | -13 | Retreat |
| Orscha | na | 24,000 | na | na | Retreat |
| Botr | na | 20,000 | -14 | -7 | Retreat |
| Studienska (reinforcements arrive) | December 1st | 50,000 | -25 | -13 | Retreat |
| Minsk | December 1st | 28,000 | -30 | -22 | Retreat |
| Moloderno | December 6th | 28,000 | -38 | -34 | Retreat |
| Smorgeni | December 7th | 12,000 | -33 | -27 | Retreat |
| Wilna | na | 8,000 | na | na | Retreat |
| Kowno (reinforcements arrive) | December 14th | 10,000 | na | na | Retreat |

#### Accessibility Features

- To help people with visual impairments identify the disclosure as interactive and make it easier to perceive that clicking either the disclosure button or its label changes the expanded state, when a pointer hovers over the button or its label, the background color changes, a border appears, and the cursor changes to a pointer.
- Because transparent borders are visible on some systems with operating system high contrast settings enabled, transparency cannot be used to create a visual difference between the element that is focused and other elements. Instead of using transparency, the focused element has a thicker border and less padding. When an element receives focus, its border changes from 0 to 2 pixels and padding is reduced by 2 pixels. When an element loses focus, its border changes from 2 pixels to 0 and padding is increased by 2 pixels.
- To ensure the inline SVG arrow graphics in the CSS have sufficient contrast with the background when high contrast settings invert colors, the color of the arrows are synchronized with the color of the text content. For example, the color of the arrow is set to match the foreground color of high contrast mode text by specifying the CSS `currentcolor` value for the `stroke` and `fill` properties of the `polygon` elements used to draw the arrows. If specific colors were instead used to specify the `polygon` properties, those colors would remain the same in high contrast mode, which could lead to insufficient contrast between the arrows and the background or even make the arrows invisible if the color matched the high contrast mode background. 
 Note: The SVG element needs to have the CSS `forced-color-adjust` property set to `auto` for the `currentcolor` value to be updated in high contrast mode. Some browsers do not use `auto` for the default value.

#### Keyboard Support

| Key | Function |
| --- | --- |
| `Tab` | Moves keyboard focus to the disclosure button. |
| `Space` or `Enter` | Activates the disclosure button, which toggles the visibility of the long description. |

#### Role, Property, State, and Tabindex Attributes

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
|  | `aria-controls="ID_REFERENCE"` | `button` | Identifies the element controlled by the disclosure button. |
|  | `aria-expanded="false"` | `button` | Indicates that the container controlled by the disclosure button is *hidden*. CSS attribute selectors (e.g. `[aria-expanded="false"]`) synchronize the visual states with the value of the `aria-expanded` attribute. The visual indicator of the show/hide state is created using the CSS `:before` pseudo element and the `content` property so the image is reliably rendered in high contrast mode of operating systems and browsers. |
|  | `aria-expanded="true"` | `button` | Indicates that the container controlled by the disclosure button is *visible*. CSS attribute selectors (e.g. `[aria-expanded="true"]`) synchronize the visual states with the value of the `aria-expanded` attribute. The visual indicator of the show/hide state is created using the CSS `:before` pseudo element and the `content` property so the image is reliably rendered in high contrast mode of operating systems and browsers. |

#### JavaScript and CSS Source Code

- CSS: [disclosure-img-long-description.css](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/css/disclosure-image-description.css)
- JavaScript: [disclosureButton.js](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/js/disclosure-button.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation-hybrid/ -->

### Example Disclosure Navigation Menu with Top-Level Links

#### About This Example

##### Important

Although this example uses the word "menu" in the colloquial sense to refer to a set of navigation links, it does not use the WAI-ARIA menu role. This implementation of site navigation does not use the menu role because it does not provide the complex functionality that assistive technologies expect in a widget that has the menu role. Typical site navigation does not need all the [keyboard interactions specified by the menu and menubar pattern](https://www.w3.org/WAI/ARIA/apg/menubar/menu-and-menubar-pattern.html#keyboard_interaction).

The following example demonstrates using the [Disclosure Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure-pattern.html) to show and hide dropdown lists of links in a navigation bar for a mythical university web site. Unlike the other [disclosure navigation menu example](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/disclosure-navigation.html), this example includes top-level links alongside the disclosure buttons.

Similar examples include:

- [Example Disclosure Navigation Menu](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/disclosure-navigation.html)
- [Example Disclosure (Show/Hide) for Answers to Frequently Asked Questions](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/disclosure-faq.html)
- [Example Disclosure (Show/Hide) for an Image Description](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/disclosure-image-description.html)
- [Disclosure (Show/Hide) Card](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/disclosure-card.html)
- [Navigation Menubar Example](https://www.w3.org/WAI/ARIA/apg/menubar/examples/menubar-navigation.html)

#### Example Usage Options

This example demonstrates two different ways of implementing keyboard support. Toggle between them with the following checkbox.

Include optional support for arrow keys, `Home`, and `End`

#### Example

Mythical University

Using a disclosure + link pattern for navigation

[About](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation-hybrid/#mythical-page-content) [Overview](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation-hybrid/#mythical-page-content) [Administration](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation-hybrid/#mythical-page-content) [Facts](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation-hybrid/#mythical-page-content) [Campus Tours](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation-hybrid/#mythical-page-content) [Admissions](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation-hybrid/#mythical-page-content) [Apply](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation-hybrid/#mythical-page-content) [Tuition](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation-hybrid/#mythical-page-content) [Sign Up](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation-hybrid/#mythical-page-content) [Visit](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation-hybrid/#mythical-page-content) [Photo Tour](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation-hybrid/#mythical-page-content) [Connect](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation-hybrid/#mythical-page-content) [Academics](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation-hybrid/#mythical-page-content) [Colleges & Schools](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation-hybrid/#mythical-page-content) [Programs of Study](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation-hybrid/#mythical-page-content) [Honors Programs](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation-hybrid/#mythical-page-content) [Online Courses](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation-hybrid/#mythical-page-content) [Course Explorer](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation-hybrid/#mythical-page-content) [Register for Class](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation-hybrid/#mythical-page-content) [Academic Calendar](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation-hybrid/#mythical-page-content) [Transcripts](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation-hybrid/#mythical-page-content)

##### Home

Sample content section. Activating a link above will update and navigate to this region.

Mythical University footer information

#### Accessibility Features

1. Since this set of links and disclosure buttons provides navigation for the mythical university web site, the list that contains them is wrapped in a navigation landmark named Mythical University.
2. The semantics of the list structure communicate the hierarchy of the navigation system to assistive technology users. The top-level list has three items where each item contains a top-level link and an associated disclosure button. The set of links controlled by a disclosure button is in a list nested inside the list item that contains the button.
3. If a dropdown is open and focus is inside the navigation region, pressing `Esc` will close the dropdown. Moving focus out of the navigation region also closes an open dropdown.
4. Optional navigation keys (Arrow keys, `Home`, and `End`):
  1. Enabling the optional arrow key support prevents the default page scroll behavior when focus is contained within the navigation region.
  2. Optional navigation key support is primarily for the benefit of keyboard users who are not running a screen reader. Screen readers that have both reading and interaction modes intercept these navigation keys and do not pass them to the page when the screen reader is in reading mode. When interacting with this example, such screen readers are typically in reading mode because this example does not use a widget role that triggers screen reader interaction mode.
  3. If implemented, the optional navigation keys supplement, but do not replace, tabbing among buttons and links. This is because the buttons and links are not contained by an element with a widget role, such as `grid`, that is expected to occupy only one stop in the page `Tab` sequence and manage focus for all its descendants.

#### Keyboard Support

| Key | Function |
| --- | --- |
| `Tab` `Shift` + `Tab` | Move keyboard focus among top-level links and buttons, and if a dropdown is open, through links in the dropdown. |
| `Space` or `Enter` | If focus is on a disclosure button, activates the button, which toggles the visibility of the dropdown. If focus is on a link: If any link has `aria-current` set, removes it. Sets `aria-current="page"` on the focused link. Activates the focused link. |
| `Escape` | If a dropdown is open, closes it and sets focus on the button that controls that dropdown. |
| `Down Arrow` or `Right Arrow` (Optional) | If focus is on a top-level link or button with a collapsed dropdown, and it is not the last top-level item, moves focus to the next top-level link or button. if focus is on a top-level button and its dropdown is expanded, moves focus to the first link in the dropdown. If focus is on a link within an expanded dropdown, and it is not the last link, moves focus to the next link. |
| `Up Arrow` or `Left Arrow` (Optional) | If focus is on a top-level link or button, and it is not the first item, moves focus to the previous link or button. If focus is on a link within an expanded dropdown, and it is not the first link, moves focus to the previous link. |
| `Home` (Optional) | If focus is on a top-level link button, and it is not the first item, moves focus to the first item. If focus is on a link within an expanded dropdown, and it is not the first link, moves focus to the first link. |
| `End` (Optional) | If focus is on a top-level link or button, and it is not the last item, moves focus to the last item. If focus is on a link within an expanded dropdown, and it is not the last link, moves focus to the last link. |

#### Role, Property, State, and Tabindex Attributes

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
|  | `aria-controls="IDREF"` | `button` | Indicates that the disclosure button controls visibility of the container identified by the `IDREF` value. |
|  | `aria-expanded="false"` | `button` | Indicates that the container controlled by the disclosure button is *hidden*. CSS attribute selectors (e.g. `[aria-expanded="false"]`) are used to synchronize the visual states with the value of the `aria-expanded` attribute. |
|  | `aria-expanded="true"` | `button` | Indicates that the container controlled by the disclosure button is *visible*. CSS attribute selectors (e.g. `[aria-expanded="true"]`) are used to synchronize the visual states with the value of the `aria-expanded` attribute. |
|  | `aria-current="page"` | `a` | Indicates that the page referenced by the link is currently displayed. |

#### JavaScript and CSS Source Code

- CSS: [disclosure-navigation.css](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/css/disclosure-navigation.css)
- JavaScript: [disclosureMenu.js](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/js/disclosureMenu.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation/ -->

### Example Disclosure Navigation Menu

#### About This Example

##### Important

Although this example uses the word "menu" in the colloquial sense to refer to a set of navigation links, it does not use the WAI-ARIA menu role. This implementation of site navigation does not use the menu role because it does not provide the complex functionality that assistive technologies expect in a widget that has the menu role. Typical site navigation does not need all the [keyboard interactions specified by the menu and menubar pattern](https://www.w3.org/WAI/ARIA/apg/menubar/menu-and-menubar-pattern.html#keyboard_interaction).

The following example demonstrates using the [Disclosure Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure-pattern.html) to show and hide dropdown lists of links in a navigation bar for a mythical university web site. Each disclosure button represents a section of the web site, and expanding it shows a list of links to pages within that section.

Similar examples include:

- [Example Disclosure (Show/Hide) for Answers to Frequently Asked Questions](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/disclosure-faq.html)
- [Example Disclosure (Show/Hide) for an Image Description](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/disclosure-image-description.html)
- [Example Disclosure Navigation Menu with Top-Level Links](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/disclosure-navigation-hybrid.html)
- [Disclosure (Show/Hide) Card](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/disclosure-card.html)
- [Navigation Menubar Example](https://www.w3.org/WAI/ARIA/apg/menubar/examples/menubar-navigation.html)

#### Example Usage Options

This example demonstrates two different ways of implementing keyboard support. Toggle between them with the following checkbox.

Include optional support for arrow keys, `Home`, and `End`

#### Example

About [Overview](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation/#mythical-page-content) [Administration](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation/#mythical-page-content) [Facts](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation/#mythical-page-content) [Campus Tours](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation/#mythical-page-content) Admissions [Apply](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation/#mythical-page-content) [Tuition](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation/#mythical-page-content) [Sign Up](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation/#mythical-page-content) [Visit](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation/#mythical-page-content) [Photo Tour](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation/#mythical-page-content) [Connect](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation/#mythical-page-content) Academics [Colleges & Schools](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation/#mythical-page-content) [Programs of Study](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation/#mythical-page-content) [Honors Programs](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation/#mythical-page-content) [Online Courses](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation/#mythical-page-content) [Course Explorer](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation/#mythical-page-content) [Register for Class](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation/#mythical-page-content) [Academic Calendar](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation/#mythical-page-content) [Transcripts](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation/#mythical-page-content)

##### Mythical University

Sample content section. Activating a link above will update and navigate to this region.

#### Accessibility Features

1. Since this set of disclosure buttons controls visibility of navigation links for the mythical university web site, the list that contains them is wrapped in a navigation landmark named Mythical University.
2. The semantics of the list structure communicates the hierarchy of the navigation system to assistive technology users. The top-level set of three buttons is in a list of three items, and the set of links controlled by each button is contained within a list nested inside the item with the controlling button.
3. If a dropdown is open and focus is inside the navigation region, pressing `Esc` will close the dropdown. Moving focus out of the navigation region also closes an open dropdown. Implementing this `Esc` behavior is necessary to meet the WCAG 2.1 [1.4.13: Content on Hover or Focus](https://www.w3.org/WAI/WCAG21/Understanding/content-on-hover-or-focus.html) criterion.
4. The visual indicator of the show/hide state is created using CSS `::after` pseudo element border styles so the caret is reliably rendered in high contrast mode of operating systems and browsers.
5. Optional navigation keys (Arrow keys, `Home`, and `End`):
  1. Implementing the optional arrow key support prevents the default page scroll behavior when focus is contained within the navigation region.
  2. Optional navigation key support is primarily for the benefit of keyboard users who are not running a screen reader. Screen readers that have both reading and interaction modes intercept these navigation keys and do not pass them to the page when the screen reader is in reading mode. When interacting with this example, such screen readers are typically in reading mode because this example does not use a widget role that triggers screen reader interaction mode.
  3. If implemented, the optional navigation keys supplement, but do not replace, tabbing among buttons and links. This is because the buttons and links are not contained by an element with a widget role, such as `grid`, that is expected to occupy only one stop in the page `Tab` sequence and manage focus for all its descendants.

#### Keyboard Support

| Key | Function |
| --- | --- |
| `Tab` `Shift` + `Tab` | Move keyboard focus among top-level buttons, and if a dropdown is open, into and through links in the dropdown. |
| `Space` or `Enter` | If focus is on a disclosure button, activates the button, which toggles the visibility of the dropdown. If focus is on a link: If any link has `aria-current` set, removes it. Sets `aria-current="page"` on the focused link. Activates the focused link. |
| `Escape` | If a dropdown is open, closes it and sets focus on the button that controls that dropdown. |
| `Down Arrow` or `Right Arrow` (Optional) | If focus is on a button and its dropdown is collapsed, and it is not the last button, moves focus to the next button. if focus is on a button and its dropdown is expanded, moves focus to the first link in the dropdown. If focus is on a link, and it is not the last link, moves focus to the next link. |
| `Up Arrow` or `Left Arrow` (Optional) | If focus is on a button, and it is not the first button, moves focus to the previous button. If focus is on a link, and it is not the first link, moves focus to the previous link. |
| `Home` (Optional) | If focus is on a button, and it is not the first button, moves focus to the first button. If focus is on a link, and it is not the first link, moves focus to the first link. |
| `End` (Optional) | If focus is on a button, and it is not the last button, moves focus to the last button. If focus is on a link, and it is not the last link, moves focus to the last link. |

#### Role, Property, State, and Tabindex Attributes

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
|  | `aria-controls="IDREF"` | `button` | The disclosure button controls visibility of the container identified by the `IDREF` value. |
|  | `aria-expanded="false"` | `button` | Indicates that the container controlled by the disclosure button is *hidden*. CSS attribute selectors (e.g. `[aria-expanded="false"]`) are used to synchronize the visual states with the value of the `aria-expanded` attribute. |
|  | `aria-expanded="true"` | `button` | Indicates that the container controlled by the disclosure button is *visible*. CSS attribute selectors (e.g. `[aria-expanded="true"]`) are used to synchronize the visual states with the value of the `aria-expanded` attribute. |
|  | `aria-current="page"` | `a` | Indicates that the page referenced by the link is currently displayed. |

#### Assistive Technology Support

[Learn how to interpret and use assistive technology support data](https://www.w3.org/WAI/ARIA/about/at-support-tables/at-support-tables.html)

#### JavaScript and CSS Source Code

- CSS: [disclosure-navigation.css](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/css/disclosure-navigation.css)
- JavaScript: [disclosureMenu.js](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/js/disclosureMenu.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```
