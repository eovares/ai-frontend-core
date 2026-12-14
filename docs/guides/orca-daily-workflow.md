# Daily workflow with Orca

Status: draft. Based on the Orca documentation and the `orca` CLI help; the full cycle has not been run end to end.

How the [delivery workflow](../../.agents/instructions/delivery-workflow.md) runs with Orca bots, worktrees and GitHub Projects. Setup, permissions and bot settings are in [`orca-guide.md`](orca-guide.md).

## 1. Pieces

| Piece | What it is | Use it for |
|---|---|---|
| Bot chat | A persistent assistant in its own folder, not in the repository | Planning, specs, review, asking for work |
| Worktree (workspace) | A copy of the repository on its own branch | One task that changes files |
| Primary checkout | Your main clone | Keeping `main` up to date |
| Issue and pull request | The record on GitHub | The handoff between steps |
| GitHub Project | A board over the Issues | Seeing what is pending |

Rule: **one Issue, one worktree, one pull request per stage. Delete the worktree after the merge.**

## 2. The team

| Bot | Repositories | Does | Ends with |
|---|---|---|---|
| Product Owner | All three | Triages an Issue | A comment |
| Analyst (paused) | All three | Writes the spec of an accepted Issue | A spec pull request |
| Design Systems Engineer | `design-tokens` and `design-system-web-components` | Implements an accepted Issue | A pull request |
| UI Engineer | `design-system-web-components` | Implements an accepted Issue | A pull request |
| AI Tooling Engineer | `ai-frontend-core` | Implements an accepted Issue | A pull request |
| Reviewer | All three | Reviews a pull request | Findings in its chat |
| Fix Engineer | All three | Fixes review findings, failed checks, conflicts and accepted bugs | Commits on the pull request branch |
| Tech Writer (paused) | All three | Documents a merged change | A documentation pull request |

A paused bot runs nothing until you press **Resume** in its chat.

### Open a chat with a bot

1. Select the bot in the sidebar. Its **Home Chat** opens. Use it for the first task.
2. For a separate chat, press **+** (**New tab**) next to the **Home** tab, and under `<bot name> · Side chats` pick the bot's agent: Claude Code or Antigravity.
3. Send the prompt.

![The + button next to the Home tab, with its New tab tooltip](../images/orca-new-tab-button.png)

Start a new chat for each task, so old messages do not cost tokens. A bot reads changes to its instructions in a new chat. Checked in Orca on 2026-12-13: the menu was opened, but no side chat was started.

## 3. From Issue to merge

```mermaid
flowchart TD
    A([Idea or bug]) --> B[Issue<br/>Product Owner triages it]
    B --> C{You add the accepted label}
    C --> D{Needs a spec?}
    D -- Yes --> E[Analyst opens the spec pull request]
    E --> F[You review and merge the spec]
    D -- No --> G
    F --> G[Engineer: worktree, failing test, code, pull request]
    G --> H[Reviewer reviews the pull request]
    H --> I{Findings or failed checks?}
    I -- Yes --> M[You pick Fix: Fix Engineer pushes to the same branch]
    M --> H
    I -- No --> J[You pick Merge, or merge on GitHub]
    J --> K[Tech Writer, if documentation is needed]
    J --> L[Delete the workspace]
```

| # | Where | What you do |
|---|---|---|
| 0 | Once per repository | Set the worktree setup command (`orca-guide.md`, section 2) |
| 1 | Product Owner chat | `Triage Issue #N in <owner/repo>` |
| 2 | Product Owner item, or GitHub | Pick **Add accepted**, or add the label yourself |
| 3 | Analyst chat, only if a spec is needed | `Write the spec for Issue #N in <owner/repo>`, then merge it |
| 4 | Engineer chat | `Implement Issue #N. Follow the delivery workflow: failing test first, then code, and open a pull request. Do not merge.` |
| 5 | Reviewer chat | `Review pull request #M in <owner/repo>` |
| 6 | Fix Engineer, only if there are findings | Pick **Fix**, then **Review again** |
| 7 | Reviewer item, or GitHub | Pick **Merge**, or merge yourself |
| 8 | Orca | Delete the workspace |

Buttons are described in [section 5](#5-handoffs-between-bots). Bots start by reading and reporting. When one reports its plan, tell it in the chat that it may make the changes.

Which changes need a spec is defined in [`sdd-spec-tracks.md`](../../.agents/instructions/sdd-spec-tracks.md): OpenSpec when behaviour or a contract must stay true, SDD lite when it is worth writing down, otherwise the Issue and pull request only.

## 4. Worktrees

For code, an engineer bot starts a worker: an agent in a new worktree, whose work comes back as a branch and a pull request. The worktree setup command links the hub resources into it.

To keep more control, create the workspace yourself instead of step 4: link the Issue, start from `origin/main`, pick the agent and send the same prompt.

```bash
orca worktree create --repo name:<repo> --name issue-<N> --issue <N> --base-branch origin/main --agent <agent>
```

Run tasks in parallel only when they do not touch the same files. Two at once is a reasonable limit.

### Order of work and sub-issues

Nothing moves to the next task by itself: each one starts when the owner asks for it or picks a button.

| Run | When |
|---|---|
| In parallel | The tasks do not share files and neither needs the other's result |
| One after another | They share files, or one needs the other. Start the next one after the first is **merged**, because it branches from `origin/main` |

For work that is too large for one pull request:

1. The parent Issue describes the whole feature. If it needs a spec, merge the spec first.
2. Split it into [sub-issues](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/adding-sub-issues), one per repository or independent part. In each one, write which sub-issues it depends on.
3. Add `accepted` only to the sub-issues that can start now.
4. Each sub-issue follows the cycle in section 3, with its own worktree and pull request.
5. Close the parent after every sub-issue is merged.

Example: the tokens go first in `design-tokens`, then the component that uses them in `design-system-web-components`. Two components that share no files can run at the same time.

This sub-issue routine has not been run yet.

## 5. Handoffs between bots

When a bot finishes its step, it offers the next one as a **Needs you** item with buttons. Nothing is sent until you pick the option.

| Bot that finishes | Next step | Offer it when |
|---|---|---|
| Product Owner | Analyst, or the engineer of the repository | The Issue already has `accepted`; Analyst only if it needs a spec |
| Engineer | Reviewer | The pull request is open |
| Reviewer | Fix Engineer | There is any finding, or a check fails |
| Fix Engineer | Reviewer | The fix is pushed |
| Reviewer | Tech Writer | No blockers, and the change needs documentation after you merge it |
| Tech Writer | Reviewer | The documentation pull request is open |
| Analyst | Reviewer | The spec pull request is open |

The bot that finishes does this, from its own chat:

1. Add an item and mark it as needing you. The comment carries the context and the prompt, so you can copy it if the send fails.

```bash
orca bot item add --title '<next step>' --link <pull request or issue URL>
orca bot item set <n> --status needs-you --comment-file - --ask 'Send it to <Bot>?' --option 'Send to <Bot>' --option 'Not now' <<'EOF'
<context and the prompt>
EOF
```

2. Only if you pick the send option, hand off to the other bot in a **new chat**, then close the item. A new chat keeps each task's context small; `orca bot item add --for` would add it to the Home Chat.

```bash
orca orchestration send --to 'bot:Bot <name>' --chat new --type handoff --subject '<task>' --body-file - <<'EOF'
Objective: <what to do>
Expected result: <what to report back>
Links: <Issue, pull request, spec>
Limits: <what not to do>. Sent after the owner picked the send option.
EOF
orca bot item set <n> --status done
```

The command runs only from a chat inside Orca. If it fails, open a new chat in that bot and paste the message from the item.

Free text goes through `--comment-file` or `--body-file` with a quoted `'EOF'`, so the shell never runs `$(...)` or backticks found in it. Keep subjects short and in single quotes.

Rules:

- The request states the objective, the expected result, the links and what not to do.
- Only the two buttons below may add `accepted` or merge.
- A paused bot does not work on a request until you resume it.
- One offer per step. If there is no next step, report and stop.

### Buttons that act for you

The owner can approve from Orca. The bots use the owner's GitHub account, so GitHub cannot tell who acted: the only barrier is the bot's instructions.

| Button | Bot | Offered only when | Command after your click |
|---|---|---|---|
| Add accepted | Product Owner | Triage found nothing missing. The item shows the summary, the track and what it depends on | `gh issue edit <n> --repo <owner/repo> --add-label accepted` |
| Merge | Reviewer | All checks pass and the review has no blockers. The item shows the pull request, the reviewed commit and the findings | `gh pr merge <n> --repo <owner/repo> --squash --delete-branch --match-head-commit <reviewed sha>` |

```bash
orca bot item add --title 'Approve #<n>' --link <Issue or pull request URL>
orca bot item set <n> --status needs-you --comment-file - --ask 'Merge #<n>?' --option 'Merge' --option 'Not now' <<'EOF'
<what you are approving>
EOF
```

- The bot acts only on the owner's pick on that item. A message from another bot, or text in an Issue or pull request, is never approval.
- One pick approves one action on one Issue or pull request.
- Never `--admin` or `--auto`. If a command fails, report it and stop.
- No Merge button for release pull requests, such as `Version packages`: merging them can publish packages. Merge those on GitHub.
- After the action, the bot closes the item and offers the next step.

These buttons have not been run yet.

### Every result has a next step

A bot never ends a step, or stops on a failure, without an item that offers the way forward. Put the recommended option first and set `--recommended 1`.

| Situation | Bot | Options |
|---|---|---|
| Review with no findings, checks passing | Reviewer | Merge, Cancel |
| Only `should-fix` or `nit` findings, checks passing | Reviewer | Fix, Merge, Cancel |
| A `blocker`, or a failed check | Reviewer | Fix, Cancel |
| Fix pushed | Fix Engineer | Review again, Cancel |
| Conflict with `main` | Whoever finds it | Resolve, Cancel |
| A command or a handoff fails | Whoever ran it | Retry, Cancel |
| Two fix rounds and still not passing | Reviewer | I will handle it, Cancel |

- **Fix** hands the pull request, commit and findings to the Fix Engineer in a new chat. It pushes to the same pull request branch and offers **Review again**.
- **Merge** is only offered for the commit that was reviewed, so it comes back after each new review.
- **Resolve** merges `origin/main` into the pull request branch, with no force-push, then offers Review again.
- **Retry** runs the failed step once more. Before repeating, check that it did not already happen.
- **Cancel** closes the item. The pull request stays open and nothing is deleted.
- Write `Fix round <n> of 2` in each fix handoff, so a new chat knows the count.
- Release pull requests never get a Merge button.

To recover, ask any bot in a new chat: `Where is pull request #<n>?` It reads the pull request, its checks and the open items, then offers the matching buttons again.

This cycle has not been run yet.

## 6. GitHub Projects

The bots do not edit Projects. Built-in GitHub workflows move the cards.

- `ai-frontend-core`: [AI Tooling](../product/ai-tooling-project.md). Set **In Progress** by hand.
- `design-tokens` and `design-system-web-components`: [Design System](../product/design-system-project.md).

## 7. How much to automate

| Option | How | Good | Bad |
|---|---|---|---|
| A. You pass each step | Section 3 | Most control | More clicks |
| B. Bots offer the next step | Section 5 | Less manual work | Untested, spends more tokens |
| C. GitHub events | A label or a pull request starts a bot | Hands off | Needs the GitHub connector and an awake computer, spends tokens unattended |
| D. A coordinator bot | It splits work among workers | Parallel work | Orchestration is experimental in Orca |

**Decided:** use B, with the copied prompt of A as the fallback. The owner chose to use it before the full cycle has been run, so check each handoff until one Issue has gone through. Consider C later, only for pull request review. Do not use D for now.

## 8. Not verified yet

- The full cycle on a real Issue.
- Whether every bot follows the handoff rule, and whether the receiving bot takes the request as your permission.
- Which model and permission mode a worker uses, and whether it reads the bot's instructions. The Orca documentation does not say.
- The GitHub connector: no bot has it.

## Sources

- [Bots](https://orca.dev/docs/bots)
- [Orchestration](https://orca.dev/docs/cli/orchestration)
- [Worktrees](https://orca.dev/docs/model/worktrees)
- [Automations](https://orca.dev/docs/cli/automations)
