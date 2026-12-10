---
name: local-ci
description: Runs the same commands as the repository's GitHub Actions CI on this machine before pushing, in the same order, and reports what passed, failed or could not run. Use when asked to check CI locally, before opening or updating a pull request, or to reproduce a failing check. Do not use to diagnose a failure only seen on GitHub (use gh-fix-ci or diagnose-ci-gate), and do not treat a local pass as a replacement for the real CI.
compatibility: Python 3.9+ (standard library only), bash, and the tools the workflow calls.
metadata:
  author: Edward Ovares
  version: "1.0"
---

# Local CI

Script: `python3 .agents/skills/local-ci/scripts/local_ci.py [options]`, run from the repository root.

1. **See the plan** (no options). It lists each `run:` step of `.github/workflows/ci.yml` and the steps it will skip.
2. **Read the plan before running it.** The commands come from the repository, so treat an unfamiliar workflow like any script you are about to execute.
3. **Run** with `--run`. It stops at the first failure; `--keep-going` runs the rest; `--only <text>` runs one step; `--workflow <path>` picks another workflow.
4. **Report** the summary as printed, including `SKIP` and `NOT RUN` lines.

## What it does not do

- It does not run `uses:` actions, set up Node versions, services or matrices. Check the workflow's Node version against `node -v` and say if it differs.
- It skips steps that use secrets or expressions, install system software, publish or push.
- `npm ci` deletes `node_modules` and reinstalls. Use `--only` to skip it when the dependencies are already installed.
- For problems in the workflow file itself, `act` (https://github.com/nektos/act) runs it in containers.

## Tests

`python3 -m unittest discover -s .agents/skills/local-ci/scripts -p 'test_*.py'`
