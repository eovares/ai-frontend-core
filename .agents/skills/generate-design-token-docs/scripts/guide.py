"""Page sections added by spec-specimen-v2.

GUIDE: Overview (when to use, when not), Do and Don't, Content, Related, per component.
checks_html: the cross-cutting checks table (forced colors, target size, RTL, long text,
text spacing, reduced motion, WCAG 2.2 notes). It documents rules; it adds no token and no value.
anatomy_html: the parts of the component, read from its token table.
"""
import html, re

E = html.escape

INTERACTIVE = {'link', 'tag', 'button', 'checkbox', 'radio', 'toggle', 'card', 'text-field', 'dropdown', 'select',
               'menu-item', 'popover', 'modal', 'alert', 'form', 'field'}

GUIDE = {
 'icon': dict(use='A glyph that backs a label or states a status.', notuse='As the only carrier of a meaning; add text or an accessible name.',
    do=['Use <code>currentColor</code> so the icon follows the text role.', 'Hide it from assistive technology when text sits next to it.'],
    dont=['Do not use color alone to tell icons apart.', 'Do not add a second accessible name beside a visible label.'],
    content='A meaningful icon needs a short name that says what it is, not how it looks.', related=['spinner', 'badge', 'button']),
 'spinner': dict(use='Work in progress with no known end, inside a control or a region.', notuse='When progress is known (use a progress bar) or the wait is very short.',
    do=['Keep a visible text label or a live status text.', 'Put <code>aria-busy</code> on the region being loaded.'],
    dont=['Do not remove the label of the control that is loading.', 'Do not keep the rotation under reduced motion; use a still or pulsing indicator.'],
    content='Name what is loading: "Loading results", not "Loading".', related=['button', 'form', 'alert']),
 'field': dict(use='A label, a hint and a message around one control.', notuse='For a single self-describing control such as a toggle.',
    do=['Link the hint and the error with <code>aria-describedby</code>.', 'Show the error with an icon and text.'],
    dont=['Do not use a placeholder as the label.', 'Do not rely on color to show the error.'],
    content='Label: a noun phrase. Hint: the format or the reason. Error: what went wrong and how to fix it.', related=['text-field', 'select', 'form']),
 'popover': dict(use='Supplementary content tied to a trigger, and it may hold interactive controls.', notuse='A list of actions (use the dropdown) or a task that blocks the page (use the modal).',
    do=['Return focus to the trigger on close.', 'Close on <kbd>Esc</kbd> and on an outside click.'],
    dont=['Do not trap focus.', 'Do not open it on hover alone.'],
    content='Start with a heading that labels the panel; keep the body short.', related=['tooltip', 'dropdown', 'modal']),
 'menu-item': dict(use='One row in a menu, a listbox or a dropdown.', notuse='As a standalone navigation link.',
    do=['Keep the whole row as the target.', 'Show the chosen row with a check mark as well as a fill.'],
    dont=['Do not remove a disabled row from the arrow order.', 'Do not nest interactive controls in a row.'],
    content='Start with a verb for an action; use the plain noun for a choice.', related=['dropdown', 'select', 'popover']),
 'link': dict(use='Navigation to another page or view, or to a place in the same page.', notuse='To run an action (use a button).',
    do=['Keep the underline in every state.', 'Say where it goes in the link text.'],
    dont=['Do not use "click here".', 'Do not disable a link; remove it or explain why.'],
    content='Link text makes sense out of context (2.4.4).', related=['button', 'card']),
 'badge': dict(use='A short status or a count next to another element.', notuse='As an action or a filter (use a tag).',
    do=['Keep the status text visible.', 'Cap a count at "99+".'],
    dont=['Do not use color as the only status cue.', 'Do not make a badge focusable.'],
    content='One or two words, or a number.', related=['tag', 'alert']),
 'tag': dict(use='A label that classifies, or a chip the person can select or remove.', notuse='A status that needs attention (use an alert).',
    do=['Use a button element when the tag is interactive.', 'Name the remove button with the tag text.'],
    dont=['Do not put <code>aria-pressed</code> on a static tag.', 'Do not rely on hue alone for status.'],
    content='An adjective or a short noun, one or two words, in sentence case.', related=['badge', 'button']),
 'button': dict(use='An action: submit, open, confirm, cancel.', notuse='Navigation to another page (use a link).',
    do=['Start the label with a verb.', 'Keep the label visible while loading.'],
    dont=['Do not use a disabled button without a reason nearby.', 'Do not nest a button in a link.'],
    content='Action and object: "Save changes". Icon-only buttons need an <code>aria-label</code>.', related=['link', 'toggle', 'spinner']),
 'checkbox': dict(use='Zero or more choices from a list, or one independent yes or no.', notuse='Exactly one choice from a set (use radios) or an instant setting (use a toggle).',
    do=['Group related boxes in a fieldset with a legend.', 'Make the label part of the target.'],
    dont=['Do not change the label when the state changes.', 'Do not use a mixed state without a parent that controls children.'],
    content='A positive statement the person agrees with.', related=['radio', 'toggle', 'field']),
 'radio': dict(use='Exactly one choice from a short, visible set.', notuse='A long list (use a select) or independent choices (use checkboxes).',
    do=['Group in a fieldset with a legend.', 'Preselect only a safe default.'],
    dont=['Do not leave a lone radio.', 'Do not hide options behind a scroll; use a select for a long list.'],
    content='Options are parallel and short.', related=['checkbox', 'select', 'field']),
 'toggle': dict(use='A setting that applies at once, on or off.', notuse='A choice that needs a Save step (use a checkbox).',
    do=['Keep the label fixed; the state shows the change.', 'Show on and off with more than color.'],
    dont=['Do not use a toggle in a form that submits later.', 'Do not add a mixed state.'],
    content='Name the setting, not the state: "Notifications".', related=['checkbox', 'button']),
 'card': dict(use='A group of related content about one subject, often in a list.', notuse='As the only way to reach important actions.',
    do=['Use one link on the title that covers the card.', 'Put cards in a list.'],
    dont=['Do not nest interactive controls inside a clickable card.', 'Do not draw the focus ring only on the link.'],
    content='A heading first, then a short summary.', related=['link', 'tag', 'badge']),
 'tooltip': dict(use='A short supplementary label on hover or focus.', notuse='Essential information, links or controls.',
    do=['Show on focus as well as on hover.', 'Dismiss on <kbd>Esc</kbd> and keep it while the pointer is over it (1.4.13).'],
    dont=['Do not put interactive content inside.', 'Do not use it as the only label.'],
    content='A few words; no full sentences.', related=['popover']),
 'text-field': dict(use='Free text or a value the person types.', notuse='A choice from a fixed set (use a select or radios).',
    do=['Use a visible label and the right <code>type</code> and <code>autocomplete</code>.', 'Do not set a maximum length that blocks typing; show a count instead.'],
    dont=['Do not use the placeholder as the label.', 'Do not clear the value on error.'],
    content='The hint states the format, with an example when it helps.', related=['field', 'select', 'form']),
 'alert': dict(use='A message about the state of the page or a task.', notuse='A one-off field error (use the field message).',
    do=['Use <code>role="status"</code> for info and success, <code>role="alert"</code> for warning and danger.', 'Say what happened and what to do next.'],
    dont=['Do not auto-dismiss a message that needs action.', 'Do not pile alerts up; group them or keep the most important.'],
    content='A short title, then one sentence of detail.', related=['form', 'modal', 'badge']),
 'dropdown': dict(use='A menu of actions or commands opened from a button.', notuse='Choosing a value for a form field (use a select).',
    do=['Close on <kbd>Esc</kbd> and return focus to the button.', 'Keep items short and verb first.'],
    dont=['Do not put a form inside a menu.', 'Do not use it for navigation between pages.'],
    content='The trigger names the group: "Actions", "More".', related=['menu-item', 'popover', 'select']),
 'modal': dict(use='A task or a decision that needs attention before the person goes on.', notuse='Supplementary content (use a popover) or a passing message (use an alert).',
    do=['Move focus in on open and back to the trigger on close.', 'Always offer Cancel when the task has a form.'],
    dont=['Do not close on a backdrop click when data can be lost.', 'Avoid opening a modal from a modal.'],
    content='A title that states the task; the primary button repeats the verb.', related=['popover', 'alert', 'button']),
 'select': dict(use='One value from a list that is too long for radios. Reduce the options first; a select is the last resort.', notuse='A short visible set (use radios) or actions (use a dropdown).',
    do=['Use the native select unless the list needs custom content.', 'Try fewer options or radios before a select.', 'Keep a visible label.'],
    dont=['Do not use it to navigate.', 'Do not put actions in the list.'],
    content='Options are parallel and sorted in a way that fits the task.', related=['radio', 'dropdown', 'field']),
 'form': dict(use='A set of fields that are sent together.', notuse='A single instant setting (use a toggle).',
    do=['Validate on submit and show an error summary at the top.', 'Link each error to its field.'],
    dont=['Do not lose the data on error.', 'Do not put <code>aria-busy</code> on the submit button.'],
    content='Summary heading: "There is a problem". Each message names the field.', related=['field', 'alert', 'button']),
}

# Components with a pointer target of their own. A non-interactive part has no target size rule.
TARGET = {
 'link': 'Inline links are exempt from 2.5.8; a standalone link has a 24 px target.',
 'tag': '24 px minimum (2.5.8); the remove button is its own target.',
 'button': '24 px minimum (2.5.8); the project control height is larger.',
 'checkbox': 'The whole row is the target, not only the box (2.5.8).',
 'radio': 'The whole row is the target, not only the circle (2.5.8).',
 'toggle': 'The track and the label are one target (2.5.8).',
 'card': 'The stretched link covers the card.',
 'text-field': 'Control height follows <code>size.control</code> (2.5.8).',
 'dropdown': 'The trigger follows <code>size.control</code>; rows follow <code>menu-item.row.height</code>.',
 'select': 'Control height follows <code>size.control</code> (2.5.8).',
 'menu-item': 'The row is the target; its height is <code>menu-item.row.height</code>.',
 'modal': 'The close control has a 48 x 48 px hit area.',
 'alert': 'The action and the close control have a 24 px target at least.',
 'popover': 'Controls inside follow their own component.',
 'form': 'Controls inside follow their own component.',
 'field': 'The control inside follows its own component.',
}

FORCED = {
 'icon': 'Uses <code>currentColor</code>, so it takes the system text color.',
 'spinner': 'Uses <code>currentColor</code>; the label stays.',
 'badge': 'Keep a transparent border so the shape survives.',
 'tag': 'Keep a transparent border so the shape survives.',
 'link': 'Keeps its underline; color changes are not the only cue.',
 'card': 'Needs a real border; a box-shadow disappears.',
 'popover': 'Needs a real border; a box-shadow disappears.',
 'modal': 'Needs a real border; a box-shadow disappears.',
 'dropdown': 'The list needs a real border; a box-shadow disappears.',
 'select': 'Needs a real border.',
 'text-field': 'Needs a real border.',
 'tooltip': 'Needs a real border.',
 'alert': 'Keeps the icon and the text; the fill may vanish.',
 'checkbox': 'The check mark uses a system color and the box keeps its border, so checked never depends on the fill alone.',
 'radio': 'The dot uses a system color and the circle keeps its border, so selected never depends on the fill alone.',
 'toggle': 'Track and knob keep a border; on and off differ by knob position, not by fill alone.',
 'button': 'Keeps a border; focus uses the system focus color.',
 'menu-item': 'The selected row keeps its check mark.',
 'field': 'The message keeps its icon.',
 'form': 'The error summary keeps its border and icon.',
}

def anatomy_html(c):
    seen, out = set(), []
    for r in c['rows']:
        n = r[0].split(',')[0].strip()
        if n.lower() in seen:
            continue
        seen.add(n.lower()); out.append(n)
    return ('<ol class="anat">' + ''.join(f'<li>{E(n)}</li>' for n in out) + '</ol>')

def overview_html(name):
    g = GUIDE[name]
    return (f'<table><tbody><tr><td>Use it for</td><td>{g["use"]}</td></tr>'
            f'<tr><td>Do not use it for</td><td>{g["notuse"]}</td></tr></tbody></table>')

def dodont_html(name):
    g = GUIDE[name]
    li = lambda xs: ''.join(f'<li>{x}</li>' for x in xs)
    return (f'<table><thead><tr><th scope="col">Do</th><th scope="col">Don\'t</th></tr></thead>'
            f'<tbody><tr><td><ul>{li(g["do"])}</ul></td><td><ul>{li(g["dont"])}</ul></td></tr></tbody></table>')

def content_html(name):
    return f'<p class="note">{GUIDE[name]["content"]}</p>'

def related_links(name):
    return ', '.join(f'<a href="component-{r}.html"><code>{r}</code></a>' for r in GUIDE[name]['related'])

def checks_html(name):
    t = TARGET.get(name, 'Not interactive: no target size rule.')
    rows = [
     ('Forced colors', FORCED.get(name, 'Uses system colors; keeps a border or an icon where color carried meaning.')),
     ('Target size (2.5.8)', t),
     ('RTL', 'Use logical properties (<code>padding-inline</code>, <code>inset-inline-start</code>); an accent or an icon sits on the inline-start side.'),
     ('Long text', 'Text wraps; the component grows in height and never clips or truncates a label without a title.'),
     ('Text spacing (1.4.12)', 'No loss of content when line height is 1.5, paragraph spacing 2x, letter spacing 0.12em and word spacing 0.16em.'),
     ('Reduced motion', 'Any motion (spinner, enter and exit) has a still or opacity-only alternative under <code>prefers-reduced-motion</code>.'),
     ('WCAG 2.2', '2.4.11 Focus not obscured: a sticky header must not cover the focus ring. 2.5.7 Dragging: no drag-only action. 3.3.7 Redundant entry: do not ask again for data already given in the same process. 3.3.8 Accessible authentication: no cognitive test to sign in.'
                  if name in ('form', 'field', 'text-field') else
                  '2.4.11 Focus not obscured: a sticky header must not cover the focus ring. 2.5.8 Target size applies where the row above says so.'),
    ]
    trs = ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in rows)
    return f'<table><tbody>{trs}</tbody></table>'

def sections_html(c):
    n = c['name']
    def sec(title, body):
        return f'<section class="block tight"><div class="col"><p class="overline">{title}</p>{body}</div></section>\n'
    return (sec('Overview', overview_html(n)) + sec('Anatomy', anatomy_html(c)) + sec('Do and don\'t', dodont_html(n))
            + sec('Content', content_html(n)) + sec('Cross-cutting checks', checks_html(n)))
