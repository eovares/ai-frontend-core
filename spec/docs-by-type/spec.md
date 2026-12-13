---
title: Organize docs/ by type with indexes
status: In progress
date_created: 2026-12-13
plan: spec/docs-by-type/plan.md
---

# Specification

## Problem

`docs/` is a flat list of files with no index, mixing guides, reference, architecture, decisions and plans.

## Requirements

- **R1** `docs/README.md` is the main index. Documents live in `guides/`, `reference/`, `architecture/`, `adr/` or `product/` (`tutorials/` only if needed), each with a `README.md` listing every file in one line.
- **R2** No document without a type. Plans go to `spec/<feature>/`, research to `.agents/context/`. An AI creates a document only when the user asks or a spec includes it.
- **R3** The location check fails when a Markdown file is missing from its index or a new folder appears.
- **R4** Files move with `git mv` and a script fixes every link, including the plain paths used in `.agents/instructions/` and `AGENTS.md`. Skills with `origin: remote` are not edited.
- **R5** `cross-repo-sdd-plan.md` moves to `spec/<feature>/plan.md`, and the table in `document-locations.md` matches the final layout.

## Non-goals

Rewriting document content.

## Owner decisions (2026-12-13)

- `agent-delivery-workflow-options.md`: keep it and link it from ADR-0002.
- `typescript-mcp-guide.md`: archive it; do not delete it.

## Acceptance criteria

- **AC1** Every Markdown file under `docs/` sits in a type folder and in its index.
- **AC2** No relative link in the repository is broken.
- **AC3** CI fails for an unindexed document.
- **AC4** Attached repositories still resolve every hub path they receive.
