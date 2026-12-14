# Cross-repository SDD: tokens and web components

Research, options and plan for bidirectional, AI-mediated work between a design tokens repository and a web components repository, using the two spec tracks in [sdd-spec-tracks.md](../../.agents/instructions/sdd-spec-tracks.md) and Atomic Design. It applies to any pair where one repository publishes design tokens and another publishes UI components that consume them. Names in angle brackets are placeholders: `<tokens-repo>`, `<components-repo>`, `<prefix>` (CSS custom property prefix), `<scope>` (package scope). Each repository records its own progress in its `docs/adr/`, not here.

## 1. Goal

From either repository, an agent can **get** (ask about tokens, specs, components), **create** (request a token, propose a spec, a story or a feature), **update** and **delete** (deprecate) things in the other repository, inside the software lifecycle and with the owner in control.

## 2. Research findings

### Atomic Design (Brad Frost)

- 2013: five stages, atoms, molecules, organisms, templates, pages. Pages are where the system is tested, and findings loop back to change molecules, organisms and templates.
- 2019 ("Extending Atomic Design"): design tokens are **subatomic**: not usable alone, applied to atoms, shareable across platforms. "Ions" is an outside proposal for component states; Brad finds the name useful but does not adopt it. Atomic Design is a mental model, not dogma; teams may rename or add stages. Motion, flows, localisation and testing live **adjacent** to it.
- Neither post covers multiple repositories, governance, versioning or tooling. Those come from the rest of this research.

Consequence: the repository boundary is the boundary between **subatomic** (tokens) and **atoms and up** (components). Templates and pages are Storybook compositions and consuming apps, and they are where feedback starts.

### Agent communication

- **MCP** connects one agent to tools and data. **A2A** (v1.0, Linux Foundation, 2026) connects autonomous agents as peers. Guidance for coding teams: one assistant needs MCP only; A2A is for agents that delegate across processes or machines.
- A community **cross-repo handoff** pattern uses a shared contract file as the source of truth, and warns that both repositories passing their own tests does not prove the feature works together.
- **`repository_dispatch`** lets a publish job in one repository trigger a workflow in another, for example opening a dependency update PR. Use a GitHub App token or a fine-grained token, not a classic PAT.

### Spec-driven development

- Thoughtworks Radar rates OpenSpec "Trial": lightweight, delta-based, suits existing code; persistent specs need discipline.
- Martin Fowler's analysis: spec-first and spec-anchored are real today; spec-as-source is an aspiration.
- Kiro, Spec Kit and BMAD all give small fixes a path without a spec. This matches the SDD lite track.

### Review of the findings

- Strong evidence: published packages as the contract, Issues and PRs as the channel, deltas over full specs, an owner gate.
- Weak or unverified: claims about MCP's July 2026 revision, a framework benchmark (40 to 42 of 50 tickets merged with a spec, 36 without), and anything specific to token pipelines. None of the plan depends on them.
- Gap: no source describes AI-mediated coordination between a token repository and a component repository. The plan combines general patterns.

## 3. Atomic Design mapped to the two repositories

| Atomic level | Lives in | Example | Spec track |
| :--- | :--- | :--- | :--- |
| Subatomic (tokens) | `<tokens-repo>` | `--<prefix>-button-container-background-pressed` | OpenSpec if consumers use it |
| Ions (states, statuses, variants) | Both: token names in tokens, behaviour in components | `pressed`, `disabled`, `invalid` | OpenSpec |
| Atoms | `<components-repo>` | `<prefix>-button` | OpenSpec |
| Molecules | `<components-repo>` | `<prefix>-text-field` (label, input, help) | OpenSpec |
| Organisms | `<components-repo>` | `<prefix>-card` | OpenSpec |
| Templates and pages | Storybook compositions and consuming apps | A form page story | SDD lite; findings become Issues |

A tokens repository often has its own build layers (for example base, semantic, components). Those are build dependencies, not Atomic levels.

## 4. The operations as an API

| Operation | From | Means | Carrier |
| :--- | :--- | :--- | :--- |
| GET | either | Read tokens, specs or the component API | Published package (`dist/`, `custom-elements.json`), `openspec/specs/`, `gh` read of the other repository |
| CREATE | components → tokens | Request a token or variant | Issue with label `token-request` |
| CREATE | tokens → components | Ask for a component to use a new token family | Issue with label `token-available` |
| UPDATE | either | Change a token value or name, a state, an API | Issue, then an OpenSpec `MODIFIED` delta in the owning repository |
| DELETE | tokens | Deprecate a token | OpenSpec `REMOVED` delta with Reason and Migration, deprecation for one minor version, then removal in a major |
| POST (feedback) | pages → atoms | A composition shows a gap | Issue with label `feedback`, Atomic level and screenshot |

Every write is an Issue in the **owning** repository. No agent edits the other repository's files directly. A spec is never copied across.

## 5. Options

| Option | How | Gain | Cost |
| :--- | :--- | :--- | :--- |
| **A. GitHub-native contract** | Issues and labels as the channel, packages as the contract, a hub skill `repo-bridge` wrapping `gh` for the six operations, OpenSpec or SDD lite inside each repository | Uses tools you have; full history; owner gate is a label; works with any agent | Asynchronous; relies on Issue quality |
| **B. A plus automation** | Option A, plus `repository_dispatch` from the tokens publish workflow to open a bump PR in components, and CI checks that every `var(--<prefix>-…)` used exists in the published tokens | Closes the loop with no manual step; drift is caught in CI | A GitHub App or fine-grained token to manage |
| **C. Custom MCP server** | A server exposing `get_token`, `find_component`, `request_token` over both repositories | Fast, typed queries from any agent | A service to build, host and secure; duplicates `gh` and the packages |
| **D. A2A agents per repository** | One autonomous agent per repository delegating to the other | Real-time agent-to-agent work | Heavy; needs hosting and auth; nothing here needs real time |
| **E. Shared specs store** | One repository or an OpenSpec Store for both repositories' specs | One place to read | OpenSpec Stores are beta; breaks "one truth per repository" |

## 6. Recommendation

**Option B, built in phases on A.** Defer C until queries through `gh` are too slow, and D and E until there is a concrete need.

Why: it uses the published package as the contract the research points to, keeps the owner as the gate, works with every agent the hub supports, and needs no new service. Automation is added only where it removes a manual step.

## 7. Plan

Apply the phases in order to each new pair of repositories. Record which phase a pair has reached in an ADR of each repository.

| Phase | Deliverable | Done when |
| :--- | :--- | :--- |
| 0. Foundations | `spec/`, `openspec/` and `docs/adr/` at the root of both repositories, versioned; an ADR that adopts the two spec tracks; the hub `sdd` profile attached; the components package declares the tokens package as a `peerDependency` | Committed in both repositories |
| 1. Channel | Issue forms in `.github/ISSUE_TEMPLATE/`. Tokens repository: `token-request`, `spec-change`, `feedback`. Components repository: `token-available`, `spec-change`, `feedback`. Fields: Atomic level, operation, origin, token ids or capability, reason, acceptance criteria, consumers, proposed track, breaking. Labels in both: `token-request`, `token-available`, `feedback`, `spec-change`, `accepted`, `breaking` | A test Issue in each repository has every field |
| 2. Skill | Hub skill `repo-bridge`: `get`, `create`, `update`, `deprecate`, `feedback` over `gh`. The paired repository comes from a per-repository config file; no owner or name is hard-coded. It never writes to the other repository's files | The skill opens and reads an Issue in the paired repository from an agent session |
| 3. First pilot | One small missing token, for example a missing state of one variant: `token-request` from components, OpenSpec change in tokens (`/openspec-ff-change`), publish, bump in components | Issue closed with a version and a PR in each repository |
| 4. Drift checks | CI in components: every `var(--<prefix>-…)` exists in the installed tokens package; `openspec validate --all --strict` in both | A missing token fails CI |
| 5. Automation | `repository_dispatch` from the tokens publish workflow opening a bump PR in components, authenticated with a GitHub App or a fine-grained token | A release in tokens opens a PR in components |
| 6. Review | After three cross-repository changes, check lead time and what was skipped; decide on option C | A short ADR with the decision |

Not in scope: the MCP server, A2A, OpenSpec Stores, and automated writes to Figma (keep those user-invoked).

## 8. Open decisions for the owner

1. Approve option B and the phase order.
2. Who may add `accepted`: only the owner, or also a maintainer.
3. Deprecation window for a removed token: one minor version, or a time.
4. GitHub App or fine-grained token for phase 5.

## 9. Sources

- Brad Frost, "Atomic Web Design" (2013): https://bradfrost.com/blog/post/atomic-web-design/
- Brad Frost, "Extending Atomic Design" (2019): https://bradfrost.com/blog/post/extending-atomic-design/
- A2A and MCP: https://www.augmentcode.com/guides/a2a-vs-mcp, https://dev.to/alexcloudstar/a2a-vs-mcp-in-2026-how-ai-agents-actually-talk-to-each-other-4lg5, https://kodekloud.com/blog/a2a-vs-mcp-agent-communication-protocols-explained-for-devops/
- Cross-repo handoff protocol: https://dev.to/gerodriguez/cross-repo-handoff-protocol-coordinating-ai-coding-agents-across-separate-repositories-43a3
- Repository dispatch: https://github.com/peter-evans/repository-dispatch, https://oneuptime.com/blog/post/2025-12-20-cross-repository-workflows-github-actions/view
- Thoughtworks Radar, OpenSpec and spec-driven development: https://www.thoughtworks.com/radar/tools/openspec, https://www.thoughtworks.com/radar/techniques/spec-driven-development
- Martin Fowler, SDD tools: https://www.martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html
