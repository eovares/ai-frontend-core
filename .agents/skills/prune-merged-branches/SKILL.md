---
name: prune-merged-branches
description: Finds local branches whose work is already merged into the default branch (by git ancestry or by a merged pull request, including squash merges) and deletes them. Dry run by default; deletes only after the owner confirms. Use when the owner asks to clean up local branches, or after merging pull requests so no stale branches remain. Do not use to delete branches with unmerged or unpushed work, or branches checked out in another worktree.
compatibility: git; the GitHub CLI (gh) signed in for squash-merge detection (optional).
metadata:
  author: Edward Ovares
  version: "1.0"
---

# Prune merged local branches

Use the script; it never deletes anything without `--apply`.

## Steps

1. Dry run, from the repository root:
   `python3 .agents/skills/prune-merged-branches/scripts/prune_merged_branches.py`
2. Show the owner the list of "would delete" and "Not merged (kept)" branches. Ask once for a yes.
3. On a yes, apply: `python3 .agents/skills/prune-merged-branches/scripts/prune_merged_branches.py --apply`.
   Add `--remote-too` only if the owner also wants the remote branches removed.
4. Report the deleted branches and the kept ones with the reason.

## Rules

- Skipped automatically: the default branch, the current branch, and any branch checked out in another worktree (remove the worktree first, then re-run).
- Merged by ancestry: deleted with `git branch -d`, which is safe.
- Merged by pull request only (squash or rebase): deleted with `-D` only when the branch has an upstream and no commits ahead of it. Otherwise it is kept and reported.
- Never force-push, never touch remote branches unless `--remote-too` is given, and never run `gh pr merge`.
- If `gh` is missing or not signed in, the script still works by ancestry and prints a warning.
