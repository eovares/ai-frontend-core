#!/usr/bin/env python3
"""repo-bridge: read from and send requests to a paired repository through GitHub.

Generic: the paired repositories come from a config file in the current repository
(default `.github/repo-bridge.json`). Writes (issues, comments) are a dry run unless
`--yes` is given. The script never edits files in another repository and never adds
the owner-only `accepted` label.

Standard library only. Needs the GitHub CLI (`gh`) signed in.
"""
import argparse
import json
import os
import subprocess
import sys

CONFIG_DEFAULT = os.path.join('.github', 'repo-bridge.json')
OWNER_ONLY_LABELS = {'accepted'}

# Issue kinds. `target` is the role of the repository that owns the request; None means
# the paired repository chosen with --pair (or the only one).
KINDS = {
    'token-request': {'target': 'tokens', 'label': 'token-request', 'id_field': 'tokens'},
    'token-available': {'target': 'components', 'label': 'token-available', 'id_field': 'tokens'},
    'spec-change': {'target': None, 'label': 'spec-change', 'id_field': 'capability'},
    'feedback': {'target': None, 'label': 'feedback', 'id_field': None},
}

TITLE_PREFIX = {'token-request': '[token] ', 'token-available': '[tokens] ',
                'spec-change': '[spec] ', 'feedback': '[feedback] '}

# Headings match the labels of the issue forms, so issues created here read the same
# as issues created in the browser.
FIELDS = [
    ('level', 'Atomic level', True),
    ('operation', 'Operation', True),
    ('origin', 'Requested from', True),
    ('tokens', 'Token ids', False),
    ('capability', 'Capability', False),
    ('reason', 'Reason', True),
    ('criteria', 'Acceptance criteria', True),
    ('consumers', 'Consumers affected', False),
    ('track', 'Proposed spec track', True),
]

TRACKS = {'openspec': 'OpenSpec (behaviour or contract)', 'lite': 'SDD lite',
          'none': 'None (Issue and PR only)'}


class BridgeError(Exception):
    pass


def run(cmd):
    """Run a command and return stdout. Replaced in tests."""
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise BridgeError(f"{' '.join(cmd[:3])} failed: {proc.stderr.strip()}")
    return proc.stdout


def load_config(path):
    if not os.path.exists(path):
        raise BridgeError(f'No config at {path}. Create it from the skill references (config-example.json).')
    with open(path, encoding='utf-8') as fh:
        cfg = json.load(fh)
    pairs = cfg.get('pairs') or []
    if not pairs:
        raise BridgeError('Config has no "pairs".')
    for p in pairs:
        if '/' not in p.get('repo', ''):
            raise BridgeError(f'Pair repo must be "owner/name": {p!r}')
    if not cfg.get('repo'):
        cfg['repo'] = json.loads(run(['gh', 'repo', 'view', '--json', 'nameWithOwner']))['nameWithOwner']
    return cfg


def pick_pair(cfg, pair=None, role=None):
    pairs = cfg['pairs']
    if pair:
        found = [p for p in pairs if pair in (p['repo'], p.get('role'))]
    elif role:
        found = [p for p in pairs if p.get('role') == role]
        if not found and cfg.get('role') == role:
            raise BridgeError(f'This repository is the {role} repository; send this kind from its pair.')
    else:
        found = pairs
    if len(found) != 1:
        names = ', '.join(f"{p['repo']} ({p.get('role', '?')})" for p in pairs)
        raise BridgeError(f'Choose one paired repository with --pair. Pairs: {names}')
    return found[0]['repo']


def build_body(kind, values, source_repo):
    spec = KINDS[kind]
    values = dict(values)
    if not values.get('origin'):
        values['origin'] = source_repo
    if values.get('track') in TRACKS:
        values['track'] = TRACKS[values['track']]
    missing = [label for key, label, required in FIELDS if required and not values.get(key)]
    if spec['id_field'] and not values.get(spec['id_field']):
        missing.append(dict((k, l) for k, l, _ in FIELDS)[spec['id_field']])
    if missing:
        raise BridgeError('Missing fields: ' + ', '.join(missing))
    parts = []
    for key, label, _ in FIELDS:
        if key in ('tokens', 'capability') and key != spec['id_field']:
            continue
        parts.append(f'### {label}\n\n{values.get(key) or "_No response_"}')
    box = 'X' if values.get('breaking') else ' '
    parts.append(f'### Breaking change\n\n- [{box}] This removes or renames something consumers use')
    parts.append(f'_Sent with repo-bridge from `{source_repo}`._')
    return '\n\n'.join(parts) + '\n'


def write(cmd, yes):
    if not yes:
        print('DRY RUN (add --yes to send):')
        print(' '.join(json.dumps(c) if (' ' in c or '\n' in c) else c for c in cmd))
        return None
    out = run(cmd)
    print(out.strip())
    return out


def cmd_create(cfg, args, kind=None, extra_labels=()):
    kind = kind or args.kind
    spec = KINDS[kind]
    target = pick_pair(cfg, args.pair, None if args.pair else spec['target'])
    values = {k: getattr(args, k, None) for k, _, _ in FIELDS}
    values['breaking'] = getattr(args, 'breaking', False)
    body = build_body(kind, values, cfg['repo'])
    labels = [spec['label'], *extra_labels]
    if values['breaking'] and 'breaking' not in labels:
        labels.append('breaking')
    bad = OWNER_ONLY_LABELS.intersection(labels)
    if bad:
        raise BridgeError(f'Label reserved for the owner: {", ".join(sorted(bad))}')
    title = args.title if args.title.startswith(TITLE_PREFIX[kind]) else TITLE_PREFIX[kind] + args.title
    cmd = ['gh', 'issue', 'create', '-R', target, '--title', title, '--body', body]
    for label in labels:
        cmd += ['--label', label]
    return write(cmd, args.yes)


def cmd_deprecate(cfg, args):
    args.operation = 'DELETE: deprecate a token'
    args.breaking = True
    if args.migration:
        args.reason = f'{args.reason}\n\nMigration: {args.migration}'
    return cmd_create(cfg, args, kind='token-request')


def cmd_feedback(cfg, args):
    args.operation = 'POST: a composition shows a gap'
    return cmd_create(cfg, args, kind='feedback')


def cmd_update(cfg, args):
    target = pick_pair(cfg, args.pair)
    text = args.comment
    if args.comment_file:
        with open(args.comment_file, encoding='utf-8') as fh:
            text = fh.read()
    if not text:
        raise BridgeError('Give --comment or --comment-file.')
    return write(['gh', 'issue', 'comment', str(args.number), '-R', target, '--body', text], args.yes)


def cmd_get(cfg, args):
    try:
        return _get(cfg, args)
    except BridgeError as exc:
        if 'Not Found' in str(exc) or '404' in str(exc):
            raise BridgeError(f'{args.what} {args.ref or ""} not found in the paired repository on GitHub '
                              '(wrong path, or not pushed to the default branch yet).') from exc
        raise


def _get(cfg, args):
    target = pick_pair(cfg, args.pair)
    what = args.what
    if what == 'issue':
        out = run(['gh', 'issue', 'view', str(args.ref), '-R', target, '--json',
                   'number,title,state,labels,body,url,comments'])
    elif what == 'issues':
        cmd = ['gh', 'issue', 'list', '-R', target, '--state', args.state, '--json',
               'number,title,state,labels,url', '--limit', str(args.limit)]
        for label in args.label or []:
            cmd += ['--label', label]
        out = run(cmd)
    elif what in ('file', 'spec'):
        path = args.ref if what == 'file' else f'openspec/specs/{args.ref}/spec.md'
        api = f'repos/{target}/contents/{path}'
        if args.git_ref:
            api += f'?ref={args.git_ref}'
        out = run(['gh', 'api', '-H', 'Accept: application/vnd.github.raw', api])
    elif what == 'specs':
        listing = json.loads(run(['gh', 'api', f'repos/{target}/contents/openspec/specs']))
        out = '\n'.join(e['name'] for e in listing if e.get('type') == 'dir') + '\n'
    elif what == 'stories':
        # One read of the whole tree, then keep Storybook story files (*.stories.*).
        ref = args.git_ref or 'HEAD'
        tree = json.loads(run(['gh', 'api', f'repos/{target}/git/trees/{ref}?recursive=1']))
        paths = sorted(e['path'] for e in tree.get('tree', [])
                       if e.get('type') == 'blob' and '.stories.' in e['path'].rsplit('/', 1)[-1])
        out = '\n'.join(paths) + '\n'
        if tree.get('truncated'):
            sys.stderr.write('warning: the tree is truncated by GitHub; the list may be incomplete\n')
    elif what == 'tokens':
        # Read the token sources (tokens/**/*.json) at one ref. Names, $type and $value
        # come straight from the DTCG files; aliases are shown as written, not resolved.
        ref = args.git_ref or 'HEAD'
        tree = json.loads(run(['gh', 'api', f'repos/{target}/git/trees/{ref}?recursive=1']))
        paths = sorted(e['path'] for e in tree.get('tree', [])
                       if e.get('type') == 'blob' and e['path'].startswith('tokens/')
                       and e['path'].endswith('.json'))
        lines = []
        for path in paths:
            doc = json.loads(run(['gh', 'api', '-H', 'Accept: application/vnd.github.raw',
                                  f'repos/{target}/contents/{path}?ref={ref}']))
            lines.extend(list_tokens(doc))
        out = '\n'.join(lines) + '\n' if lines else ''
        if tree.get('truncated'):
            sys.stderr.write('warning: the tree is truncated by GitHub; the list may be incomplete\n')
    else:
        raise BridgeError(f'Unknown get target: {what}')
    sys.stdout.write(out)
    return out


def list_tokens(doc, path=(), inherited_type=None):
    """Return one `name<TAB>type<TAB>value` line per DTCG token in `doc`.

    `$type` is inherited from the nearest group that sets it. `$root` is the token of
    its own group. Other `$` keys are metadata and are skipped.
    """
    lines = []
    if not isinstance(doc, dict):
        return lines
    if '$value' in doc:
        value = doc['$value']
        if not isinstance(value, str):
            value = json.dumps(value, separators=(',', ':'), sort_keys=True)
        lines.append(f"{'.'.join(path)}\t{doc.get('$type', inherited_type) or '-'}\t{value}")
        return lines
    own_type = doc.get('$type', inherited_type)
    for key, child in doc.items():
        if key == '$root':
            lines.extend(list_tokens(child, path, own_type))
        elif not key.startswith('$'):
            lines.extend(list_tokens(child, path + (key,), own_type))
    return lines


def add_fields(p, kind_fields=True):
    p.add_argument('--title', required=True)
    p.add_argument('--level', help='Atomic level, e.g. "Subatomic (token)" or "Atom"')
    if kind_fields:
        p.add_argument('--operation', help='e.g. "CREATE: new token or variant"')
    p.add_argument('--origin', help='Requested from (default: this repository)')
    p.add_argument('--tokens', help='Token ids, comma separated')
    p.add_argument('--capability', help='OpenSpec capability (kebab-case)')
    p.add_argument('--reason', required=True)
    p.add_argument('--criteria', help='AC1..., one per line')
    p.add_argument('--consumers')
    p.add_argument('--track', help='openspec, lite or none')
    p.add_argument('--yes', action='store_true', help='Send. Without it, print the command only')


def parser():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--config', default=CONFIG_DEFAULT)
    ap.add_argument('--pair', help='Paired repository (owner/name) or its role')
    sub = ap.add_subparsers(dest='command', required=True)

    sub.add_parser('config', help='Show the resolved configuration')

    g = sub.add_parser('get', help='Read from the paired repository')
    g.add_argument('what', choices=['issue', 'issues', 'file', 'spec', 'specs', 'stories', 'tokens'])
    g.add_argument('ref', nargs='?', help='Issue number, file path or capability')
    g.add_argument('--label', action='append')
    g.add_argument('--state', default='open', choices=['open', 'closed', 'all'])
    g.add_argument('--limit', type=int, default=30)
    g.add_argument('--git-ref', help='Branch, tag or commit for file and spec')

    c = sub.add_parser('create', help='Open an issue in the repository that owns the request')
    c.add_argument('kind', choices=sorted(KINDS))
    add_fields(c)
    c.add_argument('--breaking', action='store_true')

    d = sub.add_parser('deprecate', help='Request deprecation of tokens (breaking)')
    add_fields(d, kind_fields=False)
    d.add_argument('--migration', required=True, help='What consumers use instead')

    f = sub.add_parser('feedback', help='Report a gap found in a composition')
    add_fields(f, kind_fields=False)
    f.add_argument('--breaking', action='store_true')

    u = sub.add_parser('update', help='Comment on an issue in the paired repository')
    u.add_argument('number', type=int)
    u.add_argument('--comment')
    u.add_argument('--comment-file')
    u.add_argument('--yes', action='store_true')
    return ap


def main(argv=None):
    args = parser().parse_args(argv)
    try:
        cfg = load_config(args.config)
        if args.command == 'config':
            print(json.dumps(cfg, indent=2))
        elif args.command == 'get':
            if args.what not in ('issues', 'specs', 'stories', 'tokens') and not args.ref:
                raise BridgeError(f'get {args.what} needs a reference')
            cmd_get(cfg, args)
        elif args.command == 'create':
            cmd_create(cfg, args)
        elif args.command == 'deprecate':
            cmd_deprecate(cfg, args)
        elif args.command == 'feedback':
            cmd_feedback(cfg, args)
        elif args.command == 'update':
            cmd_update(cfg, args)
    except BridgeError as exc:
        print(f'repo-bridge: {exc}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
