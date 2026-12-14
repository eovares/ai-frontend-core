<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/ -->

# Landmarks Pattern

## About This Pattern

[Landmarks](https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/#landmark) are a set of eight roles that identify the major sections of a page. Each landmark role enables assistive technology users to perceive the start and end of a feature of the high-level page structure that is usually conveyed visually with placement, spacing, color, or borders. For example, the [main](https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/#main) landmark designates the section that contains the main content of the page. In addition to conveying structure, landmarks enable browsers and assistive technologies to facilitate efficient keyboard navigation among sections of a page.

Several landmark roles are implied by HTML elements. For example, the HTML `main` element automatically creates a main landmark region, and the HTML `nav` element creates a navigation landmark region.

Since landmarks are intended to help assistive technology users perceive the high-level structure of a page, their value diminishes as their number grows. For optimum value, a general rule of thumb is that a page contains seven or fewer landmark regions. Another best practice is to ensure that all content is contained within an appropriate landmark region. The [Landmark Regions Practice](https://www.w3.org/WAI/ARIA/apg/practices/landmark-regions/landmark-regions-practice.html) describes ways of using HTML sectioning elements and ARIA landmark roles that will most benefit users.

## Examples

- [Main Landmark Example](https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/main.html)
- [Navigation Landmark Example](https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/navigation.html)
- [Search Landmark Example](https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/search.html)
- [Banner Landmark Example](https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/banner.html)
- [Contentinfo Landmark Example](https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/contentinfo.html)
- [Complementary Landmark Example](https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/complementary.html)
- [Form Landmark Example](https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/form.html)
- [Region Landmark Example](https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/region.html)

## Keyboard Interaction

Not applicable.

## WAI-ARIA Roles, States, and Properties

The [Landmark Regions Practice](https://www.w3.org/WAI/ARIA/apg/practices/landmark-regions/landmark-regions-practice.html) describes the HTML elements, roles, properties, and usage guidelines for each of the landmark region roles.

---

## Pattern Examples

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/HTML5.html -->

### HTML Sectioning Elements

It is important to understand that many HTML sectioning (e.g. `main`, `nav`, `aside` ...) elements by default define ARIA landmarks. If HTML sectioning elements are used without understanding the associated landmark structure, assistive technology users will most likely be confused and less efficient in accessing content and interacting with web pages.

| HTML Element | Default Landmark Role |
| --- | --- |
| `aside` | `complementary` |
| `footer` | `contentinfo` when in context of the `body` element. The `footer` element is **not** a `contentinfo` landmark when it is a descendant of the following HTML sectioning elements: `article` `aside` `main` `nav` `section` |
| `form` | `form` when it has an accessible name using `aria-labelledby`, `aria-label` or `title` attributes |
| `header` | `banner` when in context of the `body` element. The `header` element is **not** a `banner` landmark when it is a descendant of the following HTML sectioning elements: `article` `aside` `main` `nav` `section` |
| `main` | `main` |
| `nav` | `navigation` |
| `section` | `region` when it has an accessible name using `aria-labelledby`, `aria-label` or `title` attribute |

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/at.html -->

### Assistive Technology

The following sections demonstrate how various popular assistive technologies support landmark navigation

- [JAWS Screen Reader for Windows](https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/at.html#jaws)
- [NVDA Screen Reader for Windows](https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/at.html#nvda)
- [VoiceOver Screen Reader for macOS](https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/at.html#vo)
- [ORCA Screen Reader for Linux/Gnome](https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/at.html#orca)
- [SkipTo Landmarks & Headings browser extension](https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/at.html#skipto)

#### JAWS Screen Reader for Windows

The following commands are available in the JAWS screen reader (since version 15) for navigating landmarks:

| Command | Action |
| --- | --- |
| Q | Go to main landmark |
| R | Go to next landmark |
| Shift+R | Go to previous landmark |
| Insert+Control+R | List of landmarks |

Screen shot of list of landmarks in JAWS

[Image: Screen shot of list of landmarks in JAWS]

#### NVDA Screen Reader for Windows

The following commands are available in NVDA screen reader (since version 2014.2) for navigating landmarks:

| Command | Action |
| --- | --- |
| D | Go to next landmark |
| Shift+D | Go to previous landmark |
| NVDA+F7 | List of landmarks |

Screen shot of list of landmarks in NVDA

[Image: Screen shot of list of landmarks in N V D A]

#### VoiceOver Screen Reader for macOS

The following commands are available in VoiceOver screen reader for navigating landmarks:

| Command | Action |
| --- | --- |
| W (Quick Nav) | Go to next landmark |
| Shift+W (Quick Nav) | Go to previous landmark |
| Control+Option+U, then left or right arrow key to landmark list | List of landmarks |

Screen shot of list of landmarks in VoiceOver

[Image: Screen shot of list of landmarks in voice over]

#### ORCA Screen Reader for Linux/GNOME

The following commands are available in ORCA Screen reader for navigating landmarks:

| Command | Action |
| --- | --- |
| M | Next landmark |
| Shift+M | Previous landmark |
| Alt+Shift+M | List of landmarks |

Screen shot of list of landmarks in Orca

[Image: Screen shot of list of landmarks in orca]

#### SkipTo Landmarks & Headings Browser Extension

The SkipTo Landmarks & Headings browser extension implements the [User Agent Accessibility Guidelines 1.0](https://www.w3.org/TR/UAAG/) requirement [9.9 Allow Structured Navigation](https://www.w3.org/TR/UAAG/guidelines.html#tech-nav-structure). It does this by providing keyboard navigation to landmarks and headings on any web page. The keyboard shortcut to open the SkipTo menu is `alt` + `2` on Windows/Linux and `option` + `2` on Mac keyboards.

- [Chrome Extension: Skip to Landmarks & Headings](https://chrome.google.com/webstore/detail/skipto-landmarks-headings/fjkpbfcodhflpdildjbmdhhmcoplghgf)
- [Firefox Extension: Skip to Landmarks & Headings](https://addons.mozilla.org/en-US/firefox/addon/skipto/)

Screen shot of list of landmarks and Headings

[Image: Screen shot of list of landmarks and headings using SkipTo Landmarks & Headings Browser Extension]

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/banner.html -->

### Banner Landmark

A `banner` landmark identifies site-oriented content at the beginning of each page within a website. Site-oriented content typically includes things such as the logo or identity of the site sponsor, and site-specific search tool. A banner usually appears at the top of the page and typically spans the full width.

ARIA 1.2 Specification: [`banner` landmark](https://www.w3.org/TR/wai-aria-1.2/#banner).

#### Design Patterns

- Each page may have one `banner` landmark.
- The `banner` landmark should be a top-level landmark.
- When a page contains nested `document` and/or `application` roles (e.g. typically through the use of `iframe` and `frame` elements), each `document` or `application` role may have one `banner` landmark.
- If a page includes more than one `banner` landmark, each should have a unique label.

- [HTML Techniques](https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/banner.html#tabpanel2)
- [ARIA Techniques](https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/banner.html#tabpanel1)

- The HTML `header` element defines a `banner` landmark when its context is the `body` element.
- The HTML `header` element is not considered a `banner` landmark when it is descendant of any of following elements:
  - `article`
  - `aside`
  - `main`
  - `nav`
  - `section`

##### HTML Example

**<header>** 
   <h1>*website information*<h1> 
   .... *banner content*.... 
**</header>**

A `role="banner"` attribute is used to define a `banner` landmark.

##### ARIA Example

<div **role="banner"**> 
   <h1>*page title identifying website*<h1> 
   .... *banner content*.... 
 </div>

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/complementary.html -->

### Complementary Landmark

A `complementary` landmark is a supporting section of the document, designed to be complementary to the main content at a similar level in the DOM hierarchy, but remains meaningful when separated from the main content.

ARIA 1.2 Specification: [`complementary` landmark](https://www.w3.org/TR/wai-aria-1.2/#complementary)

#### Design Patterns

- `complementary` landmarks should be top level landmarks (e.g. not contained within any other landmarks).
- If the complementary content is not related to the main content, a more general role should be assigned (e.g. `region`).
- If a page includes more than one `complementary` landmark, each should have a unique label.

- [HTML Techniques](https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/complementary.html#tabpanel2)
- [ARIA Techniques](https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/complementary.html#tabpanel1)

Use the HTML `aside` element to define a `complementary` landmark.

##### HTML Example: One Complementary Landmark on Page

When only one complementary landmark on a page, a label is optional.

**<aside>** 
 
   <h2>*Title for complementary area*<h2> 
 
   .... *complementary content area* .... 
 
**</aside>**

##### HTML Example: Multiple Complementary Landmarks

When there is more than one complementary landmark on a page, each should have a unique label.

**<aside aria-labelledby="comp1">** 
 
   <h2 **id="comp1"**>*Title for complementary area 1*</h2> 
 
   ... *complementary content area 1* ... 
 
**</aside>** 
 
**<aside aria-labelledby="comp2">** 
 
   <h2 **id="comp2"**>*Title for complementary area 2*</h2> 
 
   ... *complementary content area 2* ... 
 
**</aside>**

A `role="complementary"` attribute is used to define a `complementary` landmark.

##### ARIA Example: One Complementary Landmark on Page

When only one complementary landmark exists on a page, a label is optional.

<div **role="complementary"**> 
 
   <h2>*Title for complementary area*<h2> 
 
   .... *complementary content area* .... 
 
 </div>

##### ARIA Example: Multiple Complementary Landmarks

When there is more than one complementary landmark on a page, each should have a unique label.

<div **role="complementary" aria-labelledby="comp1"**> 
 
   <h2 **id="comp1"**>*Title for complementary area 1*</h2> 
 
   ... *complementary content area 1* ... 
 
 </div> 
 
 <div **role="complementary" aria-labelledby="comp2"**> 
 
   <h2 **id="comp2"**>*Title for complementary area 2*</h2> 
 
   ... *complementary content area 2* ... 
 
 </div>

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/contentinfo.html -->

### Contentinfo Landmark

A `contentinfo` landmark is a way to identify common information at the bottom of each page within a website, typically called the "footer" of the page, including information such as copyrights and links to privacy and accessibility statements.

ARIA 1.2 Specification: [`contentinfo` landmark](https://www.w3.org/TR/wai-aria-1.2/#contentinfo).

#### Design Patterns

- Each page may have one `contentinfo` landmark.
- The `contentinfo` landmark should be a top-level landmark.
- When a page contains nested `document` and/or `application` roles (e.g. typically through the use of `iframe` and `frame` elements), each `document` or `application` role may have one `contentinfo` landmark.
- If a page includes more than one `contentinfo` landmark, each should have a unique label.

- [HTML Techniques](https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/contentinfo.html#tabpanel2)
- [ARIA Techniques](https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/contentinfo.html#tabpanel1)

- The HTML `footer` element defines a `contentinfo` landmark when its context is the `body` element.
- The HTML `footer` element is not considered a `contentinfo` landmark when it is descendant of any of following elements:
  - `article`
  - `aside`
  - `main`
  - `nav`
  - `section`

##### HTML Example

**<footer>** 
 
   <h2>*Contact, Policies and Legal*<h2> 
 
   .... *contentinfo area content* .... 
 
**</footer>**

A `role="contentinfo"` attribute is used to define a `contentinfo` landmark.

##### ARIA Example

<div **role="contentinfo"**> 
 
   <h2>*Contact, Policies and Legal*<h2> 
 
   .... *contentinfo area content* .... 
 
 </div>

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/form.html -->

### Form Landmark

A `form` landmark identifies a region that contains a collection of items and objects that, as a whole, combine to create a form when no other named landmark is appropriate (e.g. main or search).

ARIA 1.2 Specification: [`form` landmark](https://www.w3.org/TR/wai-aria-1.2/#form)

#### Design Patterns

- Use the `search` landmark instead of the `form` landmark when the form is used for search functionality.
- A `form` landmark should have a label to help users understand the purpose of the form.
- A label for the `form` landmark should be identified using `aria-labelledby` to visible heading element (e.g. an `h1-h6` element).
- If a page includes more than one `form` landmark, each should have a unique label.
- Whenever possible, controls contained in a `form` landmark in an HTML document should use native host semantics:
  - `button`
  - `input`
  - `select`
  - `textarea`

- [HTML Techniques](https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/form.html#tabpanel2)
- [ARIA Techniques](https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/form.html#tabpanel1)

If a `form` element has an accessible name it is considered `form` landmark.

##### HTML Form Landmark Example

Assume the following two forms (e.g. add contact and add organization) can be independently submitted from the same web page.

Add Contact Name E-mail Phone Add Organization Organization WWW

##### Source Code

<**form aria-labelledby="contact"**> 
     <fieldset> 
 
       <legend **id="contact"**>Add Contact </legend> 
 
     ... *form controls add contact* ... 
 
     </fieldset> 
   <**/form**> 
 
   ............... 
 
   <**form aria-labelledby="organization"**> 
     <fieldset> 
 
       <legend **id="organization"**>Add Organization </legend> 
 
     ... *form controls add organization* ... 
 
     </fieldset> 
   <**/form**>

- The `role="form"` attribute defines a form landmark.
- Use the `role="form"` to identify a region of the page; do not use it to identify every form field.

##### ARIA Form Landmark Example

Assume the following two forms (e.g. add contact and add organization) can be independently submitted from the same web page.

Add Contact Name E-mail Phone

Add Organization Organization WWW

##### Source Code

<div **role="form" aria-labelledby="contact"**> 
     <fieldset> 
 
       <legend **id="contact"**>Add Contact </legend> 
 
     ... *form controls add contact* ... 
 
     </fieldset> 
   </div> 
 
   ............... 
 
   <div **role="form" aria-labelledby="organization"**> 
     <fieldset> 
 
       <legend **id="organization"**>Add Organization </legend> 
 
     ... *form controls add organization* ... 
 
     </fieldset> 
   </div>

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/general-principles.html -->

### General Principles

Landmarks provide a powerful way to identify the organization and structure of a web page. The structural information conveyed visually to users should be represented programmatically in the markup using landmark roles. The use of landmark roles supports keyboard navigation to the structure of a web page for screen reader users and provides targets for author-supplied "skip links" and browser extensions that enhance keyboard navigation.

This section is intended to assist designers, developers and quality assurance staff in defining and understanding the importance of logical, usable, and accessible layout for assistive technologies using HTML sectioning elements and ARIA landmark roles.

Due to the complexity of today's web content, if using landmarks, **all perceivable content** should reside in a semantically meaningful landmark in order that content is not missed by the user.

Step 1: Identify the logical structure

- Break the page into perceivable areas called "areas".
- Typically, designers indicate areas visually using alignment and spacing of content.
- Regions can be further defined into logical sub-areas as needed.
- An example of a sub-area is a portlet in a portal application.

Step 2: Assign landmark roles to each area

- Assign landmark roles based on the type of content in the area.
- `banner`, `main`, `complementary` and `contentinfo` landmarks should be top level landmarks.
- Landmark roles can be nested to identify parent/child relationships of the information being presented.
- Note that wrapping the content of a modal dialog in a landmark region is unnecessary. A landmark that wraps modal content cannot provide any benefit to users because it is not perceivable unless the modal is open. In addition, when a modal is open, a landmark containing its content is superfluous because the modal itself is a container that provides both a name and boundaries.

Step 3: Label each area

- If a specific landmark role is used more than once on a web page, it should have a unique label.
- If an area begins with a heading element (e.g. `h1-h6`), it can be used as the label for the area using `aria-labelledby` attribute.
- If an area does not have a heading element, provide a label using the `aria-label` attribute.
- Avoid using the landmark role as part of the label. For example, a navigation landmark with a label "Site Navigation" will be announced by a screen reader as "Site Navigation Navigation". The label should simply be "Site".

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/main.html -->

### Main Landmark

A `main` landmark identifies the primary content of the page.

ARIA 1.2 Specification: [`main` landmark](https://www.w3.org/TR/wai-aria-1.2/#main)

#### Design Patterns

- Each page should have one `main` landmark.
- The `main` landmark should be a top-level landmark.
- When a page contains nested `document` and/or `application` roles (e.g. typically through the use of `iframe` and `frame` elements), each `document` or `application` role may have one `main` landmark.
- If a page includes more than one `main` landmark, each should have a unique label.

- [HTML Techniques](https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/main.html#tabpanel2)
- [ARIA Techniques](https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/main.html#tabpanel1)

Use the HTML `main` element to define a `main` landmark.

##### HTML Example: One Main Landmark

When only one main landmark on a page, a label is optional.

**<main>** 
 
   <h1>*title for main content*<h1> 
 
   .... *main content area* .... 
 
**</main>**

##### HTML Example: Multiple Main Landmarks

When there is more than one main landmark on a page, each should have a unique label.

**<main aria-labelledby="*title1*">** 
 
   <h1 **id="*title1*"**>*title for main content area 1*<h1> 
 
   .... *main content area 1* .... 
 
**</main>** 
 
 .... 
 
**<main aria-labelledby="*title2*">** 
 
   <h1 **id="*title2*"**>*title for main content area 2*<h1> 
 
   .... *main content area 2* .... 
 
**</main>**

A `role="main"` attribute is used to define a `main` landmark.

##### ARIA Example: One Main Landmark

When only one main landmark exists on a page, a label is optional.

<div **role="main">** 
 
   <h1>*title for main content*<h1> 
 
   .... *main content area* .... 
 
 </div>

##### ARIA Example: Multiple Main Landmarks

When there is more than one main landmark on a page, each should have a unique label.

<div **role="main" aria-labelledby="*title1*"**> 
 
   <h1 **id="*title1*"**>*title for main content area 1*<h1> 
 
   .... *main content area 1* .... 
 
 </div> 
 
 .... 
 
 <div **role="main" aria-labelledby="*title2*"**> 
 
   <h1 **id="*title2*"**>*title for main content area 2*<h1> 
 
   .... *main content area 2* .... 
 
 </div>

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/navigation.html -->

### Navigation Landmark

Navigation landmarks provide a way to identify groups (e.g. lists) of links that are intended to be used for website or page content navigation.

ARIA 1.2 Specification: [`navigation` landmark](https://www.w3.org/TR/wai-aria-1.2/#navigation)

#### Design Patterns

- If a page includes more than one `navigation` landmark, each should have a unique label.
- If a `navigation` landmark has an identical set of links as another `navigation` landmark on the page, use the same label for each `navigation` landmark.

- [HTML Techniques](https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/navigation.html#tabpanel2)
- [ARIA Techniques](https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/navigation.html#tabpanel1)

Use the HTML `nav` element to define a `navigation` landmark.

##### HTML Example: One Navigation Landmark

When only one navigation landmark on a page, a label is optional.

**<nav>** 
 
   <h2>*title for navigation area*<h2> 
 
   <ul> 
     <li><a href="page1.html">Link 1</a></li> 
     <li><a href="page2.html">Link 2</a></li> 
     <li><a href="page3.html">Link 3</a></li> 
     <li><a href="page4.html">Link 4</a></li> 
     ..... 
   </ul> 
**</nav>**

##### HTML Example: More Than One Navigation Landmark Example

When there is more than one navigation landmark on a page, each should have a unique label.

**<nav aria-labelledby="*nav1*">** 
 
   <h2 **id="*nav1*"**>*title for navigation 1*<h2> 
 
   <ul> 
     <li><a href="page11.html">Link 1</a></li> 
     <li><a href="page12.html">Link 2</a></li> 
     <li><a href="page13.html">Link 3</a></li> 
     <li><a href="page14.html">Link 4</a></li> 
     ..... 
   </ul> 
**</nav>** 
 
 .... 
 
**<nav aria-labelledby="*nav2*">** 
 
   <h2 **id="*nav2*"**>*title for navigation 2*<h2> 
 
   <ul> 
     <li><a href="page21.html">Link 5</a></li> 
     <li><a href="page22.html">Link 6</a></li> 
     <li><a href="page23.html">Link 7</a></li> 
     <li><a href="page24.html">Link 8</a></li> 
     ..... 
   </ul> 
**</nav>**

A `role="navigation"` attribute is used to define a `navigation` landmark.

#### ARIA Example: One Navigation Landmark

When only one navigation landmark on a page, a label is optional.

<div **role="navigation"**> 
 
   <h2>*title for navigation area*<h2> 
 
   <ul> 
     <li><a href="page1.html">Link 1</a></li> 
     <li><a href="page2.html">Link 2</a></li> 
     <li><a href="page3.html">Link 3</a></li> 
     <li><a href="page4.html">Link 4</a></li> 
     ..... 
   </ul> 
 </div>

##### ARIA Example: More Than One Navigation Landmark

When there is more than one navigation landmark on a page, each should have a unique label.

<div **role="navigation" aria-labelledby="*nav1*"**> 
 
   <h2 **id="*nav1*"**>*title for navigation area 1*<h2> 
 
   <ul> 
     <li><a href="page11.html">Link 1</a></li> 
     <li><a href="page12.html">Link 2</a></li> 
     <li><a href="page13.html">Link 3</a></li> 
     <li><a href="page14.html">Link 4</a></li> 
     ..... 
   </ul> 
 </div> 
 
 .... 
 
 <div **role="navigation" aria-labelledby="*nav2*"**> 
 
   <h2 **id="*nav2*"**>*title for navigation area 2*<h2> 
 
   <ul> 
     <li><a href="page21.html">Link 5</a></li> 
     <li><a href="page22.html">Link 6</a></li> 
     <li><a href="page23.html">Link 7</a></li> 
     <li><a href="page24.html">Link 8</a></li> 
     ..... 
   </ul> 
 </div>

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/region.html -->

### Region Landmark

A `region` landmark is a perceivable section containing content that is relevant to a specific, author-specified purpose and sufficiently important that users will likely want to be able to navigate to the section easily and to have it listed in a summary of the page.

ARIA 1.2 Specification: [`region` landmark](https://www.w3.org/TR/wai-aria-1.2/#region)

#### Design Patterns

- A `region` landmark must have a label.
- If a page includes more than one `region` landmark, each should have a unique label.
- The `region` landmark can be used identify content that named landmarks do not appropriately describe.

- [HTML Techniques](https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/region.html#tabpanel2)
- [ARIA Techniques](https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/region.html#tabpanel1)

Use the HTML `section` element to define a `region` landmark.

##### HTML Example: Using `section[aria-labelledby]` attribute

Defines a label for each region using existing content on the page.

<main> 
 
   <h1>*title for main content area*<h1> 
 
**<section aria-labelledby="region1">** 
 
     <h2 **id="region1"**>title for region area 1</h2> 
 
     ... *content for region area 1* ... 
 
**</section>** 
 
**<section aria-labelledby="region2">** 
 
     <h2 **id="region2"**>title for region area 2</h2> 
 
     ... *content for region area 2* ... 
 
**</section>** 
 
 </main>

##### HTML Example: Using `section[aria-label]` attribute

Defines a label for each region using attribute value that is only visible to assistive technologies.

<main> 
 
   <h1>*title for main content*<h1> 
 
**<section aria-label="title for region area 1">** 
 
     <h2>title for region area 1</h2> 
 
     ... *content for region area 1* ... 
 
**</section>** 
 
**<section aria-label="title for region area 2">** 
 
     <h2>title for region area 2</h2> 
 
     ... *content for region area 2* ... 
 
**</section>** 
 
 </main>

##### HTML Example: Using `section[title]` attribute

Defines a label for each region using attribute value that maybe available as a tooltip on some browsers.

<main> 
 
   <h1>*title for main content*<h1> 
 
**<section title="title for region area 1">** 
 
     <h2>title for region area 1</h2> 
 
     ...content for region area 1... 
 
**</section>** 
 
**<section title="title for region area 2">** 
 
     <h2>title for region area 2</h2> 
 
     ...content for region area 2... 
 
**</section>** 
 
 </main>

A `role="region"` attribute is used to define a `region` landmark.

##### ARIA Example: Using `role="region"` attribute

<div role="main"> 
 
   <h1>*title for main content area*<h1> 
 
   <div **role="region" aria-labelledby="region1"**> 
     <h2 **id="region1"**>title for region area 1</h2> 
 
     ... *content for region area 1* ... 
 
   </div> 
 
   <div **role="region" aria-labelledby="region2"**> 
 
     <h2 **id="region2"**>title for region area 2</h2> 
 
     ... *content for region area 2* ... 
 
   </div> 
 
 </div>

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/resources.html -->

### ARIA Landmark Resources

#### Read More

- [ARIA11: Using ARIA landmarks to identify regions of a page](https://www.w3.org/TR/WCAG20-TECHS/aria#ARIA11) (WCAG 2.0 Technique)
- [ARIA20: Using the region role to identify a region of the page](https://www.w3.org/TR/WCAG20-TECHS/aria#ARIA20) (WCAG 2.0 Technique)
- [WAI-finding with ARIA Landmark Roles](https://alistapart.com/column/wai-finding-with-aria-landmark-roles) (A List Apart)
- [Using WAI-ARIA Landmarks – updated](https://vispero.com/resources/using-wai-aria-landmark-roles/) (Vispero)
- [Basic screen reader commands for accessibility testing](https://vispero.com/resources/basic-screen-reader-commands-for-accessibility-testing/) (Vispero)
- [Screen Reader User Survey #10 Results: Landmarks/Regions](https://webaim.org/projects/screenreadersurvey10/#landmarks) (WebAIM)

#### Tools

- [Headings, Landmarks and Links Browser Extensions](https://opena11y.github.io/h2l-side-panel/) (H2L)
- [SkipTo.js: Browser Extensions](https://skipto-landmarks-headings.github.io/page-script-5/extensions.html)
- [SkipTo.js: Page Script](https://skipto-landmarks-headings.github.io/page-script-5/page-script.html) (used on this page)
- [Landmarks Browser Extension](http://matatk.agrip.org.uk/landmarks/)
- [Accessibility Bookmarklets: Landmark Bookmarklet](https://accessibility-bookmarklets.org/)
- [The Visual ARIA Bookmarklet](https://whatsock.github.io/visual-aria/github-bookmarklet/visual-aria.htm)
- [Accessibility Inspector for WCAG Evaluation](https://opena11y.github.io/ainspector/) (Landmark Rule Category)

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/search.html -->

### Search Landmark

#### Definition

- A `search` landmark contains a collection of items and objects that, as a whole, combine to create search functionality to content on the website.
- ARIA 1.2 Specification: [`search` landmark](https://www.w3.org/TR/wai-aria-1.2/#search)

#### Design Patterns

- Use the `search` landmark instead of the `form` landmark when the form is used for search functionality.
- If a page includes more than one `search` landmark, each should have a unique label.

- [HTML Techniques](https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/search.html#tabpanel2)
- [ARIA Techniques](https://www.w3.org/WAI/ARIA/apg/patterns/landmarks/examples/search.html#tabpanel1)

Use the HTML `search` element to define a `search` landmark.

##### HTML Example

**<search>** 
 
   <input type="search" aria-label="search text" size="20"> 
 
   <input type="submit" value="Search"> 
 
**</search>**

A `role="search"` attribute is used to define a `search` landmark.

##### ARIA Example

<form **role="search"**> 
 
   <input type="search" aria-label="search text" size="20"> 
 
   <input type="submit" value="Search"> 
 
 </form>
