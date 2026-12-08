"""Component rows of spec-specimen-v2 T-S3, priority H (CMP-72). Same conventions as rows.py:
(title, light_html, dark_html, note); classes from specimens.py; no value invented. Options without a token are
listed as TBD in a11y.py, never drawn."""
from instances import icon, cell, row
from rows import _both, _btn, _menu, _mi, SEP, CHECK

def _opt(t, kind='checkbox', cls='', mark=''):
    rnd = ' sp-round' if kind == 'radio' else ''
    return f'<span class="sp-opt rw-rowopt {cls}"><span class="sp-box{rnd} {cls}">{mark}</span>{t}</span>'

def _fs(legend, opts, extra=''):
    return f'<div class="rw-fs"><div class="rw-leg">{legend}</div>{"".join(opts)}{extra}</div>'

def tag_rows2():
    st = '<span class="sp-tag">Design</span>'
    sel = '<span class="sp-tag s-selected">Design</span>'
    dis = '<span class="sp-tag">Design<i>×</i></span>'
    foc = '<span class="sp-tag s-selected s-focus rw-tagfocus">Design<i>×</i></span>'
    return [_both('default · types: read-only, selectable, dismissible',
                  row([cell(st, 'read-only · span, no ARIA'), cell(sel, 'selectable · button aria-pressed="true"'), cell(dis, 'dismissible · remove button aria-label="Remove Design"')])),
            _both('focus-visible · interactive tag', row([cell(foc, 'border.focus ring · only on an interactive tag')]),
                  'A static tag is not focusable and has no focus row.')]

def link_rows2():
    cur = '<p class="rw-p"><span class="sp-lnk">Home</span> · <span class="sp-lnk">Pricing</span> · <span class="sp-lnk">Docs</span></p>'
    wrap = '<p class="rw-p" style="max-width:150px">Read the <span class="sp-lnk s-focus">terms of use and the privacy policy</span> before you continue.</p>'
    return [_both('default · current page', row([cell(cur, 'aria-current="page" on the link of the current page')]),
                  'The current page is marked with a cue that is not color alone, such as a different font weight or underline (CMP-81); it has no token.'),
            _both('focus-visible · wrapped inline link', row([cell(wrap, 'the focus ring follows every line box of the link')]))]

def toggle_rows2():
    def sw(on):
        tg = f'<span class="sp-tg{" s-selected" if on else ""}"><span class="sp-knob"></span></span>'
        return cell(f'<span class="rw-sw">{tg}<span>{"On" if on else "Off"}</span></span>', 'role="switch" aria-checked="' + ('true' if on else 'false') + '" · state text next to the track')
    return [_both('default · On and Off text', row([sw(True), sw(False)]),
                  'Use a toggle only for a change that applies at once; a form that submits later uses a checkbox.')]

def checkbox_rows2():
    dis = _fs('Updates', [_opt('Email', 'checkbox', 's-disabled', '✓'), _opt('Phone', 'checkbox', 's-disabled')])
    par = _fs('Notifications', [_opt('All', 'checkbox', 's-selected', '−'), _opt('Email', 'checkbox', 's-selected', '✓'), _opt('Phone', 'checkbox', '')])
    err = _fs('Terms', [_opt('I agree', 'checkbox', 's-error')], '<div class="sp-help sp-errtxt rw-err">' + icon(None, 16, 'danger') + '<span>Select at least one option.</span></div>')
    return [_both('disabled · checked and unchecked', row([cell(dis, 'disabled · checked keeps its mark; the label is still readable')])),
            _both('default · parent with mixed children', row([cell(par, 'parent set to indeterminate (exposed as mixed) when some children are checked')])),
            _both('error · group message on the fieldset', row([cell(err, 'aria-describedby on the fieldset · icon and text, not color alone')]))]

def radio_rows2():
    dis = _fs('Plan', [_opt('Basic', 'radio', 's-disabled s-selected'), _opt('Pro', 'radio', 's-disabled')])
    non = _fs('Contact by', [_opt('Email', 'radio'), _opt('Phone', 'radio'), SEP_NONE])
    inl = '<div class="rw-fs"><div class="rw-leg">Answer</div><div style="display:flex;gap:16px">' + _opt('Yes', 'radio') + _opt('No', 'radio') + '</div></div>'
    return [_both('disabled · selected and unselected', row([cell(dis, 'disabled · the selected radio keeps its dot')])),
            _both('default · no pre-selection, "None" option', row([cell(non, 'no radio is checked until the person chooses; add "None" when no choice is valid')])),
            _both('default · inline, two short options', row([cell(inl, 'inline only for two short options; otherwise stack')]))]

SEP_NONE = _opt('None of these', 'radio')

def field_rows2():
    req = ('<label class="sp-lab">Full name <span class="rw-req">(required)</span></label><div class="sp-in">Ada Lovelace</div>'
           '<label class="sp-lab" style="margin-top:12px">Phone <span class="rw-opt">(optional)</span></label><div class="sp-in">+506 8888 0000</div>')
    fs = _fs('Address', [f'<div class="sp-in" style="margin-bottom:8px">Street</div>', '<div class="sp-in">City</div>'])
    return [_both('default · required and optional', row([cell(req, 'field.required.color on the marker · the words are text, not color alone')]),
                  'Recommendation D4: mark optional fields in text; keep the required marker token for the star or word already defined.'),
            _both('default · fieldset and legend', row([cell(fs, 'fieldset + legend names a group of related controls (address, date)')]))]

def text_field_rows2():
    types = ('<table class="rw-tbl"><thead><tr><th scope="col">Data</th><th scope="col">type</th><th scope="col">inputmode</th><th scope="col">autocomplete</th></tr></thead><tbody>'
             '<tr><td>Email</td><td>email</td><td>email</td><td>email</td></tr>'
             '<tr><td>Phone</td><td>tel</td><td>tel</td><td>tel</td></tr>'
             '<tr><td>One-time code</td><td>text</td><td>numeric</td><td>one-time-code</td></tr>'
             '<tr><td>Password</td><td>password</td><td>none</td><td>current-password</td></tr></tbody></table>')
    aff = ('<label class="sp-lab">Price</label><div class="sp-in rw-icin"><span class="rw-fix">$</span><span class="rw-grow">0.00</span><span class="rw-fix">USD</span></div>'
           '<div class="sp-help">Prefix and suffix are outside the value and read by assistive technology as part of the label.</div>')
    pw = ('<label class="sp-lab">Password</label><div class="sp-in rw-icin"><span class="rw-grow">••••••••</span>' + _btn('Show', True) + '</div>'
          '<div class="sp-help">The Show button is a toggle button: aria-pressed, label stays "Show password".</div>')
    return [_both('default · input types', row([cell(types, 'type, inputmode and autocomplete go together (1.3.5)')])),
            _both('default · prefix and suffix', row([cell(aff, 'text-field.icon.subtle for the affixes')])),
            _both('default · password with show toggle', row([cell(pw, 'a button inside the field, 24 px target at least')]),
                  'No maxlength: show a count and let the person type; validate on submit.')]

def dropdown_rows2():
    m = _menu([_mi('Edit'), _mi('Duplicate'), SEP, '<div class="rw-grp">Share</div>', _mi('Copy link'), _mi('Send by email')])
    return [_both('open · group label and separator', row([cell(m, 'role="group" aria-labelledby on the group · separator role="separator" (menu-item.separator)')]),
                  'Item types: action, checkbox, radio, submenu; see the item roles row.')]

def card_rows2():
    one = '<li class="rw-li"><div class="sp-card"><b>Card one</b><span>Supporting text.</span></div></li>'
    lst = '<ul class="rw-ul">' + one + one.replace('one', 'two') + '</ul>'
    foot = ('<div class="sp-card"><b>Card title</b><span>Supporting text.</span><span class="rw-act">' + _btn('Action', True) + '</span></div>')
    return [_both('default · cards in a list', row([cell(lst, 'ul and li: the count and the position are announced')])),
            _both('default · footer actions', row([cell(foot, 'a card with a footer action is not a clickable card: the action is its own control')]),
                  'A clickable card uses the stretched link; the text of the card stays selectable.')]

def popover_rows2():
    def one(place):
        pop = '<div class="sp-pop rw-popsm">Content</div>'
        trg = _btn('Open', True)
        return cell(f'<div class="rw-plh {place}">{trg + pop if place == "right" else pop + trg}</div>', f'{place} · aria-expanded="true"')
    full = ('<div class="sp-pop rw-pophead"><b>Heading</b><span>Body text that explains one thing.</span><span class="rw-act">' + _btn('Got it', True) + '</span></div>')
    scr = '<div class="sp-pop rw-popscroll" tabindex="0"><p>Long content scrolls inside the panel.</p><p>The panel keeps its max height.</p><p>The page behind does not move.</p><p>More text.</p><p>More text.</p></div>'
    return [_both('open · left and right', row([one('left'), one('right')]), 'The browser flips or shifts the panel when it does not fit.'),
            _both('open · heading, body and actions', row([cell(full, 'aria-labelledby on the heading · actions after the body')])),
            _both('open · scrolling content', row([cell(scr, 'max-height from CMP-40 · tabindex="0" on the scroll area if it has no focusable child')]))]

def modal_rows2():
    def m(w, label):
        return (f'<div class="rw-szcol"><div class="sp-modal rw-szmod" style="width:{w}px"><b>Title</b><p>Body</p></div><span class="rw-szcap">{label}</span></div>')
    sizes = row([cell('<div class="rw-szrow">' + m(80, 'small · 400 px') + m(112, 'medium · 560 px (default)') + m(150, 'large · 800 px') + '</div>', 'modal.container widths follow a rule, not tokens (CMP-39)')])
    lng = ('<div class="sp-modal rw-long"><b>Terms</b><div class="rw-scroll" tabindex="0"><p>Long content scrolls.</p><p>The header and the footer stay.</p><p>More text.</p><p>More text.</p><p>More text.</p></div>'
           '<div class="sp-acts"><span class="sp-btn sp-sec">Cancel</span><span class="sp-btn">Accept</span></div></div>')
    dm = ('<table class="rw-tbl"><thead><tr><th scope="col">Variant</th><th scope="col">Esc</th><th scope="col">Backdrop</th><th scope="col">Close button</th></tr></thead><tbody>'
          '<tr><td>Form</td><td>Closes</td><td>No</td><td>Yes, plus Cancel</td></tr>'
          '<tr><td>Informational</td><td>Closes</td><td>Opt-in</td><td>Yes</td></tr>'
          '<tr><td>Danger</td><td>Closes</td><td>No</td><td>Cancel is the safe action</td></tr></tbody></table>')
    dng = ('<div class="sp-modal"><b>Delete file?</b><p id="d">This cannot be undone.</p><div class="sp-acts"><span class="sp-btn sp-sec">Cancel</span><span class="sp-btn rw-danger">Delete</span></div></div>')
    return [_both('open · sizes (rule, not tokens)', sizes, 'Widths are the CMP-39 rule; the drawing is scaled.'),
            _both('open · long content, fixed header and footer', row([cell(lng, 'the body scrolls; max-height from the rule; header and footer stay')])),
            _both('default · dismissal matrix (CMP-23)', row([cell(dm, 'Esc always closes; a click on the backdrop does not unless the dialog is informational')])),
            # Light and dark panels get their own id: a page must not repeat an id (html-validate no-dup-id).
            ('open · danger with described action',
             row([cell(dng.replace('id="d"', 'id="d-light"'), 'role="alertdialog" aria-describedby points to the consequence text · danger button is the confirm action')]),
             row([cell(dng.replace('id="d"', 'id="d-dark"'), 'role="alertdialog" aria-describedby points to the consequence text · danger button is the confirm action')]),
             'Scroll lock: overscroll-behavior: contain on the dialog; the page behind is inert.')]

def alert_rows2():
    body = '<div class="sp-alert rw-alert"><span>Your changes were saved.</span></div>'
    emb = '<div class="sp-alert rw-alert" style="width:220px"><b>Embedded</b><span>Sits inside a card or a section, same component.</span></div>'
    dec = ('<table class="rw-tbl"><thead><tr><th scope="col">Need</th><th scope="col">Use</th></tr></thead><tbody>'
           '<tr><td>Message about the page, stays</td><td>alert</td></tr>'
           '<tr><td>Passing confirmation</td><td>toast (no component yet)</td></tr>'
           '<tr><td>Site-wide notice</td><td>banner (no component yet)</td></tr>'
           '<tr><td>Needs a decision now</td><td>modal</td></tr>'
           '<tr><td>Form errors</td><td>error summary (form)</td></tr></tbody></table>')
    return [_both('default · body only', row([cell(body, 'role="status" · a title is optional')])),
            _both('default · embedded', row([cell(emb, 'same tokens; it never moves focus')])),
            _both('default · alert, toast, banner, modal, error summary', row([cell(dec, 'decision table')]),
                  'Live-region timing: the container exists before the text is inserted, or the announcement can be lost (4.1.3). An alert never moves focus.')]

def form_rows2():
    ok = '<div class="sp-alert rw-alert"><b>Saved</b><span>Your profile was updated.</span></div>'
    srv = ('<div class="rw-sum"><b>There is a problem</b><ul><li>We could not save your changes. Try again in a few minutes.</li></ul></div>')
    sec = _fs('Personal details', ['<div class="sp-in" style="margin-bottom:8px">Name</div>', '<div class="sp-in">Email</div>'])
    dis = ('<div class="rw-fs" style="opacity:1"><div class="rw-leg">Billing</div><div class="sp-in s-disabled">Card number</div></div>')
    return [_both('default · success', row([cell(ok, 'role="status" · focus stays where it is')])),
            _both('error · server error', row([cell(srv, 'same summary pattern; the text does not blame the person')])),
            _both('default · sections with fieldset and legend', row([cell(sec, 'fieldset + legend per section')])),
            _both('disabled · fieldset disabled', row([cell(dis, '<fieldset disabled> disables every control inside; text stays readable')]),
                  'Validation timing: on submit (D3). The error summary text is identical to the inline message and sits above the h1.')]

BUILDERS = {'tag': tag_rows2, 'link': link_rows2, 'toggle': toggle_rows2, 'checkbox': checkbox_rows2, 'radio': radio_rows2,
            'field': field_rows2, 'text-field': text_field_rows2, 'dropdown': dropdown_rows2, 'card': card_rows2,
            'popover': popover_rows2, 'modal': modal_rows2, 'alert': alert_rows2, 'form': form_rows2}

def extras(name):
    f = BUILDERS.get(name)
    return f() if f else []

CSS = """
.sp-box.s-disabled.s-selected{color:var(--s-dis-fg);border-color:var(--s-dis-fg)}
.sp-box.sp-round.s-disabled.s-selected::after{background:var(--s-dis-fg)}
.rw-req,.rw-opt{font-weight:400;color:var(--s-sub)}
.sp-stage table.rw-tbl{border-collapse:collapse;font:400 13px/18px var(--font-sans);text-align:left;background:transparent;color:var(--s-fg);border:0;box-shadow:none}
.sp-stage .rw-tbl th,.sp-stage .rw-tbl td{border:0;border-bottom:1px solid var(--s-soft);padding:6px 10px;background:transparent;color:var(--s-fg);text-transform:none;letter-spacing:0}
.sp-stage .rw-tbl th{font-weight:600;color:var(--s-sub)}
.rw-fix{color:var(--s-sub)}
.rw-grp{padding:8px 12px 2px;font:600 12px/16px var(--font-sans);color:var(--s-sub)}
.rw-ul{list-style:none;margin:0;padding:0;display:flex;gap:12px}
.rw-li{margin:0}
.rw-szrow{display:flex;gap:12px;align-items:flex-end}
.rw-szcol{display:flex;flex-direction:column;align-items:center;gap:6px}
.rw-szcap{font:400 11px/14px var(--font-sans);color:var(--s-sub);max-width:110px}
.sp-modal.rw-szmod{min-width:0;padding:12px}
.rw-ul .sp-card{width:190px}
.rw-plh{display:flex;gap:8px;align-items:center}
.rw-popsm{width:auto;min-width:0;padding:8px 12px}
.rw-alert{text-align:left}
.rw-alert span{text-align:left}
.rw-pophead{display:flex;flex-direction:column;gap:6px;text-align:left}
.rw-popscroll{max-height:80px;overflow:auto;text-align:left}
.rw-popscroll p{margin:0 0 6px}
.rw-long{width:260px;padding-bottom:20px}
.rw-scroll{max-height:70px;overflow:auto;text-align:left;margin:8px 0}
.rw-scroll p{margin:0 0 6px}
.rw-tagfocus{outline:2px solid var(--s-focus);outline-offset:3px}
"""
