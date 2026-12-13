---
name: merge-pull-request
description: Merges one pull request after checking that CI is green, resolves merge conflicts when needed, then deletes the branch locally and on the remote and verifies the default branch. Use only when the user asks to merge a specific pull request or to fix its merge conflicts. Do not use for merging on your own initiative, approving a pull request, bypassing protection or failing checks, or fixing failing tests (use gh-fix-ci).
compatibility: git and the GitHub CLI (gh) signed in.
metadata:
  author: Edward Ovares
  version: "1.0"
---

# Merge a pull request

Only on the owner's request, for the pull request they named. Never `--admin`, never skip checks.

## Before merging

1. `gh pr view <n> --json state,isDraft,mergeable,mergeStateStatus,reviewDecision,headRefName,baseRefName,title,commits,statusCheckRollup`
2. Stop and report when: it is a draft; a required check failed or is still running; there are unresolved review conversations or a requested change; the commits or the head moved since the user last saw them (list the new ones).

## Conflicts (`mergeable: CONFLICTING`)

1. Work on the pull request branch, with a clean working tree. Use `rebase-current-branch` to rebase onto the default branch.
2. Resolve by intent: read both sides and the commits that made them. Do not take one side for a whole file.
3. Generated files (build outputs, lockfiles, manifests, changelog indexes): do not merge by hand. Take the default branch's version and regenerate with the repository's command.
4. Run `local-ci`. Then ask the owner to approve the force-push (`AGENTS.md`, rule 11, Push Approval), push with `git push --force-with-lease` (this branch only) and wait for CI again.
5. If a conflict needs a product or design decision, stop and ask.

## Merge and clean up

1. `gh pr merge <n> --squash --delete-branch` (use the repository's allowed merge style if squash is off). Keep the pull request title as the commit subject.
2. `git switch <default> && git pull --ff-only`.
3. Delete the local branch if it remains (`git branch -d <branch>`; after a squash merge use `-D` only once `gh pr view <n>` shows `MERGED`). Delete the remote branch if `--delete-branch` did not.
4. Check the default branch CI: `gh run list --branch <default> --limit 3`.
5. Report the merge commit, the closed Issues, the deleted branches and the CI result. If the default branch CI fails, say so and offer a revert pull request; do not push a fix to the default branch.
