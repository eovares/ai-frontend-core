# Prompt: Frontend Pull Request & Architecture Review

## Purpose
Conduct a rigorous, evidence-backed code review for frontend changes (TypeScript, Web Components, Design Tokens, CSS, and tests) without modifying unrelated code.

## Inputs
- `diff_scope`: Git branch, commit range, or PR diff to inspect.
- `focus_areas`: Optional priorities (e.g., accessibility, bundle size, security, test coverage).

## Checklist / Execution Steps
1. Read `.agents/instructions/code-review-generic.md` and `.agents/instructions/taming.md`.
2. Inspect the full diff and classify findings across:
   - **Correctness & Edge Cases**: async race conditions, cleanup/lifecycle leaks, error handling.
   - **Accessibility & Semantics**: semantic HTML, ARIA state updates, keyboard support, token usage.
   - **Security**: XSS sinks (`innerHTML`, unsafe HTML bindings), secrets, untrusted external inputs (referencing `.agents/skills/security-review/SKILL.md`).
   - **Tests & Documentation**: missing unit/E2E coverage (`.agents/skills/test-gap-audit/SKILL.md`) and docs drift (`.agents/skills/docs-sync-audit/SKILL.md`).
3. Verify zero private AI orchestration files (`.agents/`, shims, MCP files) appear in the diff of a public repository.

## Expected Output
- Findings ordered by severity (`Blocker`, `Major`, `Minor`, `Nit`) citing exact file paths and line numbers.
- Actionable fix recommendations and verification commands.
