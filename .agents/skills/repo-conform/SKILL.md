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

1. **Worktree check**: Detect active worktrees (`git worktree list`, `ORCA_*`). When any are found, the run warns and asks before it executes. There is no flag that skips this pause. Worktrees nested inside the repository are never read or rewritten.
2. **Report mode (`ai-core conform`)**: Analyze and write only the report to `.agents/context/conform/report-<date>.md`. It lists proposed destinations, alternatives and skip reasons. It changes no repository file and creates no branch.
3. **Approval (`ai-core conform --execute`)**: Every proposal is asked for, one at a time, before anything is written. For `AGENTS.md` -> `PROJECT.md` the preview (all eight sections) is printed first, then the approval is asked. If nothing is approved, nothing is written: no branch, no report, no backup.
4. **Execute** (approved rows only):
   - Run on branch `chore/conform-<date>`.
   - Skip files modified in the last 24 hours, topics with `status: active`, and files cited in `handoff.md`.
   - Scan for secrets and private hub content before versioning anything; require a second confirmation.
   - Use `git mv` for tracked files. Copy unversioned files to `.agents/context/archive/<yyyy-mm>/` and then move them.
   - Leave a notice at every old path, and rewrite links so each one resolves from the file that holds it. The moved file's own relative links are rewritten too.
   - Back up `AGENTS.md` to `AGENTS.md.bak` before writing `PROJECT.md`. An existing `PROJECT.md` is never overwritten.
   - Write an undo manifest (`undo-<date>.json`), which records every operation in order.
5. **Post-checks**: Broken links introduced by the run block the commit and the command exits non-zero. The context and `AGENTS.md` fingerprint checks of `doctor` run and their findings are reported.
6. **Undo (`ai-core conform --undo <manifest>`)**: Replays the manifest in reverse and restores every file on disk. It does not revert the git commit.

## Guardrails

- Never delete original files.
- Never edit skills with `origin: remote`.
- Never translate without asking.
- Never bypass per-file approval; there is no `--yes` flag.
