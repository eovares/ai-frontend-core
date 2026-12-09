"""Extra Specimen rows for the template review (spec-component-template-review, amendments of 2026-12-07).

Each row is (title, light_html, dark_html, note). The markup uses the Specimen classes of specimens.py; the colors
come from the panel variables, which are the resolved roles of each mode. Nothing here invents a value: an option
without a token is listed as TBD in a11y.py and is not drawn.
"""
import instances
from instances import icon, cell, row

def _both(title, html, note=''):
    return (title, html, html, note)

def _lab(text, cls=''):
    return f'<span class="rw-lab {cls}">{text}</span>'

def _btn(label, sec=False, state=''):
    cls = 'sp-btn' + (' sp-sec' if sec else '') + (f' {state}' if state else '')
    return f'<span class="{cls}">{label}</span>'

def _menu(items):
    return '<div class="rw-menu">' + ''.join(items) + '</div>'

def _mi(label, lead='', trail='', cls=''):
    # disabled menu item: inactive, exempt from 1.4.3 (the axe test skips data-wcag-exempt)
    attr = ' data-wcag-exempt="inactive"' if 'rw-dis' in cls else ''
    return f'<div class="rw-mi {cls}"{attr}><span class="rw-lead">{lead}</span><span class="rw-txt">{label}</span><span class="rw-trail">{trail}</span></div>'

SEP = '<div class="rw-sep"></div>'
CHECK = icon(None, 16, 'check')
ARROW = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg>'
DOT = '<span class="rw-dot"></span>'

def menu_roles():
    return _menu([
        _mi('Show grid', CHECK, '', 'rw-sel'),
        _mi('Show rulers', '', ''),
        SEP,
        _mi('Small', DOT, '', 'rw-sel'),
        _mi('Large', '', ''),
        SEP,
        _mi('Share', '', ARROW),
        _mi('Copy', '', '<span class="rw-kbd">Ctrl+C</span>'),
        _mi('Paste', '', '', 'rw-dis'),
    ])

def toggle_rows():
    def sw(on, label_left=False):
        ic = icon(None, 10, 'check' if on else 'close')
        knob = f'<span class="sp-knob rw-knob">{ic}</span>'
        tg = f'<span class="sp-tg{" s-selected" if on else ""}">{knob}</span>'
        txt = 'Notifications'
        inner = (f'<span class="rw-sw {"rev" if label_left else ""}">{tg}<span>{txt}</span></span>')
        cap = ('on' if on else 'off') + (' · label left' if label_left else ' · label right') + ' · ' + ('toggle.icon.color.on' if on else 'toggle.icon.color.off') + (' · aria-checked="true"' if on else ' · aria-checked="false"')
        return cell(inner, cap)
    r1 = row([sw(True), sw(False)])
    r2 = row([sw(True, True), sw(False, True)])
    return [_both('default · on and off icons, label right', r1, 'role="switch"; the label does not change when the state changes. The icon is a second cue next to color (WCAG 1.4.1).'),
            _both('default · label left', r2)]

def tooltip_rows():
    inner = ('<div class="sp-tipbox center"><div class="sp-tip">Tooltip text</div>' + _btn('Trigger', True) + '</div>')
    return [_both('open · dismiss, hover, persist', row([cell(inner, 'Esc dismisses · the pointer can move onto the tooltip · it stays until dismissed')]),
                  'WCAG 1.4.13: dismissible, hoverable and persistent. Shown on hover and on keyboard focus.')]

def spinner_rows():
    inner = '<span class="rw-sw"><span class="sp-spin-l"></span><span>Loading results</span></span>'
    return [_both('loading · visible label', row([cell(inner, 'role="status" · the label names what is loading')]),
                  'Put aria-busy="true" on the region that loads, not on the spinner.')]

def icon_rows():
    dec = '<span class="rw-sw">' + icon(None, 16, 'info') + '<span>Account settings</span></span>'
    mean = icon(None, 20, 'warning')
    return [_both('default · decorative and meaningful', row([
        cell(dec, 'decorative · aria-hidden="true" · the text names it'),
        cell(mean, 'meaningful · role="img" aria-label="Warning"')]))]

def menu_item_rows():
    sel = '<div class="rw-menu"><div class="rw-mi rw-sel s-hover"><span class="rw-lead">' + CHECK + '</span><span class="rw-txt">Selected, hovered</span><span class="rw-trail"></span></div></div>'
    return [
        _both('default · checkbox, radio, submenu, shortcut, separator, disabled', row([cell(menu_roles(), 'menuitemcheckbox · menuitemradio · submenu arrow menu-item.icon.trailing.color · shortcut text · separator · disabled stays focusable (aria-disabled)')])),
        _both('selected · hover', row([cell(sel, 'selected keeps its fill on hover; the check shows it without the fill')])),
    ]

def dropdown_rows():
    trig = '<div class="sp-in sp-trig">Actions<svg class="sp-chev" width="12" height="12" viewBox="0 0 12 12"><path d="M2 4l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></div>'
    return [_both('open · item roles', row([cell(trig + menu_roles(), 'trigger aria-haspopup="menu" aria-expanded="true" · items menuitem, menuitemcheckbox, menuitemradio')]),
                  'Uses the menu-item and popover tokens; the dropdown has no tokens of its own.')]

def card_rows():
    st = '<div class="sp-card"><b>Card title</b><span>Supporting text.</span></div>'
    cl = '<div class="sp-card rw-click s-focus"><b><span class="rw-a">Card title</span></b><span>Supporting text.</span></div>'
    return [_both('default · static', row([cell(st, 'no ARIA, a heading and text')])),
            _both('default · clickable (stretched link)', row([cell(cl, 'one focusable link on the title; its ::after covers the card; focus ring on the whole card')]),
                  'No nested interactive controls inside a clickable card.')]

def group_rows(kind):
    rnd = ' sp-round' if kind == 'radio' else ''
    def opt(t, cls=''):
        return f'<span class="sp-opt rw-rowopt {cls}"><span class="sp-box{rnd}"></span>{t}</span>'
    grp = ('<div class="rw-fs"><div class="rw-leg">Contact by</div>' + opt('Email') + opt('Phone', 's-hover') + opt('Post') + '</div>')
    cap = 'fieldset + legend' + (' · role="radiogroup"' if kind == 'radio' else '') + ' · hover covers the whole row (' + kind + '.row.background.hover)'
    return [_both('default · group with legend', row([cell(grp, cap)]))]

def field_rows():
    hint = '<label class="sp-lab">Email</label><div class="sp-in">name@example.com</div><div class="sp-help">We only use it to send the receipt.</div>'
    err = ('<label class="sp-lab">Email</label><div class="sp-in s-error">name</div>'
           '<div class="sp-help sp-errtxt rw-err">' + icon(None, 16, 'danger') + '<span>Enter an email address, for example name@example.com.</span></div>')
    return [_both('default · hint', row([cell(hint, 'field.hint.color · aria-describedby')])),
            _both('error · icon and text', row([cell(err, 'field.error.color · field.error.icon.color · aria-invalid="true" · icon + text, not color alone')]))]

def text_field_rows():
    inner = ('<label class="sp-lab">Search</label><div class="sp-in rw-icin">' + icon(None, 16, 'info') + '<span class="rw-grow">Placeholder</span>' + icon(None, 16, 'close') + '</div>'
             '<div class="rw-meta"><span class="sp-help">Hint text</span><span class="sp-help">12 / 80</span></div>')
    return [_both('default · icons, hint, count', row([cell(inner, 'text-field.icon.default · text-field.icon.subtle · hint and count in aria-describedby')]),
                  'Read-only uses the default tokens plus the readonly attribute.')]

def link_rows():
    inl = '<p class="rw-p">Read the <span class="sp-lnk">terms of use</span> before you continue.</p>'
    nt = '<p class="rw-p"><span class="sp-lnk">Help center</span> ' + icon(None, 14, 'plus').replace('display:block', 'display:inline-block;vertical-align:-2px') + '<span class="rw-sr"> (opens in a new tab)</span></p>'
    return [_both('inline in text', row([cell(inl, 'a href · underlined, color is not the only cue (1.4.1)')])),
            _both('new tab', row([cell(nt, 'text "(opens in a new tab)" or an icon with a name · rel="noopener"')]),
                  'The safest default is not to open a new tab (G201).')]

def button_rows():
    return [_both('pressed', row([cell(_btn('Button', False, 's-pressed') + _btn('Button', True, 's-pressed'), 'pressed · aria-pressed only for toggle buttons')])),
            _both('loading · spinner in the icon slot', row([cell('<span class="sp-btn sp-sec rw-loadbtn"><span class="sp-spin-l"></span>Saving</span>', 'aria-disabled="true" · label stays · no opacity token · role="status" announcement')]),
                  'Button loading keeps height and grows by spinner size plus gap.')]

def tag_rows():
    t = '<span class="sp-tag s-selected s-hover">' + icon(None, 14, 'check') + 'Selected<i>×</i></span>'
    return [_both('selected · hover', row([cell(t, 'aria-pressed="true" · keeps its fill on hover; leading check icon.color.default')]))]

def alert_rows():
    inner = ('<div class="sp-alert rw-alert"><b>Payment failed</b><span>Your card was declined. Try another card.</span>'
             '<span class="rw-act">' + _btn('Try again', True) + '</span></div>')
    return [_both('default · title, body, action', row([cell(inner, 'role="alert" for danger · title, body, then the action')]))]

def modal_rows():
    foot = ('<div class="sp-modal"><b>Rename file</b><p>Choose a new name.</p>'
            '<div class="sp-acts"><span class="sp-btn sp-sec">Cancel</span><span class="sp-btn">Save</span></div></div>')
    dng = ('<div class="sp-modal"><b>Delete file?</b><p>This cannot be undone.</p>'
           '<div class="sp-acts"><span class="sp-btn sp-sec">Cancel</span><span class="sp-btn rw-danger">Delete</span></div></div>')
    return [_both('open · footer, primary and secondary', row([cell(foot, 'role="dialog" aria-modal="true" aria-labelledby · modal.footer.gap')])),
            _both('open · danger', row([cell(dng, 'role="alertdialog" · destructive confirmation · focus starts on the safe action')]))]

def popover_rows():
    def one(place):
        pop = '<div class="sp-pop">Popover content</div>'
        trg = _btn('Trigger', True)
        inner = {'top': pop + trg}.get(place, trg + pop)
        return cell(f'<div class="rw-pl {place}">{inner}</div>', f'{place} · trigger aria-expanded="true" aria-controls')
    return [_both('open · placements', row([one('top'), one('bottom')]),
                  'Placement and flip belong to the component; the panel is role="dialog" without aria-modal.')]

def form_rows():
    summ = ('<div class="rw-sum"><b>There is a problem</b>'
            '<ul><li><span class="rw-a">Enter a valid email</span></li><li><span class="rw-a">Choose a country</span></li></ul></div>')
    load = ('<div class="sp-form"><label class="sp-lab">Email</label><div class="sp-in">name@example.com</div>'
            '<div style="margin-top:12px"><span class="sp-btn sp-sec rw-loadbtn"><span class="sp-spin-l"></span>Submitting</span></div></div>')
    return [_both('error · summary', row([cell(summ, 'role="alert" · heading · each link moves focus to its field · each field keeps its own message')])),
            _both('loading · aria-busy', row([cell(load, 'aria-busy="true" on the form region · submit button aria-disabled="true"')]))]

def select_rows():
    t = '<label class="sp-lab">Country</label><div class="sp-in sp-trig">Choose one<svg class="sp-chev" width="12" height="12" viewBox="0 0 12 12"><path d="M2 4l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></div><div class="sp-help">Pick the country of your address.</div>'
    return [_both('default · hint', row([cell(t, 'native select · aria-describedby for the hint; a custom one uses the select-only combobox')]))]

BUILDERS = {
 'toggle': toggle_rows, 'tooltip': tooltip_rows, 'spinner': spinner_rows, 'icon': icon_rows, 'menu-item': menu_item_rows,
 'dropdown': dropdown_rows, 'card': card_rows, 'checkbox': lambda: group_rows('checkbox'), 'radio': lambda: group_rows('radio'),
 'field': field_rows, 'text-field': text_field_rows, 'link': link_rows, 'button': button_rows, 'tag': tag_rows,
 'alert': alert_rows, 'modal': modal_rows, 'popover': popover_rows, 'form': form_rows, 'select': select_rows,
}

def extras(name):
    import rows2
    f = BUILDERS.get(name)
    return (f() if f else []) + rows2.extras(name)

CSS = """
.rw-menu{width:260px;box-sizing:border-box;background:var(--s-bg);color:var(--s-fg);border:1px solid var(--s-line);border-radius:8px;padding:4px 0;text-align:left}
.rw-mi{display:flex;align-items:center;gap:8px;padding:8px 12px;font:400 14px/20px var(--font-sans)}
.rw-mi .rw-lead{width:16px;display:inline-flex;color:var(--s-fg)}
.rw-mi .rw-txt{flex:1}
.rw-mi .rw-trail{display:inline-flex;color:var(--s-sub)}
.rw-mi.rw-sel{background:var(--s-fill-h)}
.rw-mi.s-hover{background:var(--s-fill-h)}
.rw-mi.rw-dis{color:var(--s-dis-fg)}
.rw-sep{height:1px;margin:4px 0;background:var(--s-soft)}
.rw-kbd{font:400 12px/16px var(--font-mono);color:var(--s-sub)}
.rw-dot{width:8px;height:8px;border-radius:50%;background:var(--s-fg);display:inline-block;margin:4px}
.rw-sw{display:inline-flex;align-items:center;gap:10px;font:400 14px/20px var(--font-sans)}
.rw-sw.rev{flex-direction:row-reverse}
.rw-knob{display:flex;align-items:center;justify-content:center}
.rw-knob svg{width:10px;height:10px}
.rw-click{cursor:pointer}
.rw-a{text-decoration:underline;color:var(--s-link)}
.rw-click.s-focus{outline:2px solid var(--s-focus);outline-offset:3px}
.rw-fs{display:flex;flex-direction:column;gap:2px;min-width:200px;text-align:left}
.rw-leg{font:600 14px/20px var(--font-sans);margin-bottom:6px}
.rw-rowopt{padding:8px;border-radius:6px}
.rw-rowopt.s-hover{background:var(--s-fill-h)}
.rw-err{display:flex;gap:6px;align-items:flex-start}
.rw-icin{display:flex;align-items:center;gap:8px}
.rw-grow{flex:1}
.rw-meta{display:flex;justify-content:space-between}
.rw-p{font:400 15px/22px var(--font-sans);margin:0;max-width:260px;text-align:left}
.rw-sr{font:400 12px/16px var(--font-sans);color:var(--s-sub)}
.rw-alert{display:flex;flex-direction:column;gap:6px;align-items:flex-start;max-width:280px}
.rw-act{margin-top:4px}
.rw-danger{background:var(--s-err);color:var(--s-bg)}
.rw-pl{display:flex;flex-direction:column;gap:8px;align-items:center}
.rw-pl.bottom{flex-direction:column}
.rw-sum{border:2px solid var(--s-err);border-radius:8px;padding:12px 16px;text-align:left;max-width:280px;font:400 14px/20px var(--font-sans)}
.rw-sum ul{margin:6px 0 0;padding-left:18px}
.rw-loadbtn{display:inline-flex;align-items:center;gap:8px}
"""

