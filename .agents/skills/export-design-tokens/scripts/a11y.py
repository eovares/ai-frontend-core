"""Accessibility data for the 20 component pages (spec-component-template-review R-T1, R-T2, R-T3).

A11Y: one block per component (role and element, ARIA by state, keyboard, WCAG criteria, APG pattern).
BASE and STATE_ARIA: the ARIA attribute shown in the caption of each state row (R-T3).
DROP and RENAME: Specimen rows that repeat another row are removed or renamed (R-T2).
TBD: options that have no token yet. They are listed, never drawn (R-T4, T-R8).
RULES: dimensions that are component rules, not tokens (CMP-29, CMP-39, CMP-40).
"""
import html

APG = 'https://www.w3.org/WAI/ARIA/apg/patterns/'

A11Y = {
 'icon': dict(
    role='Decorative: <code>&lt;svg aria-hidden="true"&gt;</code>. Meaningful: <code>role="img"</code> with <code>aria-label</code>.',
    aria=['decorative: <code>aria-hidden="true"</code>', 'meaningful: <code>role="img" aria-label="Warning"</code>', 'inside a named control: decorative'],
    keys='Not interactive: no keys.', wcag='1.1.1 Non-text content, 1.4.11 Non-text contrast (3:1).',
    apg=('Images tutorial (no APG pattern)', 'https://www.w3.org/WAI/tutorials/images/')),
 'spinner': dict(
    role='<code>role="status"</code> on a live region with a visible text label.',
    aria=['loading: <code>role="status"</code> and a text label ("Loading results")', 'region being loaded: <code>aria-busy="true"</code> on the region, not on the spinner', 'reduced motion: still or pulsing indicator, label stays'],
    keys='Not interactive: no keys.', wcag='4.1.3 Status messages, 2.3.3 Animation from interactions, 2.2.2 Pause, stop, hide.',
    apg=('No APG pattern; ARIA status role', 'https://www.w3.org/TR/wai-aria-1.2/#status')),
 'field': dict(
    role='<code>&lt;label for&gt;</code> plus the control; hint and error linked with <code>aria-describedby</code>.',
    aria=['hint: <code>aria-describedby="hint-id"</code>', 'error: <code>aria-invalid="true"</code> and <code>aria-describedby="error-id"</code> (icon + text, never color alone)', 'required: visible text plus <code>required</code>'],
    keys='<kbd>Tab</kbd> moves to the control.', wcag='1.3.1 Info and relationships, 3.3.1 Error identification, 3.3.2 Labels or instructions, 1.4.1 Use of color.',
    apg=('No APG pattern', '')),
 'popover': dict(
    role='Trigger is a button with the disclosure attributes; the panel is <code>role="dialog"</code> without <code>aria-modal</code>, labelled by its heading.',
    aria=['trigger closed: <code>aria-expanded="false"</code> and <code>aria-controls</code>', 'trigger open: <code>aria-expanded="true"</code>', 'panel: <code>role="dialog" aria-labelledby</code>, no <code>aria-modal</code>, no focus trap'],
    keys='<kbd>Enter</kbd> or <kbd>Space</kbd> toggles; <kbd>Esc</kbd> closes and returns focus to the trigger; <kbd>Tab</kbd> moves through the content.',
    wcag='1.4.13 Content on hover or focus, 2.1.1 Keyboard, 2.4.3 Focus order, 4.1.2 Name, role, value.',
    apg=('Disclosure pattern', APG + 'disclosure/')),
 'menu-item': dict(
    role='<code>role="menuitem"</code>, <code>menuitemcheckbox</code> or <code>menuitemradio</code> inside <code>role="menu"</code>.',
    aria=['checkbox and radio items: <code>aria-checked="true|false"</code>, one radio per group; <kbd>Space</kbd> may keep the menu open, <kbd>Enter</kbd> activates and closes it (APG)', 'submenu: <code>aria-haspopup="menu"</code> and <code>aria-expanded</code>', 'disabled: <code>aria-disabled="true"</code>, stays focusable'],
    keys='<kbd>Up</kbd>/<kbd>Down</kbd> move; <kbd>Enter</kbd>/<kbd>Space</kbd> activate; <kbd>Right</kbd> opens a submenu, <kbd>Left</kbd> closes it; <kbd>Home</kbd>/<kbd>End</kbd>; <kbd>Esc</kbd> closes.',
    wcag='2.1.1 Keyboard, 4.1.2 Name, role, value, 1.4.11 Non-text contrast.',
    apg=('Menu pattern', APG + 'menu/')),
 'link': dict(
    role='<code>&lt;a href&gt;</code>; it navigates, a button acts.',
    aria=['current page: <code>aria-current="page"</code>', 'disabled link: avoid; if kept, <code>aria-disabled="true"</code> and no href', 'new tab: text "(opens in a new tab)" or an icon with an accessible name, <code>rel="noopener"</code>'],
    keys='<kbd>Enter</kbd> follows the link.', wcag='1.4.1 Use of color (always underlined), 2.4.4 Link purpose, 2.4.7 Focus visible, G201 new-window warning.',
    apg=('Link pattern', APG + 'link/')),
 'badge': dict(
    role='Decorative element; the parent carries the meaning in its accessible name.',
    aria=['count: parent name includes it, for example <code>aria-label="Inbox, 3 unread"</code>', 'status badge: text stays visible and is not hidden; color is never the only cue', 'count or dot only: the parent names it; hide the badge only when the parent already says it', 'cap the count at "99+"'],
    keys='Not interactive: no keys.', wcag='1.4.1 Use of color, 1.4.3 Contrast (4.5:1), 1.1.1 Non-text content.',
    apg=('No APG pattern', '')),
 'tag': dict(
    role='Static: text in a <code>&lt;span&gt;</code>. Interactive: a <code>&lt;button&gt;</code>. Removable: a second button.',
    aria=['static tag: no ARIA, text only', 'interactive selected tag: <code>aria-pressed="true"</code>', 'remove button: <code>aria-label="Remove {tag name}"</code>', 'disabled: <code>aria-disabled="true"</code>', 'status tag: icon and label, not color alone'],
    keys='<kbd>Enter</kbd>/<kbd>Space</kbd> toggle or remove.', wcag='1.4.1 Use of color, 4.1.2 Name, role, value, 2.5.8 Target size (24 px; 48 px on coarse pointers).',
    apg=('Button pattern (toggle button)', APG + 'button/')),
 'button': dict(
    role='<code>&lt;button&gt;</code>; the visible label is part of the accessible name.',
    aria=['toggle button: <code>aria-pressed="true|false"</code>', 'disabled: <code>aria-disabled="true"</code>', 'loading: <code>aria-disabled="true"</code>, spinner in the icon slot, no <code>aria-busy</code> on the button, <code>role="status"</code> announcement', 'icon only: <code>aria-label</code> required'],
    keys='<kbd>Enter</kbd> and <kbd>Space</kbd> activate.', wcag='2.5.3 Label in name, 4.1.2 Name, role, value, 2.4.7 Focus visible, 1.4.11 Non-text contrast, 2.5.8 Target size.',
    apg=('Button pattern', APG + 'button/')),
 'checkbox': dict(
    role='<code>&lt;input type="checkbox"&gt;</code> in a <code>&lt;fieldset&gt;</code> with a <code>&lt;legend&gt;</code> for a group.',
    aria=['checked: native <code>checked</code> (no ARIA on a native input)', 'mixed: set <code>indeterminate</code>; the browser exposes "mixed"', 'disabled: native <code>disabled</code>', 'error: <code>aria-invalid="true"</code> and a text message'],
    keys='<kbd>Space</kbd> toggles.', wcag='1.3.1 Info and relationships, 3.3.2 Labels, 1.4.11 Non-text contrast, 2.5.8 Target size (the whole row is the target).',
    apg=('Checkbox pattern', APG + 'checkbox/')),
 'radio': dict(
    role='<code>&lt;input type="radio"&gt;</code> in a <code>&lt;fieldset&gt;</code> with a <code>&lt;legend&gt;</code> (radio group).',
    aria=['selected: native <code>checked</code> (no ARIA on a native input)', 'group: <code>&lt;fieldset&gt;</code> and <code>&lt;legend&gt;</code>; <code>role="radiogroup"</code> only for custom radios', 'disabled: native <code>disabled</code>'],
    keys='<kbd>Tab</kbd> enters the group; <kbd>Arrow</kbd> keys move and select; <kbd>Space</kbd> selects.', wcag='1.3.1 Info and relationships, 3.3.2 Labels, 1.4.11 Non-text contrast, 2.5.8 Target size.',
    apg=('Radio group pattern', APG + 'radio/')),
 'toggle': dict(
    role='<code>role="switch"</code> (a button with a switch role, or a checkbox with <code>role="switch"</code>).',
    aria=['on: <code>aria-checked="true"</code>', 'off: <code>aria-checked="false"</code>; a switch has no mixed state', 'the label does not change when the state changes', 'disabled: <code>aria-disabled="true"</code>'],
    keys='<kbd>Space</kbd> toggles; <kbd>Enter</kbd> is optional.', wcag='4.1.2 Name, role, value, 1.4.11 Non-text contrast, 1.4.1 Use of color (on and off icons).',
    apg=('Switch pattern', APG + 'switch/')),
 'card': dict(
    role='Static: a container with a heading. Clickable: one link on the title whose <code>::after</code> covers the card (stretched link).',
    aria=['clickable: one focusable link, no nested interactive controls', 'focus ring on the whole card (<code>:focus-within</code>)', 'there is no ARIA card pattern; use headings and lists'],
    keys='<kbd>Tab</kbd> reaches the link; <kbd>Enter</kbd> follows it.', wcag='1.3.1 Info and relationships, 2.4.4 Link purpose, 2.4.7 Focus visible, 2.5.8 Target size.',
    apg=('No APG pattern; Inclusive Components, Cards', 'https://inclusive-components.design/cards/')),
 'tooltip': dict(
    role='<code>role="tooltip"</code>; the trigger points to it with <code>aria-describedby</code>.',
    aria=['open: trigger <code>aria-describedby="tip-id"</code>', 'shows on hover and on focus', 'content is supplementary; it never holds interactive controls'],
    keys='<kbd>Esc</kbd> dismisses it without moving the pointer or the focus.',
    wcag='1.4.13 Content on hover or focus: dismissible (Esc), hoverable (the pointer can move over it), persistent (stays until dismissed).',
    apg=('Tooltip pattern', APG + 'tooltip/')),
 'text-field': dict(
    role='<code>&lt;input&gt;</code> with a visible <code>&lt;label&gt;</code>.',
    aria=['hint and character count: <code>aria-describedby</code>', 'error: <code>aria-invalid="true"</code>, icon and text message', 'read-only: <code>readonly</code> (default tokens, CMP-84)', 'purpose: <code>autocomplete</code> where it applies'],
    keys='<kbd>Tab</kbd> focuses; typing edits.', wcag='1.3.5 Identify input purpose, 3.3.1 Error identification, 3.3.2 Labels, 1.4.11 Non-text contrast, 2.5.8 Target size.',
    apg=('No APG pattern', '')),
 'alert': dict(
    role='<code>role="status"</code> for info and success; <code>role="alert"</code> for warning and danger.',
    aria=['info, success: <code>role="status"</code> (polite)', 'warning, danger: <code>role="alert"</code> (assertive)', 'dismiss: icon-only button with <code>aria-label="Dismiss"</code>', 'icon and text, not color alone'],
    keys='<kbd>Tab</kbd> reaches the action and the dismiss button.', wcag='4.1.3 Status messages, 1.4.1 Use of color, 1.4.3 Contrast.',
    apg=('Alert pattern', APG + 'alert/')),
 'dropdown': dict(
    role='A menu button: a button with <code>aria-haspopup="menu"</code> that opens a <code>role="menu"</code>.',
    aria=['closed: <code>aria-expanded="false"</code>', 'open: <code>aria-expanded="true"</code> (<code>aria-controls</code> is optional; browsers barely expose it)', 'items: <code>menuitem</code>, <code>menuitemcheckbox</code>, <code>menuitemradio</code> with <code>aria-checked</code>', 'a list of actions uses this component; a panel of content uses the popover'],
    keys='<kbd>Enter</kbd>/<kbd>Space</kbd>/<kbd>Down</kbd> open on the first item; <kbd>Up</kbd> opens on the last item; <kbd>Up</kbd>/<kbd>Down</kbd> move; <kbd>Home</kbd>/<kbd>End</kbd>; <kbd>Esc</kbd> closes and returns focus; type-ahead.',
    wcag='2.1.1 Keyboard, 4.1.2 Name, role, value, 2.4.3 Focus order.',
    apg=('Menu button pattern', APG + 'menu-button/')),
 'modal': dict(
    role='<code>role="dialog"</code> with <code>aria-modal="true"</code>, labelled by its title. A destructive confirmation uses <code>role="alertdialog"</code>.',
    aria=['open: <code>aria-modal="true"</code>, <code>aria-labelledby</code>, <code>aria-describedby</code>', 'danger: <code>role="alertdialog"</code>', 'close: icon-only button with <code>aria-label="Close"</code>', 'the page behind is inert'],
    keys='<kbd>Tab</kbd> stays inside; <kbd>Esc</kbd> closes and returns focus to the trigger; focus moves in on open.',
    wcag='2.4.3 Focus order, 2.1.2 No keyboard trap (Esc exits), 4.1.2 Name, role, value, 1.4.10 Reflow.',
    apg=('Dialog (modal) pattern', APG + 'dialog-modal/')),
 'select': dict(
    role='Native <code>&lt;select&gt;</code> by default. A custom one follows the select-only combobox pattern.',
    aria=['native: no ARIA; <code>disabled</code> and <code>aria-invalid</code> are enough', 'custom: <code>role="combobox"</code>, <code>aria-expanded</code>, <code>aria-controls</code>, <code>aria-activedescendant</code>', 'list: <code>role="listbox"</code>, options <code>aria-selected</code>', 'error: <code>aria-invalid="true"</code> and a text message', 'disabled: native <code>disabled</code>; custom <code>aria-disabled="true"</code>'],
    keys='<kbd>Enter</kbd>/<kbd>Space</kbd>/<kbd>Down</kbd> open; <kbd>Up</kbd>/<kbd>Down</kbd> move; <kbd>Esc</kbd> closes.',
    wcag='4.1.2 Name, role, value, 1.4.11 Non-text contrast, 3.3.1 Error identification.',
    apg=('Select-only combobox', APG + 'combobox/examples/combobox-select-only/')),
 'form': dict(
    role='<code>&lt;form&gt;</code> with an error summary at the top.',
    aria=['error summary: <code>role="alert"</code>, a heading ("There is a problem") and links to each field', 'each field keeps its own message: <code>aria-invalid="true"</code>', 'loading: <code>aria-busy="true"</code> on the form region', 'submit button keeps its label'],
    keys='<kbd>Tab</kbd> moves between fields; <kbd>Enter</kbd> submits; the summary links move focus to the field.',
    wcag='3.3.1 Error identification, 3.3.3 Error suggestion, 3.3.4 Error prevention, 4.1.3 Status messages.',
    apg=('No APG pattern', '')),
}

# Attribute shown in the caption of a state row. BASE is used when the state has no override.
BASE = {
 'icon': 'aria-hidden="true"', 'spinner': 'role="status"', 'field': 'aria-describedby', 'popover': 'aria-expanded="false"',
 'menu-item': 'role="menuitem"', 'link': 'a href', 'badge': 'visible text; a count is named by the parent', 'tag': 'static span, no ARIA',
 'button': 'button, name = label', 'checkbox': 'native checkbox', 'radio': 'native radio', 'toggle': 'role="switch" aria-checked="false"',
 'card': 'no ARIA (static article)', 'tooltip': 'role="tooltip"', 'text-field': 'label for', 'alert': 'role="status" or role="alert"',
 'dropdown': 'aria-haspopup="menu" aria-expanded="false"', 'modal': 'role="dialog"', 'select': 'native select', 'form': 'form',
}
STATE_ARIA = {
 ('checkbox', 'selected'): 'checked', ('checkbox', 'disabled'): 'disabled', ('checkbox', 'mixed'): 'indeterminate (exposed as mixed)',
 ('radio', 'selected'): 'checked', ('radio', 'disabled'): 'disabled',
 ('toggle', 'selected'): 'role="switch" aria-checked="true"', ('toggle', 'disabled'): 'aria-disabled="true"',
 ('button', 'disabled'): 'aria-disabled="true"', ('button', 'pressed'): 'aria-pressed (toggle buttons only)', ('button', 'loading'): 'aria-disabled="true", role="status"',
 ('link', 'disabled'): 'aria-disabled="true"', ('link', 'visited'): 'a href (visited not styled in v1)',
 ('tag', 'selected'): 'aria-pressed="true" (interactive tag)', ('tag', 'disabled'): 'aria-disabled="true" (interactive tag)',
 ('menu-item', 'selected'): 'aria-checked="true"', ('menu-item', 'disabled'): 'aria-disabled="true"',
 ('dropdown', 'open'): 'aria-expanded="true"', ('select', 'open'): 'browser list (custom: aria-expanded="true")',
 ('select', 'error'): 'aria-invalid="true"', ('select', 'disabled'): 'disabled',
 ('text-field', 'error'): 'aria-invalid="true"', ('text-field', 'disabled'): 'aria-disabled="true"', ('text-field', 'success'): 'aria-describedby (message)',
 ('field', 'error'): 'aria-invalid="true"', ('field', 'success'): 'aria-describedby (message)', ('field', 'inherited'): 'aria-describedby (message)',
 ('popover', 'open'): 'aria-expanded="true"', ('tooltip', 'open'): 'aria-describedby="tip-id"', ('modal', 'open'): 'aria-modal="true"',
 ('form', 'loading'): 'aria-busy="true"', ('form', 'error'): 'aria-invalid="true", role="alert" summary', ('form', 'disabled'): 'aria-disabled="true"',
 ('spinner', 'loading'): 'role="status", aria-busy on the region', ('spinner', 'reduced motion'): 'role="status", label stays',
 ('alert', 'dismissible'): 'aria-label="Dismiss"', ('card', 'focus-visible'): 'ring on the card via :focus-within (the link has focus)',
}
# States and rows that repeat another one (R-T2).
DROP = {
 'tooltip': {'closed'}, 'modal': {'closed'}, 'popover': {'closed'},
 'dropdown': {'closed', 'per item'}, 'select': {'per field state'}, 'link': {'all states'},
}
RENAME = {}  # the old link row 'all states' is replaced by the real 'inline in text' row in rows.py

TBD = {
 'badge': ['Dot (small, no content): half of <code>badge.count.height</code>, a component rule (CMP-83). Count is capped at "99+", max 4 characters.'],
 'link': ['Visited color: no token (Q-T3); visited is not styled in v1.'],
 'text-field': ['Read-only state: the default tokens plus the <code>readonly</code> attribute (CMP-84).'],
 'modal': ['Close control has no hover layer in v1 (CMP-81): it uses <code>icon.default</code>.'],
 'alert': ['Close control has no hover layer in v1 (CMP-81): it uses <code>icon.default</code>.'],
 'select': ['Size rows: select takes the text-field heights; no select tokens until the L2 scope opens (Q-T5).'],
 'dropdown': ['No dropdown tokens: it reuses <code>menu-item</code> and <code>popover</code> tokens (Q-T5).'],
 'form': ['No form tokens: it reuses <code>alert</code> and <code>field</code> tokens (Q-T5).'],
}
TOPLAYER = 'Stacking: a native <code>dialog</code> or <code>popover</code> opens in the top layer, so a <code>z-index</code> token has no effect on it. Use z-index only for non-top-layer fallbacks.'
RULES = {
 'dropdown': [TOPLAYER],
 'tooltip': ['Width: <code>max-width: 28ch</code>, no token (CMP-29).', TOPLAYER],
 'modal': ['Width: <code>min(size, 100% - 2 x space.inset.relaxed)</code>; small 400, medium 560 (default), large 800 px; <code>max-height: 100dvh - 2 x margin</code>. A rule, not a token (CMP-39).', TOPLAYER],
 'popover': ['Width: <code>max-content</code> with <code>max-width: min(368px, 100% - 2 x space.inset.default)</code>; <code>max-height: 100dvh - 2 x margin</code>. A rule, not a token (CMP-40).', TOPLAYER],
}

TITLE_ARIA = {
 ('tag', 'interactive tag'): 'button; aria-pressed when selectable',
 ('tag', 'types: read-only, selectable, dismissible'): 'span, or button when interactive',
 ('form', 'fieldset disabled'): 'disabled on the fieldset',
 ('card', 'cards in a list'): 'ul and li',
 ('card', 'footer actions'): 'card with its own button',
 ('modal', 'sizes (rule, not tokens)'): 'role="dialog"',
 ('alert', 'alert, toast, banner, modal, error summary'): 'decision table',
 ('modal', 'dismissal matrix (CMP-23)'): 'role="dialog"',
 ('popover', 'left and right'): 'aria-expanded="true"',
 ('field', 'required and optional'): 'label text, not color alone',
}

def aria_for(name, title):
    """Attribute for the caption of a state row, from the title (for example 'hover' or 'default · with icon')."""
    if 'on and off' in title.lower():
        return 'aria-checked="true" and "false"'
    tl = title.split(' · ')[-1].strip().lower()
    if (name, tl) in TITLE_ARIA:
        return TITLE_ARIA[(name, tl)]
    first = title.split(' · ')[0].strip().lower()
    if (name, first) in STATE_ARIA:
        return STATE_ARIA[(name, first)]
    tail = title.split(' · ')[-1].strip().lower()
    if (name, tail) in STATE_ARIA:
        return STATE_ARIA[(name, tail)]
    return BASE[name]

def block_html(name):
    d = A11Y[name]
    li = ''.join(f'<li>{a}</li>' for a in d['aria'])
    label, url = d['apg']
    return (f'<table><tbody>'
            f'<tr><td>Role and element</td><td>{d["role"]}</td></tr>'
            f'<tr><td>ARIA by state</td><td><ul>{li}</ul></td></tr>'
            f'<tr><td>Keyboard</td><td>{d["keys"]}</td></tr>'
            f'<tr><td>WCAG 2.2</td><td>{d["wcag"]}</td></tr>'
            + (f'<tr><td>APG pattern</td><td>None</td></tr>' if label.startswith('No APG pattern') or 'no APG pattern' in label else
               f'<tr><td>APG pattern</td><td><a href="{html.escape(url)}">{html.escape(label)}</a></td></tr>') +
            f'</tbody></table>')

def notes_html(name):
    out = ''
    if name in RULES:
        out += '<p class="overline" style="margin-top:32px">Rules without a token</p>' + ''.join(f'<p class="note">{r}</p>' for r in RULES[name])
    if name in TBD:
        out += '<p class="overline" style="margin-top:32px">Not drawn</p>' + ''.join(f'<p class="note">{r}</p>' for r in TBD[name])
    return out

import json, os, re
def _walk(o, p, out):
    if isinstance(o, dict):
        if '$value' in o:
            out.append(('.'.join(p), o['$value'])); return
        for k, v in o.items():
            if not k.startswith('$'):
                _walk(v, p + [k], out)

def component_tokens_html(name, repo):
    """Tier 3 tokens of the component (alias -> semantic role), read from tokens/components (G-1 of the gap plan)."""
    f = os.path.join(repo, 'tokens', 'components', f'{name}.tokens.json')
    if not os.path.exists(f):
        return ('<p class="note">No component tokens yet: this component reuses the tokens of L0 and L1 components and the semantic roles (Q-T5).</p>')
    out = []
    _walk(json.load(open(f, encoding='utf-8')), [], out)
    trs = ''
    for n, v in out:
        v = str(v)
        m = re.fullmatch(r'\{([^{}]+)\}', v.strip())
        tgt = m.group(1) if m else v
        trs += f'<tr><td class="code"><code>{html.escape(n)}</code></td><td class="code"><code>{html.escape(tgt)}</code></td></tr>'
    return (f'<table><thead><tr><th scope="col">Component token</th><th scope="col">Alias of (semantic role)</th></tr></thead><tbody>{trs}</tbody></table>')

# T-S3, priority H (CMP-72): rules that are text, not drawings. No token, no value.
RULES_H = {
 'icon': ['Contrast: a meaningful icon needs 3:1 against its background (1.4.11); an icon that only repeats adjacent text is exempt. Sizes: show the four <code>size.icon.*</code> in the part row.'],
 'spinner': ['The live region (<code>role="status"</code>) exists in the page before its text changes, or the announcement can be lost (4.1.3).'],
 'badge': ['A status badge keeps its visible text; a count is capped at "99+" (max 4 characters).'],
 'link': ['Always underlined: color is never the only cue (1.4.1, technique G183).'],
 'button': ['Group order: on a page the primary action comes first; in a dialog footer the secondary sits left and the primary right. RTL mirrors the order with logical alignment. Buttons in one group share a height and, when stacked, an equal width; two or three at most.',
            'Outline hover: the border keeps its color and the fill changes by the hover role; the label does not change.'],
 'toggle': ['Use a toggle only for a change that applies at once. A setting that needs Save is a checkbox.'],
 'tooltip': ['Label vs description: a tooltip that names an icon-only control uses <code>aria-labelledby</code>; extra help uses <code>aria-describedby</code>.',
             'Delay: show on hover after a short delay and at once on focus; hide on <kbd>Esc</kbd>. Touch: no hover, so the content must be reachable another way (a visible hint or a popover).'],
 'select': ['Native by default; the keys are the browser keys. A custom select follows the select-only combobox key table in the Accessibility block.'],
}
for _k, _v in RULES_H.items():
    RULES.setdefault(_k, []).extend(_v)

# T-S3, priority M (CMP-72): options without a token are TBD and not drawn; the rest are rules.
TBD_M = {
 'icon': ['Icon in a disabled control and on a bold fill: uses the role of the parent; no icon token of its own.'],
 'spinner': ['Spinner on a bold fill: no track, only the arc in <code>icon.inverse</code> (CMP-84).'],
 'badge': ['Neutral badge and badge with icon: reuse existing roles; no new token.'],
 'link': ['Inverse link on a dark surface: <code>link.inverse.color</code> aliases <code>text.inverse</code>; hover and pressed thicken the underline instead of changing the color (CMP-84).'],
 'button': ['Ghost or tertiary button: not in v1 (CMP-84).'],
 'field': ['A conditional reveal must not change the focus order and its trigger exposes <code>aria-expanded</code> (WCAG 4.1.2).'],
 'text-field': ['Autofill background: the browser sets it; do not override without a contrast check. Width is fluid and set by the layout; read-only uses the default tokens (CMP-84). RTL: the affixes follow the inline direction.'],
 'select': ['Sizes: the select takes the text-field heights.'],
 'dropdown': ['Menu size is a component rule: min width 160, max width 288, max height 312 with scrolling (CMP-84).'],
 'menu-item': ['Danger item: <code>menu-item.label.color.danger</code> and <code>menu-item.icon.danger.color</code> alias <code>text.danger</code> and <code>icon.danger</code> (CMP-81). Keep the word that says it is destructive.'],
 'card': ['Interactive hover uses <code>background.neutral.hover</code>; the optional arrow uses <code>icon.default</code> (CMP-84).'],
 'tooltip': ['Toggletip (a tooltip opened by a button) is a sibling pattern, not in v1. Forced colors: needs a real border. Arrow and offset: <code>tooltip.arrow.size</code> and <code>tooltip.offset</code> (CMP-84). Show after 400 ms on hover and at once on focus.'],
 'popover': ['The <code>popover</code> attribute values <code>auto</code>, <code>hint</code> and <code>manual</code> differ in light dismiss and stacking; v1 uses <code>auto</code>. Focus moves in only when the content is interactive. Arrow and offset: <code>popover.arrow.size</code> and <code>popover.offset</code> (CMP-84).'],
 'modal': ['Wiring: <code>commandfor</code> and <code>requestClose()</code> with a click-handler fallback (D6).'],
 'alert': ['Accent bar sits on the inline-start side so it mirrors in RTL.'],
}
for _k, _v in TBD_M.items():
    TBD[_k] = TBD.get(_k, []) + _v

RULES.setdefault('button', []).append('Disabled has one token set for every variant (CMP-76): the page shows the two real looks, filled and outline. A disabled button is exempt from contrast (1.4.3, 1.4.11).')
RULES.setdefault('button', []).append('Avoid disabling (CMP-79): prefer an inactive button (aria-disabled="true", focusable, same disabled look) with visible helper text that says why and what to do. Use native disabled only in rare cases, and do not rely on a tooltip alone.')

RULES.setdefault('spinner', []).append('Small inline size reuses <code>size.icon.small</code> or <code>size.icon.x-small</code>; the spinner has no size token of its own (CMP-81).')
RULES.setdefault('link', []).append('Current page (<code>aria-current="page"</code>): mark it with a cue that is not color alone, such as a different font weight or underline (1.4.1; CMP-81). No token.')
RULES.setdefault('field', []).append('Warning message: <code>field.warning.color</code> and <code>field.warning.icon.color</code> alias <code>text.warning</code> and <code>icon.warning</code>; pair with an icon and words (CMP-81).')
