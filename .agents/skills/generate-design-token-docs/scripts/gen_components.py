import re, html, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import specimens
import instances
import rows as _rows
# Paths are set by environment variables; defaults are relative to the tokens repo (cwd) and the skill.
#   DESIGN_TOKENS_REPO      root of the design-tokens repo (has tokens/). Default: current directory.
#   DTOKENS_COMPONENTS_SRC  components definitions markdown. Default: <repo>/.agents/context/design-tokens-components.md
SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.abspath(os.environ.get('DESIGN_TOKENS_REPO', os.getcwd()))
SRC = os.environ.get('DTOKENS_COMPONENTS_SRC', os.path.join(REPO, '.agents', 'context', 'design-tokens-components.md'))
SKILL_ASSETS = os.path.join(SKILL_DIR, 'assets', 'examples')
DOCS_DIR = os.path.join(REPO, 'docs', 'design-system', 'design-tokens', 'components')
text = open(SRC, encoding='utf-8').read()

LEVEL_OF = {}
level = None
for line in text.splitlines():
    m = re.match(r'^## (L[0-3])\b', line)
    if m: level = m.group(1)
    m = re.match(r'^### ([a-z-]+)$', line)
    if m and level: LEVEL_OF[m.group(1)] = level

def section(name):
    m = re.search(r'^### %s\n(.*?)(?=^### |^## )' % re.escape(name), text, re.S | re.M)
    return m.group(1) if m else ''

def field(sec, key):
    m = re.search(r'^%s: (.*)$' % key, sec, re.M)
    return m.group(1).strip() if m else ''

def rows(sec):
    out = []
    for line in sec.splitlines():
        if line.startswith('|') and not line.startswith('|---') and not line.startswith('| Part'):
            cells = [c.strip() for c in line.strip().strip('|').split('|')]
            if len(cells) == 4: out.append(cells)
    return out

USES = {
 'icon': 'Used by button, tag, alert, text-field and select.',
 'spinner': 'Used by button in its loading state.',
 'field': 'Wraps text-field, select, checkbox and radio groups.',
 'popover': 'Used by dropdown and tooltip for positioning.',
 'menu-item': 'Used by dropdown.',
 'link': 'Standalone, in text and navigation.',
 'badge': 'Standalone; also inside cards and lists.',
 'tag': 'Standalone; a removable tag uses a button for removal.',
 'button': 'Uses icon and spinner (loading).',
 'checkbox': 'Uses field and icon.',
 'radio': 'Uses field and icon.',
 'toggle': 'Uses field.',
 'card': 'Standalone; a link or a button may sit inside.',
 'tooltip': 'Uses popover.',
 'text-field': 'Uses field and icon.',
 'alert': 'Uses icon, and button when dismissible.',
 'dropdown': 'Uses popover, menu-item and button.',
 'modal': 'Uses button and icon.',
 'select': 'Native select: uses field and text-field tokens, and icon for the chevron. It does not use dropdown or menu-item.',
 'form': 'Uses field, text-field, select, checkbox, radio, button and alert.',
}
TITLE = {'text-field': 'Text field', 'menu-item': 'Menu item'}
LEVEL_NAME = {'L0': 'Base pieces', 'L1': 'Simple', 'L2': 'Composed', 'L3': 'Composites'}
ORDER = ['icon','spinner','field','popover','menu-item','link','badge','tag','button','checkbox','radio','toggle','card','tooltip','text-field','alert','dropdown','modal','select','form']


ID_PAREN = re.compile(r'\s*\((?:(?:[A-Z]{1,4}-?[A-Za-z]*\d[\w.-]*)|Q\d+|G\d+|\d\.\d+|[A-Z]\d+[\w-]*)(?:[,;] ?[^)]*)?\)')
INTERNAL = re.compile(r'\s*\((?:Q-?T?\d|CMP-|R-\d|T-?R?S?\d|S-\d|AC-|A\d|A11-|G1\b|G8\b|TM-|SP-|C-\d|D\d|OD-|F-\d|X\d)[^)]*\)')
BARE_ID = re.compile(r'\b(?:CMP-\d+|A11-[a-z])\s*')
def scrub_out(v):
    v = INTERNAL.sub('', v)
    v = BARE_ID.sub('', v)
    return wrap_tables(re.sub(r';\s*\)', ')', v))

TABLE_WRAP = re.compile(r'(<p class="overline"[^>]*>([^<]*)</p>\s*)?<table>(.*?)</table>', re.S)
def wrap_tables(v):
    # Token tables are wider than a narrow viewport: scroll them inside a labelled, focusable region.
    def rep(m):
        pre = m.group(1) or ''
        label = m.group(2) or 'Table'
        return pre + '<div class="tbl-scroll" role="region" tabindex="0" aria-label="' + label + '"><table>' + m.group(3) + '</table></div>'
    return TABLE_WRAP.sub(rep, v)
def clean(v):
    if not isinstance(v, str): return v
    v = INTERNAL.sub('', v)
    v = ID_PAREN.sub('', v)
    v = re.sub(r'\s+\(\s*[\w-]*\s*(?:and|or|to)?\s*[\w-]*\)', lambda m: m.group(0) if not re.search(r'\d', m.group(0)) else '', v)
    v = re.sub(r'\s+([.,;])', r'\1', v)
    v = v.replace(' .', '.').replace('  ', ' ').strip()
    v = re.sub(r'The pilot component of 4\.1\.?', '', v).strip()
    v = re.sub(r'\s{2,}', ' ', v)
    return v
def fix_open(v):
    if not isinstance(v,str): return v
    return v
def cap(v):
    return v[:1].upper() + v[1:] if v else v

comps = []
for name in ORDER:
    sec = section(name)
    rr = [[fix_open(clean(c)) for c in r] for r in rows(sec)]
    comps.append(dict(
        name=name, title=TITLE.get(name, name.capitalize()), level=LEVEL_OF[name],
        definition=cap(clean(field(sec,'Definition'))), notes=cap(fix_open(clean(field(sec,'Short notes')))),
        rows=rr, format=clean(field(sec,'Format')), stays=cap(clean(field(sec,'What stays out'))),
        behaviors=cap(clean(field(sec,'Behaviors'))), uses=USES[name],
        states=sorted({s.strip() for r in rr for s in r[2].split(',') if s.strip()}, key=lambda s: (['default','hover','pressed','selected','focus-visible','focus','disabled','error','success','open','closed','loading','reduced motion','pressed','on','off','inside','open'].index(s) if s in ['default','hover','pressed','selected','focus-visible','focus','disabled','error','success','open','closed','loading','reduced motion'] else 99, s)),  # name breaks ties: set order varies with PYTHONHASHSEED
    ))

def md_inline(s):
    return s

def esc(s):
    return html.escape(s, quote=False)

def esc_code(s):
    # `x` -> <code>x</code>
    out = html.escape(s, quote=False)
    return re.sub(r'`([^`]+)`', r'<code>\1</code>', out)

CSS = open(os.path.join(SKILL_ASSETS,'themes.html'), encoding='utf-8').read()
CSS = CSS[CSS.index('<style>')+len('<style>'):CSS.index('</style>')]
CSS = CSS.replace('#285A8D','var(--doc-brand)').replace('#84AFDD','var(--doc-brand-dark)').replace('#A8CBF2','var(--doc-link-dark)')
CSS = ':root{--doc-brand:#285A8D;--doc-brand-dark:#84AFDD;--doc-link-dark:#A8CBF2}\n' + CSS
CSS += specimens.CSS
CSS += instances.CSS
CSS += _rows.CSS
import rows2 as _rows2
CSS += _rows2.CSS
CSS += '.deep summary{cursor:pointer;font:600 14px/20px var(--font-sans);color:var(--text-subtle);margin:24px 0 8px}\n'
CSS += '''
.chips{display:flex;flex-wrap:wrap;gap:12px;margin-top:20px}
.chip{font:500 14px/20px var(--font-sans);border:1px solid var(--border-default);border-radius:999px;padding:8px 14px;background:var(--surface-raised);color:var(--text-default)}
.chip.s-hover{background:#EEF1F4}
.chip.s-pressed{background:#E3E6EA}
.chip.s-focus{outline:2px solid #1A1E26;outline-offset:3px}
.chip.s-disabled{color:#8A909C;background:#F6F7F9}
.chip.s-selected{border-color:var(--doc-brand);color:var(--doc-brand)}
.chip.s-error{border-color:#B42318;color:#B42318}
.band{background:var(--surface-sunken);padding:64px 0}
.block{padding:40px 0}
.block.tight{padding-top:0}
.overline a{color:inherit;text-decoration:underline;text-underline-offset:3px}
.title-row{display:flex;align-items:center;flex-wrap:wrap;gap:12px 16px;margin-top:12px}
.title-row .title{margin:0}
.status{display:inline-flex;align-items:center;padding:4px 12px;border-radius:999px;border:1px solid var(--border-default);background:var(--surface-raised);font:600 12px/16px var(--font-sans);letter-spacing:.02em;color:var(--text-subtle)}
.status[data-status="draft"]{background:var(--surface-raised);border-color:var(--border-default);color:var(--text-subtle)}
.status[data-status="beta"]{background:#EAF2FB;border-color:#9DC0E6;color:#1A446E}
.status[data-status="stable"]{background:#E8F6EE;border-color:#86CFA3;color:#026A2F}
.status[data-status="deprecated"]{background:#FEF0EE;border-color:#F3A69E;color:#A01F1E}
table.tokens{table-layout:fixed}
.tokens th:nth-child(1){width:14%}
.tokens th:nth-child(2){width:24%}
.tokens th:nth-child(3){width:11%}
.tokens th:nth-child(4){width:14%}
.tokens th:nth-child(5){width:14%}
.tokens th:nth-child(6){width:23%}
td code{font-family:var(--font-mono);font-size:12px}
.def dt{font-weight:600;font-size:14px;margin-top:16px}
.def dd{margin:4px 0 0;font-size:15px;line-height:22px;color:var(--text-subtle)}
.srow{margin-top:24px}
.grp td{font:600 12px/16px var(--font-sans);letter-spacing:.06em;text-transform:uppercase;color:var(--text-subtle);background:transparent;padding-top:20px}
.anat{margin:0;padding-left:20px;columns:3;font-size:15px;line-height:24px}
.scap{font-size:14px;line-height:20px;font-weight:600;margin:0 0 8px;color:var(--text-subtle)}
.sx{display:inline-block;font:600 16px/24px var(--font-sans);border-radius:6px;padding:12px 16px;border:2px solid transparent}
.panel.light .sx{background:var(--doc-brand);color:#FFFFFF}
.panel.light .sx.s-hover{background:#1A446E;color:#FFFFFF}
.panel.light .sx.s-pressed{background:#0D2F50;color:#FFFFFF}
.panel.light .sx.s-focus{outline:2px solid var(--doc-brand);outline-offset:3px}
.panel.light .sx.s-disabled{background:#F6F7F9;color:#8A909C;border-color:#E3E6EA}
.panel.light .sx.s-selected{background:#FFFFFF;color:var(--doc-brand);border-color:var(--doc-brand)}
.panel.light .sx.s-error{background:#FFFFFF;color:#B42318;border-color:#B42318}
.panel.dark .sx{background:var(--doc-brand-dark);color:#0E1117}
.panel.dark .sx.s-hover{background:#A8CBF2;color:#0E1117}
.panel.dark .sx.s-pressed{background:#C6E1FF;color:#0E1117}
.panel.dark .sx.s-focus{outline:2px solid #A8CBF2;outline-offset:3px}
.panel.dark .sx.s-disabled{background:#2F3542;color:#6B7280}
.panel.dark .sx.s-selected{background:transparent;color:#A8CBF2;border-color:#A8CBF2}
.panel.dark .sx.s-error{background:transparent;color:#FFB0A6;border-color:#F5877B}
'''

def strip_trailing(text):
    # html-validate no-trailing-whitespace: generated lines never end in spaces.
    return '\n'.join(line.rstrip() for line in text.split('\n'))

def state_class(s):
    s0 = s.split(',')[0].strip()
    m = {'hover':'s-hover','pressed':'s-pressed','focus-visible':'s-focus','focus':'s-focus','disabled':'s-disabled','selected':'s-selected','error':'s-error'}
    return m.get(s0, '')

TK_CSS = """
.l-cell{background:#FFFFFF;color:#1A1E26}
.d-cell{background:#1A1E26;color:#F8F9FA}
.sw-bg{display:inline-block;width:28px;height:18px;border-radius:4px;border:1px solid rgba(128,128,128,.35);vertical-align:middle;margin-right:6px}
.sw-bd{display:inline-block;width:28px;height:18px;border-radius:4px;border:2px solid;box-sizing:border-box;vertical-align:middle;margin-right:6px}
.sw-aa{display:inline-block;font:600 14px/18px Inter,sans-serif;vertical-align:middle;margin-right:6px}
.sw-v{font:400 12px/18px "Geist Mono",monospace;vertical-align:middle}
.sw-chip{display:inline-flex;align-items:center;padding:2px 6px;border-radius:4px;margin-right:6px;vertical-align:middle}
.sw-chip .sw-aa,.sw-chip .sw-bg{margin-right:0}
"""
# Inverse text and icons are drawn on the surface they are designed for (the same mode's surface),
# not on the specimen panel. Text.on-warning-bold sits on the warning bold fill.
SWATCH_SURFACE = {
    'text.inverse': 'surface.inverse',
    'icon.inverse': 'surface.inverse',
    'text.on-warning-bold': 'background.warning.bold',
}
def _sw(name, v, surface=None):
    esc_v = html.escape(str(v))
    p = name.split('.')[0]
    if isinstance(v, str) and v.startswith('#'):
        if p == 'text':
            # Disabled text is exempt from 1.4.3 (inactive components). The attribute lets the axe test skip it.
            exempt = ' data-wcag-exempt="inactive"' if name.endswith('.disabled') else ''
            inner = f'<span class="sw-aa" style="color:{v}"{exempt}>Aa</span>'
        elif p == 'border':
            inner = f'<span class="sw-bd" style="border-color:{v}"></span>'
        elif p == 'icon':
            # Icons are non-text (1.4.11, 3:1): a shape, not "Aa", so the text contrast rule does not apply.
            exempt = ' data-wcag-exempt="inactive"' if name.endswith('.disabled') else ''
            inner = f'<span class="sw-bg" style="background:{v}"{exempt}></span>'
        else:
            inner = f'<span class="sw-bg" style="background:{v}"></span>'
        if surface:
            inner = f'<span class="sw-chip" style="background:{surface}">{inner}</span>'
        return f'{inner}<span class="sw-v">{esc_v}</span>'
    return f'<span class="sw-v">{esc_v}</span>'
def _html_mode(cell, flat):
    names = re.findall(r'`([^`]+)`', cell)
    out = []
    for n in names:
        if n in flat:
            v = _tk.resolve(flat[n], flat)
            surf_name = SWATCH_SURFACE.get(n)
            surf = _tk.resolve(flat[surf_name], flat) if surf_name and surf_name in flat else None
            if v is not None: out.append(_sw(n, v, surf))
        elif any(k.startswith(n + '.') for k in flat):
            out.append(f'<span class="sw-v">{html.escape(_mode_cell(n, flat, "", ""))}</span>')
    return '<br>'.join(out) if out else '—'

LIFECYCLE_NS = os.environ.get('DTOKENS_LIFECYCLE_NS', 'com.design-system.lifecycle')

def component_lifecycle(name, repo_root):
    for cand in (
        os.path.join(repo_root, 'tokens', 'components', f'{name}.tokens.json'),
        os.path.join(repo_root, 'tokens', 'components', f'{name}.json'),
    ):
        if os.path.isfile(cand):
            try:
                data = json.load(open(cand, encoding='utf-8'))
                grp = data.get(name) if isinstance(data, dict) else None
                if not isinstance(grp, dict) and isinstance(data, dict):
                    grp = next((v for k, v in data.items() if not k.startswith('$') and isinstance(v, dict)), None)
                lc = grp.get('$extensions', {}).get(LIFECYCLE_NS, {}) if isinstance(grp, dict) else {}
                if isinstance(lc, dict) and (lc.get('version') or lc.get('status')):
                    return str(lc.get('version', '0.1.0')), str(lc.get('status', 'draft'))
            except (OSError, json.JSONDecodeError):
                pass
    return '0.1.0', 'draft'

def html_page(c):
    lead = esc(c['definition'])
    ver, st = component_lifecycle(c['name'], REPO)
    chips = ''.join(f'<span class="chip {state_class(s)}">{esc(s)}</span>' for s in c['states'])
    def srow(title, l, d, note=''):
        n = f'<p class="note">{esc(note)}</p>' if note else ''
        cap = f'{title} · {a11y.aria_for(c["name"], title)}'
        return (f'<div class="srow"><p class="scap">{esc(cap)}</p><div class="grid2">'
                f'<div class="panel light sp-stage">{l}</div>'
                f'<div class="panel dark sp-stage">{d}</div></div>{n}</div>')
    spec_parts = []
    if c['name'] in instances.REPLACE:
        for t, l, d, n in instances.blocks(c['name']):
            if t.startswith('deep:'):
                spec_parts.append('<details class="deep"><summary>' + esc(t) + '</summary>' + srow(t, l, d, n) + '</details>')
            else:
                spec_parts.append(srow(t, l, d, n))
    else:
        for st in c['states']:
            if st in a11y.DROP.get(c['name'], ()):
                continue
            spec_parts.append(srow(a11y.RENAME.get((c['name'], st), st), specimens.specimen(c['name'], st, 'light'),
                                   specimens.specimen(c['name'], st, 'dark')))
    for t, l, d, n in instances.extras(c['name']):
        spec_parts.append(srow(t, l, d, n))
    for t, l, d, n in _rows.extras(c['name']):
        spec_parts.append(srow(t, l, d, n))
    spec = ''.join(spec_parts)
    rule_note = ', '.join(specimens.rule_names(c['rows']))
    def _cat(r):
        m = re.search(r'([a-z][a-z-]*)\.', r[1])
        return m.group(1) if m else 'other'
    rows_html = ''
    last_cat = None
    for r in c['rows']:
        cat = _cat(r)
        if cat != last_cat:
            rows_html += f'<tr class="grp"><td colspan="6">{esc(cat)}</td></tr>'
            last_cat = cat
        rows_html += f'<tr><td class="code">{esc_code(r[0])}</td><td class="code">{esc_code(r[1])}</td><td>{esc_code(r[2])}</td><td class="l-cell">{_html_mode(r[1], _LIGHT)}</td><td class="d-cell">{_html_mode(r[1], _DARK)}</td><td>{esc_code(r[3])}</td></tr>'
    lvl = c['level']
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(c['title'])}: page template example</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Geist+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>{CSS}{TK_CSS}</style>
</head>
<body>
<main class="frame">

  <!-- A. Header band -->
  <header class="band">
    <div class="col">
      <p class="overline"><a href="cover.html">Design tokens</a> / <a href="divider-components.html">Components</a> / {esc(c['title'])}</p>
      <div class="title-row"><h1 class="title">{esc(c['title'])}</h1><span class="status" data-version="{esc(ver)}" data-status="{esc(st)}">v{esc(ver)} · {esc(st)}</span></div>
      <p class="summary">{lead}</p>
    </div>
  </header>

  <!-- B. Definition -->
  <section class="block">
    <div class="col">
      <p class="overline">Definition</p>
      <p class="lead">{lead}</p>
      <p class="para">{esc(c['notes'])}</p>
    </div>
  </section>

  <!-- C. Uses and specimen -->
  <section class="block tight">
    <div class="col">
      <p class="overline">Uses</p>
      <p class="para" style="margin-top:12px">{esc(c['uses'])}</p>
      <p class="overline" style="margin-top:40px">Specimen: states</p>
      {spec}
      <p class="note">States are a visual proxy. Values come from the Tokens table below.</p>

    </div>
  </section>

  <!-- D. Tokens -->
  <section class="block tight">
    <div class="col">
      <p class="overline">Tokens</p>
      <table class="tokens">
        <thead><tr><th scope="col">Part</th><th scope="col">Token</th><th scope="col">State</th><th scope="col">Light</th><th scope="col">Dark</th><th scope="col">Use</th></tr></thead>
        <tbody>{rows_html}</tbody>
      </table>
      {('<p class="note">Rules without a value (no sample): ' + rule_note + '</p>') if rule_note else ''}
    </div>
  </section>

  <!-- D2. Component tokens -->
  <section class="block tight">
    <div class="col">
      <p class="overline">Component tokens</p>
      {a11y.component_tokens_html(c['name'], REPO)}
    </div>
  </section>

  <!-- E. Format and behaviors -->
  <section class="block tight">
    <div class="col">
      <p class="overline">Format and behavior</p>
      <dl class="def">
        <dt>Format</dt><dd>{esc_code(c['format'])}</dd>
        <dt>What stays out</dt><dd>{esc_code(c['stays'])}</dd>
        <dt>Behaviors</dt><dd>{esc_code(c['behaviors'])}</dd>
      </dl>
    </div>
  </section>

  <!-- E2. Accessibility -->
  <section class="block tight">
    <div class="col">
      <p class="overline">Accessibility</p>
      {a11y.block_html(c['name'])}
      {a11y.notes_html(c['name'])}
    </div>
  </section>

  <!-- E3. Guide (X4) -->
  {guide.sections_html(c)}

  <!-- F. Figma location -->
  <section class="block tight">
    <div class="col">
      <p class="overline">Figma location</p>
      <table>
        <tbody>
          <tr><td>Page</td><td>{esc('Components - ' + c['title'])}</td></tr>
          <tr><td>Collection</td><td>Semantic (modes: Light, Dark). Components use semantic roles only.</td></tr>
          <tr><td>Variables</td><td>None on this page; the page shows the resolved roles.</td></tr>
          <tr><td>Styles</td><td>None</td></tr>
        </tbody>
      </table>
    </div>
  </section>

  <!-- G. Related -->
  <footer class="related">
    <div class="col">
      <p class="overline">Related</p>
      <div class="links">
        <span class="note">Related components: {guide.related_links(c['name'])}</span>
        <a href="cover.html">Cover</a>
        <a href="divider-components.html">Components</a>
      </div>
    </div>
  </footer>

</main>
</body>
</html>
'''

import sys as _sys
_sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tokres as _tk
import a11y
import guide
_LIGHT = _tk.flat_for('light'); _DARK = _tk.flat_for('dark')
MISSES = []
def _mode_cell(cell, flat, mode, part):
    names = re.findall(r'`([^`]+)`', cell)
    vals = []
    for n in names:
        if n in flat:
            v = _tk.resolve(flat[n], flat)
            if v is not None: vals.append(v)
        elif any(k.startswith(n + '.') for k in flat):
            parts = []
            for k in sorted(k for k in flat if k.startswith(n + '.')):
                v = _tk.resolve(flat[k], flat)
                if v is not None: parts.append(f"{k[len(n)+1:]} {v}")
            vals.append('; '.join(parts))
    if not vals:
        return '—'
    return ' / '.join(vals)
def md_page(c):
    def _row(r):
        lt = _mode_cell(r[1], _LIGHT, 'light', r[0]); dk = _mode_cell(r[1], _DARK, 'dark', r[0])
        return f'| {r[0]} | {r[1]} | {r[2]} | {lt} | {dk} | {r[3]} |'
    rows_md = '\n'.join(_row(r) for r in c['rows'])
    return f'''## L{c['level'][1]} - {c['title']}

HTML example: {URL_OF.get(c['name']) or 'TBD'}

```
# {c['title']}                          <- page "L{c['level'][1]} - {c['title']}", component page
Overline: "Components / {c['level']}"
Status: illustrative

## Definition (fill: surface.default)
Lead: "{c['definition']}"   body.large
Paragraph: "{c['notes']}"   body.default

## Uses
- {c['uses']}

## Specimen: states                     <- one row of state chips, visual proxy
States: {', '.join(c['states'])}

## Tokens                               <- one table: Part | Token | State | Use
| Part | Token | State | Light | Dark | Use |
|---|---|---|---|---|---|
{rows_md}

## Format and behavior
Format: {c['format']}
What stays out: {c['stays']}
Behaviors: {c['behaviors']}

## Figma location
Page: "L{c['level'][1]} - {c['title']}". Collection: Semantic (modes: Light, Dark). Variables: none on this page. Styles: none.

## Related
- Components divider: "— Components —"
- Semantic divider: "— Semantic —"
```
'''

# ---- write HTML files
os.makedirs(SKILL_ASSETS, exist_ok=True)
for c in comps:
    open(os.path.join(SKILL_ASSETS, f"component-{c['name']}.html"), 'w', encoding='utf-8').write(strip_trailing(scrub_out(html_page(c))))

# ---- divider
groups = {}
for c in comps: groups.setdefault(c['level'], []).append(c)
cards = ''
for lvl in ['L0','L1','L2','L3']:
    items = ''.join(f'<a href="#{c["name"]}">{esc(c["title"])}</a>' for c in groups[lvl])
    cards += f'''        <article class="card"><p class="overline label">{lvl} · {LEVEL_NAME[lvl]}</p><div class="links" style="margin-top:12px">{items}</div></article>\n'''

ORDER = [
 ('icon','Icon',''),
 ('spinner','Spinner',''),
 ('field','Field',''),
 ('popover','Popover',''),
 ('menu-item','Menu item',''),
 ('link','Link',''),
 ('badge','Badge',''),
 ('tag','Tag',''),
 ('button','Button',''),
 ('checkbox','Checkbox',''),
 ('radio','Radio',''),
 ('toggle','Toggle',''),
 ('card','Card',''),
 ('tooltip','Tooltip',''),
 ('text-field','Text field',''),
 ('alert','Alert',''),
 ('dropdown','Dropdown',''),
 ('modal','Modal',''),
 ('select','Select',''),
 ('form','Form',''),
]
def _first_sentence(name):
    f = os.path.join(SKILL_ASSETS, f'component-{name}.html')
    h = open(f, encoding='utf-8').read()
    m = re.search(r'<p class="lead">(.*?)</p>', h, re.S)
    t = html.unescape(re.sub(r'<[^>]+>', '', m.group(1))).strip() if m else ''
    t = re.sub(r'[`<>]', '', t)
    return html.escape(t.split('. ')[0].rstrip('.') + '.')
URL_OF = {n: u for n, _t, u in ORDER}
LVL_TITLE = {'L0':'Base pieces','L1':'Simple','L2':'Composed','L3':'Composites'}
cards = ''
for lv in ['L0','L1','L2','L3']:
    items = [(n,t,u) for n,t,u in ORDER if LEVEL_OF.get(n)==lv]
    cards += f'<div class="lvl"><p class="overline label">{lv} · {LVL_TITLE[lv]}</p><div class="grid">\n'
    cards += ''.join(f'<article class="card"><a href="{u}">{t}</a><p>{_first_sentence(n)}</p></article>\n' for n,t,u in items)
    cards += '</div></div>\n'
divider = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Components divider: page template example</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Geist+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>{CSS}
.lvl{{margin-top:28px}}
.lvl:first-child{{margin-top:20px}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:12px}}
.card a{{font:600 20px/28px var(--font-sans);color:var(--text-default);text-decoration:none}}
.card a:hover{{text-decoration:underline;text-underline-offset:3px}}
@media (max-width:640px){{.grid{{grid-template-columns:1fr}}}}
</style>
</head>
<body>
<div class="frame">

  <!-- A. Header band -->
  <header class="band">
    <div class="col">
      <p class="overline">Design tokens / Components</p>
      <h1 class="title">Components</h1>
      <p class="summary">Components built from semantic roles only, in four levels, from base pieces to composites.</p>
    </div>
  </header>

  <!-- B. Definition -->
  <section class="block">
    <div class="col">
      <p class="overline label">Definition</p>
      <p class="lead">Components are built only from semantic roles. They are grouped in four build levels: L0 base pieces, L1 simple, L2 composed and L3 composites.</p>
    </div>
  </section>

  <!-- C. Contents -->
  <section class="block" style="padding-top:0">
    <div class="col">
      <p class="overline label">Contents</p>
{cards}
    </div>
  </section>

  <!-- D. Related -->
  <footer class="related">
    <div class="col">
      <p class="overline label">Related</p>
      <div class="links">
        <a href="#">Themes divider</a>
      </div>
    </div>
  </footer>

</div>
</body>
</html>
"""
open(os.path.join(SKILL_ASSETS, 'divider-components.html'), 'w', encoding='utf-8').write(strip_trailing(scrub_out(divider)))

# ---- markdown doc
os.makedirs(DOCS_DIR, exist_ok=True)
head = '''# Components: Figma page templates

These are the page templates for the Components group of the Figma file. The layer may be illustrative in a given phase, so the pages are examples until their scope is committed. Each template has a markdown version (the text and the layout order) and an HTML file in the export skill of `ai-frontend-core` (`assets/component-<name>.html`, and `assets/divider-components.html` for the divider).

Token table: the Light and Dark columns show each token's resolved value from `tokens/` in that mode (brand from the Themes part). A name that is a group of properties, such as a text style or a motion pair, lists each property with its value. `—` means there is no value to show (a rule, a behavior or a placeholder).

Rules that apply to every page:
- Components read semantic roles only, never base values (rule 4).
- Hover and pressed change the background only; text, icon and border never change on hover.
- Every token name in a table is a semantic name checked against `tokens/semantic/`. A dash (—) means no token: a rule, an open question or a behavior.
- The page text is English. The values come from `tokens/`; the HTML colors are visual proxies.
- The Light and Dark columns show the default brand (`DTOKENS_BRAND`, else the resolver's brand default). The brand roles (`background.brand` with its hover and pressed states, `text.brand`, `icon.brand`, `border.selected`, `border.focus`) and every token that points to them change with the other brands; read those values from the brand files in `dist/`.

Source: the components definitions markdown (`SRC` in `gen_components.py`): definitions, token tables and behaviors.

## Divider: `— Components —`

HTML example: TBD

```
# — Components —                        <- page "— Components —", divider of the group

## Header band (fill: surface.sunken)
Overline: "Design tokens / Components"
Title: "Components"
Summary: "Components built from semantic roles only, in four levels, from base pieces to composites."

## Definition (fill: surface.default)
Lead: "A component reads semantic roles and never a base value. Each level builds on the one before it."
Paragraph: "Components are illustrative in this phase. Their tokens are listed on each page. The component token files in `tokens/components/` each alias one semantic or base token."

## Contents (cards, one per level, each with links to its component pages)
- L0 · Base pieces: Icon, Spinner, Field, Popover, Menu item
- L1 · Simple: Link, Badge, Tag, Button, Checkbox, Radio, Toggle, Card, Tooltip
- L2 · Composed: Text field, Alert, Dropdown, Modal
- L3 · Composites: Select, Form

## Related
- Docs overview: docs/design-system/design-tokens/components/overview.md
- Semantic divider: "— Semantic —"

## Figma location
Page: "— Components —", the divider of the Components group. Collection: none. Variables: none. Styles: none.
```

'''
body = '# Component page templates\n\n'
for c in comps:
    body += md_page(c) + '\n'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import template_sections
# figma-page-templates.md is maintained by hand in the repo (decision CMP-93): the generator does not write it.
# template_sections.finish() stays available for comparison runs.
print('figma-page-templates.md not written: the repo copy is the source')
open(os.path.join(DOCS_DIR, 'overview.md'), 'w', encoding='utf-8').write('''# Components

Components are built from the semantic roles. They are grouped in four build levels: L0 base pieces (icon, spinner, field, popover, menu item), L1 simple (link, badge, tag, button, checkbox, radio, toggle, card, tooltip), L2 composed (text field, alert, dropdown, modal) and L3 composites (select, form).

This layer is illustrative in this phase. The repo has component token files in `tokens/components/`, each an alias of one semantic or base token. The Figma templates for each page are in [Figma page templates](figma-page-templates.md).

Related:

- [Semantic overview](../semantic/overview.md)
- [Design tokens overview](../overview.md)
''')
print('components:', len(comps), 'html files:', len(comps)+1)
print('rows per component:', {c['name']: len(c['rows']) for c in comps})
print('missing levels:', [c['name'] for c in comps if not c['definition']])
print('missing tokens:', sorted(set(instances.MISSING)))
print('contrast fails:', instances.FAILS)
