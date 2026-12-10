import json, os, re, glob
# DESIGN_TOKENS_REPO: root of the design-tokens repo (default: current directory). DTOKENS_BRAND: brand file (default: sea).
ROOT = os.path.join(os.path.abspath(os.environ.get('DESIGN_TOKENS_REPO', os.getcwd())), 'tokens')
BRAND = os.environ.get('DTOKENS_BRAND', 'sea')
def walk(d, prefix, out):
    if isinstance(d, dict):
        if '$value' in d:
            out[prefix] = d['$value']; return
        if isinstance(d.get('$root'), dict) and '$value' in d['$root']:
            out[prefix] = d['$root']['$value']
        for k, v in d.items():
            if k.startswith('$'): continue
            walk(v, f'{prefix}.{k}' if prefix else k, out)
def load(files, out):
    for f in files:
        walk(json.load(open(f, encoding='utf-8')), '', out)
def flat_for(mode):
    base = sorted(glob.glob(f'{ROOT}/base/**/*.json', recursive=True))
    sem = sorted(glob.glob(f'{ROOT}/semantic/**/*.json', recursive=True))
    comp = sorted(glob.glob(f'{ROOT}/components/*.json'))
    brand = [f'{ROOT}/themes/brands/{BRAND}.tokens.json']
    m = [f'{ROOT}/themes/modes/{mode}.tokens.json']
    out = {}
    load(base + sem + comp + brand + m, out)
    return out
def resolve(v, flat, depth=0):
    if depth > 20: return None
    if isinstance(v, str):
        m = re.fullmatch(r'\{([^{}]+)\}', v.strip())
        if m:
            tgt = flat.get(m.group(1))
            return resolve(tgt, flat, depth+1) if tgt is not None else None
        return v
    if isinstance(v, dict):
        if 'hex' in v: return v['hex']
        if 'value' in v and 'unit' in v: return f"{v['value']} {v['unit']}"
        if v.get('colorSpace') == 'srgb' and isinstance(v.get('components'), list):
            r, g, b = [round(c * 255) for c in v['components']]
            a = v.get('alpha', 1)
            return f"rgba({r}, {g}, {b}, {a:g})"
        if 'color' in v and 'offsetY' in v and 'blur' in v:
            parts = [resolve(v.get(k), flat, depth+1) for k in ('offsetX', 'offsetY', 'blur', 'spread')]
            col = resolve(v['color'], flat, depth+1)
            return ' '.join(str(x) for x in parts) + f" {col}"
        return json.dumps(v, separators=(',',':'))
    return str(v)
if __name__ == '__main__':
    L = flat_for('light'); D = flat_for('dark')
    for p in ['background.brand','background.brand.hover','background.neutral','text.inverse','border.focus','size.control.medium','spinner','background.disabled']:
        print(p, resolve(L.get(p), L), '|', resolve(D.get(p), D))
    print(len(L), len(D))
