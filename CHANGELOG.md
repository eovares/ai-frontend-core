# Changelog

All notable changes to **`ai-frontend-core`** will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).
Entries in this hub are hand-written under `## [Unreleased]` and released with Changesets (`.changeset/`).

## [Unreleased]

### Added
- **popover**: Add ds-popover with directional placements, accessible dialog semantics, focus management, and dismissal behavior.
- **components**: Add ds-dropdown with keyboard navigation, status messaging, and option selection.

### Changed
- **ai-core**: Adapter forwarders (`CLAUDE.md`, `GEMINI.md`, `QWEN.md`, `.cursorrules`, `.windsurfrules`, `.github/copilot-instructions.md`) now end with a `Specific Notes` block that points to `AGENTS.md` and `.agents/`. The template in `adapters.py` is the source; the files were regenerated from it.

## [1.2.0] - 2026-12-14

### Changed
- **ai-core**: Attached repositories get their `AGENTS.md` generated from the shared rules and `PROJECT.md`, with the rules copied in. The shared rules and the document-location and spec-track guides are mounted in every profile. `doctor` warns when `AGENTS.md` lacks the current shared rules (spec `shared-rules` T2).

### Fixed
- **governance**: Restored the shared rules lost in the `AGENTS.md` split (commit approval, secret check before push, attribution override, parallel worktrees, branch deletion, memory and context rules, neutralization preview, vendor folders, remote skills) and added a test that fails if one is removed.

## [1.1.0] - 2026-12-14

### Added
- **docs**: Organized `docs/` by type (`guides/`, `reference/`, `architecture/`, `adr/`, `product/`, `archive/`), added `docs/README.md` and per-folder `README.md` indexes, moved `cross-repo-sdd-plan.md` to `spec/cross-repo-sdd/plan.md`, added `.agents/scripts/check-docs-links.py`, and enforced `docs/` index completeness and allowed type folders in `.agents/scripts/check-document-locations.py` (Closes #78, #79, #80).
- **agents**: Bot Fix Engineer role: fixes review findings, failed checks and accepted bugs in the three repositories.
- **ci(sdd)**: Added `.github/pull_request_template.md` with `Track` (`OpenSpec`, `SDD lite`, or `Issue and PR only`) and `Spec` fields, plus non-blocking PR track check (`.github/workflows/pr-track-check.yml`, `.github/scripts/check-pr-track.py`) and tests (`tests/test_pr_track_check.py`).
- **ci(release)**: Added GitHub Actions release workflow (`.github/workflows/release.yml`), non-blocking missing-changeset PR warning check (`.github/workflows/changeset-check.yml`), and initial 1.1.0 changeset (`.changeset/initial-release-1-1-0.md`).
- Orca bots offer a next step for every result, including fixes, conflicts, failures and recovery.
- Orca buttons let the owner add `accepted` (Product Owner) and merge a reviewed pull request (Reviewer).
- **tests**: Added `tests/test_attach_sync_snapshots.py` and `tests/snapshots/` to verify deterministic `attach` and `pull` (`sync`) file lists and content hashes across all profiles.
- Documented the order of work with Orca bots: parallel or one after another, and sub-issues.
- Orca bots offer the next step with buttons and send it into a new chat of another bot only after the owner picks it.
- Design System project: added the In Review status, turned off Auto-close issue and linked both repositories.
- Documented how to open a chat with an Orca bot in the daily workflow guide.
- Bot developers may edit CI workflows when the accepted Issue asks for it, without weakening checks.
- Recorded that the Orca bots use Approve for me permissions.
- Rewrote the Orca daily workflow guide: the bot team, handoffs, worktrees and GitHub Projects.
- **docs**: Recorded the `Bot AI Tooling Engineer` Orca bot for the hub in `docs/guides/orca-guide.md`.
- **docs**: Added `docs/product/ai-tooling-project.md`, describing the AI Tooling GitHub Project: statuses, views, automations and the Issue to merge flow.
- **docs**: Recorded the Orca app settings and their reasons in `docs/guides/orca-guide.md`, and updated the agent permission setting.
- **docs**: Recorded the result of testing the Orca worktree setup in `docs/guides/orca-guide.md`.
- **docs**: Recorded the Orca worktree setup settings of the three projects in `docs/guides/orca-guide.md`.
- **docs**: Added the Orca daily workflow and bot configuration guides, and made the delivery-workflow link in `AGENTS.md` a plain path so it resolves in attached repositories.
- **instructions**: Added the `delivery-workflow` instruction (plan, specify, implement, review, merge), made it rule 14 in `AGENTS.md`, and added it to the `minimal` profile.
- **agents**: `bot-software-engineer` stops when a change needs a spec that is not merged yet, and `pr-reviewer` checks the diff against the linked spec.
- **docs**: Added the Orca bot team configuration (model, effort, bound project and state) to `docs/guides/orca-guide.md`.
- **agents**: Added `bot-business-analyst` (writes the spec for one `accepted` Issue under `openspec/` or `spec/`) and `bot-technical-writer` (keeps documentation in sync with a merged change, never edits accepted ADRs). Registered in `registry.json`; not in any profile.
- **agents**: Added `bot-product-owner` (triage, read-only) and `bot-software-engineer` (implements one `accepted` Issue and stops at an open PR) as role definitions for the Orca bot team. Registered in `registry.json`; not added to any profile, so `attach` does not inject them into other repositories.
- **repo-bridge**: `get tokens` lists the DTCG tokens of the paired repository (`tokens/**/*.json`), one `name<TAB>type<TAB>value` line per token, read-only, from one tree call and one read per file. Aliases are shown as written.
- **repo-bridge**: `get stories` lists Storybook story files of the paired repository, read-only, from one tree call.
- **ai-core**: `ai-core pull` recognizes a husky pre-commit hook that already calls the anti-leak guard, and stops warning about it. Added tests in `tests/test_attach_hooks.py`.
- **rules**: Added rule 13 to `AGENTS.md`: format changed files before commit, and never bypass a pre-commit hook with `--no-verify`.
- **rules**: Added rule 12 to `AGENTS.md`: no assistant attribution in commits or pull requests, and no rewriting of shared history without the owner's approval.
- **docs**: Added `docs/architecture/cross-repo-github-app-dispatch.md`, a generic guide to send `repository_dispatch` from one repository to another with a GitHub App token, with placeholders only.
- **agents**: Added read-only `pr-reviewer` agent (ADR-0002 step 4): reads one PR, its diff and CI logs, and reports findings with severity; it never edits, approves, comments or merges. Added to the `minimal` profile.
- **skills**: Added `verify-token-sync` skill with `check_token_sync.py` (read-only check of component Tokens tables in templates and Figma against the built token values in dist/json, with unit tests); added to the design-tokens profile.
- **skills**: Added 14 skills from `vercel/vercel` (`vercel-cli`, `cli-ux`, two `.vc` automation skills), `vercel-labs/autoship`, `vercel-labs/agentic-commerce-skills` (`ucp`), `vercel/workflow` (8 skills) and 13 from `vercel/ai/skills` as remote resources, upstream content unchanged. Known audit items kept for review: hardcoded example model IDs in `capture-api-response-test-fixture`, `develop-ai-functions-example`, `update-provider-models` and `workflow`; assistant-coupled wording in `internal-dev-workbench`.
- **skills**: Added 13 skills from `vercel-labs/agent-browser` (`skills/agent-browser`, `skill-data/*`, `.agents/skills/technical-writer`) with upstream content kept. Names prefixed `agent-browser-` (except the main `agent-browser`) to avoid clashes with the `vercel-sandbox`, `modern-web-guidance`, `vercel` MCP and `core` schema entries; frontmatter `name` set to match each folder.
- **skills**: Added `building-components` from `vercel/components.build` (`skills/building-components`, upstream content kept, 14 reference files). Its scripts and hook in that repo are not imported.
- **skills**: Added `vercel-sandbox` from `vercel/sandbox` (`skills/sandbox`, upstream content kept). Its frontmatter `name` is `vercel-sandbox` instead of `sandbox`, to match the directory and avoid the existing `sandbox` instruction name.
- **skills**: Added nine Vercel skills from `vercel-labs/agent-skills` as remote resources (unchanged upstream content): `deploy-to-vercel`, `vercel-cli-with-tokens`, `vercel-optimize`, `vercel-react-best-practices`, `vercel-composition-patterns`, `vercel-react-view-transitions`, `vercel-react-native-skills`, `web-design-guidelines`, `writing-guidelines`. Registry provenance and catalog entries added; `vercel-composition-patterns` and `vercel-react-native-skills` have their multi-line frontmatter `description` collapsed to one line so the hub parser reads it, and the `vercel-optimize` scripts are marked executable.
- **skills**: Added `export-design-tokens` skill to export the DTCG tokens in `tokens/` as docs (`docs/design-system/design-tokens/`) or as one HTML file in `dist/`, with update and prune modes, the `export_design_tokens.py` exporter and its unit tests, registry provenance and catalog entry.
- **skills**: Added `create-token-semantics` to define the semantic token layer one category per chat, with the `verify_semantic_block.py` checker and its unit tests, registry provenance and catalog entry.
- **skills**: Added `create-token-foundations` skill to define the primitive token categories one at a time (evaluate, analyze, plan, execute, create, verify), with the `verify_foundation.py` format checker and its unit tests.
- **Multi-Assistant Expansion**: Added first-class support for 12 AI coding assistants including OpenCode (`opencode.json`), Qwen Code (`QWEN.md`, `.qwen/settings.json` with `httpUrl` mapping, `.qwenignore`), Kimi Code CLI, Hermes Agent (`mcp export --format hermes`), and Grok via host adapters.
- **Selective Injection Profiles**: Added `.agents/profiles.json` and `.agents/schemas/profiles.schema.json` supporting `minimal`, `design-tokens`, `web-components`, `full-frontend`, `sdd`, `all`, plus `--profile auto` project detection.
- **Reusable Prompts & SDD Integration**: Added 5 prompt templates under `.agents/prompts/` and integrated the 13 Spec-Driven Development resources into the `sdd` and `full-frontend` profiles.
- **Multi-Core Readiness (Phase 4A)**: Added `.agents/core.json`, `.agents/schemas/core.schema.json`, `verify --run-core-hooks`, and `"layer": "base" | "domain"` classification across all tracked entries in `.agents/registry.json`.
- **Modular Python Engine**: Refactored `agents-manager.py` into the acyclic stdlib package `.agents/scripts/ai_core/` (`config`, `manifest`, `registry`, `mcp`, `ignore`, `verify`, `discover`, `doctor`, `attach`, `sync`, `changelog`, `cli`).
- **CLI DX Enhancements**: Added fleet management (`status --all`, `pull --all`), token budget reporting (`profiles --tokens`, `analyze --summary`), per-project `.agents/mcp.local.json` overlay merging, and dry-run upstream checking (`update --check` + weekly GitHub Action).
- **Automated Changelog & Rule 11**: Added `CHANGELOG.md`, `ai-core changelog add|sync|release|show`, the `changelog-manager` skill, and Rule 11 (Hybrid Verified Auto-Commit) in `AGENTS.md`.
- **Automated Tests**: Added `tests/test_agents_manager.py` unit and integration suite wired into CI and `.husky/pre-commit`.
- **skills**: Added writing clarity and AI-pattern auditing skills (humanizer, writing-clearly-and-concisely, avoid-ai-writing) with provenance and catalog disambiguation.
- **skills**: Added communication-coach skill for drafting natural, tactful messages, with registry provenance and catalog sync.
- **skills**: Added wai-aria-apg skill mirroring WAI-ARIA 1.2 (default), WAI-ARIA 1.3 (draft support), and all 30 APG patterns, 8 practices, and general guides with sync_aria.py --verify.
- **profiles**: Added accessibility and figma injection profiles, and included figma-use and figma-generate-library in design-tokens (plus figma-use in full-frontend).
- **cli**: Added multi-profile composition (--profile a,b, --add-profile, --remove-profile) and ai-core profile add|remove|list commands with automatic pruning.
- **profiles**: Added atomic profiles qa-testing and docs-writing extending minimal.
- **profiles**: Added atomic profile cicd-security (extending minimal) and included github-release and npm-trusted-publishing in web-components.
- **agents**: Added repo-sync-watchdog agent (included in minimal) for agentic drift, profile-gap, and IP-safety detection with confirmation and manual fallback.
- **security**: Added [NPM LEAK RISK] detection to ai-core attach/status and repo-sync-watchdog when a publishable package.json lacks a files allowlist or .npmignore.
- **security**: Auto-manage .npmignore AI/LLM exclusions on attach for publishable npm packages without files allowlist
- **governance**: Document generic .agents/context/ convention in AGENTS.md and scaffold it on attach
- **skills**: Add context-sync skill and context-sync-agent for bidirectional context/ADR sync across AI assistants
- **qa**: Import playwright-tester agent and playwright-automation-fill-in-form skill, and expand Playwright MCP/CLI client docs
- **mcp**: Add official GitHub remote MCP server (github/github-mcp-server) and sync adapters
- **mcp**: Add Storybook, Vercel, and Cloudflare remote MCP servers and sync adapters
- **skills**: Import web-artifacts-builder, webapp-testing, and mcp-builder skills from anthropics/skills
- **skills**: Import figma-create-design-system-rules, vercel-deploy, gh-fix-ci, and security-threat-model from openai/skills
- **skills**: Import 17 awesome-copilot frontend, React 19, a11y, CI/CD, and MCP resources and add react, ui-css, and ai-mcp-engineering profiles
- **skills**: Import 48 resources across 5 awesome-copilot packs (React 18/19, Refactor/QA, AI/MCP/Sandboxes, SDLC/Architecture/Diagrams, GitHub/PRs) and wire into thematic profiles
- **skills**: add ai-agent-sandboxing skill
- **sandbox**: Add Level 2 hybrid multi-model sandbox architecture (spec, ADR-0001, plan, ISO/IEC 25010 standard, sandbox profile/instructions/verify script, orchestrator-supervisor agent, handoff schema, LiteLLM config, and rootless Dockerfile)
- **design-tokens**: Add automatic DTCG component token SemVer/lifecycle engine (version_tokens.py + pre-commit hook), validator rules, and specimen HTML visual/WCAG 1.4.11 fixes
- **design-tokens**: Extend automatic DTCG lifecycle and tier-aware SemVer rollup across Foundations, Semantics, Themes, and Components
- **sync**: Add auto-core-pull skill, core-sync-runner agent, and husky post-commit/post-merge hooks to run ai-core pull automatically when the hub changes
- **sync**: Add auto-commit skill, auto-commit-runner agent (in minimal profile), and deterministic sync_context.py script for context-sync
- **skills**: Add session-commit skill: commit this session's edits in logical batches, immediately, vendor-neutral
- **hooks**: Per-session scoped auto-commit: `session-ledger` (records edited files, commits only those) and `ai-hook-adapter` (Claude Code, Gemini CLI, Cursor payloads)
- **sync**: Documented the macOS LaunchAgent that runs auto-core-pull every 15 minutes (setup, verification and removal) in the auto-core-pull skill and the hub guide
- **docs**: SDD spec tracks guide (docs/reference/sdd-spec-tracks.md): when to use SDD lite or OpenSpec, skills per step and workflow
- **skills**: Import 13 OpenSpec skills from Fission-AI/OpenSpec (remote) into the sdd profile
- **docs**: OpenSpec usage guide (docs/guides/openspec-usage-guide.md): setup, daily loop, example and process options
- **docs**: Cross-repository SDD plan (spec/cross-repo-sdd/plan.md): research, options and phased plan for tokens and web components
- **skills**: repo-bridge: get, create, update, deprecate and feedback between paired repositories through GitHub issues (dry run by default)
- **docs**: Branch protection guide (docs/guides/branch-protection-guide.md): settings for main with one owner, required CI, no required approval
- **docs**: Delivery workflow agents: inventory, gaps, options and recommendation (docs/architecture/agent-delivery-workflow-options.md)
- **skills**: create-pull-request, local-ci and merge-pull-request in the minimal profile
- **release**: Add private Changesets config, package.json version SSOT, sync-version.py, and .changeset/*.md naming exceptions
- **governance**: add Context & File Governance section, governance.json schema, single-template adapters, docs/adr/README.md, and blocking document location check (#72)
- **ai-core**: Generate local AGENTS.md from hub rules + PROJECT.md in attach and sync with .core-state.json fingerprint, pre-commit regeneration, and doctor warning
- **verify**: Enforce closed .agents/ folder list from governance.json in verify and CI (#73)
- **governance**: Add AGENTS.md->PROJECT.md migration, context-manage skill, doctor context/worktree checks, repo-conform skill, and ai-core conform/context audit commands (#75, #76, #81, #82, #83)

### Changed
- **skills**: `internal-dev-workbench` no longer names a specific assistant, so the audit reports no warning.
- **skills**: `generate-design-token-docs` component examples: swatches have a 1 px #858D98 outline so near-black and dark fills stay visible in the Dark column (matches the design-tokens templates, section 374).
- **skills**: Renamed `export-design-tokens` to `generate-design-token-docs`, since the skill generates design-token documentation (Markdown or HTML) and updates it when tokens change. The folder, registry key, catalog row, `profiles.json` and `core.json` test target (`generate-design-token-docs-tests`) follow the new name. The exporter script keeps its file name `export_design_tokens.py`. Earlier entries keep the old name.
- **skills**: `generate-design-token-docs` now ends with a user-invoked pointer to `/sync-figma-token` for any Figma write, and does not call that skill itself.
- **Registry Provenance**: Normalized all 29 legacy `repo_url`/`subpath` fields in `.agents/registry.json` to canonical `source_url`/`source_subpath` and enforced strict schema validation.
- **Skill Auditing & Docs**: Updated `audit-skill`, CI workflows (`verify --run-core-hooks`), Mermaid architecture diagrams, and living documentation in lockstep.
- **tokens**: Promoted W3C DTCG 2025.10 Final Report as the default specification and demoted Working Draft to supporting preview reference across tokens.md, design-tokens, and design-tokens-workflow.
- **docs**: Documented base, atomic domain, and composite profile taxonomy inside the frontend core along with multi-profile CLI composition in ai-frontend-core-guide.md and AGENTS.md.
- **profiles**: Changed default_profile in .agents/profiles.json from all to minimal so new ai-core attach runs start lean.
- **skills**: Added export-design-tokens to design-tokens/web-components/full-frontend profiles, made SKILL.md target repo path agnostic, and wired export-design-tokens-tests into core.json.
- **docs**: Document interactive npm login and secure user-level token setup for GitHub Packages.
- **docs**: Document docs/adr/ vs local .agents/context/ boundary and npmignore auto-sync
- **agents**: Remove ai-agent-sandboxing skill and document SDD artifact locations and Git exclusion rules in .agents/instructions/memory.md
- **docs**: Expand hybrid-hierarchical-ai-platform-blueprint.md into an expert-level technical architecture reference covering context engineering, OWASP agentic security, OTel observability, control API, and Engineering Department subgraph
- **skills**: Added explicit Use when / Do not use for triggers to five skills; audit no longer reports vendor metadata as a warning (kept for upstream sync)
- **skills**: Neutralized assistant-specific wording in four remote skills (audit-design-system, dependabot, secret-scanning, figma-use-slides); audit now reports 0 warnings
- **sandbox**: Expanded the sandbox instruction with a threat model, isolation tiers, third-party code rules and manual verification checks, and added it and verify-sandbox.sh to the catalog.
- **sandbox**: verify-sandbox.sh now checks network egress, the cloud metadata endpoint and secret-like environment variable names, and removes its outside-write probe file.
- **profiles**: Token budget estimator counts only SKILL.md for skills (references and scripts load on demand); 'all' profile drops from ~3.1M to ~0.48M tokens
- **sync**: auto-core-pull: git hooks are the base trigger (git and python3 only); the timer is optional, generated with --print-cron for macOS and Linux, and the macOS LaunchAgent is no longer documented
- **skills**: session-commit no longer asks for assistant Co-Authored-By trailers
- **docs**: spec/ and openspec/ are a rule in every target repository: versioned, never ignored
- **docs**: SDD spec tracks guide: workflow commands, diagrams and skills involved for OpenSpec and SDD lite
- **docs**: SDD, OpenSpec and cross-repo guides are generic: placeholders instead of project names, no per-project status
- **skills**: Hub resources are project-neutral: generic `tokens` instruction and `new-web-component` prompt. The scripts of `generate-design-token-docs` and `create-token-themes` are an exception and stay project-specific
- **rules**: Target repositories integrate to main through one PR per repository (branch, CI, owner merges, branch deleted); no direct push
- **docs**: ADR-0002 accepted: skills for procedures, few agents, no approval agent
- **docs**: Branch protection guide rewritten as a basic, generic guide with optional code coverage
- **docs**: Branch protection guide covers rulesets, private package access in CI and blocked merges
- **docs**: Branch protection guide lists the repository pull request settings
- **governance**: Push approval: a new branch of an accepted task and its pull request need no approval; merging, force-push, pushing to main and remote branch deletion still do.
- **governance**: SDD lite specs go in spec/<feature>/spec.md; changelog, changeset and archive go in the implementation pull request; spec and implementation use separate pull requests.

### Fixed
- **docs**: Fixed relative links broken by the docs-by-type move: `check-docs-links.py` now maps old to new paths (the previous map was an identity), skips `origin: remote` skills by `target_path`, and only checks moved-doc paths. Regenerated the attach and sync snapshot baselines from the committed tree.
- **skills**: `wai-aria-apg` resolves relative APG links against each page's source URL (`sync_aria.py` now joins every relative `href`, not only `#` anchors), and its `SOURCE.json` hashes were updated.
- **repo**: Added `LICENSE.md` (proprietary license) and pointed the README license link at it.
- **docs**: Corrected how Orca chooses the worktree command source in `docs/guides/orca-guide.md`, and the settings path in the setup script comment.
- **docs**: Corrected where the Orca worktree setup script and bot permissions are set in `docs/guides/orca-guide.md`.
- **changelog**: `changelog add` keeps wrapped lines and the existing section order; it no longer rewrites other sections (regression tests in `tests/test_changelog.py`).
- **security**: Validated all mounted AI config paths (not only .agents/) in _check_target_npm_leaks when checking .npmignore.
- **doctor**: Doctor secret scan no longer flags task-name filename templates (sk- matched inside 'task-desc'); requires a non-alphanumeric boundary before sk-
- **skills**: Removed a stale link to a generated snapshot from playwright-cli example output
- **agents**: Added missing frontmatter (name, description) to the agents-manager agent, matching the other 29 agents
- **ci**: Prevent PR track-check parser from matching across newlines on empty Track or Spec fields
- **conform**: Conform: approval before any write, PROJECT.md with the eight sections, link rewriting relative to each file, full undo, -y bypass removed, report written to .agents/context/conform/, and context-manage and repo-conform registered in the minimal profile (PR #101 review)

## [1.0.0] - 2026-12-01

### Added
- **docs**: Organized `docs/` by type (`guides/`, `reference/`, `architecture/`, `adr/`, `product/`, `archive/`), added `docs/README.md` and per-folder `README.md` indexes, moved `cross-repo-sdd-plan.md` to `spec/cross-repo-sdd/plan.md`, added `.agents/scripts/check-docs-links.py`, and enforced `docs/` index completeness and allowed type folders in `.agents/scripts/check-document-locations.py` (Closes #78, #79, #80).
- **Initial Private Hub Architecture**: Evolved repository into `ai-frontend-core` with the global `ai-core` CLI, `register`, `cores`, `install-cli`, `attach`, `detach`, `pull`, `promote`, and `status`.
- **Zero-Leak IP Protection**: Implemented local `<git-dir>/info/exclude` isolation, the `.agents/hooks/prevent-ai-ip-leak` pre-commit guardrail, and `bootstrap-core.sh` for remote environments.
