#!/usr/bin/env python3
"""Fail when the saved example pages differ from what the generator produces now.

Usage (from the tokens repo, or with DESIGN_TOKENS_REPO set):
    python3 check_examples_fresh.py            # check only; leaves every file as it was
    python3 check_examples_fresh.py --update   # keep the regenerated pages (review the diff first)

It runs gen_components.py, compares the 21 component pages (assets/examples/component-*.html and
divider-components.html) with the copies it saved before the run, and restores them unless --update
is given. docs/.../components/overview.md, which the generator also writes, is restored in both cases.
"""
import os, sys, shutil, subprocess, difflib, glob

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL_DIR = os.path.dirname(HERE)
EXAMPLES = os.path.join(SKILL_DIR, 'assets', 'examples')
REPO = os.path.abspath(os.environ.get('DESIGN_TOKENS_REPO', os.getcwd()))
OVERVIEW = os.path.join(REPO, 'docs', 'design-system', 'design-tokens', 'components', 'overview.md')


def pages():
    return sorted(glob.glob(os.path.join(EXAMPLES, 'component-*.html')) + [os.path.join(EXAMPLES, 'divider-components.html')])


def read(p):
    with open(p, encoding='utf-8') as f:
        return f.read()


def main():
    update = '--update' in sys.argv[1:]
    saved = {p: read(p) for p in pages() if os.path.exists(p)}
    overview = read(OVERVIEW) if os.path.exists(OVERVIEW) else None
    env = dict(os.environ, DESIGN_TOKENS_REPO=REPO)
    try:
        r = subprocess.run([sys.executable, os.path.join(HERE, 'gen_components.py')], env=env, cwd=REPO,
                           capture_output=True, text=True)
        if r.returncode != 0:
            print('generator failed:\n' + r.stderr[-800:])
            return 2
        stale = []
        for p in pages():
            new = read(p) if os.path.exists(p) else ''
            if saved.get(p) != new:
                stale.append((p, saved.get(p, ''), new))
        for p, old, new in stale:
            name = os.path.basename(p)
            print(f'STALE {name}')
            d = list(difflib.unified_diff(old.replace('><', '>\n<').splitlines(), new.replace('><', '>\n<').splitlines(), 'saved', 'generated', lineterm='', n=0))
            for line in d[:12]:
                print('   ' + line[:160])
        if not stale:
            print(f'fresh: {len(saved)} pages match the generator')
            return 0
        print(f'{len(stale)} stale page(s). Review the diff, then run with --update.')
        if update:
            return 0
        return 1
    finally:
        if not update:
            for p, text in saved.items():
                with open(p, 'w', encoding='utf-8') as f:
                    f.write(text)
        if overview is not None:
            with open(OVERVIEW, 'w', encoding='utf-8') as f:
                f.write(overview)


if __name__ == '__main__':
    sys.exit(main())
