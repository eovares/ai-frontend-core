"""Real rendered instances for Specimen (V-1, V-8, 8.2, 8.3).

Colors and sizes come from the resolved tokens of each mode. Captions show token names only (V-8a, V-5).
"""
import html, re
import specimens, tokres

MISSING = []   # (mode, where, token)
EXEMPT_ATTR = ' data-wcag-exempt="inactive"'  # WCAG 1.4.3 and 1.4.11 exempt inactive components
FAILS = []     # (where, fg, bg, ratio, need)
PANEL = {'light': '#FFFFFF', 'dark': '#1A1E26'}

def esc(s):
    return html.escape(str(s), quote=False)

def tv(flat, name, mode, where):
    if name is None:
        return None
    if name not in flat:
        MISSING.append((mode, where, name))
        return None
    return tokres.resolve(flat[name], flat)

def ok(fg, bg, need, where):
    if not (isinstance(fg, str) and fg.startswith('#') and isinstance(bg, str) and bg.startswith('#')):
        return
    r = specimens._contrast(fg, bg)
    if r < need:
        FAILS.append((where, fg, bg, round(r, 2), need))

def px(v):
    m = re.match(r'^\s*(-?[\d.]+)\s*px\s*$', str(v or ''))
    return f'{float(m.group(1)):g}px' if m else None

GLYPHS = {
    'plus': '<path d="M12 5v14M5 12h14"/>',
    'info': '<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7h.01"/>',
    'success': '<circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.5 2.5L16 9.5"/>',
    'warning': '<path d="M12 3.5l9.5 16.5h-19z"/><path d="M12 10v4.5M12 17h.01"/>',
    'danger': '<circle cx="12" cy="12" r="9"/><path d="M9 9l6 6M15 9l-6 6"/>',
    'close': '<path d="M6 6l12 12M18 6L6 18"/>',
    'minus': '<path d="M6 12h12"/>',
    'check': '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    'discovery': '<path d="M12 3l2.6 5.6 6.1.7-4.5 4.2 1.2 6-5.4-3.1-5.4 3.1 1.2-6-4.5-4.2 6.1-.7z"/>',
}
def icon(color, size=16, key='plus'):
    c = color or 'currentColor'
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="display:block;flex:none;color:{c}">'
            f'{GLYPHS.get(key, GLYPHS["plus"])}</svg>')

def cell(inner, caption):
    return f'<div class="sp-icell">{inner}<span class="sp-icap">{esc(caption)}</span></div>'

def row(cells, col=False):
    cls = 'sp-row sp-col' if col else 'sp-row'
    return f'<div class="{cls}">{"".join(cells)}</div>'

def block(title, light, dark, note=''):
    # plain text: srow() adds the <p class="note"> wrapper once and escapes it
    return (title, light, dark, note)

# ---------- Button (8.2 matrix B, 8.3 instances)
BUTTONS = [
    ('primary', 'background.brand', 'text.inverse', 'icon.inverse', None, None),
    ('secondary', 'background.neutral', 'text.default', 'icon.default', 'border.control', '1px'),
    ('outline secondary', None, 'text.default', 'icon.default', 'border.control', '2px'),
    ('danger', 'background.danger.bold', 'text.inverse', 'icon.inverse', None, None),
    ('warning', 'background.warning.bold', 'text.on-warning-bold', 'text.on-warning-bold', None, None),
]
BTN_SIZES = [('small', 'size.control.small'), ('medium', 'size.control.medium'), ('large', 'size.control.large')]
BTN_STATES = ['default', 'hover', 'focus', 'disabled']

def button_cell(flat, mode, v, state, size_tok, with_icon=False):
    name, fill, lab, ico, bd, bw = v
    where = f'button/{name}/{state}/{size_tok}'
    if state == 'disabled':
        f_tok, l_tok, i_tok = 'background.disabled', 'text.disabled', 'icon.disabled'
        b_tok = 'border.disabled' if (bd and not fill) else None
        b_width = bw or '2px'
    else:
        f_tok = fill
        if fill and state == 'hover' and (fill + '.hover') in flat:
            f_tok = fill + '.hover'
        l_tok, i_tok, b_tok = lab, ico, bd
        b_width = bw or '2px'
    bg = tv(flat, f_tok, mode, where) if f_tok else None
    fg = tv(flat, l_tok, mode, where)
    ic = tv(flat, i_tok, mode, where)
    bc = tv(flat, b_tok, mode, where) if b_tok else None
    h = px(tv(flat, size_tok, mode, where)) or '48px'
    rad = px(tv(flat, 'radius.control', mode, where)) or '6px'
    focus = tv(flat, 'border.focus', mode, where)
    panel = PANEL[mode]
    if state != 'disabled':
        ok(fg, bg or panel, 4.5, where)
    if bc and state != 'disabled':  # disabled controls are exempt from 3:1
        ok(bc, panel, 3, where + '/border')
    outline = f'outline:2px solid {focus};outline-offset:3px;' if (state == 'focus' and focus) else ''
    style = (f'background:{bg or "transparent"};color:{fg or "inherit"};'
             f'border:{b_width} solid {bc or "transparent"};height:{h};border-radius:{rad};'
             f'padding:0 16px;display:inline-flex;align-items:center;gap:8px;box-sizing:border-box;'
             f'font:600 16px/24px var(--font-sans);white-space:nowrap;{outline}')
    cap = f'{name} · fill {f_tok or "none"}'
    glyph = icon(ic, 16, "plus") if with_icon else ''
    # trailing icon after the label (trailing is reserved for disclosure)
    attr = EXEMPT_ATTR if state == 'disabled' else ''  # inactive control: exempt from 1.4.3 and 1.4.11
    return cell(f'<span style="{style}"{attr}>Button{glyph}</span>', cap)

# Disabled has one token set for every variant: show the two real looks, filled and outline.
DIS_FILLED = ('primary, secondary, danger, warning', 'background.brand', 'text.inverse', 'icon.inverse', None, None)
DIS_OUTLINE = BUTTONS[2]
DIS_ICON = [('primary, secondary, danger, warning', 'background.brand', 'icon.inverse', None, None), (BUTTONS[2][0], None, 'icon.default', 'border.control', '2px')]

def button_blocks(mode):
    flat = specimens._flat(mode)
    out = []
    for st in BTN_STATES:
        vs = [DIS_FILLED, DIS_OUTLINE] if st == 'disabled' else BUTTONS
        cells = [button_cell(flat, mode, v, st, 'size.control.medium') for v in vs]
        out.append(specimens.ghead('Variants') + row(cells))
    return out

def button_icon_rows(mode, state='default'):
    flat = specimens._flat(mode)
    vs = [DIS_FILLED, DIS_OUTLINE] if state == 'disabled' else BUTTONS
    cells = [button_cell(flat, mode, v, state, 'size.control.medium', with_icon=True) for v in vs]
    return row(cells)

# Same five variants as the labelled button; the icon takes the variant's icon token.
ICON_BUTTONS = [(n, f, i, b, bw) for n, f, _l, i, b, bw in BUTTONS]

def icon_button_cell(flat, mode, kind, fill, ic_tok, bd_tok, bw='2px', state='default'):
    where = f'button/icon-only/{kind}/{state}'
    if state == 'disabled':
        f_tok = 'background.disabled' if fill else None
        i_tok = 'icon.disabled'
        b_tok = 'border.disabled' if (bd_tok and not fill) else None
    else:
        f_tok = fill
        if fill and state == 'hover' and (fill + '.hover') in flat:
            f_tok = fill + '.hover'
        i_tok, b_tok = ic_tok, bd_tok
    bg = tv(flat, f_tok, mode, where) if f_tok else None
    ic = tv(flat, i_tok, mode, where)
    bc = tv(flat, b_tok, mode, where) if b_tok else None
    b_width = bw or '2px'
    h = px(tv(flat, 'size.control.medium', mode, where)) or '48px'
    rad = px(tv(flat, 'radius.control', mode, where)) or '6px'
    focus = tv(flat, 'border.focus', mode, where)
    if state != 'disabled':  # disabled controls are exempt from contrast (WCAG 1.4.3, 1.4.11)
        ok(ic, bg or PANEL[mode], 3, where + '/icon')  # icon is non-text: 3:1 (WCAG 1.4.11)
        if bc:
            ok(bc, PANEL[mode], 3, where + '/border')
    outline = f'outline:2px solid {focus};outline-offset:3px;' if (state == 'focus' and focus) else ''
    style = (f'background:{bg or "transparent"};border:{b_width} solid {bc or "transparent"};'
             f'width:{h};height:{h};border-radius:{rad};display:inline-flex;align-items:center;'
             f'justify-content:center;box-sizing:border-box;{outline}')
    cap = f'{kind} · fill {f_tok or "none"}'
    attr = EXEMPT_ATTR if state == 'disabled' else ''  # inactive control: exempt from 1.4.3 and 1.4.11
    return cell(f'<span style="{style}"{attr}>{icon(ic, 20, "plus")}</span>', cap)

def icon_button_rows(mode, state='default'):
    flat = specimens._flat(mode)
    items = DIS_ICON if state == 'disabled' else ICON_BUTTONS
    return row([icon_button_cell(flat, mode, k, f, i, b, bw, state) for k, f, i, b, bw in items])

def button_size_rows(mode):
    flat = specimens._flat(mode)
    parts = []
    for label, tok in BTN_SIZES:
        h = px(tv(flat, tok, mode, 'button/size/' + label)) or ''
        cells = [button_cell(flat, mode, v, 'default', tok) for v in BUTTONS]
        parts.append(f'<p class="sp-sizelbl">{esc(label)} · {esc(tok)} · {esc(h)}</p>' + row(cells))
    return specimens.ghead('Sizes') + ''.join(parts)

# ---------- Badge (subtle and bold, five statuses)
STATUSES = ['info', 'success', 'warning', 'danger', 'discovery']

def badge_row(flat, mode, fam):
    cells = []
    for st in STATUSES:
        where = f'badge/{st}/{fam}'
        fill = f'background.{st}.{fam}'
        bg = tv(flat, fill, mode, where)
        lab = 'text.default' if fam == 'subtle' else ('text.on-warning-bold' if st == 'warning' else 'text.inverse')
        fg = tv(flat, lab, mode, where)
        # On a bold fill the icon takes the same pairing as the label; icon.<status> is for subtle fills.
        ic_tok = lab if fam == 'bold' else f'icon.{st}'
        ic = tv(flat, ic_tok, mode, where)
        ok(fg, bg or PANEL[mode], 4.5, where)
        if fam == 'bold':
            ok(ic, bg or PANEL[mode], 4.5, where + '/icon')
        style = (f'background:{bg};color:{fg};border-radius:999px;padding:2px 10px;display:inline-flex;'
                 f'align-items:center;gap:6px;font:600 12px/16px var(--font-sans);box-sizing:border-box')
        cells.append(cell(f'<span style="{style}">{icon(ic, 14, st)}{st.capitalize()}</span>',
                          f'{fam} · fill {fill}'))
    return row(cells)

# ---------- Alert (status variants with icon and text, V-7; role note Q-S6)
ALERTS = [('info', 'status'), ('success', 'status'), ('warning', 'alert'), ('danger', 'alert')]

def alert_row(flat, mode):
    cells = []
    for st, role in ALERTS:
        where = f'alert/{st}'
        bg = tv(flat, f'background.{st}.subtle', mode, where)
        bc = tv(flat, f'border.{st}', mode, where)
        ic = tv(flat, f'icon.{st}', mode, where)
        fg = tv(flat, 'text.default', mode, where)
        bw = px(tv(flat, 'border.width.default', mode, where)) or '1px'
        ok(fg, bg or PANEL[mode], 4.5, where)
        ok(bc, PANEL[mode], 3, where + '/border')
        inner = (f'<div style="width:100%;max-width:220px;box-sizing:border-box;background:{bg};color:{fg};'
                 f'border:{bw} solid {bc};border-radius:8px;padding:10px 12px;'
                 f'font:400 14px/20px var(--font-sans)">'
                 f'<div style="display:flex;align-items:center;gap:8px;font-weight:600">{icon(ic, 18, st)}{st.capitalize()}</div>'
                 f'<div>Message text for the user.</div></div>')
        cells.append(cell(inner, f'{st} · background.{st}.subtle'))  # border and icon tokens: block note (V1/D-L5)
    return row(cells)

# ---------- Tag (five accent tones in one default row; neutral states)
TONES = ['blue', 'teal', 'purple', 'magenta', 'gray']
TAG_STATES = [('default', 'background.neutral'), ('hover', 'background.neutral.hover'),
              ('selected', 'background.selected'), ('disabled', 'background.disabled')]

def tag_style(bg, fg, extra=''):
    return (f'background:{bg};color:{fg};border-radius:999px;padding:4px 12px;display:inline-flex;'
            f'align-items:center;gap:8px;font:500 14px/20px var(--font-sans);box-sizing:border-box;{extra}')

def tag_tones_row(flat, mode):
    cells = []
    for t in TONES:
        where = f'tag/accent/{t}'
        bg = tv(flat, f'background.accent.{t}.subtle', mode, where)
        fg = tv(flat, 'text.default', mode, where)
        ic = tv(flat, 'icon.subtle', mode, where)
        ok(fg, bg or PANEL[mode], 4.5, where)
        bd = tv(flat, 'border.control', mode, where)
        ok(bd, PANEL[mode], 3, where + '/border')
        glyph = f'<span style="{tag_style(bg, fg, "border:1px solid " + bd + ";box-sizing:border-box")}">{t.capitalize()}{icon(ic, 12, "close")}</span>'
        cap = f'<span class="sp-icap">accent {t} · background.accent.{t}.subtle</span>'  # label and icon tokens: block note (V3)
        cells.append(f'<div class="sp-icell">{glyph}{cap}</div>')
    return row(cells)

def tag_status_row(flat, mode, with_icon):
    cells = []
    for st in STATUSES:
        where = f'tag/status/{st}'
        bg = tv(flat, f'background.{st}.subtle', mode, where)
        fg = tv(flat, 'text.default', mode, where)
        bd = tv(flat, 'border.control', mode, where)
        ok(fg, bg or PANEL[mode], 4.5, where)
        ok(bd, PANEL[mode], 3, where + '/border')
        lead, cap = '', f'{st} · background.{st}.subtle'
        if with_icon:
            ic_lead = tv(flat, f'icon.{st}', mode, where)
            ok(ic_lead, bg or PANEL[mode], 3, where + '/icon')  # non-text: 3:1
            lead = icon(ic_lead, 12, st)
        rm = icon(tv(flat, 'icon.subtle', mode, where), 12, 'close')
        style = tag_style(bg or 'transparent', fg, f'border:1px solid {bd};box-sizing:border-box')
        cells.append(cell(f'<span style="{style}">{lead}{st.capitalize()}{rm}</span>', cap))
    return row(cells)

def tag_state_row(flat, mode, state, tok):
    where = f'tag/neutral/{state}'
    bg = tv(flat, tok, mode, where)
    fg = tv(flat, 'text.disabled' if state == 'disabled' else 'text.default', mode, where)
    ic = tv(flat, 'icon.subtle', mode, where)
    outline = ''
    if state == 'selected':
        bc = tv(flat, 'border.control', mode, where)
        outline = f'border:1px solid {bc};'
    ok(fg, bg or PANEL[mode], 4.5, where) if state != 'disabled' else None
    attr = EXEMPT_ATTR if state == 'disabled' else ''  # inactive tag: exempt from 1.4.3
    return row([cell(f'<span style="{tag_style(bg or "transparent", fg, outline)}"{attr}>Tag{icon(ic, 12, "close")}</span>',
                     f'neutral · {state} · fill {tok} · label {"text.disabled" if state == "disabled" else "text.default"}')])

# ---------- Spinner sizes and text field sizes (8.2 size rows)
def spinner_size_rows(mode):
    flat = specimens._flat(mode)
    cells = []
    for label, tok in [('medium', 'size.icon.medium'), ('large', 'size.icon.large')]:
        where = 'spinner/' + label
        s = px(tv(flat, tok, mode, where)) or '24px'
        arc = tv(flat, 'icon.default', mode, where)
        track = tv(flat, 'spinner.track.color', mode, where)
        style = (f'width:{s};height:{s};box-sizing:border-box;border-radius:50%;'
                 f'border:3px solid {track or "transparent"};border-top-color:{arc or "currentColor"}')
        cells.append(cell(f'<span style="{style}"></span>', f'{label} · {tok} · arc icon.default · track spinner.track.color'))
    return row(cells)

def text_field_size_rows(mode):
    flat = specimens._flat(mode)
    cells = []
    for label, tok in [('small', 'text-field.container.height.small'), ('default', 'text-field.container.height.default')]:
        where = 'text-field/' + label
        h = px(tv(flat, tok, mode, where)) or '48px'
        bg = tv(flat, 'background.input', mode, where)
        bc = tv(flat, 'border.input', mode, where)
        fg = tv(flat, 'text.placeholder', mode, where)
        ok(fg, bg or PANEL[mode], 4.5, where + '/placeholder')
        ok(bc, PANEL[mode], 3, where + '/border')
        style = (f'width:200px;height:{h};box-sizing:border-box;border:1px solid {bc};border-radius:6px;'
                 f'background:{bg};color:{fg};padding:0 12px;display:flex;align-items:center;'
                 f'font:400 16px/24px var(--font-sans)')
        cells.append(cell(f'<span style="{style}">Placeholder</span>', f'{label} · {tok} · placeholder text.placeholder'))
    return row(cells)

# ---------- page assembly
# Components whose state specimen is replaced by the instance matrix (V-1, V-2, 8.2 B).
REPLACE = {'button', 'badge', 'alert', 'tag'}

def blocks(name, mode_pair=('light', 'dark')):
    """(title, light_html, dark_html, note) for components in REPLACE."""
    L, D = mode_pair
    fl, fd = specimens._flat(L), specimens._flat(D)
    out = []
    if name == 'button':
        for i, st in enumerate(BTN_STATES):
            out.append(block(st, button_blocks(L)[i], button_blocks(D)[i]))
        out.append(block('sizes · default state', button_size_rows(L), button_size_rows(D),
                         'Small keeps a 48 px hit area on coarse pointers (values in Tokens).'))
        for st in BTN_STATES:
            note = ('Trailing icon, after the label. Icon 16 px; label and icon share the label token. Use a trailing icon for disclosure.' if st == 'default' else '')
            out.append(block(f'{st} · with icon', button_icon_rows(L, st), button_icon_rows(D, st), note))
        for st in BTN_STATES:
            note = ('Icon only: the accessible name (aria-label) is required. It shows as a tooltip on hover and focus. Variants: the same five as the labelled button (primary, secondary, outline secondary, danger, warning).' if st == 'default' else '')
            out.append(block(f'{st} · icon button', icon_button_rows(L, st), icon_button_rows(D, st), note))
    elif name == 'badge':
        out.append(block('default · subtle', specimens.ghead('Variants') + badge_row(fl, L, 'subtle'), specimens.ghead('Variants') + badge_row(fd, D, 'subtle')))
        out.append(block('default · bold', specimens.ghead('Variants') + badge_row(fl, L, 'bold'), specimens.ghead('Variants') + badge_row(fd, D, 'bold')))
    elif name == 'alert':
        out.append(block('default · dismissible', alert_dismiss_row(fl, L), alert_dismiss_row(fd, D),
                         'Dismiss is an icon-only button; the alert keeps its status icon and text.'))
        out.append(block('default', specimens.ghead('Variants') + alert_row(fl, L), specimens.ghead('Variants') + alert_row(fd, D),
                         'Border uses border.<status> and the icon uses icon.<status>. Info and success use role="status"; warning and danger use role="alert".'))
    elif name == 'tag':
        out.append(block('default · accent tones', specimens.ghead('Variants') + tag_tones_row(fl, L), specimens.ghead('Variants') + tag_tones_row(fd, D),
                         'Label uses text.default and the remove icon uses icon.subtle on every tag.'))
        out.append(block('default · status · leading icon', specimens.ghead('Variants') + tag_status_row(fl, L, True), specimens.ghead('Variants') + tag_status_row(fd, D, True),
                         'Status tags pair the label with the icon.<status> token; color is never the only cue (WCAG 1.4.1).'))
        out.append(block('default · status · no icon', specimens.ghead('Variants') + tag_status_row(fl, L, False), specimens.ghead('Variants') + tag_status_row(fd, D, False),
                         'Same fill as the row above, without the leading icon.'))
        for st, tok in TAG_STATES:
            out.append(block(st, tag_state_row(fl, L, st, tok), tag_state_row(fd, D, st, tok)))
    return out

def close_cell(flat, mode, where):
    ic_tok = 'icon.default'
    ic = tv(flat, ic_tok, mode, where)
    ok(ic, PANEL[mode], 3, where + '/icon')  # non-text: 3:1
    glyph = f'<span style="width:48px;height:48px;display:inline-flex;align-items:center;justify-content:center;border-radius:6px">{icon(ic, 16, "close")}</span>'
    return glyph  # bare glyph: the caption belongs to the outer cell, never inside the sample box (V1)

def modal_header_row(flat, mode):
    where = 'modal/header'
    bg = tv(flat, 'modal.container.background', mode, where)
    fg = tv(flat, 'modal.title.text', mode, where)
    box = (f'<div style="width:260px;box-sizing:border-box;background:{bg};color:{fg};'
           f'border-radius:8px;padding:16px;display:flex;align-items:center;justify-content:space-between;gap:8px">'
           f'<span style="font:600 16px/24px var(--font-sans)">Modal title</span>{close_cell(flat, mode, where)}</div>')
    return row([cell(box, 'modal container · title modal.title.text · close icon.default')])

def checkbox_mixed_row(flat, mode):
    where = 'checkbox/mixed'
    bg = tv(flat, 'checkbox.box.background.selected', mode, where)
    mk = tv(flat, 'checkbox.mark.color.default', mode, where)
    bc = tv(flat, 'checkbox.box.border.color.selected', mode, where)
    ok(mk, bg or PANEL[mode], 3, where + '/mark')
    box = (f'<span style="width:18px;height:18px;box-sizing:border-box;border:2px solid {bc};background:{bg};'
           f'border-radius:4px;display:inline-flex;align-items:center;justify-content:center">{icon(mk, 12, "minus")}</span>')
    return row([cell(box, 'mixed · checkbox.box.background.selected · mark checkbox.mark.color.default · aria-checked mixed')])

def menu_item_rows(flat, mode):
    where = 'menu-item'
    lab = tv(flat, 'menu-item.label.color.default', mode, where)
    ic = tv(flat, 'menu-item.icon.color', mode, where)
    sel_bg = tv(flat, 'menu-item.background.selected', mode, where)
    chk = tv(flat, 'menu-item.check.color.selected', mode, where)
    ok(lab, PANEL[mode], 4.5, where)
    ok(ic, PANEL[mode], 3, where + '/icon')
    ok(chk, sel_bg or PANEL[mode], 3, where + '/check')
    def item(bg, leading, trailing, caption):
        inner = (f'<div style="width:220px;box-sizing:border-box;background:{bg or "transparent"};color:{lab};'
                 f'padding:10px 12px;border-radius:6px;display:flex;align-items:center;gap:8px;font:400 16px/24px var(--font-sans)">'
                 f'{leading}<span style="flex:1">Menu item</span>{trailing}</div>')
        return cell(inner, caption)
    lead = icon(ic, 16, 'info')
    chk_glyph = icon(chk, 16, 'check')
    return row([
        item(None, lead, '', 'default · with icon · icon menu-item.icon.color'),
        item(sel_bg, '', chk_glyph, 'selected · check menu-item.check.color.selected · fill menu-item.background.selected'),
    ])

def alert_dismiss_row(flat, mode):
    where = 'alert/dismiss'
    st = 'info'
    bg = tv(flat, f'background.{st}.subtle', mode, where)
    bc = tv(flat, f'border.{st}', mode, where)
    fg = tv(flat, 'text.default', mode, where)
    ok(fg, bg or PANEL[mode], 4.5, where)
    box = (f'<div style="width:260px;box-sizing:border-box;background:{bg};color:{fg};border:1px solid {bc};'
           f'border-radius:8px;padding:10px 12px;display:flex;align-items:center;justify-content:space-between;gap:8px">'
           f'<span style="font:400 14px/20px var(--font-sans)">Alert message</span>{close_cell(flat, mode, where)}</div>')
    return row([cell(box, 'info · dismissible · close icon.default · aria-label required')], col=True)

def extras(name):
    """Size rows added below the state specimens of components not replaced."""
    if name == 'spinner':
        return [block('sizes · default state', specimens.ghead('Sizes') + spinner_size_rows('light'), specimens.ghead('Sizes') + spinner_size_rows('dark'))]
    if name == 'modal':
        return [block('default · header with close', modal_header_row(specimens._flat('light'), 'light'), modal_header_row(specimens._flat('dark'), 'dark'),
                      'Close is an icon-only button, 48 x 48 px hit area; the modal widths are a component rule (400, 560, 800 px), not tokens.')]
    if name == 'checkbox':
        return [block('default · mixed', checkbox_mixed_row(specimens._flat('light'), 'light'), checkbox_mixed_row(specimens._flat('dark'), 'dark'),
                      'Mixed is the partially checked state (APG tri-state checkbox).')]
    if name == 'menu-item':
        return [block('default · with icon and check', menu_item_rows(specimens._flat('light'), 'light'), menu_item_rows(specimens._flat('dark'), 'dark'),
                      'Leading icon on the default row; the check marks the selected row.')]
    if name == 'text-field':
        return [block('sizes · default state', specimens.ghead('Sizes') + text_field_size_rows('light'), specimens.ghead('Sizes') + text_field_size_rows('dark'),
                      'Small is 40 px; the default is 48 px (tokens in the Tokens table).')]
    return []

CSS = """
.sp-row{display:grid;grid-template-columns:repeat(auto-fit,minmax(136px,1fr));gap:20px 12px;justify-items:center;align-items:end;width:100%}
.sp-row.sp-col{grid-template-columns:1fr;gap:24px;justify-items:center}
.sp-icell{display:flex;flex-direction:column;align-items:center;gap:8px;max-width:100%;min-width:0}
.sp-icap{font:400 12px/16px var(--font-sans);color:var(--s-sub);text-align:center;overflow-wrap:anywhere}
.sp-sizelbl{font:600 13px/18px var(--font-sans);color:var(--s-sub);margin:0 0 8px;text-align:center;width:100%}
.sp-pill{display:inline-flex}
"""
