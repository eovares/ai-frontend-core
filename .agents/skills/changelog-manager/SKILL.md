---
name: changelog-manager
description: >-
  Maintains CHANGELOG.md in Keep a Changelog 1.1.0 format via the ai-core changelog
  CLI and Conventional Commit synchronization. Use when completing repository additions,
  modifications, removals, bug fixes, security patches, or SemVer releases. Do not use
  for low-level git commit formatting alone (use git-commit instead).
---

# Changelog Manager

Automated workflow for maintaining [CHANGELOG.md](../../../CHANGELOG.md) following Keep a Changelog 1.1.0 and Semantic Versioning, integrated with **Rule 11 (Hybrid Verified Auto-Commit)** in `AGENTS.md`.

## 1. Change Classification Matrix

| Task / Commit Type | Keep a Changelog Section | `--type` Flag |
| :--- | :--- | :--- |
| New capability, skill, agent, prompt, CLI flag | `### Added` | `added` |
| Refactor, update, docs sync, CI, dependency change | `### Changed` | `changed` |
| Feature marked for future removal | `### Deprecated` | `deprecated` |
| Deleted skill, script, config, or capability | `### Removed` | `removed` |
| Bug fix, regression patch, test repair | `### Fixed` | `fixed` |
| IP guard hardening, secret/vulnerability fix | `### Security` | `security` |

## 2. Recording Entries During Everyday Tasks

Whenever a meaningful repository change passes the Quality Gate, record a concise bullet under `## [Unreleased]` before committing:

```bash
python3 .agents/scripts/agents-manager.py changelog add \
  --type added \
  --scope skills \
  "Added changelog-manager skill and automated CHANGELOG.md CLI."
```

Or, in other repositories (the hub does not use `changelog sync`), synchronize directly from recent Conventional Commits (deduplicated automatically):

```bash
python3 .agents/scripts/agents-manager.py changelog sync
python3 .agents/scripts/agents-manager.py changelog show
```

Skip trivial WIP edits, internal `chore(changelog):` commits, or target-repo files that should not be tracked.

## 3. Cutting a SemVer Release

When promoting `[Unreleased]` entries into a tagged release:

```bash
python3 .agents/scripts/agents-manager.py changelog release 1.1.0 --bump-core
```

- Validates SemVer format and rejects duplicate version headings or empty `[Unreleased]` blocks.
- Moves all `[Unreleased]` entries under `## [1.1.0] - YYYY-MM-DD`.
- With `--bump-core`, updates `"version"` in `.agents/core.json` in lockstep.

## 4. Integration with Rule 11 (Hybrid Verified Auto-Commit)

1. Complete and verify the task (`verify --run-core-hooks`, `audit_skills.py`, `unittest` in the hub; project checks in attached repos).
2. Update `CHANGELOG.md` via `changelog add` or by hand (other repositories may use `changelog sync`).
3. Stage `CHANGELOG.md` surgically alongside only the files modified by the current task:
   - Inside `ai-frontend-core`: create the local Conventional Commit automatically. Push only as `AGENTS.md`, rule 11, Push Approval allows.
   - Inside attached target repos: propose the staged file list and commit message and wait for user confirmation before committing.
