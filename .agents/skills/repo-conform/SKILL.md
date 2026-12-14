---
name: repo-conform
description: Conform an existing repository to governance rules (AGENTS.md to PROJECT.md, .agents/context/, and docs/) with report mode, per-file approval, and undo manifest. Use when migrating or conforming an attached repository. Do not use for routine feature work or without per-file approval.
---

# Repo Conform

Safely conform an existing repository to `ai-frontend-core` governance rules across three migrations:
1. `AGENTS.md` -> `PROJECT.md`
2. `.agents/context/`
3. `docs/`

## Workflow

1. **Worktree check**: Detect active worktrees (`git worktree list`, `ORCA_*`) and warn before doing anything (passing `-y`/`--yes` accepts active worktree warnings without pausing). Never touch another worktree's folder.
2. **Report mode (`ai-core conform --report`)**: Analyze without making changes and write a report to `.agents/context/conform/report-<date>.md` with proposed destinations and alternatives.
3. **Approval**: Obtain per-file or per-area approval before executing.
4. **Execute (`ai-core conform --execute`)**:
   - Run on branch `chore/conform-<date>`.
   - Skip files modified in the last 24 hours, topics with `status: active`, and files cited in `handoff.md`.
   - Scan for secrets and private hub content before versioning anything; require confirmation.
   - Use `git mv` for tracked files and copy unversioned files to `.agents/context/archive/<yyyy-mm>/`.
   - Rewrite markdown links and leave a notice at old paths.
   - Write an undo manifest (`undo-<date>.json`) so any run can be reverted with `ai-core conform --undo <manifest>` (reverts file changes on disk; does not revert the git commit).

## Guardrails

- Never delete original files.
- Never edit skills with `origin: remote`.
- Never translate without asking.
