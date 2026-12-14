# Design System

Cross-repository request queue for the design system.

## What goes here

Request Issues from the two repositories:

- `design-tokens`: `token-request`, `spec-change`, `feedback`
- `design-system-web-components`: `token-available`, `spec-change`, `feedback`

Both repositories are linked to the Project. A `project-sync` workflow in each repository adds these Issues to this Project automatically. Being in the Project does not mean a request is accepted.

## Who works the queue

The owner of the repository in the `Repository` field. Use the **Tokens** and **Components** views to see one repository's queue, and **By repository** to see both.

## Acceptance

Before anyone explores, proposes or implements a change, the owner adds the `accepted` label to the Issue. This follows the SDD lite and OpenSpec lifecycle in the hub (`.agents/instructions/sdd-spec-tracks.md`, step 1).

- Use the **Accepted** view (filter `label:accepted is:open`, grouped by **Status**) to see the accepted work: what is ready to start and what is in progress.
- Use the **Board** view as the full backlog, including requests not yet accepted.
- An Issue in **Todo** that has no `accepted` label is still waiting for a decision.

## Status

- **Todo:** the request is in the Project and not started. It may or may not be accepted yet.
- **In Progress:** someone has started the work. Set by hand.
- **In Review:** a pull request is linked to the Issue. Set automatically (`Pull request linked to issue`).
- **Done:** the Issue is closed. Set automatically (`Item closed`). A pull request that says `Closes #n` closes the Issue when it merges. Moving a card to Done does not close the Issue (`Auto-close issue` is off).

The **Linked pull requests** field shows the pull request that implements each Issue.

## Rules

- The Issue is the record. The Project shows and orders it.
- Keep the request labels accurate: the workflow adds an Issue only when it has one.
- Test Issues must be closed and removed, including their Project items.

