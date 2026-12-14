# Agents for the delivery workflow: review and options

What the hub already has for commit, test, lint, CI, pull request, review, merge and release work, what is missing, and which of it should be an agent. Written 2026-12-10. It applies to any repository that uses this hub.

Rule it must respect: `AGENTS.md`, rule 11 (one pull request per repository, CI before merge, the owner merges, no required approval). See also [branch-protection-guide.md](../guides/branch-protection-guide.md).

## 1. What already exists

| Task                           | Resources in the hub                                                                                           | Gap                                                                                 |
| :----------------------------- | :------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------- |
| Commit                         | Skills `session-commit`, `auto-commit`, `git-commit`, `commit-message-storyteller`; agent `auto-commit-runner` | None. Three commit skills overlap: pick one default                                 |
| Create pull request            | `pr-screenshots` (only images)                                                                                 | **No skill that creates the pull request**                                          |
| Unit tests                     | Skills `tdd-workflow`, `verification-loop`                                                                     | None                                                                                |
| Coverage                       | `verification-loop`, `test-gap-audit`                                                                          | No per-repository coverage script or threshold                                      |
| Lint                           | `verification-loop`                                                                                            | None as a procedure; the command lives in each repository                           |
| Check CI locally               | None                                                                                                           | **Missing**                                                                         |
| Review pull request            | Prompt `frontend-pr-review`, instruction `code-review-generic`, skills `security-review`, `ci-accessibility`   | No read-only reviewer agent that uses them                                          |
| Approve pull request           | None                                                                                                           | Not to be added (section 4)                                                         |
| Fix problems in a pull request | `gh-fix-ci`, `diagnose-ci-gate`, `pr-address-feedback`                                                         | None                                                                                |
| Merge                          | None                                                                                                           | **Missing** (merge, then delete the branch)                                         |
| Merge conflicts                | `rebase-current-branch`                                                                                        | Covers rebase onto the default branch; no guidance for conflicts in generated files |
| Release and version            | `github-release`, `autoship`, `changelog-manager`, `npm-trusted-publishing`                                    | No single procedure that fits a repository with Changesets                          |
| Dependencies                   | `dependabot`                                                                                                   | None                                                                                |

## 2. Research findings

- **Skills and agents.** A skill teaches a procedure in the current context and costs little until used. A subagent has its own context and permissions, costs more tokens, and pays off when you want a second opinion without the author's bias. Many agents with similar purposes make the assistant pick badly. Start with the lightest mechanism that works.
- **Approval.** GitHub does not let an author approve their own pull request. GitHub offers an opt-in Copilot approving review (public preview, September 2026); if it is ever used, turn on dismissal of stale approvals.
- **Review quality.** Passing tests is not enough for agent-written changes; a reviewer should check redundancy, scope and security.
- **Local CI.** `act` runs workflows in containers but its images differ from GitHub runners and are large. Running the same package scripts the workflow runs is faster and enough for most failures.

Evidence is mostly vendor and practitioner writing. No published limit says how many agents is too many.

## 3. Options

| Option                                                 | What it is                                                                                                    | Gain                                         | Cost                                                                            |
| :----------------------------------------------------- | :------------------------------------------------------------------------------------------------------------ | :------------------------------------------- | :------------------------------------------------------------------------------ |
| **A. One agent per task**                              | About ten agents: commit, test, coverage, lint, CI, pull request, review, approve, fix, merge, release        | Explicit names                               | Duplicates skills; the assistant picks between similar agents; much to maintain |
| **B. Skills for procedures, few agents (recommended)** | Add three or four skills for the gaps; add agents only where a separate context or limited permissions matter | Reuses what exists; low cost; vendor-neutral | You call skills, not a single "do everything" agent                             |
| **C. One delivery agent that chains everything**       | One agent: commit, verify, pull request, wait CI, fix, report                                                 | One entry point                              | Long context, broad permissions, harder to stop mid-way                         |
| **D. Vendor built-ins only**                           | Use each tool's own ship, review and monitor commands                                                         | Nothing to build                             | Not portable; behaviour differs per assistant                                   |

## 4. Recommendation

Option B, built in this order:

1. **Skill `create-pull-request`**: branch from the commits, push, open the pull request with the Issue link, checklist and screenshots (`pr-screenshots`), report CI.
2. **Skill `local-ci`**: read the workflow file and run the same commands locally, in the same order; report what could not run. Use `act` only to debug the workflow itself.
3. **Skill `merge-pull-request`**: only when the owner asks; confirm CI is green, squash merge, delete the branch locally and remotely, verify `main`. Conflicts: use `rebase-current-branch`, and regenerate generated files instead of merging them by hand.
4. **Agent `pr-reviewer` (read-only)**: runs `frontend-pr-review`, `code-review-generic`, `security-review` and `ci-accessibility` in a fresh context and posts a comment review. It never approves and never edits.
5. **Agent `release-manager` (optional)**: wraps `changelog-manager`, `github-release` and `npm-trusted-publishing`; publishes only after the owner confirms the version.
6. **Coverage**: add a coverage script and threshold in each repository, and have `verification-loop` report it. No agent.

Commit: keep `session-commit` as the default and `auto-commit` for runners; do not add another.

**No approval agent.** An agent runs with the owner's credentials, so its approval would be the owner approving their own work. The gate is CI plus the owner's merge.

Merge and publish are never started by an agent on its own: both need the owner's request.

Status: option B is **accepted** (2026-12-10, [ADR-0002](../adr/0002-skills-for-procedures-few-agents.md)). Steps 1 to 3 are built (skills `create-pull-request`, `local-ci`, `merge-pull-request`, in the `minimal` profile). Steps 4 to 6 are not.

## 5. Decisions for the owner

1. Approve option B, or choose another.
2. Which steps to build first (1 to 3 close the largest gaps).
3. Coverage threshold, if any.

## 6. Sources

- Self-approval and Copilot review: https://github.blog/ai-and-ml/generative-ai/code-review-in-the-age-of-ai-why-developers-will-always-own-the-merge-button/, https://www.augmentcode.com/guides/ai-agents-pull-request-approval-guardrails
- Reviewing agent pull requests: https://github.blog/ai-and-ml/generative-ai/agent-pull-requests-are-everywhere-heres-how-to-review-them/
- Skills and subagents: https://claude.com/blog/skills-explained, https://infoq.com/news/2026/08/choosing-between-subagent-skills, https://www.ssw.com.au/rules/when-to-use-skills-agents-subagents-mcps-plugins
- act: https://github.com/nektos/act, https://man.archlinux.org/man/act.1.en
