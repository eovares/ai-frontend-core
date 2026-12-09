---
name: auto-commit
description: >-
  Deterministic, IP-safe Conventional Commit workflow for any repository. Checks
  pending files, runs lightweight project checks, stages surgically (never `git add .`),
  and creates a local commit without pushing. Use when asked to auto-commit verified
  changes in a repository or run a low-cost commit runner. Do not use to push, rebase,
  or bypass pre-commit hooks.
---

# Auto Commit (`auto-commit`)

Creates clean, verified local Conventional Commits in any repository using a deterministic script (`scripts/auto_commit.py`) so even the lowest-cost model tier can run it reliably.

## Commands

```bash
python3 .agents/skills/auto-commit/scripts/auto_commit.py --check
python3 .agents/skills/auto-commit/scripts/auto_commit.py --dry-run
python3 .agents/skills/auto-commit/scripts/auto_commit.py
python3 .agents/skills/auto-commit/scripts/auto_commit.py --message "feat(ui): add button"
```

## Safety rules

- Never runs `git push`.
- Stages files explicitly (`git add -- <files>`), respecting `.git/info/exclude` and `prevent-ai-ip-leak`.
- In attached target repositories, confirm with the user before committing unless the user explicitly requested an auto-commit.
