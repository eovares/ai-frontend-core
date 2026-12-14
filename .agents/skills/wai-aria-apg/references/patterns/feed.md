<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/feed/ -->

# Feed Pattern

## About This Pattern

A [feed](https://www.w3.org/WAI/ARIA/apg/patterns/feed/#feed) is a section of a page that automatically loads new sections of content as the user scrolls. The sections of content in a feed are presented in [article](https://www.w3.org/WAI/ARIA/apg/patterns/feed/#article) elements. So, a feed can be thought of as a dynamic list of articles that often appears to scroll infinitely.

The feature that most distinguishes feed from other ARIA patterns that support loading data as users scroll, e.g., a [grid](https://www.w3.org/WAI/ARIA/apg/patterns/grid/grid-pattern.html), is that a feed is a structure, not a widget. Consequently, assistive technologies with a reading mode, such as screen readers, default to reading mode when interacting with feed content. However, unlike most other WAI-ARIA structures, a feed establishes an interoperability contract between the web page and assistive technologies. The contract governs scroll interactions so that assistive technology users can read articles, jump forward and backward by article, and reliably trigger new articles to load while in reading mode.

For example, a product page on a shopping site may have a related products section that displays five products at a time. As the user scrolls, more products are requested and loaded into the DOM. While a static design might include a next button for loading five more products, a dynamic implementation that automatically loads more data as the user scrolls simplifies the user experience and reduces the inertia associated with viewing more than the first five product suggestions. But, unfortunately when web pages load content dynamically based on scroll events, it can cause usability and interoperability difficulties for users of assistive technologies.

The feed pattern enables reliable assistive technology reading mode interaction by establishing the following interoperability agreement between the web page and assistive technologies:

1. In the context of a feed, the web page code is responsible for:
  - Appropriate visual scrolling of the content based on which article contains DOM focus.
  - Loading or removing feed articles based on which article contains DOM focus.
2. In the context of a feed, assistive technologies with a reading mode are responsible for:
  - Indicating which article contains the reading cursor by ensuring the article element or one of its descendants has DOM focus.
  - providing reading mode keys that move DOM focus to the next and previous articles.
  - Providing reading mode keys for moving the reading cursor and DOM focus past the end and before the start of the feed.

Thus, implementing the feed pattern allows a screen reader to reliably read and trigger the loading of feed content while staying in its reading mode.

Another feature of the feed pattern is its ability to facilitate skim reading for assistive technology users. Web page authors may provide both an accessible name and description for each article. By identifying the elements inside of an article that provide the title and the primary content, assistive technologies can provide functions that enable users to jump from article to article and efficiently discern which articles may be worthy of more attention.

## Example

[Infinite Scrolling Feed Example](https://www.w3.org/WAI/ARIA/apg/patterns/feed/examples/feed.html)

## Keyboard Interaction

The feed pattern is not based on a desktop GUI widget so the `feed` role is not associated with any well-established keyboard conventions. Supporting the following, or a similar, interface is recommended.

When focus is inside the feed:

- `Page Down`: Move focus to next article.
- `Page Up`: Move focus to previous article.
- `Control` + `End`: Move focus to the first focusable element after the feed.
- `Control` + `Home`: Move focus to the first focusable element before the feed.

### Note

1. Due to the lack of convention, providing easily discoverable keyboard interface documentation is especially important.
2. In some cases, a feed may contain a nested feed. For example, an article in a social media feed may contain a feed of comments on that article. To navigate the nested feed, users first move focus inside the nested feed. Options for supporting nested feed navigation include:
  - Users move focus into the nested feed from the content of the containing article with `Tab`. This may be slow if the article contains a significant number of links, buttons, or other widgets.
  - Provide a key for moving focus from the elements in the containing article to the first item in the nested feed, e.g., `Alt` + `Page Down`.
  - To continue reading the outer feed, `Control` + `End` moves focus to the next article in the outer feed.
3. In the rare circumstance that a feed article contains a widget that uses the above suggested keys, the feed navigation key will operate the contained widget, and the user needs to move focus to an element that does not utilize the feed navigation keys in order to navigate the feed.

## WAI-ARIA Roles, States, and Properties

- The element that contains the set of feed articles has role [feed](https://www.w3.org/WAI/ARIA/apg/patterns/feed/#feed).
- If the feed has a visible label, the `feed` element has [aria-labelledby](https://www.w3.org/WAI/ARIA/apg/patterns/feed/#aria-labelledby) referring to the element containing the title. Otherwise, the `feed` element has a label specified with [aria-label](https://www.w3.org/WAI/ARIA/apg/patterns/feed/#aria-label).
- Each unit of content in a feed is contained in an element with role [article](https://www.w3.org/WAI/ARIA/apg/patterns/feed/#article). All content inside the feed is contained in an `article` element.
- Each `article` element has [aria-labelledby](https://www.w3.org/WAI/ARIA/apg/patterns/feed/#aria-labelledby) referring to elements inside the article that can serve as a distinguishing label.
- It is optional but strongly recommended for each `article` element to have [aria-describedby](https://www.w3.org/WAI/ARIA/apg/patterns/feed/#aria-describedby) referring to one or more elements inside the article that serve as the primary content of the article.
- Each `article` element has [aria-posinset](https://www.w3.org/WAI/ARIA/apg/patterns/feed/#aria-posinset) set to a value that represents its position in the feed.
- Each `article` element has [aria-setsize](https://www.w3.org/WAI/ARIA/apg/patterns/feed/#aria-setsize) set to a value that represents either the total number of articles that have been loaded or the total number in the feed, depending on which value is deemed more helpful to users. If the total number in the feed is undetermined, it can be represented by a `aria-setsize` value of `-1`.
- When `article` elements are being added to or removed from the `feed` container, and if the operation requires multiple DOM operations, the `feed` element has [aria-busy](https://www.w3.org/WAI/ARIA/apg/patterns/feed/#aria-busy) set to `true` during the update operation. Note that it is extremely important that `aria-busy` is set to `false` when the operation is complete or the changes may not become visible to some assistive technology users.

---

## Pattern Examples

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/feed/examples/feed-display/ -->

##### Recommended Restaurants

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/feed/examples/feed/ -->

### Infinite Scrolling Feed Example

#### About This Example

**NOTE:** The feed role was introduced by WAI-ARIA 1.1. Since native desktop operating systems offer only a few conventions that are applicable to the feed pattern, the implementation of a feed illustrated by this example is intended to serve as as a proposal. Feedback is welcome in [issue 565.](https://github.com/w3c/aria-practices/issues/565)

The example below implements the [Feed Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/feed-pattern.html) for a restaurant review site. To imitate an infinitely scrolling set of data, information about ten restaurants is repeatedly loaded as the user reads the feed. This example includes an article load time selector that simulates data fetch delays.

#### Example Usage Option

The following article loading delay time selector enables simulation of different amounts of latency introduced by data fetches. Such latency can affect assistive technology behavior when using assistive technology functions for navigating by article.

Loading delay 200 ms 400 ms

#### Example

The example feed experience below is presented in an iframe in order not to obstruct from the rest of the content of the page.

Terms of use

#### Keyboard Support

| Key | Function |
| --- | --- |
| `Page Down` | Move focus to next article. |
| `Page Up` | Move focus to previous article. |
| `Control` + `End` | Move focus to the first focusable element after the feed. |
| `Control` + `Home` | Move focus to the first focusable element in the feed. |

#### Role, Property, State, and Tabindex Attributes

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `feed` |  | `div` | Identifies the element that contains the set of feed articles. The feed element is a structural container that it is not focusable. |
|  | `aria-labelledby="IDREF"` | `div` | Provides an accessible name for the feed element. |
|  | `aria-busy="true"` | `div` | Set during the process of loading additional articles. Removed when the article load process is complete. Enables assistive technologies to ignore DOM changes during the load process and then render the changes when the DOM is stable. |
| `article` |  | `div` | Identifies an element that contains content for a feed article. Feed articles and their content are Dynamically created in the JavaScript. |
|  | `tabindex="0"` | `div` | Makes the article element focusable and includes it in the page `Tab` sequence. As the user reads, the feed loads additional articles based on either focus position or scroll position. Assistive technologies can ensure new articles are loaded and correctly visually positioned by ensuring that the article containing the assistive technology reading cursor has or contains DOM focus. |
|  | `aria-labelledby="IDREF_LIST"` | `div` | Identifies one or more elements in the article that provide a distinguishing label. In this example, the restaurant name sufficiently identifies each article. Note: due to the nature of feeds, labels are often not unique. |
|  | `aria-describedby="IDREF_LIST"` | `div` | Refers to the list of elements that provide the main content of the article. Does not include elements that are identically repeated in every article, e.g., does not include the "Bookmark" button. Enables assistive technology users to skim the feed. |
|  | `aria-posinset="INTEGER"` | `div` | Indicates the position of the article in the feed. Numbering starts with 1. Note: If articles are added to the beginning of the feed, all articles are renumbered. |
|  | `aria-setsize="INTEGER"` | `div` | Set to the total number of articles currently contained by the feed element. |

#### JavaScript and CSS Source Code

The following JavaScript and CSS is used by the feed-display.html page:

- CSS: [feedDisplay.css](https://www.w3.org/WAI/ARIA/apg/patterns/feed/css/feedDisplay.css)
- JavaScript: [feed.js](https://www.w3.org/WAI/ARIA/apg/patterns/feed/js/feed.js), [feedDisplay.js](https://www.w3.org/WAI/ARIA/apg/patterns/feed/js/feedDisplay.js), [main.js](https://www.w3.org/WAI/ARIA/apg/patterns/feed/js/main.js), [utils.js](https://www.w3.org/WAI/ARIA/shared/js/utils.js)

#### HTML Source Code

Please open [feed-display.html](https://www.w3.org/WAI/ARIA/apg/patterns/feed/feed-display.html) and view source.
