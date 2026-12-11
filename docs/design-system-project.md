# Design System

Cross-repository request queue for the design system.

## What goes here

Request Issues from the two repositories:

- `design-tokens`: `token-request`, `spec-change`, `feedback`
- `design-system-web-components`: `token-available`, `spec-change`, `feedback`

A `project-sync` workflow in each repository adds these Issues to this Project automatically.

## Who works the queue

The owner of the repository in the `Repository` field. Use the **Tokens** and **Components** views to see one repository's queue, and **Table By repository** to see both.

## Status

- **Todo:** the request is received and not started.
- **In Progress:** someone is working on it.
- **Done:** the Issue is closed. This is set automatically.

## Rules

- The Issue is the record. The Project shows and orders it.
- Keep the request labels accurate: the workflow adds an Issue only when it has one.
- Test Issues must be closed and removed, including their Project items.
