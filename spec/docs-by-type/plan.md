---
title: Implementation plan - docs by type
status: In progress
date_created: 2026-12-13
spec: spec/docs-by-type/spec.md
---

# Implementation plan

Runs after `spec/agents-governance/` task T5.

| Task | Content | Covers |
|---|---|---|
| T1 | Proposed move map and link checker, applying the owner decisions in the spec | R4, AC2 |
| T2 | Move files, fix links, add indexes, update `document-locations.md` | R1, R2, R5, AC1, AC4 |
| T3 | Index check in the location script and CI | R3, AC3 |

## Retrospective

- `git mv` + `.agents/scripts/check-docs-links.py` kept history intact and updated relative links and plain `docs/` paths across the repo without touching `origin: remote` skills.
- `check-document-locations.py` now blocks unindexed docs, flat `docs/*.md` files, and unapproved `docs/` subfolders.
