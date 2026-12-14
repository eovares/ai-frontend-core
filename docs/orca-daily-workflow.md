# Daily workflow with Orca

Status: draft. Based on the Orca documentation and the `orca` CLI help; the full cycle has not been run end to end.

How the [delivery workflow](../.agents/instructions/delivery-workflow.md) runs with Orca bots, worktrees and GitHub Projects. Setup, permissions and bot settings are in [`orca-guide.md`](orca-guide.md).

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
| Tech Writer (paused) | All three | Documents a merged change | A documentation pull request |

A paused bot runs nothing until you press **Resume** in its chat.

### Open a chat with a bot

1. Select the bot in the sidebar. Its **Home Chat** opens. Use it for the first task.
2. For a separate chat, press **+** (**New tab**) next to the **Home** tab, and under `<bot name> · Side chats` pick the bot's agent: Claude Code or Antigravity.
3. Send the prompt.

![The + button next to the Home tab, with its New tab tooltip](images/orca-new-tab-button.png)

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
    H --> I{Blockers?}
    I -- Yes --> G
    I -- No --> J[You merge]
    J --> K[Tech Writer, if documentation is needed]
    J --> L[Delete the workspace]
```

| # | Where | What you do |
|---|---|---|
| 0 | Once per repository | Set the worktree setup command (`orca-guide.md`, section 2) |
| 1 | Product Owner chat | `Triage Issue #N in <owner/repo>` |
| 2 | GitHub | Add `accepted` |
| 3 | Analyst chat, only if a spec is needed | `Write the spec for Issue #N in <owner/repo>`, then merge it |
| 4 | Engineer chat | `Implement Issue #N. Follow the delivery workflow: failing test first, then code, and open a pull request. Do not merge.` |
| 5 | Reviewer chat | `Review pull request #M in <owner/repo>` |
| 6 | GitHub | Merge |
| 7 | Orca | Delete the workspace |

Bots start by reading and reporting. When one reports its plan, tell it in the chat that it may make the changes.

Which changes need a spec is defined in [`sdd-spec-tracks.md`](sdd-spec-tracks.md): OpenSpec when behaviour or a contract must stay true, SDD lite when it is worth writing down, otherwise the Issue and pull request only.

## 4. Worktrees

For code, an engineer bot starts a worker: an agent in a new worktree, whose work comes back as a branch and a pull request. The worktree setup command links the hub resources into it.

To keep more control, create the workspace yourself instead of step 4: link the Issue, start from `origin/main`, pick the agent and send the same prompt.

```bash
orca worktree create --repo name:<repo> --name issue-<N> --issue <N> --base-branch origin/main --agent <agent>
```

Run tasks in parallel only when they do not touch the same files. Two at once is a reasonable limit.

## 5. Handoffs between bots

One bot can reach another. These commands come from the CLI help and have not been run.

| Kind | Command | Effect |
|---|---|---|
| Handoff | `orca orchestration send --to bot:<name> --type handoff --subject "<task>" --body "<limits and expected result>"` | The other bot takes over and answers in its own chat |
| Question | `orca orchestration send --to bot:<name> --type question --subject "<question>"` | The answer comes back and the first bot finishes the job |

The Orca documentation also describes reassigning an open item to another bot.

A handoff is not your approval. The bots' instructions say not to change anything until the owner allows it, and the gates stay yours: the `accepted` label and every merge.

## 6. GitHub Projects

The bots do not edit Projects. Built-in GitHub workflows move the cards.

- `ai-frontend-core`: [AI Tooling](ai-tooling-project.md). Set **In Progress** by hand.
- `design-tokens` and `design-system-web-components`: [Design System](design-system-project.md).

## 7. How much to automate

| Option | How | Good | Bad |
|---|---|---|---|
| A. You pass each step | Section 3 | Most control | More clicks |
| B. Bots hand off | Section 5 | Less manual work | Untested, spends more tokens |
| C. GitHub events | A label or a pull request starts a bot | Hands off | Needs the GitHub connector and an awake computer, spends tokens unattended |
| D. A coordinator bot | It splits work among workers | Parallel work | Orchestration is experimental in Orca |

**Decided:** run A until one Issue has gone through the whole cycle. Then try B, starting with engineer to Reviewer; that needs a change in the bots' instructions first. Consider C later, only for pull request review. Do not use D for now.

## 8. Not verified yet

- The full cycle on a real Issue.
- Any handoff or question between bots.
- Which model and permission mode a worker uses, and whether it reads the bot's instructions. The Orca documentation does not say.
- The GitHub connector: no bot has it.

## Sources

- [Bots](https://orca.dev/docs/bots)
- [Orchestration](https://orca.dev/docs/cli/orchestration)
- [Worktrees](https://orca.dev/docs/model/worktrees)
- [Automations](https://orca.dev/docs/cli/automations)
