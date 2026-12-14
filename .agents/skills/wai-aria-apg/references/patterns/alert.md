<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/alert/ -->

# Alert Pattern

## About This Pattern

An [alert](https://www.w3.org/WAI/ARIA/apg/patterns/alert/#alert) is an element that displays a brief, important message in a way that attracts the user's attention without interrupting the user's task. Dynamically rendered alerts are automatically announced by most screen readers, and in some operating systems, they may trigger an alert sound. It is important to note that, at this time, screen readers do not inform users of alerts that are present on the page before page load completes.

Because alerts are intended to provide important and potentially time-sensitive information without interfering with the user's ability to continue working, it is crucial they do not affect keyboard focus. The [Alert Dialog Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/alertdialog/alertdialog-pattern.html) is designed for situations where interrupting work flow is necessary.

It is also important to avoid designing alerts that disappear automatically. An alert that disappears too quickly can lead to failure to meet [WCAG 2.0 success criterion 2.2.3](https://www.w3.org/TR/UNDERSTANDING-WCAG20/time-limits-no-exceptions.html). Another critical design consideration is the frequency of interruption caused by alerts. Frequent interruptions inhibit usability for people with visual and cognitive disabilities, which makes meeting the requirements of [WCAG 2.0 success criterion 2.2.4](https://www.w3.org/TR/UNDERSTANDING-WCAG20/time-limits-postponed.html) more difficult.

## Example

[Alert Example](https://www.w3.org/WAI/ARIA/apg/patterns/alert/examples/alert.html)

## Keyboard Interaction

Not applicable.

## WAI-ARIA Roles, States, and Properties

The widget has a role of [alert](https://www.w3.org/WAI/ARIA/apg/patterns/alert/#alert).

---

## Pattern Examples

<!-- Source: https://www.w3.org/WAI/ARIA/apg/patterns/alert/examples/alert/ -->

### Alert Example

#### About This Example

The below example demonstrates the [Alert Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/alert-pattern.html). Activating the Trigger Alert button causes a message to be inserted into the example alert element.

Similar examples include:

- [Alert Dialog Example](https://www.w3.org/WAI/ARIA/apg/alertdialog/examples/alertdialog.html): A confirmation prompt that demonstrates an alert dialog.

#### Example

This is just a test. A typical alert is triggered by an event, such as an error, warning condition, or the arrival of information that is important in the context of the user's task.

Trigger Alert

#### Accessibility Features

Because an alert is for critical information, assistive technologies may provide special behaviors designed to help call attention to changes in the text of an alert. For example, screen readers may interrupt all other speech and preface announcement of the new alert text with a special sound or phrase.

#### Keyboard Support

No keyboard interaction needed.

#### Role, Property, State, and Tabindex Attributes

| Role | Attribute | Element | Usage |
| --- | --- | --- | --- |
| `alert` |  | `div` | Identifies the element as the container where alert content will be added or updated. |
|  | `aria-live=assertive` | Implicit on `div` | This does not have to be declared in the code because it is implicit in the alert role. Tells assistive technologies to interrupt other processes to provide users with immediate notification of relevant alert container changes. |
|  | `aria-atomic=true` | Implicit on `div` | This does not have to be declared in the code because it is implicit in the alert role. Tells assistive technologies to use the entire content of the alert element as the alert message even if only a portion of it has changed. |

#### Assistive Technology Support

[Learn how to interpret and use assistive technology support data](https://www.w3.org/WAI/ARIA/about/at-support-tables/at-support-tables.html)

#### JavaScript and CSS Source Code

- CSS: [alert.css](https://www.w3.org/WAI/ARIA/apg/patterns/alert/css/alert.css)
- JavaScript: [alert.js](https://www.w3.org/WAI/ARIA/apg/patterns/alert/js/alert.js)

#### HTML Source Code

To copy the following HTML code, please open it in CodePen.

```

```
