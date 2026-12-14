# ADR-0002: Skills for Procedures, Few Agents

- **Status**: Accepted
- **Date**: 2026-12-10
- **Deciders**: owner of `ai-frontend-core`
- **Related**: [agent-delivery-workflow-options.md](../architecture/agent-delivery-workflow-options.md)

## Context

The delivery workflow (commit, tests, lint, local CI, pull request, review, merge, release) was requested as agents. The hub already had skills for most of these tasks. Several agents with similar purposes make an assistant choose badly and cost more tokens than a skill.

## Decision

1. A repeatable procedure is a **skill**. An **agent** is added only when a separate context or limited permissions matter (for example a read-only reviewer or a release step with publish rights).
2. Search the existing skills and agents before adding a resource, and extend one instead of duplicating it.
3. **No approval agent.** An agent runs with the owner's credentials, so its approval would be the owner approving their own work. The gate is CI plus the owner's merge.
4. Merging and publishing happen only on the owner's request.
5. Resources stay vendor-neutral under `.agents/`.

## Consequences

- The user calls skills; there is no single agent that does the whole delivery.
- Built: `create-pull-request`, `local-ci`, `merge-pull-request` (`minimal` profile).
- Built: a read-only `pr-reviewer` agent (`.agents/agents/pr-reviewer.md`, ADR-0002 step 4).
- Not built: an optional `release-manager` agent (step 5), and a coverage script per target repository (the coverage rule is set per repository; see `docs/guides/branch-protection-guide.md`).
