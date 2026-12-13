---
title: Conform existing repositories to the governance rules
status: In progress
date_created: 2026-12-13
plan: spec/repo-conform/plan.md
---

# Specification

## Problem

Existing attached repositories have many local context files, hand-edited `AGENTS.md` files and documents that do not follow the new rules.

## Requirements

- **R1** A `repo-conform` skill and an `ai-core conform` command cover three migrations: `AGENTS.md` to `PROJECT.md`, `.agents/context/` and `docs/`. `ai-core context audit` is the report for context files.
- **R2** Order: analyze without changes (report in `.agents/context/conform/`); propose a destination per file with a recommendation and alternatives; approval per row or per area; execute on branch `chore/conform-<date>`; verify links, locations, secrets, hub content and `doctor`; open a pull request with an undo manifest; the owner merges.
- **R3** Execution uses `git mv`, copies unversioned files to `archive/`, writes a move map, rewrites links and leaves a notice at old paths. Cleanup happens 30 days later, with approval.
- **R4** It never deletes, never edits remote-origin skills and never translates without asking.
- **R5** It skips files modified in the last 24 hours, topics with status `active` and files cited in `handoff.md`.
- **R6** It detects other worktrees (`git worktree list`, `ORCA_*`), warns, and never touches another worktree's folder. `doctor` reports active worktrees.
- **R7** Before anything becomes versioned it is checked for secrets and private hub content, and the user confirms.

## Non-goals

New agents. Running without per-file approval.

## Risks

- Moving files another session is using: R5 and R6.
- Publishing private content by versioning a context file: R7.

## Acceptance criteria

- **AC1** Report mode changes nothing.
- **AC2** An executed run can be undone from its manifest.
- **AC3** No file is lost: every original is at its destination or in `archive/`.
- **AC4** No broken links after execution.
- **AC5** A run with another active worktree warns before doing anything.
