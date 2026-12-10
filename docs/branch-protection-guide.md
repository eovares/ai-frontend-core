# Branch protection for `main`

How to protect `main` in a repository that uses this hub, so that changes reach `main` only through a pull request that has passed CI. It applies to each target repository (for example a tokens repository and a components repository) and to the hub itself.

This guide replaces a generic checklist that recommended one required approval. For a repository with one owner that setting blocks every merge, so the checklist below differs from it where the reason is given.

Rule it implements: `AGENTS.md`, rule 11, "Integration to `main` in target repositories". Decision: one pull request per repository, CI before merge, the owner merges, no required approval.

## 1. Settings to apply

Settings → Branches → Add branch protection rule (or a ruleset with the same settings). Branch name pattern: `main`.

| Setting                                                            | Value                     | Why                                                                                                                                                           |
| :----------------------------------------------------------------- | :------------------------ | :------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Require a pull request before merging                              | On                        | No direct push to `main`.                                                                                                                                     |
| Required approvals                                                 | **0**                     | GitHub does not let an author approve their own pull request, so 1 would block every merge. Raise it to 1 when a second person reviews.                       |
| Require status checks to pass before merging                       | On, with the CI job names | CI must pass before merge. Add each job name exactly as it appears in the workflow, for example `Lint, Typecheck, Build & Test` in the components repository. |
| Require branches to be up to date before merging                   | On                        | The branch contains the current `main` when its CI ran.                                                                                                       |
| Require conversation resolution before merging                     | On                        | Open review comments block the merge.                                                                                                                         |
| Block force pushes                                                 | On                        | Protects the history of `main`.                                                                                                                               |
| Restrict deletions                                                 | On                        | `main` cannot be deleted by accident.                                                                                                                         |
| Do not allow bypassing the above settings (include administrators) | On                        | The owner also goes through a pull request. Needed because an agent that runs with the owner's credentials would otherwise push directly.                     |

Repository settings (General → Pull Requests):

- Allow squash merging. Turn off the other merge styles if you want one commit per change.
- Automatically delete head branches. This implements the branch deletion in rule 11.

## 2. What this gives you

- No one pushes directly to `main`, including the owner and automated tools.
- Each change arrives as one pull request that links its Issue and its spec change, with the CI result attached.
- Merging closes the Issue when the pull request says `Closes #n`.
- Force pushes and deleting `main` are blocked.

## 3. Workflow

```
feat/<topic>  →  push branch  →  pull request (links the Issue)
                                      │
                                      ▼
                             CI passes (required)
                                      │
                                      ▼
                    owner merges (squash) → branch deleted
```

Commands for the author (no approval is needed):

```bash
git switch -c feat/<topic>
git push -u origin feat/<topic>
gh pr create --fill --body "Closes #<issue>"
```

## 4. Emergency: a bypass is needed

With "do not allow bypassing" on, a broken `main` can only be fixed through a pull request. If CI itself is broken, fix the workflow in a pull request; do not turn protection off. If protection must be disabled, do it in the settings, record the reason in the pull request that restores it, and turn it back on the same day.

## 5. Checklist after applying it

1. Push a trivial change to a branch and open a pull request. Confirm CI appears as a required check.
2. Try `git push origin main` from the terminal. It must be rejected.
3. Confirm that a merged branch is deleted automatically.
4. Confirm that the agent workflow (branch, pull request) still works with `gh`.

## 6. When to change the settings

- A second person joins: set required approvals to 1 and keep the rest.
- CI job names change: update the required checks, or the merge will wait forever on a check that no longer runs.
- A release process needs a tag on `main` only: add a ruleset for tags; do not relax `main`.

## 7. Sources

- GitHub documentation, about protected branches: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches
- GitHub documentation, about rulesets: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets
- Settings reviewed against the checklist provided in chat (2026-12-10); corrections in sections 1 and 2 are ours.
