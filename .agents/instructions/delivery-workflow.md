---
description: 'The plan, specify, implement, review and merge flow that every change follows'
applyTo: '**'
---

# Delivery workflow

How a change goes from an idea to `main`. It applies to any repository and does not depend on who or what does each step. Which changes need a spec, and how to write one, is defined in the hub document `docs/reference/sdd-spec-tracks.md`.

## 1. The flow

```mermaid
flowchart TD
    A([Need or problem]) --> B[1. Plan: Issue with acceptance criteria]
    B --> C{Owner accepts?}
    C -- No --> B
    C -- Yes --> D{Does it change behaviour or a contract<br/>that must stay true?}
    D -- Yes --> E[2. Specify: OpenSpec]
    D -- "No, but worth writing down" --> F[2. Specify: SDD lite]
    D -- "No, and obvious" --> H
    E --> G{Spec reviewed and merged?}
    F --> G
    G -- No --> D
    G -- Yes --> H[3. Implement: failing test, then code]
    H --> M[Same branch: changelog, release note if the repository uses one, archive the change]
    M --> I[4. Pull request linked to the Issue]
    I --> J{Review and checks pass?}
    J -- No --> H
    J -- Yes --> K[5. Owner merges]
    K --> L([Close the Issue])
```

## 2. Steps

| Step | What happens | Output | Gate to continue |
|---|---|---|---|
| 1. Plan | Describe the problem and pick the track | Issue with acceptance criteria | The owner accepts it |
| 2. Specify | Write what must be true | The spec | Reviewed and merged |
| 3. Implement | Write the failing test, then the code; add the changelog entry and release note (changeset) if the repository uses them, and archive the change | Branch | Tests pass |
| 4. Review | Compare the pull request with the spec or the criteria | Findings | No blockers |
| 5. Merge | Integrate and close | Change on `main` | The owner decides |

## 3. Tracks

| Question: does the change alter behaviour or a contract that must stay true? | Track | Spec location |
|---|---|---|
| Yes | OpenSpec | `openspec/changes/<name>/` |
| No, but worth writing down | SDD lite | `spec/<feature>/spec.md` |
| No, and obvious | Issue and pull request only | The pull request and the changelog |

## 4. Rules

- One pull request per repository and per stage: the spec is reviewed and merged first, then the implementation. No direct push to `main`.
- Nothing is left to commit after the merge: what closes the change goes in the implementation pull request.
- Whoever reviews is not whoever implemented.
- A spec does not replace tests or review.
- If the scope changes during implementation, update the spec first.
- If a step cannot be done, stop and say so. Do not skip it silently.

## 5. Exceptions

Only the owner can skip a step, and says so for that change. The pull request records what was skipped and why.
