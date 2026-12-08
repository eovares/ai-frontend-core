# Context file template (themes)

Use this when the project records work as context files in the repo. Create the file in the
project's context folder, or update the existing one on the same subject. Use kebab-case names,
for example `theme-<subject>.md`. If the project records work elsewhere (Project knowledge docs,
a wiki), keep the same sections there.

```
---
title: <short title>
status: draft | approved | done
source: notebook | repo | user | mixed
updated: YYYY-MM-DD
---

# <Title>

## Purpose
One or two sentences.

## Decisions
Numbered, each with its ID, date and the user's answer in their words when given.

## Tokens or rules
Exact names and values. Aliases only for theme files. State the contrast ratio of each color pair.

## Sources
Notebook source title or section, repo files, official documents with dates.

## Open questions
Each item with an owner or a trigger. Write TBD for any value not known; never invent one.
```

Then add one line to the index under the matching group:
`- [Title](relative/path) - one-line purpose - updated YYYY-MM-DD`.

For a large change, the spec is a context file with `status: draft` and the SDD sections: goal,
scope and non-goals, requirements, token and naming decisions, accessibility criteria, acceptance
criteria, open questions, and a plan of small tasks with files and checks. Add it to the index under
Specs.
