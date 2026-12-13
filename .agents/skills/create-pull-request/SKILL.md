---
name: create-pull-request
description: Opens one pull request for the current repository from the committed work - names and creates a feature branch, pushes it, writes the title and body (linked Issue, spec change, test results, breaking changes), and reports CI. Use when the user asks to create, open or raise a pull request, or to publish committed work for review. Do not use to commit (use session-commit), to merge (use merge-pull-request), to answer review comments (use pr-address-feedback) or to fix failing checks (use gh-fix-ci). Never pushes to the default branch.
compatibility: git and the GitHub CLI (gh) signed in.
metadata:
  author: Edward Ovares
  version: "1.0"
---

# Create a pull request

One pull request per repository. The work reaches the default branch only through it.

## Steps

1. **Check the state.** `git status --short`, `git fetch`, `git log --oneline origin/<default>..HEAD`.
   - Uncommitted changes that belong to this work: stop and commit them first (`session-commit`).
   - Commits that you did not make: list them to the user. They go into the pull request.
   - Nothing ahead of the default branch: stop. If the commits are already on the default branch (someone pushed them), say so and do not create an empty branch.
2. **Look for an existing pull request.** `gh pr list --head <branch>`. If one is open, push to it and update its body instead.
3. **Branch.** If you are on the default branch, create `feat/`, `fix/`, `docs/` or `chore/<topic>` (kebab-case) at `HEAD`, switch to it, and set the local default branch back to `origin/<default>` with `git branch -f <default> origin/<default>`. This loses nothing: the commits are on the new branch.
4. **Run the checks first** with `local-ci`. If a check fails, report it and ask before opening the pull request.
5. **Push:** `git push -u origin <branch>`. Pushing publishes the code. No confirmation is needed for a new branch of an accepted task (`AGENTS.md`, rule 11, Push Approval); otherwise ask the user.
6. **Write the body** from the diff and the commits, not from memory:

   ```markdown
   ## What and why
   <2-4 lines>

   ## Links
   Closes #<issue>   <!-- only when merging should close it; otherwise "Refs #<issue>" -->
   Spec change: openspec/changes/archive/<date>-<name>/ (when there is one)

   ## Checks run locally
   <command: result, one line each; say what was not run>

   ## Breaking changes
   <none, or what consumers must do>
   ```

7. **Create:** `gh pr create --base <default> --head <branch> --title "<Conventional Commit title>" --body-file <file>`. Add screenshots with `pr-screenshots` when the change is visual.
8. **Report** the pull request URL and `gh pr checks <n>`. Leave the merge to the owner.

## Rules

- Never `git push` to the default branch, never force-push a branch other people use.
- Never put secrets, tokens or private paths in the title or body. When the target repository is public and a linked one is private, describe the need without copying private content.
- State what was not verified.
- If the repository has `.github/pull_request_template.md`, use its headings instead of the ones above.
