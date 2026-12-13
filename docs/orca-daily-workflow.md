# Daily workflow with Orca

Status: draft. Based on the Orca documentation; the full cycle has not been run end to end.

How to apply the [delivery workflow](../.agents/instructions/delivery-workflow.md) with Orca bots and worktrees. Setup and permissions are in [`orca-guide.md`](orca-guide.md).

## 1. Three pieces

| Piece | What it is | Use it for |
|---|---|---|
| Bot chat | A persistent assistant in its own folder | Planning, specs, review |
| Worktree (workspace) | A copy of the repository on its own branch | One task that changes files |
| Primary checkout | Your main clone | Keeping `main` up to date |

Rule: **one Issue, one worktree, one pull request. Delete the worktree after the merge.**

## 2. From start to finish

```mermaid
flowchart TD
    A([Idea or bug]) --> B[Create the Issue<br/>Product Owner bot triages it]
    B --> C{You add the accepted label}
    C --> D{Needs a spec?}
    D -- Yes --> E[Analyst bot opens the spec pull request]
    E --> F[You review and merge the spec]
    D -- No --> G
    F --> G[Orca: new workspace from the Issue<br/>base origin/main]
    G --> H[Engineer agent: failing test, code, pull request]
    H --> I[Reviewer bot reviews the pull request]
    I --> J{Blockers?}
    J -- Yes --> H
    J -- No --> K[You merge]
    K --> L[Delete the workspace in Orca]
```

## 3. Step by step

| # | Where | What you do |
|---|---|---|
| 0 | Once per repository | Set the worktree setup command (`orca-guide.md`, section 2). Without it a new worktree has no AI resources |
| 1 | Product Owner chat | `Triage Issue #N in <owner/repo>` |
| 2 | GitHub | Add `accepted` |
| 3 | Analyst chat, only if a spec is needed | `Write the spec for Issue #N in <owner/repo>`, then merge it |
| 4 | Orca, new workspace | Link the Issue, start from `origin/main`, pick the agent |
| 5 | The workspace | `Implement Issue #N. Follow the delivery workflow: failing test first, then code, and open a pull request. Do not merge.` |
| 6 | Reviewer chat | `Review pull request #M in <owner/repo>` |
| 7 | GitHub | Merge |
| 8 | Orca | Delete the workspace |

Command line version of step 4:

```bash
orca worktree create --repo name:<repo> --name issue-<N> --issue <N> --base-branch origin/main --agent <agent>
```

## 4. A normal day

```mermaid
flowchart LR
    M[Start: review open pull requests] --> P[Pick one or two accepted Issues]
    P --> W[One workspace per Issue]
    W --> R[Review and merge]
    R --> C[End: delete merged workspaces]
```

- Finish and merge before starting more. Two tasks at once is a reasonable limit.
- Run tasks in parallel only when they do not touch the same files.
- Start a new chat for each task.

## 5. Options for implementation

**Decided:** start with option A. Move to B for routine Issues once a few have gone through. Keep C off.

| Option | How | Good | Bad |
|---|---|---|---|
| A. You create the workspace | Steps 4 and 5 | Most control, one agent per task | A few manual clicks |
| B. The engineer bot starts a worker | Ask the bot; it opens a worker in a new worktree and gets the pull request back | Less manual work | Two agents spend tokens; check which agent and model the worker uses |
| C. Automations or GitHub mentions | A schedule or an `@` mention starts the job | Hands off | Spends tokens unattended; the computer must be awake |
| D. Several agents on the same task | Compare the diffs and keep one | Better choice on hard problems | Multiplies the cost |

Recommended: **A** until a few Issues have gone through, then **B** for routine ones. Keep C off and use D only for hard problems.

## 6. Not verified yet

- The full cycle on a real Issue.
- Whether the setup command is configured in each repository.
- The bot role files are not mounted in `design-tokens` or `design-system-web-components`, so the prompt in step 5 states the rules itself.
- Which agent and model a bot uses for its workers.

## Sources

- [Bots](https://orca.dev/docs/bots)
- [Worktrees](https://orca.dev/docs/model/worktrees)
- [Automations](https://orca.dev/docs/cli/automations)
- [GitHub review](https://orca.dev/docs/review/github)
- [Parallel agents](https://orca.dev/docs/recipes/parallel-agents)
