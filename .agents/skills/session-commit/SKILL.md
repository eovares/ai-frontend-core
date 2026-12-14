---
name: session-commit
description: >-
  Commit, in logical batches and immediately, only the files this session edited.
  Vendor-neutral: works in any AI assistant that can run shell commands. Use when
  asked to commit the work of this session, to "commit por lotes", or after a
  verified change in the ai-frontend-core hub. Do not use to push, rebase, amend,
  or commit files this session did not edit. Never pushes, never uses git add -A.
---

# Session Commit (`session-commit`)

Commits the changes made in the current conversation, grouped into logical batches, right away. Other pending changes in the working tree are not touched.

## Target repositories (attached via `ai-core attach`)

- Commit only when the user explicitly asked for a commit in this request.
- Otherwise, present the session files, the proposed batches and their Conventional Commit messages, and wait for confirmation.
- The hub's opt-in environment variable (`AI_CORE_HUB_AUTOCOMMIT`) is not used here.

## Scope

- Files = files this session created or edited (from your own edit history in this conversation), not everything in `git status`.
- Cross-check with `git status --porcelain -uall`. Ignore pending files you did not touch. If one of them overlaps a file you edited, stop and ask the user before committing.

## Procedure

1. **List session files.** Write down every path you edited or created in this conversation, repo-relative.
2. **Verify (quality gate).** Run the checks the change needs (for the hub: `python3 .agents/scripts/agents-manager.py verify --run-core-hooks` and `python3 -m unittest discover -s tests -p 'test_*.py'` when relevant). If a check fails, do not commit; report the error.
3. **Batch.** Group the files by purpose (one logical change per batch). Each batch gets one Conventional Commit.
4. **Commit each batch immediately**, scoped to its files:

   ```bash
   python3 .agents/skills/auto-commit/scripts/auto_commit.py --only <path> [--only <path> ...] --message "<type(scope): summary>"
   ```

   Preview first with `--dry-run` if unsure. The runner stages only the listed paths.
5. **Sync records** (AGENTS.md rules 6 and 11): if you added or changed agent resources, update `.agents/registry.json` and `docs/reference/agent-resources-catalog.md`, and add a `CHANGELOG.md` entry under `## [Unreleased]` when the change is meaningful.
6. **Report** the commit hashes and subjects. Confirm `git status` shows nothing from this session left over.

## Hard limits

- Never run `git push`.
- Never run `git add .` or `git add -A`.
- Never bypass hooks (`--no-verify`).
- Commit message in English, Conventional Commits. Do not add `Co-Authored-By` or other assistant attribution trailers.

## Limits of this method

- Edits made through shell commands (`sed`, scripts, `git mv`) may not appear in your edit history. Check `git status` and list them explicitly, or leave them out and say so.
- If another session edited the same file, the batch includes that file. Ask before committing shared files.
