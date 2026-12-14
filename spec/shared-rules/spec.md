---
title: Shared rules delivered to every attached repository
status: Draft
date_created: 2026-12-14
plan: spec/shared-rules/plan.md
---

# Specification

## Problem

The general rules (governance, standards, delivery workflow, where each file goes) do not reach attached repositories reliably:

- A child `AGENTS.md` only links to `.agents/CORE-AGENTS.md`. A Markdown link is not loaded, so a tool follows the rules only if it decides to open the file.
- `docs/reference/document-locations.md` and `docs/reference/sdd-spec-tracks.md` exist only in the hub.
- Copying the whole hub `AGENTS.md` would carry hub-only content and broken links.

The rules must work in every tool listed in `.agents/governance.json`, not only in tools that support imports.

## Requirements

- **R1** The rules that apply to every repository live in one file, `.agents/instructions/shared-rules.md`: governance, file roles and locations, standards, delivery workflow, spec tracks summary, commit, push and attribution rules, memory and local context.
- **R2** Shared rules name no vendor-specific feature and contain nothing that applies only to the hub.
- **R3** Each attached repository's `AGENTS.md` is generated as a header, the full text of the shared rules and the full text of its `PROJECT.md`. The rules are written in the file, not linked or imported.
- **R4** The hub's `AGENTS.md` is generated the same way, from the shared rules and a hub `PROJECT.md`, and stays versioned. CI fails when it differs from its sources. No rule is written by hand in two places.
- **R5** Every path named in the generated file resolves in the repository that receives it. Details the rules point to live under `.agents/instructions/` and are mounted by every profile, including the document locations and the spec tracks.
- **R6** The generated `AGENTS.md` of a child stays under 32 KiB, the lowest default size limit known among the declared tools (Codex; to be confirmed). A test fails above the limit.
- **R7** Regeneration keeps the protections of `spec/agents-governance/` R3: a hand-edited `AGENTS.md` is never overwritten, and `doctor` warns when a child `AGENTS.md` does not contain the current shared rules.
- **R8** Before the first generation in an existing repository, project content that only exists in its `AGENTS.md` moves to `PROJECT.md` or a file it names, with a preview, a backup and the owner's approval. Nothing is lost.
- **R9** Each declared tool is checked for whether it receives the rules. Untested tools are recorded as not verified.

## Non-goals

Changing what the rules say, beyond removing hub-only content. New adapters.

## Risks

- Generation changes can break attached repositories: the snapshots of `spec/agents-governance/` R20 are updated on purpose and reviewed.
- Moving reference documents breaks links: the link check must pass.
- The shared text plus a large `PROJECT.md` can pass the size limit: long content goes to files the rules point to.

## Acceptance criteria

- **AC1** After `attach`, a child `AGENTS.md` contains the shared rules and its `PROJECT.md`, and `git status` stays clean.
- **AC2** A test fails if a path named in a generated `AGENTS.md` does not exist in the attached repository.
- **AC3** CI fails when the hub `AGENTS.md` differs from its sources.
- **AC4** A test fails when a child `AGENTS.md` passes the size limit.
- **AC5** Running `attach` twice changes nothing.
- **AC6** `design-tokens` and `design-system-web-components` receive the rules and keep their project content.
- **AC7** The results per tool are recorded.
