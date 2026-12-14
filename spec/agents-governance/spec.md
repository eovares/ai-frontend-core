---
title: AI governance for the hub and attached repositories
status: In progress
date_created: 2026-12-13
plan: spec/agents-governance/plan.md
---

# Specification

## Problem

Attached repositories edit their local `AGENTS.md`, and `ai-core` then stops updating it. Rules, context files and generated files have no single defined place, and the adapter files for each AI tool repeat rules. The same work should behave the same way in every declared AI tool.

## Requirements

### Project rules

- **R1** Each attached repository has a versioned `PROJECT.md` at its root with eight sections: project; stack and template; structure; commands; tests; own rules; boundaries (always, ask first, never); decisions and links.
- **R2** `attach` and `sync` generate the local `AGENTS.md` as the hub rules followed by the content of `PROJECT.md`, copied in, not referenced. Which hub rules are copied, and from which file, is defined in `spec/shared-rules/spec.md`.
- **R3** The generated file has a fingerprint in `.agents/.core-state.json`. `sync` never overwrites a hand-edited `AGENTS.md`; a pre-commit hook regenerates it and `doctor` warns.
- **R4** Migrating an existing `AGENTS.md` to `PROJECT.md` makes a backup, separates project content from template and hub content, flags conflicts, shows a preview and waits for approval.

### Governance

- **R5** `AGENTS.md` has a "Context & File Governance" section with a table for `AGENTS.md`, `PROJECT.md`, `docs/adr/`, `.agents/context/` and `.agents/` (content, who edits, versioned or not, when to read) and the governance rules. It replaces the scattered rules.
- **R6** `docs/adr/` has an index (`docs/adr/README.md`) and its own rules.
- **R7** `.agents/` holds exactly nine folders: `skills`, `agents`, `instructions`, `prompts`, `hooks`, `scripts`, `schemas`, `plugins`, `context`. Empty ones keep a `.gitkeep`. CI checks the list.
- **R8** The section includes a table of `.agents/` folders, a table of its root files, and a skill discovery rule: check `.agents/skills/` and read `SKILL.md` before acting. No `.claude/` folders, links or copies are created.
- **R9** Lists used by rules and checks (folders, adapters, tools, document types) live in one file with a schema.
- **R10** No two rules in `AGENTS.md` share a number.

### Local context and generated files

- **R11** `.agents/context/` is local memory shared by all tools: `README.md` (index, always read), `environment.md`, `handoff.md` (read at start, updated at close), one folder or kebab-case file per topic, and `archive/` (not read). It holds no secrets, no decisions and no project knowledge; decisions go to `docs/adr/` and project knowledge to `PROJECT.md`.
- **R12** Files an AI creates go by level: session scratch in a temporary folder, work in progress in `.agents/context/`, permanent work in `spec/<feature>/`, `docs/adr/` or `docs/`. Never outside the project unless the user asks.
- **R13** A topic has a header with `status`, `created`, `tool` and `promote-to`. A closed topic moves whole to `archive/<yyyy-mm>/`.
- **R14** A `context-manage` skill opens, closes and audits topics. `doctor` reports missing headers, files outside the index and topics active for more than 30 days. No new agent.

### Adapters

- **R15** One template generates `CLAUDE.md`, `GEMINI.md`, `QWEN.md`, `.github/copilot-instructions.md`, `.cursorrules` and `.windsurfrules`, with a "do not edit" header. Import line: Claude `@AGENTS.md`; Gemini and Qwen `@./AGENTS.md`; Copilot, Cursor and Windsurf none.
- **R16** Adapters repeat no rules. `doctor` checks that they match the template and that no tool loads `AGENTS.md` twice. Antigravity and Qwen are marked not verified until tested.

### Flow and safety

- **R17** Before implementing, the change is classified per `docs/reference/sdd-spec-tracks.md`, and a required spec is merged first.
- **R18** The pull request template has a "Track" field and a link to the spec. CI warns before it ever blocks.
- **R19** The document location check becomes blocking together with `PROJECT.md`, which is an allowed root file and a fixed name.
- **R20** Before any change to generation, snapshots of what `attach` and `sync` produce per profile exist, and running either twice changes nothing.

## Non-goals

Replacing `.claudeignore`, pinning MCP server versions, testing `.vscode/mcp.json`, adding missing MCP adapters and replacing the TypeScript language server. `docs/` reorganization, changesets and conforming existing repositories have their own specs.

## Risks

- Generation changes can break attached repositories: snapshots first, warnings before blocking, pilot in `design-tokens`.
- A hand-edited `AGENTS.md` could be lost: fingerprint, backup and preview.
- Skill use in Claude Code depends on the model following the discovery rule.

## Acceptance criteria

- **AC1** Attaching a repository with a `PROJECT.md` produces an `AGENTS.md` containing the hub rules and that content, and `git status` stays clean.
- **AC2** `sync` leaves a hand-edited `AGENTS.md` unchanged and reports it.
- **AC3** Running `attach` or `sync` twice produces no difference.
- **AC4** CI fails when `.agents/` gains a tenth folder.
- **AC5** CI fails when a Markdown file sits outside the allowed locations.
- **AC6** Each adapter matches the template; editing one is reported by `doctor`.
- **AC7** No `.claude/` path is created by `attach` or `sync`.
- **AC8** `verify --run-core-hooks`, the skills audit and the unit tests pass.
