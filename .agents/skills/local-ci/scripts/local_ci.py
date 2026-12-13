#!/usr/bin/env python3
"""local-ci: run the commands of a GitHub Actions workflow on this machine.

Reads the `run:` steps of a workflow file and runs them in order, in the repository
root. Steps that use actions (`uses:`), need secrets or expressions, or install
system software are skipped and listed. This is not a runner emulation.

Standard library only. Dry run by default; add --run to execute.
"""
import argparse
import os
import re
import subprocess
import sys

SKIP_PATTERNS = [
    (re.compile(r'\$\{\{'), 'uses a GitHub expression or secret'),
    (re.compile(r'\bsudo\b|\bapt(-get)?\b|--with-deps'), 'installs system software'),
    (re.compile(r'\b(npm|pnpm|yarn)\s+publish\b|\bchangeset\s+publish\b|\bgh\s+release\b|\bgit\s+push\b'),
     'publishes or pushes'),
]


def parse_steps(text):
    """Return [(job, name, command)] for every `run:` step, without a YAML library."""
    lines = text.split('\n')
    steps, job, name, in_jobs, i = [], None, None, False, 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        indent = len(line) - len(line.lstrip(' '))
        if indent == 0 and stripped.endswith(':'):
            in_jobs = stripped == 'jobs:'
        elif in_jobs and indent == 2 and re.match(r'^[\w-]+:\s*$', stripped):
            job, name = stripped[:-1], None
        if stripped.startswith('- '):
            name = None
        m = re.match(r'^(?:-\s+)?name:\s*(.+)$', stripped)
        if m and indent > 4:
            name = m.group(1).strip().strip('"\'')
        m = re.match(r'^(?:-\s+)?run:\s*(.*)$', stripped)
        if m and in_jobs:
            value = m.group(1).strip()
            if value in ('|', '|-', '>', '>-', '|+', '>+'):
                block, key_indent = [], indent + (2 if stripped.startswith('- ') else 0)
                i += 1
                while i < len(lines) and (not lines[i].strip() or
                                          len(lines[i]) - len(lines[i].lstrip(' ')) > key_indent):
                    block.append(lines[i].strip())
                    i += 1
                joiner = ' ' if value.startswith('>') else '\n'
                value = joiner.join(block).strip()
                steps.append((job, name or value.split('\n')[0], value))
                continue
            value = value.strip('"\'') if value[:1] in '"\'' else value
            steps.append((job, name or value, value))
        i += 1
    return steps


def skip_reason(command):
    for pattern, reason in SKIP_PATTERNS:
        if pattern.search(command):
            return reason
    return None


def execute(command, cwd):
    """Run one step. Replaced in tests."""
    # Steps must not inherit the repository variables Git exports to hooks (GIT_DIR, ...).
    git_vars = subprocess.run(['git', 'rev-parse', '--local-env-vars'],
                              capture_output=True, text=True, check=True).stdout.split()
    env = {k: v for k, v in os.environ.items() if k not in git_vars}
    return subprocess.run(['bash', '-eo', 'pipefail', '-c', command], cwd=cwd,
                          env={**env, 'CI': 'true'}).returncode


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--workflow', default=os.path.join('.github', 'workflows', 'ci.yml'))
    ap.add_argument('--root', default='.', help='Repository root')
    ap.add_argument('--run', action='store_true', help='Execute. Without it, only list the plan')
    ap.add_argument('--only', help='Run only steps whose name or command contains this text')
    ap.add_argument('--keep-going', action='store_true', help='Continue after a failure')
    args = ap.parse_args(argv)

    path = os.path.join(args.root, args.workflow)
    if not os.path.exists(path):
        print(f'local-ci: no workflow at {path}', file=sys.stderr)
        return 2
    with open(path, encoding='utf-8') as fh:
        steps = parse_steps(fh.read())
    if args.only:
        steps = [s for s in steps if args.only in s[1] or args.only in s[2]]
    if not steps:
        print('local-ci: no run steps found', file=sys.stderr)
        return 2

    results, failed = [], False
    for job, name, command in steps:
        reason = skip_reason(command)
        if reason:
            results.append(('SKIP', name, reason))
        elif not args.run:
            results.append(('PLAN', name, command.replace('\n', ' && ')))
        elif failed and not args.keep_going:
            results.append(('NOT RUN', name, 'an earlier step failed'))
        else:
            print(f'\n=== [{job}] {name}', flush=True)
            code = execute(command, args.root)
            failed = failed or code != 0
            results.append(('PASS' if code == 0 else 'FAIL', name, '' if code == 0 else f'exit {code}'))

    print('\n--- local-ci summary ---')
    for status, name, detail in results:
        print(f'{status:8} {name}' + (f'  ({detail})' if detail else ''))
    if any(s == 'SKIP' for s, _, _ in results):
        print('Skipped steps run only on GitHub; the real CI is still required.')
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
