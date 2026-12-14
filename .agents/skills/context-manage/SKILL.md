---
name: context-manage
description: Open, close, and audit local context topics under .agents/context/ (README.md, environment.md, handoff.md, archive/<yyyy-mm>/). Use when managing local AI working memory or auditing context topics. Do not use for permanent architecture decisions (use docs/adr/) or project rules (use PROJECT.md).
---

# Context Manage

Manage local AI working memory in `.agents/context/` without storing secrets, architectural decisions (`docs/adr/`), or project knowledge (`PROJECT.md`).

## Structure

- `.agents/context/README.md`: Topic index (always read).
- `.agents/context/environment.md`: Local environment notes.
- `.agents/context/handoff.md`: Session handoff notes (read at start, updated at close).
- `.agents/context/<topic>.md` (or `<topic>/`): One kebab-case file or folder per topic.
- `.agents/context/archive/<yyyy-mm>/`: Closed topics (not read).

## Opening a Topic

1. Create `.agents/context/<topic>.md` with required frontmatter:
   ```yaml
   ---
   status: active
   created: YYYY-MM-DD
   tool: <assistant>
   promote-to: <docs/adr/ | PROJECT.md | none>
   ---
   ```
2. Add a link to the new topic in `.agents/context/README.md`.

## Closing a Topic

1. Promote any durable decisions to `docs/adr/` or project rules to `PROJECT.md`.
2. Update frontmatter `status: closed`.
3. Move the topic whole into `.agents/context/archive/<yyyy-mm>/`.
4. Update `.agents/context/README.md` to remove or mark the topic as archived.

## Auditing Topics

Run `ai-core context audit` or `ai-core doctor` to report:
- Topics missing required headers (`status`, `created`, `tool`, `promote-to`).
- Files outside the `README.md` index.
- Topics with `status: active` for more than 30 days.
