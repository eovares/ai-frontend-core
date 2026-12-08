"""Post-process figma-page-templates.md: copy the text of the HTML example sections into each
component block, mark each template section as Figma or documentation only (CMP-88), and add the legend.

Used by gen_components.py. Standard library only.
"""
import os
import re
from html.parser import HTMLParser

EXAMPLE_REPO_DIR = 'ai-frontend-core/.agents/skills/export-design-tokens/assets/examples/'
WANT = ['Overview', "Do and don't", 'Content', 'Accessibility', 'Rules without a token', 'Cross-cutting checks', 'Not drawn']

# CMP-88: which template section is drawn in Figma, pending, or documentation only.
MARKS = [
    ('## Definition', ' · Figma'),
    ('## Specimen: states', ' · Figma'),
    ('## Tokens', ' · Figma'),
    ('## Uses', ' · solo documentación (pasa a Overview)'),
    ('## Format and behavior', ' · solo documentación'),
    ('## Figma location', ' · solo documentación'),
    ('## Related', ' · solo documentación'),
    ('### Overview', ' · Figma: campo de descripción'),
    ("### Do and don't", ' · prueba pendiente'),
    ('### Content', ' · opcional, prueba pendiente'),
    ('### Accessibility', ' · Figma: nota'),
    ('### Rules without a token', ' · solo documentación'),
    ('### Cross-cutting checks', ' · solo documentación'),
    ('### Not drawn', ' · solo documentación'),
]

LEGEND = ("Figma marks (decision CMP-88, `.agents/context/spec-figma-page-sections.md`): "
          "**Figma** = drawn on the Figma page (Definition, Specimen: states, Tokens); "
          "**Figma: campo de descripción** = Figma component description field; "
          "**Figma: nota** = annotation next to the component; "
          "**prueba pendiente** / **opcional, prueba pendiente** = test first (Do and don't on Button, Field, Checkbox); "
          "**solo documentación** = stays in this doc, not drawn in Figma. The divider page is not changed.\n")


class _Sections(HTMLParser):
    """Collect (section name, [lines]) from a generated example page. Section = text of <p class="overline">."""
    BLOCK = {'p', 'li', 'h2', 'h3', 'h4', 'dt', 'dd', 'caption', 'summary', 'figcaption', 'blockquote'}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.sections = []
        self.cur = None
        self.buf = []
        self.skip = 0
        self.in_overline = False
        self.row = None
        self.cell = None

    def _flush(self):
        t = re.sub(r'\s+', ' ', ''.join(self.buf)).strip()
        self.buf = []
        if t and self.cur is not None:
            self.cur[1].append(t)

    def handle_starttag(self, tag, a):
        cls = dict(a).get('class', '') or ''
        if tag in ('style', 'script', 'svg', 'template'):
            self.skip += 1
            return
        if self.skip:
            return
        if tag == 'p' and 'overline' in cls:
            self.in_overline = True
            self.buf = []
            return
        if tag == 'tr':
            self._flush()
            self.row = []
        if tag in ('td', 'th'):
            self._flush()
            self.cell = []
        if tag in self.BLOCK:
            self._flush()

    def handle_endtag(self, tag):
        if tag == 'li' and self.cell is not None:
            self.cell.append('; ')
        if tag in ('style', 'script', 'svg', 'template'):
            self.skip = max(0, self.skip - 1)
            return
        if self.skip:
            return
        if tag == 'p' and self.in_overline:
            name = re.sub(r'\s+', ' ', ''.join(self.buf)).strip()
            self.in_overline = False
            self.buf = []
            self._flush()
            self.cur = [name, []]
            self.sections.append(self.cur)
            return
        if tag in ('td', 'th') and self.cell is not None:
            self.row.append(re.sub(r'\s+', ' ', ''.join(self.cell)).strip().rstrip(';').strip())
            self.cell = None
            return
        if tag == 'tr' and self.row is not None:
            r = [c for c in self.row if c]
            if r:
                self._flush()
                self.buf = [' | '.join(r)]
                self._flush()
            self.row = None
            return
        if tag in self.BLOCK:
            self._flush()

    def handle_data(self, d):
        if self.skip:
            return
        if self.in_overline:
            self.buf.append(d)
        elif self.cell is not None:
            self.cell.append(d)
        else:
            self.buf.append(d)


def example_sections(path):
    p = _Sections()
    with open(path, encoding='utf-8') as f:
        p.feed(f.read())
    p._flush()
    return [(n, [l for l in lines if l]) for n, lines in p.sections]


def _bullets(name, lines):
    out = []
    for l in lines:
        if l == "Do | Don't":
            continue
        if name == "Do and don't" and ' | ' in l:
            left, right = l.split(' | ', 1)
            out.append(f'- **Do:** {left}')
            out.append(f"- **Don't:** {right}")
        elif ' | ' in l:
            left, right = l.split(' | ', 1)
            out.append(f'- **{left}:** {right}')
        else:
            out.append(f'- {l}')
    return out


def _block(html_path, file_name):
    secs = dict(example_sections(html_path))
    out = [f'HTML example: `{EXAMPLE_REPO_DIR}{file_name}`, generated by `scripts/gen_components.py`. The text of its sections is copied below, in the order of the page, for the parts this template does not already cover.', '']
    for n in WANT:
        if secs.get(n):
            out.append(f'### {n} (from the HTML example)')
            out.append('')
            out.extend(_bullets(n, secs[n]))
            out.append('')
    return out


def finish(text, examples_dir):
    """Return the template doc text with copied sections, CMP-88 marks and legend."""
    lines = text.split('\n')
    # 1. find component and divider blocks (headings outside code fences)
    fence = False
    flags = []
    for l in lines:
        if l.startswith('```'):
            fence = not fence
        flags.append(fence)
    heads = [i for i, l in enumerate(lines) if not flags[i] and re.match(r'^## ', l)]
    jobs = []
    for k, h in enumerate(heads):
        end = heads[k + 1] if k + 1 < len(heads) else len(lines)
        m = re.match(r'^## L\d - (.+)$', lines[h])
        if m:
            name = m.group(1).strip()
            jobs.append((h, end, 'component-' + name.lower().replace(' ', '-') + '.html'))
        elif lines[h].startswith('## Divider:'):
            jobs.append((h, end, 'divider-components.html'))
    # 2. insert the copied blocks, bottom to top so indices stay valid
    for h, end, fname in sorted(jobs, reverse=True):
        path = os.path.join(examples_dir, fname)
        if not os.path.exists(path):
            continue
        if fname.startswith('divider'):
            body = [f'HTML example: `{EXAMPLE_REPO_DIR}divider-components.html`, generated by `scripts/gen_components.py`. Its sections, in order: '
                    + ', '.join(n for n, _ in example_sections(path)) + '.', '']
        else:
            body = _block(path, fname)
        seg = [l for l in lines[h:end] if l != 'HTML example: TBD']
        while seg and seg[-1] == '':
            seg.pop()
        seg = seg + [''] + body
        while seg and seg[-1] == '':
            seg.pop()
        seg.append('')
        lines[h:end] = seg
    text = '\n'.join(lines)
    # 3. CMP-88 marks on the template headings (fenced page blocks and copied sections)
    out = []
    fence = False
    divider = False
    for l in lines:
        if l.startswith('```'):
            fence = not fence
            out.append(l)
            continue
        if not fence and l.startswith('## Divider'):
            divider = True
        elif not fence and re.match(r'^## L\d', l):
            divider = False
        if not divider and (l.startswith('## ') or l.startswith('### ')):
            for pre, suf in MARKS:
                if l == pre or l.startswith(pre + ' ') or l.startswith(pre + '('):
                    if fence:
                        head, sep, rest = l.partition('  <-')
                        if suf.strip() not in head:
                            l = head.rstrip() + suf + (sep + rest if sep else '')
                    elif suf.strip() not in l:
                        l = l.rstrip() + suf
                    break
        out.append(l)
    text = '\n'.join(out)
    # 4. legend before the divider section
    anchor = '## Divider: `— Components —`'
    if text.count(anchor) == 1:
        text = text.replace(anchor, LEGEND + '\n' + anchor, 1)
    return text
