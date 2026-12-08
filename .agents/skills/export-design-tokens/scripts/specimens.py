import re, html
import html as _h

def _s(st):
    s0 = st.split(',')[0].strip()
    m = {'hover': 's-hover', 'pressed': 's-pressed', 'focus-visible': 's-focus', 'focus': 's-focus',
         'disabled': 's-disabled', 'selected': 's-selected', 'error': 's-error', 'open': 's-open',
         'closed': 's-closed', 'loading': 's-loading', 'success': 's-success', 'inherited': 's-inherited',
         'visited': 's-visited', 'reduced motion': 's-reduced'}
    return m.get(s0, '')

REG = {}
def reg(*names):
    def deco(f):
        for n in names:
            REG[n] = f
        return f
    return deco

def _btn(s, label='Button', sec=False):
    spin = '<i class="sp-spin"></i>' if s == 's-loading' else ''
    cls = 'sp-btn' + (' sp-sec' if sec else '') + (' ' + s if s else '')
    return f'<span class="{cls}">{spin}{label}</span>'

def _field(s, label, value, help_text=''):
    cls = " sp-errtxt" if s == "s-error" else (" sp-oktxt" if s == "s-success" else "")
    h = f'<div class="sp-help{cls}">{help_text}</div>' if help_text else ''
    return f'<label class="sp-lab">{label}</label><div class="sp-in {s}">{value}</div>{h}'

def _trig(s, label):
    chev = '<svg class="sp-chev" width="12" height="12" viewBox="0 0 12 12"><path d="M2 4l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>'
    return f'<div class="sp-in sp-trig {s}">{label}{chev}</div>'

@reg('button')
def _b(s, st):
    return _btn(s)

@reg('alert')
def _a(s, st):
    return '<div class="sp-alert"><b>Alert title</b><span>Message text for the user.</span></div>'

@reg('badge')
def _bd(s, st):
    return '<span class="sp-badge">3</span>'

@reg('card')
def _c(s, st):
    return f'<div class="sp-card {s}"><b>Card title</b><span>Supporting text.</span></div>'

def _onoff(s, build):
    off_s = '' if s == 's-selected' else s
    on_s = 's-selected' if s == 's-selected' else (s + ' s-selected').strip()
    return f'<span class="sp-pair">{build(off_s, False)}{build(on_s, True)}</span>'

@reg('checkbox')
def _cb(s, st):
    if s == 's-selected':
        return _onoff(s, lambda c, on: f'<span class="sp-opt {c}"><span class="sp-box {c}">{"✓" if on else ""}</span>{"On" if on else "Off"}</span>')
    return (f'<span class="sp-pair"><span class="sp-opt {s}"><span class="sp-box {s}"></span>Option 1</span>'
            f'<span class="sp-opt {s}"><span class="sp-box {s}"></span>Option 2</span></span>')

@reg('radio')
def _r(s, st):
    # Default, hover and focus: both options unselected. Selected: the second option is chosen.
    if s == 's-selected':
        return _onoff(s, lambda c, on: f'<span class="sp-opt {c}"><span class="sp-box sp-round {c}"></span>{"On" if on else "Off"}</span>')
    return (f'<span class="sp-pair"><span class="sp-opt {s}"><span class="sp-box sp-round {s}"></span>Option 1</span>'
            f'<span class="sp-opt {s}"><span class="sp-box sp-round {s}"></span>Option 2</span></span>')

@reg('toggle')
def _t(s, st):
    if s == 's-selected':
        return _onoff(s, lambda c, on: f'<span class="sp-opt {c}"><span class="sp-tg {c}"><span class="sp-knob"></span></span>{"On" if on else "Off"}</span>')
    return (f'<span class="sp-pair"><span class="sp-opt {s}"><span class="sp-tg {s}"><span class="sp-knob"></span></span>Option 1</span>'
            f'<span class="sp-opt {s}"><span class="sp-tg {s}"><span class="sp-knob"></span></span>Option 2</span></span>')

@reg('tag')
def _tg(s, st):
    return f'<span class="sp-tag {s}">Tag<i>×</i></span>'

@reg('text-field')
def _tf(s, st):
    return _field(s, 'Label', 'Placeholder', {'s-error': 'Error text', 's-success': 'Looks good'}.get(s, ''))

@reg('field')
def _fd(s, st):
    return _field(s, 'Label', 'Value', {'s-error': 'Error text', 's-success': 'Saved', 's-inherited': 'Inherited from the parent'}.get(s, 'Help text'))

@reg('dropdown')
def _dd(s, st):
    if s == 's-open' or 'per item' in st:
        lst = '<div class="sp-list"><div class="sp-opt-row sp-on">Option A</div><div class="sp-opt-row">Option B</div><div class="sp-opt-row">Option C</div></div>'
        return _trig('s-focus' if s == 's-focus' else '', 'Option A') + lst
    return _trig(s, 'Actions')

@reg('select')
def _sl(s, st):
    if s == 's-open':
        return _trig('', 'Option A') + '<div class="sp-list"><div class="sp-opt-row sp-on">Option A</div><div class="sp-opt-row">Option B</div></div>'
    if s == 's-error':
        return _trig(s, 'Choose one') + '<div class="sp-help sp-errtxt">Error text</div>'
    return _trig(s, 'Choose one')

@reg('menu-item')
def _mi(s, st):
    mark = '✓ ' if s == 's-selected' else ''
    return f'<div class="sp-mi {s}">{mark}Menu item</div>'

@reg('link')
def _lk(s, st):
    return f'<span class="sp-lnk {s}">Link</span>'

@reg('icon')
def _ic(s, st):
    return f'<svg class="sp-ico {s}" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 8v5M12 16h.01"/></svg>'

@reg('spinner')
def _sp(s, st):
    if s == 's-reduced':
        return '<span class="sp-spin-l"></span><span class="sp-cap">Loading</span>'
    return f'<span class="sp-spin-l {s}"></span>'

@reg('popover')
def _po(s, st):
    bub = '<div class="sp-pop">Popover content</div>' if s == 's-open' else ''
    return _btn('', 'Trigger', sec=True) + bub

@reg('tooltip')
def _tt(s, st):
    if s == 's-open':
        # Top placement in three alignments: center (default), start, end.
        def one(align, label):
            return (f'<div class="sp-tipbox {align}"><div class="sp-tip">Tooltip text</div>'
                    + _btn('', 'Trigger', sec=True) + f'<span class="sp-cap">{label}</span></div>')
        def side(place, label):
            tip = '<div class="sp-tip">Tooltip text</div>'
            trg = _btn('', 'Trigger', sec=True)
            if place == 'bottom':
                inner = trg + tip
            elif place == 'left':
                inner = tip + trg
            elif place == 'right':
                inner = trg + tip
            else:
                inner = tip + trg
            cls = 'sp-tipside ' + place
            return f'<div class="{cls}">{inner}<span class="sp-cap">{label}</span></div>'
        return (ghead('Position · top') +
                '<div class="sp-glyphs">' +
                one('center', 'center · default') +
                one('start', 'start (left)') +
                one('end', 'end (right)') +
                '</div>' +
                ghead('Position · bottom, left, right') +
                '<div class="sp-glyphs">' +
                side('bottom', 'bottom · center') +
                side('left', 'left · center') +
                side('right', 'right · center') +
                '</div>')
    if s in ('s-hover', 's-focus'):
        # Hover and focus show the tooltip above the trigger, with the state on the trigger.
        return ('<div class="sp-tipbox center"><div class="sp-tip">Tooltip text</div>'
                + _btn(s, 'Trigger', sec=True) + '</div>')
    return _btn('', 'Trigger', sec=True)

@reg('modal')
def _md(s, st):
    if s == 's-open':
        return ('<div class="sp-modal"><b>Dialog title</b><p>Body text.</p>'
                '<div class="sp-acts"><span class="sp-btn sp-sec">Cancel</span><span class="sp-btn">Save</span></div></div>')
    return _btn('', 'Open dialog', sec=True)

@reg('form')
def _fm(s, st):
    fin = 's-disabled' if s == 's-disabled' else ('s-error' if s == 's-error' else '')
    btn = 's-disabled' if s == 's-disabled' else ('s-loading' if s == 's-loading' else '')
    err = '<div class="sp-help sp-errtxt">Enter a valid email.</div>' if s == 's-error' else ''
    return (f'<div class="sp-form"><label class="sp-lab">Email</label><div class="sp-in {fin}">name@example.com</div>{err}'
            f'<div style="margin-top:12px">{_btn(btn, "Submit")}</div></div>')

_ICON_GLYPHS = [
    ('Neutral', 'icon.default'), ('Secondary', 'icon.subtle'), ('Brand', 'icon.brand'),
    ('On bold fill', 'icon.inverse'), ('Info', 'icon.info'), ('Success', 'icon.success'),
    ('Warning', 'icon.warning'), ('Danger', 'icon.danger'), ('Discovery', 'icon.discovery'),
]
_ICON_SIZES = [('x-small', 'size.icon.x-small'), ('small', 'size.icon.small'),
               ('medium', 'size.icon.medium'), ('large', 'size.icon.large')]
_SVG = '<svg width="{w}" height="{w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true" style="color:{c};display:block"><circle cx="12" cy="12" r="9"/><path d="M12 8v5M12 16h.01"/></svg>'

def ghead(text):
    return f'<p class="sp-ghead">{html.escape(text)}</p>'

_ICON_GROUPS = [
    ('Neutrals', ['icon.default', 'icon.subtle']),
    ('Brand and surface', ['icon.brand', 'icon.inverse']),
    ('States', ['icon.info', 'icon.success', 'icon.warning', 'icon.danger', 'icon.discovery']),
]

def _icon_specimen(st, mode):
    import tokres
    flat = tokres.flat_for(mode)
    def val(n):
        return tokres.resolve(flat.get(n), flat)
    def px(n):
        v = val(n) or '24 px'
        return int(str(v).split()[0])
    s = _s(st)
    if s == 's-disabled':
        c = val('icon.disabled')
        return f'<div class="sp-glyphs"><div class="sp-gcell">{_SVG.format(w=24, c=c)}<span class="sp-cap">Disabled<br>icon.disabled</span></div></div>'
    labels = dict((t, l) for l, t in _ICON_GLYPHS)
    out = []
    for gname, toks in _ICON_GROUPS:
        cells = []
        for tok in toks:
            c = val(tok)
            label = labels[tok]
            if tok == 'icon.inverse':
                bg = val('background.brand')
                glyph = f'<span style="display:inline-block;padding:6px;border-radius:6px;background:{bg}">{_SVG.format(w=24, c=c)}</span>'
            else:
                glyph = _SVG.format(w=24, c=c)
            cells.append(f'<div class="sp-gcell">{glyph}<span class="sp-cap">{label}<br>{tok}</span></div>')
        out.append(ghead(gname) + f'<div class="sp-glyphs">{"".join(cells)}</div>')
    sizes = []
    for label, tok in _ICON_SIZES:
        w = px(tok)
        sizes.append(f'<div class="sp-gcell">{_SVG.format(w=w, c=val("icon.default"))}<span class="sp-cap">{label}<br>{tok}</span></div>')
    out.append(ghead('Sizes') + f'<div class="sp-glyphs">{"".join(sizes)}</div>')
    return ''.join(out)

_FLAT = {}
def _flat(mode):
    if mode not in _FLAT:
        import tokres
        _FLAT[mode] = tokres.flat_for(mode)
    return _FLAT[mode]

def _lum(hex_):
    h = hex_.lstrip('#')
    c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]

def _contrast(a, b):
    la, lb = sorted([_lum(a), _lum(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)

def _sample(n, v, mode=None):
    p = n.split('.')[0]
    if isinstance(v, str) and v.startswith('#'):
        if p == 'text':
            # Sample sits on the panel surface; if the text would be unreadable there,
            # show it on the panel's own inverse surface (existing panel token, not a new value).
            if mode == 'dark':
                panel, chip = '#1A1E26', '#F8F9FA'
            else:
                panel, chip = '#FFFFFF', '#1A1E26'
            if _contrast(v, panel) < 3:
                return (f'<span style="display:inline-block;padding:2px 8px;border-radius:4px;background:{chip}">'
                        f'<span class="sp-aa" style="color:{v}">Aa</span></span>')
            return f'<span class="sp-aa" style="color:{v}">Aa</span>'
        if p == 'icon':
            return _SVG.format(w=24, c=v)
        if p == 'border':
            return f'<span style="display:inline-block;width:64px;height:32px;box-sizing:border-box;border:2px solid {v};border-radius:6px"></span>'
        return f'<span style="display:inline-block;width:64px;height:32px;border-radius:6px;background:{v};border:1px solid rgba(128,128,128,.35)"></span>'
    m = re.fullmatch(r'(-?[\d.]+) px', str(v))
    if m:
        px = float(m.group(1))
        if p == 'radius':
            return f'<span style="display:inline-block;width:64px;height:40px;box-sizing:border-box;border:2px solid currentColor;border-radius:{px}px"></span>'
        if p == 'border':
            return f'<span style="display:inline-block;width:64px;border-top:{px}px solid currentColor"></span>'
        w = min(max(px, 4), 120)
        return f'<span style="display:inline-block;width:{w}px;height:12px;border-radius:2px;background:currentColor;opacity:.55"></span>'
    txt = str(v)
    if len(txt) > 60:
        txt = txt[:57] + '...'
    return f'<span class="sp-cap">{html.escape(txt)}</span>'

def _part_cell(row, mode):
    import tokres
    flat = _flat(mode)
    names = re.findall(r'`([^`]+)`', row[1])
    vals = []
    for n in names:
        if n in flat:
            v = tokres.resolve(flat[n], flat)
            if v is not None:
                vals.append((n, v))
    if not vals:
        sample = '<span class="sp-cap">rule</span>'
        val = '—'
    else:
        sample = _sample(vals[0][0], vals[0][1], mode)
        val = ' / '.join(str(v) for _, v in vals)
        if len(val) > 60:
            val = val[:57] + '...'
    return (f'<div class="sp-gcell">{sample}<span class="sp-cap">{html.escape(row[0])}</span></div>')

def has_value(row):
    import tokres
    flat = _flat('light')
    def known(n):
        if n in flat:
            return tokres.resolve(flat[n], flat) is not None
        # token group (typography.label.default, a composite) or a pattern such as background.<status>.bold
        pat = re.compile('^' + re.escape(n).replace('\\<', '<').replace('\\>', '>') + r'(\..+)?$') if '<' not in n else \
              re.compile('^' + re.sub(r'<[^>]+>', r'[^.]+', re.escape(n).replace('\\<', '<').replace('\\>', '>')) + r'(\..+)?$')
        return any(pat.match(k) for k in flat)
    return any(known(n) for n in re.findall(r'`([^`]+)`', row[1]))

def new_rows(st, rows, seen):
    """Rows of this state not yet shown for the component: each part appears once.
    Rows without a token value are left out (they go to the rule note)."""
    key = st.lower()
    out = []
    for r in rows or []:
        if not (key in r[2].lower() or 'all states' in r[2].lower()):
            continue
        if r[0] in seen or not has_value(r):
            continue
        seen.add(r[0]); out.append(r)
    return out

def rule_names(rows):
    return sorted({r[0] for r in rows or [] if not has_value(r)})

def parts_block(st, mode, rows):
    if not rows:
        return ''
    sel = rows
    return '<div class="sp-glyphs sp-parts">' + ''.join(_part_cell(r, mode) for r in sel) + '</div>'

def variant_rows(rows):
    """Default-state fills that resolve to one color each: the variants the default state should show."""
    out = []
    for r in rows or []:
        n = r[0]
        if 'default' not in r[2].lower(): continue
        if not re.match(r'^Fill, ', n): continue
        if re.search(r'hover|pressed|disabled|focus|selected', n.lower()): continue
        if not has_value(r): continue
        out.append(r)
    return out

def variant_strip(rows, mode):
    import tokres
    vr = variant_rows(rows)
    if len(vr) < 2:
        return ''
    flat = _flat(mode)
    items = []
    for r in vr:
        fill = tokres.resolve(flat[re.findall(r'`([^`]+)`', r[1])[0]], flat) if re.findall(r'`([^`]+)`', r[1]) else None
        if not (isinstance(fill, str) and fill.startswith('#')):
            continue
        var = r[0].split(', ', 1)[1].strip()
        word = var.split(',')[0].split(' ')[0].lower()
        txt = None
        for x in rows or []:
            if 'label' in x[0].lower() and word in x[0].lower():
                names = re.findall(r'`([^`]+)`', x[1])
                if names and names[0] in flat:
                    t = tokres.resolve(flat[names[0]], flat)
                    if isinstance(t, str) and t.startswith('#'):
                        txt = t; break
        if txt is None:
            txt = '#FFFFFF' if _contrast('#FFFFFF', fill) >= _contrast('#1A1E26', fill) else '#1A1E26'
        items.append(f'<span class="sp-var" style="background:{fill};color:{txt}">{html.escape(var)}</span>')
    if len(items) < 2:
        return ''
    return '<div class="sp-variants">' + ''.join(items) + '</div>'

def specimen(name, st, mode='light', rows=None):
    if name == 'icon':
        return _icon_specimen(st, mode)
    s = _s(st)
    f = REG.get(name)
    base = f(s, st) if f else _btn(s, name)
    return base  # swatches are not shown in Specimen (V-8b); values stay in the Tokens table

CSS = """
.panel.light{--s-ok:#05893E;--s-oktxt:#026A2F;--s-bg:#FFFFFF;--s-fg:#1A1E26;--s-sub:#4B5260;--s-line:#8A909C;--s-soft:#E3E6EA;--s-brand:#285A8D;--s-brand-h:#1A446E;--s-brand-p:#0D2F50;--s-on:#FFFFFF;--s-link:#285A8D;--s-fill-h:#EEF1F4;--s-fill-p:#E3E6EA;--s-dis-fg:#8A909C;--s-dis-bg:#F6F7F9;--s-err:#B42318;--s-focus:#285A8D;--s-inv-bg:#1A1E26;--s-inv-fg:#F8F9FA}
.panel.dark{--s-ok:#77BE87;--s-oktxt:#9FD8AA;--s-bg:#1A1E26;--s-fg:#F8F9FA;--s-sub:#AAB0BB;--s-line:#6B7280;--s-soft:#2F3542;--s-brand:#84AFDD;--s-brand-h:#A8CBF2;--s-brand-p:#C6E1FF;--s-on:#0E1117;--s-link:#A8CBF2;--s-fill-h:#2F3542;--s-fill-p:#0E1117;--s-dis-fg:#6B7280;--s-dis-bg:#2F3542;--s-err:#FFB0A6;--s-focus:#A8CBF2;--s-inv-bg:#F8F9FA;--s-inv-fg:#1A1E26}
.sp-stage{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;min-height:120px;text-align:center}
.srow .grid2>*{min-width:0}
.sp-stage>*{max-width:100%}
.sp-stage .sp-lab{text-align:left;width:240px}
.sp-stage .sp-help{text-align:left}
.sp-btn{display:inline-flex;align-items:center;gap:8px;font:600 16px/24px var(--font-sans);border-radius:6px;padding:12px 16px;border:2px solid transparent;background:var(--s-brand);color:var(--s-on)}
.sp-btn.sp-sec{background:var(--s-bg);color:var(--s-fg);border-color:var(--s-line)}
.sp-btn.s-hover{background:var(--s-brand-h)}
.sp-btn.sp-sec.s-hover{background:var(--s-fill-h);color:var(--s-fg)}
.sp-btn.s-pressed{background:var(--s-brand-p)}
.sp-btn.sp-sec.s-pressed{background:var(--s-fill-p);color:var(--s-fg)}
.sp-btn.s-focus{outline:2px solid var(--s-focus);outline-offset:3px}
.sp-btn.s-disabled{background:var(--s-dis-bg);color:var(--s-dis-fg);border-color:transparent}
.sp-spin{width:14px;height:14px;border:2px solid currentColor;border-right-color:transparent;border-radius:50%;display:inline-block;animation:sp-rot .9s linear infinite}
@keyframes sp-rot{to{transform:rotate(360deg)}}
@media (prefers-reduced-motion:reduce){.sp-spin,.sp-spin-l.s-loading{animation:none}}
.sp-alert{display:flex;flex-direction:column;gap:4px;width:280px;box-sizing:border-box;background:var(--s-bg);color:var(--s-fg);border:1px solid var(--s-soft);border-left:4px solid var(--s-brand);border-radius:8px;padding:12px 16px;font:400 14px/20px var(--font-sans)}
.sp-alert b{font-weight:600}
.sp-alert span{color:var(--s-sub)}
.sp-badge{display:inline-block;background:var(--s-brand);color:var(--s-on);border-radius:999px;padding:2px 8px;font:600 12px/16px var(--font-sans)}
.sp-card{display:flex;flex-direction:column;gap:6px;width:220px;box-sizing:border-box;background:var(--s-bg);color:var(--s-fg);border:1px solid var(--s-soft);border-radius:12px;padding:16px;font:400 14px/20px var(--font-sans)}
.sp-card b{font:600 16px/24px var(--font-sans)}
.sp-card span{color:var(--s-sub)}
.sp-card.s-hover{background:var(--s-fill-h)}
.sp-card.s-focus{outline:2px solid var(--s-focus);outline-offset:3px}
.sp-opt{display:inline-flex;align-items:center;gap:10px;font:400 16px/24px var(--font-sans);color:var(--s-fg)}
.sp-opt.s-disabled{color:var(--s-dis-fg)}
.sp-box{width:18px;height:18px;box-sizing:border-box;border:2px solid var(--s-line);border-radius:4px;display:inline-flex;align-items:center;justify-content:center;font-size:12px;line-height:1;color:var(--s-on);background:var(--s-bg)}
.sp-box.sp-round{border-radius:50%}
.sp-box.sp-round.s-selected{border-color:var(--s-brand)}
.sp-box.sp-round.s-selected::after{content:"";width:8px;height:8px;border-radius:50%;background:var(--s-brand)}
.sp-box.s-selected{background:var(--s-brand);border-color:var(--s-brand)}
.sp-box.s-hover{border-color:var(--s-brand)}
.sp-box.s-focus{outline:2px solid var(--s-focus);outline-offset:3px}
.sp-box.s-disabled{border-color:var(--s-dis-fg);background:var(--s-dis-bg)}
.sp-box.s-error{border-color:var(--s-err)}
.sp-tg{position:relative;display:inline-block;width:40px;height:24px;box-sizing:border-box;border-radius:12px;background:var(--s-fill-p);border:2px solid var(--s-line)}
.sp-tg .sp-knob{position:absolute;top:2px;left:2px;width:16px;height:16px;border-radius:50%;background:var(--s-line)}
.sp-tg.s-selected{background:var(--s-brand);border-color:var(--s-brand)}
.sp-tg.s-selected .sp-knob{left:18px;background:var(--s-on)}
.sp-tg.s-hover{border-color:var(--s-brand)}
.sp-tg.s-focus{outline:2px solid var(--s-focus);outline-offset:3px}
.sp-tg.s-disabled{background:var(--s-dis-bg);border-color:var(--s-dis-bg)}
.sp-tg.s-disabled .sp-knob{background:var(--s-dis-fg)}
.sp-tag{display:inline-flex;align-items:center;gap:8px;border:1px solid var(--s-line);border-radius:999px;padding:4px 12px;font:500 14px/20px var(--font-sans);color:var(--s-fg);background:var(--s-bg)}
.sp-tag i{font-style:normal;color:var(--s-sub)}
.sp-tag.s-hover{background:var(--s-fill-h)}
.sp-tag.s-selected{border-color:var(--s-brand);color:var(--s-brand)}
.sp-tag.s-disabled{color:var(--s-dis-fg);background:var(--s-dis-bg);border-color:transparent}
.sp-tag.s-focus{outline:2px solid var(--s-focus);outline-offset:3px}
.sp-lab{display:block;font:500 14px/20px var(--font-sans);color:var(--s-fg);margin-bottom:6px}
.sp-in{width:240px;box-sizing:border-box;border:1px solid var(--s-line);border-radius:6px;padding:10px 12px;background:var(--s-bg);color:var(--s-sub);font:400 16px/24px var(--font-sans)}
.sp-in.s-hover{border-color:var(--s-brand)}
.sp-in.s-focus{outline:2px solid var(--s-focus);outline-offset:2px;color:var(--s-fg)}
.sp-in.s-disabled{background:var(--s-dis-bg);color:var(--s-dis-fg);border-color:transparent}
.sp-in.s-error{border-color:var(--s-err)}
.sp-in.s-success{border-color:var(--s-ok)}
.sp-help.sp-oktxt{color:var(--s-oktxt)}
.sp-in.s-inherited{border-style:dashed}
.sp-help{font:400 12px/16px var(--font-sans);color:var(--s-sub);margin-top:4px;width:240px}
.sp-errtxt{color:var(--s-err)}
.sp-parts{margin-top:10px;border-top:1px dashed var(--s-line);padding-top:10px}
.sp-aa{display:inline-block;font:600 16px/20px Inter,sans-serif}
.sp-glyphs{display:flex;flex-wrap:wrap;gap:14px;justify-content:center;align-items:flex-end}
.sp-tipbox{display:flex;flex-direction:column;align-items:center;gap:8px;width:220px}
.sp-tipbox.start{align-items:flex-start}
.sp-tipbox.end{align-items:flex-end}
.sp-tipbox .sp-cap{font:400 12px/16px var(--font-sans);color:var(--s-sub)}
.sp-tipside{display:flex;flex-direction:column;align-items:center;gap:8px;width:220px}
.sp-tipside.left,.sp-tipside.right{flex-direction:row;width:auto;min-width:300px;justify-content:center}
.sp-tipside .sp-cap{font:400 12px/16px var(--font-sans);color:var(--s-sub)}
.sp-ghead{font:600 12px/16px var(--font-sans);letter-spacing:.06em;text-transform:uppercase;color:var(--s-sub);width:100%;text-align:center;margin:14px 0 6px}
.sp-gcell{display:flex;flex-direction:column;align-items:center;gap:6px}
.sp-pair{display:flex;flex-direction:column;gap:10px;align-items:flex-start}
.sp-trig{display:flex;justify-content:space-between;align-items:center;color:var(--s-fg)}
.sp-chev{color:var(--s-sub)}
.sp-list{width:240px;box-sizing:border-box;margin-top:4px;border:1px solid var(--s-soft);border-radius:8px;background:var(--s-bg);padding:4px;box-shadow:0 4px 12px rgba(0,0,0,.12)}
.sp-opt-row{padding:8px 12px;border-radius:6px;font:400 14px/20px var(--font-sans);color:var(--s-fg)}
.sp-opt-row.sp-on{background:var(--s-fill-h);font-weight:600}
.sp-mi{width:220px;box-sizing:border-box;padding:8px 12px;border-radius:6px;font:400 14px/20px var(--font-sans);color:var(--s-fg);background:var(--s-bg)}
.sp-mi.s-hover{background:var(--s-fill-h)}
.sp-mi.s-pressed{background:var(--s-fill-p)}
.sp-mi.s-selected{color:var(--s-brand);font-weight:600}
.sp-mi.s-disabled{color:var(--s-dis-fg)}
.sp-mi.s-focus{outline:2px solid var(--s-focus);outline-offset:2px}
.sp-lnk{font:400 16px/24px var(--font-sans);color:var(--s-link);text-decoration:underline;text-underline-offset:3px}
.sp-lnk.s-hover{color:var(--s-brand-h)}
.sp-lnk.s-pressed{color:var(--s-brand-p)}
.sp-lnk.s-focus{outline:2px solid var(--s-focus);outline-offset:3px}
.sp-lnk.s-disabled{color:var(--s-dis-fg);text-decoration:none}
.sp-ico{color:var(--s-fg)}
.sp-ico.s-disabled{color:var(--s-dis-fg)}
.sp-spin-l{display:inline-block;width:24px;height:24px;box-sizing:border-box;border-radius:50%;border:3px solid var(--s-fill-p);border-top-color:var(--s-brand)}
.sp-spin-l.s-loading{animation:sp-rot .9s linear infinite}
.sp-cap{margin-left:8px;font:400 14px/20px var(--font-sans);color:var(--s-sub)}
.sp-pop{margin-top:8px;width:220px;box-sizing:border-box;background:var(--s-bg);color:var(--s-fg);border:1px solid var(--s-soft);border-radius:8px;padding:10px 12px;font:400 14px/20px var(--font-sans);box-shadow:0 4px 12px rgba(0,0,0,.12)}
.sp-tip{margin-bottom:8px;width:max-content;background:var(--s-inv-bg);color:var(--s-inv-fg);border-radius:6px;padding:6px 10px;font:500 12px/16px var(--font-sans)}
.sp-modal{width:260px;box-sizing:border-box;background:var(--s-bg);color:var(--s-fg);border:1px solid var(--s-soft);border-radius:12px;padding:20px;box-shadow:0 8px 24px rgba(0,0,0,.2);font:400 14px/20px var(--font-sans)}
.sp-modal b{font:600 16px/24px var(--font-sans);display:block}
.sp-modal p{margin:8px 0 16px;color:var(--s-sub)}
.sp-acts{display:flex;gap:8px;justify-content:flex-end}
.sp-form{display:flex;flex-direction:column;width:240px}
.sp-form .sp-in{width:100%}

.sp-variants{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin-top:12px}
.sp-var{display:inline-flex;align-items:center;padding:10px 14px;border-radius:6px;font:600 14px/20px var(--font-sans)}
"""
