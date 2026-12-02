# Prompt: Frontend Library Release & Governance Checklist

## Purpose
Prepare a safe, reproducible SemVer release for a frontend, design-tokens, or web-components package with changelog hygiene, CI validation, and zero leaked local configuration.

## Inputs
- `version_bump`: `patch`, `minor`, or `major` (or target tag `vX.Y.Z`).
- `publish_target`: `npm` (OIDC trusted publishing), `github-release`, or `both`.

## Checklist / Execution Steps
1. Run `.agents/skills/doublecheck/SKILL.md` verification mindset and confirm working tree cleanliness (`git status` shows zero untracked or private AI files).
2. Execute project build, typecheck, linter, unit tests, and Playwright/token validations.
3. Follow `.agents/skills/github-release/SKILL.md` to update `CHANGELOG.md` (Keep a Changelog format) and validate SemVer bump against breaking changes.
4. If publishing to npm via GitHub Actions, verify OIDC trusted publishing configuration per `.agents/skills/npm-trusted-publishing/SKILL.md` (zero long-lived `NPM_TOKEN` secrets).
5. Run `.agents/skills/docs-sync-audit/SKILL.md` to confirm `README.md` and public API docs match the release.

## Expected Output
- Go / No-Go release readiness table with observed command results.
- Ready-to-publish release notes and exact `git tag` / push commands.
