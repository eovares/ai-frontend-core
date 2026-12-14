# Agent Resources Catalog & Taxonomy Directory

> **Canonical Categorized Inventory of all Workspace AI Resources** (Agents, Skills, Instructions, MCP Servers, Schemas, Scripts, Hooks, Plugins, Prompts, and Governance assets).

---

## 1. Overview & Architecture

This directory serves as the centralized, human-readable catalog and domain taxonomy for all agent capabilities within `.agents/` and workspace configurations.

```
                                  .agents/ ARTIFACT REGISTRY (142 Resources)
 ┌──────────────────────────────────────────────────────────────────────────────────────────────────┐
 │                                                                                                  │
 │  🎨 Design Systems & Figma Integration  │  💻 Front End Development                              │
 │  30 Skills, 1 Inst, 1 MCP (32 assets)   │  13 Skills, 1 MCP, 1 Inst, 1 Agent (16 assets)        │
 │                                                                                                  │
 │  🧪 Web App Testing & Playwright        │  📝 Documentation & Visual Diagramming                 │
 │  6 Skills, 3 Instructions, 2 Agents,    │  13 Skills, 2 Instructions, 1 Agent (16 assets)         │
 │  2 MCPs (13 assets)                     │                                                        │
 │                                                                                                  │
 │  ⚙️ AgentOps, Governance & Workflows    │  ☁️ CI/CD, GitHub Actions & Releases                   │
 │  16 Skills, 2 Instructions, 2 Agents,   │  7 Skills (7 assets)                                   │
 │  4 Scripts, 4 Schemas, 1 MCP (29 assets)│                                                        │
 │                                                                                                  │
 │  🛡️ Security, SAST & Vulnerabilities    │  📐 Spec-Driven Dev & Architecture                     │
 │  4 Skills (4 assets)                    │  12 Skills, 1 Agent (13 assets)                        │
 │                                         │                                                        │
 │  🔌 Extensibility Points                │                                                        │
 │  3 Hooks, 5 Prompts, Plugins (.gitkeep) │                                                        │
 │                                                                                                  │
 └──────────────────────────────────────────────────────────────────────────────────────────────────┘
```

Every resource is tracked in the provenance registry [`.agents/registry.json`](../../.agents/registry.json) and classified by domain specialization and functional subcategory below.

---

## 2. Categorized Catalog

### 1. 🎨 Design Systems & Figma Integration (Design ↔ Code)
*Complete ecosystem for design tokens, component contracts, canvas manipulation, design-to-code translation, SwiftUI mirroring, 3D transforms, shaders, and UI motion.*

#### 1.1. Design Tokens & Hierarchical Spacing (Skills)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **Skill** | `cc-figma-tokens` | `.agents/skills/cc-figma-tokens/SKILL.md` | Builds and updates Figma native variable collections (Primitives & Semantic) from component-contract token definitions. |
| **Skill** | `sync-figma-token` | `.agents/skills/sync-figma-token/SKILL.md` | Token synchronization workflow between codebases, design tokens, and Figma files. |
| **Skill** | `figma-token-structure` | `.agents/skills/figma-token-structure/SKILL.md` | Defines and generates a Figma file structure (pages, variable collections, modes, styles and a per-page template) for a DTCG design token system. |
| **Skill** | `rad-spacing` | `.agents/skills/rad-spacing/SKILL.md` | Hierarchical spacing using Gestalt proximity in 8px/4px library variable increments. |
| **Skill** | `design-tokens` | `.agents/skills/design-tokens/SKILL.md` | Concepts of design tokens: anatomy, tiers, types, aliases, groups, naming rules, modes and resolvers, and the W3C DTCG spec references (drafts and 2025.10). Holds the synced spec sources (`references/`), `scripts/sync_spec.py`, `scripts/import_stable.py`, and the validator with lifecycle extension checks (`scripts/validate_tokens.py`, `scripts/test_validate_tokens.py`). |
| **Skill** | `design-tokens-workflow` | `.agents/skills/design-tokens-workflow/SKILL.md` | Procedure for adding, renaming, deprecating, and regenerating tokens and themes, maintaining the spec references, validating token and resolver files, and automatic SemVer/lifecycle management (`scripts/version_tokens.py`). |
| **Skill** | `create-token-semantics` | `.agents/skills/create-token-semantics/SKILL.md` | Defines the semantic token layer for any project, one category per chat: discovers the project conventions, analyzes options, plans decisions, drafts the block, verifies it with `scripts/verify_semantic_block.py` (optional project profile), and records it only after approval. Categories: color roles, emphasis and states, typography, space, size, radius, border width, elevation, layer, motion, opacity. References: category order, block template, naming rules, profile, worked example. |
| **Skill** | `create-token-themes` | `.agents/skills/create-token-themes/SKILL.md` | Defines, researches, analyzes, tests and documents the theme layer of a design token system for any project (modes, brand slots, runtime selection, contrast and color-vision checks, browser tests, theme docs, design-tool theme page spec), one area per chat. Verifies with `scripts/verify_theme_files.py` (optional project profile) and the repo checks; `scripts/cvd_sweep.mjs` is a color-vision review aid. References: theme areas, theme contract, color-vision and contrast, context file template, profile. |
| **Skill** | `generate-design-token-docs` | `.agents/skills/generate-design-token-docs/SKILL.md` | Exports the design tokens in `tokens/` as docs (`docs/design-system/design-tokens/`, every part) or as one HTML file in `dist/` (Foundations by default, Semantics, Components and Themes on request), renders component lifecycle badges (`v<version> · <status>`), and updates existing exports after token edits. Script: `export_design_tokens.py` with unit tests. |
| **Skill** | `verify-token-sync` | `.agents/skills/verify-token-sync/SKILL.md` | Read-only check that the component Tokens tables in `.agents/templates/components/` and the Figma Components pages match the built token values in `dist/json` (authority: `tokens/`). Reports hex differences and rows without a source. Script: `check_token_sync.py` with unit tests. |
| **Skill** | `repo-bridge` | `.agents/skills/repo-bridge/SKILL.md` | Get, create, update, deprecate and feedback between paired repositories through GitHub issues (`gh`), in the issue-form format; reads the other repository's OpenSpec specs and files. Pairs from `.github/repo-bridge.json`. Dry run by default; never adds `accepted`. Script: `repo_bridge.py` with unit tests. |
| **Skill** | `create-pull-request` | `.agents/skills/create-pull-request/SKILL.md` | Opens one pull request per repository from committed work: feature branch, push, body with linked Issue, spec change, checks and breaking changes; reports CI. Never pushes to the default branch. |
| **Skill** | `local-ci` | `.agents/skills/local-ci/SKILL.md` | Runs the run: steps of the CI workflow locally in order (dry run by default), skipping steps that need secrets, install system software, publish or push. Script local_ci.py with unit tests. |
| **Skill** | `merge-pull-request` | `.agents/skills/merge-pull-request/SKILL.md` | Merges a named pull request on the owner request after green CI, resolves conflicts, deletes the branch locally and remotely and checks the default branch. Never approves or bypasses protection. |
| **Skill** | `prune-merged-branches` | `.agents/skills/prune-merged-branches/SKILL.md` | Finds local branches already merged into the default branch (ancestry or merged pull request, including squash merges) and deletes them after confirmation. Dry run by default; skips the current, default and worktree branches. |
| **Skill** | `brand-palette-from-images` | `.agents/skills/brand-palette-from-images/SKILL.md` | Turns reference images into brand/theme color options for any design system: extracts hues, names themes in English, builds gamut-safe 50-950 scales, checks WCAG contrast and status-hue collisions, previews each theme in light and dark side by side with rich components and the full palette, and writes one file per theme (HTML, Markdown, DTCG tokens). Scripts: `extract_palette.py`, `build_theme.py`, `render_preview.py`. |
| **Skill** | `create-token-foundations` | `.agents/skills/create-token-foundations/SKILL.md` | Defines one primitive foundations category of the design token base for any project, one category per chat: discovers the project conventions, analyzes open decisions, plans, drafts the block, verifies it with `scripts/verify_foundation.py` (optional project profile), and records it only after approval. |
| **Instruction** | `tokens` | `.agents/instructions/tokens.md` | Tier, naming, component usage, and governance rules for design tokens. |

#### 1.2. Component Architecture & Code Connect (Skills)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **Skill** | `cc-figma-component` | `.agents/skills/cc-figma-component/SKILL.md` | Generates Figma component sets with full variant properties from component contract files. |
| **Skill** | `figma-generate-library` | `.agents/skills/figma-generate-library/SKILL.md` | Generates comprehensive Figma component libraries, token bindings, and Light/Dark themes. |
| **Skill** | `figma-code-connect` | `.agents/skills/figma-code-connect/SKILL.md` | Creates and maintains Figma Code Connect templates (`.figma.ts` / `.figma.js`). |
| **Skill** | `figma-design-to-code` | `.agents/skills/figma-design-to-code/SKILL.md` | Mandatory prerequisite protocol for translating Figma designs into clean production code. |
| **Skill** | `figma-create-design-system-rules` | `.agents/skills/figma-create-design-system-rules/SKILL.md` | Generates codebase-specific design system and Figma-to-code rules for the repository. |
| **Skill** | `figma-code-workflows` | `.agents/skills/figma-code-workflows/SKILL.md` | Imports HTML/code to Figma and supports standalone Code Layers and Make environments. |
| **Skill** | `atomic-and-subatomic-design` | `.agents/skills/atomic-and-subatomic-design/SKILL.md` | Hierarchical UI component methodology (Atomic Design Ch. 2), subatomic design tokens, and Chris Cid's Ions property layer. |

#### 1.3. Screen Layouts, Specs & Diagramming (Skills)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **Skill** | `figma-generate-design` | `.agents/skills/figma-generate-design/SKILL.md` | Assembles full pages, views, dialogs, and layouts in Figma from specs or code. |
| **Skill** | `apply-design-system` | `.agents/skills/apply-design-system/SKILL.md` | Reviews existing canvas designs and maps loose elements to design system components. |
| **Skill** | `figma-create-new-file` | `.agents/skills/figma-create-new-file/SKILL.md` | Guided workflow for initializing new Figma Design, FigJam, or Slides files. |
| **Skill** | `figma-generate-diagram` | `.agents/skills/figma-generate-diagram/SKILL.md` | Generates technical diagrams (flowchart, sequence, ERD, state machines) in FigJam/Mermaid. |
| **Skill** | `figma-spec` | `.agents/skills/figma-spec/SKILL.md` | Creates and edits PRDs, RFCs, and engineering specifications inside Figma. |

#### 1.4. Multi-Canvas Workspaces: FigJam & Slides (Skills)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **Skill** | `figma-use-figjam` | `.agents/skills/figma-use-figjam/SKILL.md` | FigJam canvas automation, sticky notes, connectors, and whiteboard actions. |
| **Skill** | `figma-use-slides` | `.agents/skills/figma-use-slides/SKILL.md` | Figma Slides automation, slide generation, and presentation layouts. |

#### 1.5. Advanced Graphics: 3D, Shaders, Motion & SwiftUI (Skills)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **Skill** | `figma-3d-transforms` | `.agents/skills/figma-3d-transforms/SKILL.md` | Adds depth, perspective, z-axis rotation, tilt, isometric views, and parallax effects. |
| **Skill** | `figma-shaders` | `.agents/skills/figma-shaders/SKILL.md` | Authors custom shader fills, procedural shader effects, and GPU visuals in Figma. |
| **Skill** | `figma-use-motion` | `.agents/skills/figma-use-motion/SKILL.md` | Canvas animation authoring via manual keyframes, easing curves, and timeline durations. |
| **Skill** | `figma-implement-motion` | `.agents/skills/figma-implement-motion/SKILL.md` | Translates Figma motion and micro-interactions into production code (CSS/Web Animations). |
| **Skill** | `figma-swiftui` | `.agents/skills/figma-swiftui/SKILL.md` | Bi-directional Figma ↔ SwiftUI translation for native iOS and macOS application development. |

#### 1.6. Canvas Automation & Generative Plugins (Skills)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **Skill** | `figma-use` | `.agents/skills/figma-use/SKILL.md` | Low-level script executor for Figma Plugin API (nodes, auto-layout, fills, bindings). |
| **Skill** | `figma-generative-plugins` | `.agents/skills/figma-generative-plugins/SKILL.md` | Authors, modifies, and debugs reusable generative Figma plugins. |

#### 1.7. Design System Auditing & Drift Resolution (Skills)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **Skill** | `audit-design-system` | `.agents/skills/audit-design-system/SKILL.md` | Audits Figma screens or components for drift, missing shared components, and unbound tokens. |
| **Skill** | `fix-design-system-finding` | `.agents/skills/fix-design-system-finding/SKILL.md` | Resolves specific audit findings (unbound tokens, raw colors, component detachments). |
| **Skill** | `design-system-auditor` | `.agents/skills/design-system-auditor/SKILL.md` | Audits color, focus ring, spacing, and motion design tokens for accessibility before reaching UI. |
| **Skill** | `kb-design-system` | `.agents/skills/kb-design-system/SKILL.md` | Token reference data: Computes contrast (AA/AAA), validates focus rings (WCAG 2.4.13), and touch targets. |

#### 1.8. Model Context Protocol Tools (MCP)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **MCP** | `figma` | `.agents/mcp.json` (`https://mcp.figma.com/mcp`) | Official Figma remote MCP server providing design context, canvas inspection, and Code Connect. |

---

### 2. 💻 Front End Development
*Modern web platform standards, distinctive user interface aesthetics, and browser runtime capabilities.*

#### 2.1. Web Standards, Modern APIs & Accessibility (Skills & Instructions)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **Skill** | `modern-web-guidance` | `.agents/skills/modern-web-guidance/SKILL.md` | Search tool and guidelines for modern HTML/CSS/JS APIs (dialogs, popovers, container queries, view transitions, a11y). |
| **Skill** | `web-component-specialist` | `.agents/skills/web-component-specialist/SKILL.md` | Custom elements and shadow DOM accessibility (ElementInternals, cross-shadow ARIA, delegatesFocus, slots). |
| **Skill** | `lit-web-components` | `.agents/skills/lit-web-components/SKILL.md` | Builds, reviews, and refactors Lit 3 web components in TypeScript (LitElement, reactive properties, templates, directives, controllers, context, task, signals, tooling). |
| **Instruction** | `web-components` | `.agents/instructions/web-components.md` | Workspace conventions and standards for Lit 3 and Web Components. |
| **Instruction** | `web-components-memory` | `.agents/instructions/web-components-memory.md` | Active project lessons learned for the `web-components` domain (append-only memory). |
| **Skill** | `i18n-accessibility` | `.agents/skills/i18n-accessibility/SKILL.md` | Right-to-left (RTL) layout, lang attributes, bidi text isolation, and icon mirroring accessibility. |

#### 2.2. Aesthetic Direction & Visual UI Design (Skills)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **Skill** | `frontend-design` | `.agents/skills/frontend-design/SKILL.md` | Guidance for intentional, distinctive visual design, typography, and anti-generic UI aesthetics. |
| **Skill** | `web-artifacts-builder` | `.agents/skills/web-artifacts-builder/SKILL.md` | Bundled toolkit (`init-artifact.sh`, `bundle-artifact.sh`) for multi-component React, Tailwind CSS, and shadcn/ui HTML artifacts. |
| **Instruction** | `tailwind-v4-vite` | `.agents/instructions/tailwind-v4-vite.md` | Modern Tailwind CSS v4 + Vite styling and configuration conventions. |
| **Instruction** | `html-css-style-color-guide` | `.agents/instructions/html-css-style-color-guide.md` | Clean HTML/CSS styling, layout, and color usage guidelines. |
| **Agent** | `expert-react-frontend-engineer.md` | `.agents/agents/expert-react-frontend-engineer.md` | Expert React 19 frontend engineer persona for modern hooks, Server Components, Actions, TypeScript, and performance. |
| **Agent** | `react19-auditor.md` | `.agents/agents/react19-auditor.md` | Deep-scan specialist identifying React 19 breaking changes and deprecated patterns across codebases. |
| **Skill** | `react19-source-patterns` | `.agents/skills/react19-source-patterns/SKILL.md` | React 19 source-file migration patterns (APIs, refs, context updates). |
| **Skill** | `react19-test-patterns` | `.agents/skills/react19-test-patterns/SKILL.md` | React 19 test migration patterns (`act()` imports, `Simulate` removal, StrictMode). |
| **Skill** | `react-container-presentation-component` | `.agents/skills/react-container-presentation-component/SKILL.md` | Scaffolds React components using the Container/Presentation pattern with TypeScript, Storybook, and SCSS. |
| **Skill** | `building-components` | `.agents/skills/building-components/SKILL.md` | Vercel `components.build` upstream: guide for accessible, composable UI components (APIs, design tokens, styling, state, docs, npm/registry publishing). Includes 14 reference files loaded on demand. |
| **Skill** | `autoship` | `.agents/skills/autoship/SKILL.md` | Upstream `vercel-labs/autoship`: changeset-based releases with AI-generated descriptions, version bumps and npm publishing. |
| **Skill** | `ucp` | `.agents/skills/ucp/SKILL.md` | Upstream `vercel-labs/agentic-commerce-skills` (`ucp`): Universal Commerce Protocol skill. |
| **Skill** | `workflow` | `.agents/skills/workflow/SKILL.md` | Upstream `vercel/workflow`: creates durable, resumable workflows with the Workflow SDK. |
| **Skill** | `workflow-init` | `.agents/skills/workflow-init/SKILL.md` | Upstream `vercel/workflow`: installs and configures the Workflow SDK in Next.js, Express and similar apps. |
| **Skill** | `migrating-to-workflow-sdk` | `.agents/skills/migrating-to-workflow-sdk/SKILL.md` | Upstream `vercel/workflow`: migrates Temporal, Inngest, Trigger.dev and AWS Step Functions workflows to the Workflow SDK. |
| **Skill** | `migrating-workflow-v4-to-v5` | `.agents/skills/migrating-workflow-v4-to-v5/SKILL.md` | Upstream `vercel/workflow`: migrates Workflow SDK v4 code to v5. |
| **Skill** | `migrating-world-v4-to-v5` | `.agents/skills/migrating-world-v4-to-v5/SKILL.md` | Upstream `vercel/workflow`: migrates Workflow SDK World v4 setups to v5. |
| **Skill** | `internal-dev-workbench` | `.agents/skills/internal-dev-workbench/SKILL.md` | Upstream `vercel/workflow`: portless + tmux dev sessions with isolated per-worktree URLs. Internal to that repo. |
| **Skill** | `web-guidelines` | `.agents/skills/web-guidelines/SKILL.md` | Upstream `vercel/workflow`: rules for the observability UI in `packages/web` and `packages/web-shared`. Internal to that repo. |
| **Skill** | `lat-md` | `.agents/skills/lat-md/SKILL.md` | Upstream `vercel/workflow`: repo-internal `.agents` skill. Internal to that repo. |
| **Skill** | `add-function-examples` | `.agents/skills/add-function-examples/SKILL.md` | Upstream `vercel/ai`: guide for adding AI function examples that test features against real provider APIs. |
| **Skill** | `add-guideline` | `.agents/skills/add-guideline/SKILL.md` | Upstream `vercel/ai`: adding or changing repository guidelines and verifiers under `.agents`. |
| **Skill** | `add-harness-package` | `.agents/skills/add-harness-package/SKILL.md` | Upstream `vercel/ai`: adding `@ai-sdk/harness-<name>` packages that adapt a coding-agent runtime to HarnessV1. |
| **Skill** | `add-provider-package` | `.agents/skills/add-provider-package/SKILL.md` | Upstream `vercel/ai`: adding first-party AI provider packages under `packages/`. |
| **Skill** | `adr-skill` | `.agents/skills/adr-skill/SKILL.md` | Upstream `vercel/ai`: creates, updates and consults Architecture Decision Records. |
| **Skill** | `ai-sdk` | `.agents/skills/ai-sdk/SKILL.md` | Upstream `vercel/ai`: answers AI SDK questions and helps build AI-powered features. |
| **Skill** | `capture-api-response-test-fixture` | `.agents/skills/capture-api-response-test-fixture/SKILL.md` | Upstream `vercel/ai`: captures API responses as test fixtures. Contains hardcoded example model IDs (neutrality audit error). |
| **Skill** | `develop-ai-functions-example` | `.agents/skills/develop-ai-functions-example/SKILL.md` | Upstream `vercel/ai`: develops and runs AI function examples under `examples/ai-functions/src`. Contains a hardcoded example model ID (neutrality audit error). |
| **Skill** | `list-npm-package-content` | `.agents/skills/list-npm-package-content/SKILL.md` | Upstream `vercel/ai`: lists the contents of an npm tarball before publishing. |
| **Skill** | `major-version-mode` | `.agents/skills/major-version-mode/SKILL.md` | Upstream `vercel/ai`: context for the next AI SDK major release. Only when explicitly invoked. |
| **Skill** | `migrate-ai-sdk-v6-to-v7` | `.agents/skills/migrate-ai-sdk-v6-to-v7/SKILL.md` | Upstream `vercel/ai`: migrates applications from AI SDK 6.x to 7.0. |
| **Skill** | `update-harness-dependencies` | `.agents/skills/update-harness-dependencies/SKILL.md` | Upstream `vercel/ai`: updates the primary SDK dependencies of harness packages. |
| **Skill** | `update-provider-models` | `.agents/skills/update-provider-models/SKILL.md` | Upstream `vercel/ai`: adds or removes model IDs for AI SDK providers. Contains hardcoded example model IDs (neutrality audit error). |
| **Skill** | `agent-browser` | `.agents/skills/agent-browser/SKILL.md` | Browser automation CLI for AI agents: navigate, fill forms, click, screenshot, extract data and test web apps. agent-browser upstream. |
| **Skill** | `agent-browser-core` | `.agents/skills/agent-browser-core/SKILL.md` | agent-browser upstream: core usage guide (snapshot-and-ref workflow, interaction, extraction, tabs, auth, parallel sessions). Heavy: long reference. |
| **Skill** | `agent-browser-vercel` | `.agents/skills/agent-browser-vercel/SKILL.md` | agent-browser upstream: testing Vercel deployments behind Deployment Protection or feature-flag variants. |
| **Skill** | `agent-browser-vercel-sandbox` | `.agents/skills/agent-browser-vercel-sandbox/SKILL.md` | agent-browser upstream: agent-browser and Chrome inside Vercel Sandbox microVMs. Distinct from `vercel-sandbox` (vercel/sandbox). |
| **Skill** | `vercel-cli` | `.agents/skills/vercel-cli/SKILL.md` | Vercel upstream (`vercel/vercel`): guides deployments, configuration and troubleshooting with the Vercel CLI. |
| **Skill** | `cli-ux` | `.agents/skills/cli-ux/SKILL.md` | Vercel upstream (`vercel/vercel`, `packages/cli`): CLI design standard for commands, prompts, output, errors and agent/CI behavior. |
| **Skill** | `fix-vi-flaky-test` | `.agents/skills/fix-vi-flaky-test/SKILL.md` | Vercel upstream (`vercel/vercel`): sets up the sandbox for internal tests and fixes one flaky test. Internal to that repo's automations. |
| **Skill** | `author-labels` | `.agents/skills/author-labels/SKILL.md` | Vercel upstream (`vercel/vercel`): decides which author label a pull request gets. Internal to that repo's automations. |
| **Skill** | `agent-browser-webmcp-gen` | `.agents/skills/agent-browser-webmcp-gen/SKILL.md` | agent-browser upstream: builds and validates experimental WebMCP page tools (`webmcp.init.js`). |
| **Skill** | `agent-browser-agentcore` | `.agents/skills/agent-browser-agentcore/SKILL.md` | agent-browser upstream: running agent-browser on AWS Bedrock AgentCore cloud browsers. |
| **Skill** | `agent-browser-poppy` | `.agents/skills/agent-browser-poppy/SKILL.md` | agent-browser upstream: joining a controlled browser to a Personal Agent Protocol session (`poppy join`). |
| **Skill** | `agent-browser-slack` | `.agents/skills/agent-browser-slack/SKILL.md` | agent-browser upstream: Slack unreads, messages and conversation search through the browser. |
| **Skill** | `agent-browser-electron` | `.agents/skills/agent-browser-electron/SKILL.md` | agent-browser upstream: automating Electron desktop apps (VS Code, Slack, Discord, Figma, Notion, Spotify). |
| **Skill** | `agent-browser-derive-client` | `.agents/skills/agent-browser-derive-client/SKILL.md` | agent-browser upstream: deriving a client from browser automation runs. |
| **Skill** | `agent-browser-dogfood` | `.agents/skills/agent-browser-dogfood/SKILL.md` | agent-browser upstream: exploratory testing, QA and bug hunts on web apps. |
| **Skill** | `agent-browser-modern-web-guidance` | `.agents/skills/agent-browser-modern-web-guidance/SKILL.md` | agent-browser upstream: modern web guidance variant. Distinct from `modern-web-guidance` (GoogleChrome). |
| **Skill** | `agent-browser-technical-writer` | `.agents/skills/agent-browser-technical-writer/SKILL.md` | agent-browser upstream: technical writing skill from the repo's own `.agents/skills`. |
| **Skill** | `react-audit-grep-patterns` | `.agents/skills/react-audit-grep-patterns/SKILL.md` | Verified grep scan command library for auditing React codebases before React 18/19 upgrades. |
| **Skill** | `react18-lifecycle-patterns` | `.agents/skills/react18-lifecycle-patterns/SKILL.md` | Migration patterns for unsafe React class component lifecycle methods. |
| **Skill** | `react18-enzyme-to-rtl` | `.agents/skills/react18-enzyme-to-rtl/SKILL.md` | Behavior-driven Enzyme-to-React Testing Library migration patterns for React 18+. |
| **Skill** | `react18-legacy-context` | `.agents/skills/react18-legacy-context/SKILL.md` | Migration patterns from React legacy context API (`contextTypes`) to modern `createContext`. |
| **Agent** | `react19-migrator.md` | `.agents/agents/react19-migrator.md` | Source-code migration agent rewriting deprecated React patterns to React 19 APIs. |
| **Agent** | `react19-test-guardian.md` | `.agents/agents/react19-test-guardian.md` | Test suite migration and verification agent for React 19 compatibility. |
| **Agent** | `react19-dep-surgeon.md` | `.agents/agents/react19-dep-surgeon.md` | Dependency upgrade specialist resolving React 19 peer dependency conflicts. |
| **Agent** | `frontend-performance-investigator.md` | `.agents/agents/frontend-performance-investigator.md` | Runtime web-performance specialist diagnosing Core Web Vitals, layout shifts, and long tasks. |

#### 2.3. Browser Extensions & Manifest V3 Engineering (Skills)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **Skill** | `chrome-extensions` | `.agents/skills/chrome-extensions/SKILL.md` | End-to-end authoring, architecture, debugging, and store publication for Chrome Extensions (Manifest V3). |

#### 2.4. Web Accessibility & WCAG 2.2 Standards (Instructions & Agents)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **Agent** | `accessibility.md` | `.agents/agents/accessibility.md` | Lead accessibility orchestrator coordinating design tokens, specialized domain skills (ARIA, modals, keyboard, forms, tables, charts, i18n), CI gating, Playwright/axe tests, and runtime audits. |
| **Instruction** | `a11y` | `.agents/instructions/a11y.md` | Comprehensive WCAG 2.2 AA accessibility standards, 38+ anti-patterns, legal compliance (EAA, ADA), and framework-specific patterns. |

#### 2.5. Model Context Protocol Language Intelligence (MCP)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **MCP** | `storybook` | `.agents/mcp.json` (`http://localhost:6006/mcp`) | Official Storybook MCP server (`@storybook/addon-mcp`) exposing local component APIs, stories, docs, and Vitest/a11y testing. |

#### 2.6. Specialized Web Accessibility Engineering (Skills)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **Skill** | `modal-specialist` | `.agents/skills/modal-specialist/SKILL.md` | Dialogs, drawers, popovers, and overlays: focus trap, return focus, and dismissal patterns. |
| **Skill** | `keyboard-navigator` | `.agents/skills/keyboard-navigator/SKILL.md` | Tab order, focus management, keyboard shortcuts, skip links, and focus indicator visibility. |
| **Skill** | `aria-specialist` | `.agents/skills/aria-specialist/SKILL.md` | ARIA roles, states, and properties for custom widgets, dynamic landmarks, and accessible names. |
| **Skill** | `wai-aria-apg` | `.agents/skills/wai-aria-apg/SKILL.md` | Authoritative W3C WAI-ARIA 1.2 (default), WAI-ARIA 1.3 (draft support), and APG reference (`references/patterns/*.md`, `references/practices/*.md`, `scripts/sync_aria.py`). |
| **Skill** | `forms-specialist` | `.agents/skills/forms-specialist/SKILL.md` | Form labels, validation, accessible error announcements, multi-step wizards, and autocomplete. |
| **Skill** | `tables-data-specialist` | `.agents/skills/tables-data-specialist/SKILL.md` | Data tables and grids: semantic headers, scope, captions, column sorting, and responsive tables. |
| **Skill** | `data-visualization-accessibility` | `.agents/skills/data-visualization-accessibility/SKILL.md` | Charts, graphs, and dashboards: SVG ARIA, table alternatives, CVD-safe palettes, and keyboard navigation. |
| **Skill** | `vercel-react-best-practices` | `.agents/skills/vercel-react-best-practices/SKILL.md` | Vercel upstream: React and Next.js performance guidelines for writing, reviewing and refactoring components, data fetching and bundles. Heavy: large context footprint. |
| **Skill** | `vercel-composition-patterns` | `.agents/skills/vercel-composition-patterns/SKILL.md` | Vercel upstream: React composition patterns (compound components, context, avoiding boolean prop proliferation) for scalable component APIs. |
| **Skill** | `vercel-react-view-transitions` | `.agents/skills/vercel-react-view-transitions/SKILL.md` | Vercel upstream: React View Transition API guidance (`ViewTransition`, transition types, shared-element and route animations). Heavy: large context footprint. |
| **Skill** | `vercel-react-native-skills` | `.agents/skills/vercel-react-native-skills/SKILL.md` | Vercel upstream: React Native and Expo best practices for performant lists, animations and native modules. Heavy: large context footprint. |
| **Skill** | `web-design-guidelines` | `.agents/skills/web-design-guidelines/SKILL.md` | Vercel upstream: reviews UI code against Web Interface Guidelines (accessibility, UX, best practices). |
| **Skill** | `ci-accessibility` | `.agents/skills/ci-accessibility/SKILL.md` | CI/CD automated accessibility pipelines: axe-core baselines, SARIF reports, and regression PR gating. |

---

### 3. 🧪 Web App Testing, Playwright & Browser QA
*Comprehensive browser automation, Playwright end-to-end test generation, website exploration, test gap audits, and runtime regression diagnostics.*

#### 3.1. E2E Automation, Exploration & Test Generation (Agents & Skills)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **Agent** | `playwright-tester.md` | `.agents/agents/playwright-tester.md` | Interactive browser QA and website testing agent powered by Playwright MCP (cross-agent neutralized). |
| **Skill** | `playwright-cli` | `.agents/skills/playwright-cli/SKILL.md` | Token-efficient browser automation CLI workflows, web testing, snapshots, and session management. |
| **Skill** | `playwright-generate-test` | `.agents/skills/playwright-generate-test/SKILL.md` | Generates Playwright end-to-end tests based on user scenarios via Playwright MCP. |
| **Skill** | `playwright-explore-website` | `.agents/skills/playwright-explore-website/SKILL.md` | Explores live websites and interactive workflows to discover edge cases using Playwright MCP. |
| **Skill** | `playwright-automation-fill-in-form` | `.agents/skills/playwright-automation-fill-in-form/SKILL.md` | Automates web form filling and validation workflows via Playwright MCP. |
| **Skill** | `webapp-testing` | `.agents/skills/webapp-testing/SKILL.md` | Local web application testing toolkit with `with_server.py` helper and Playwright verification workflows. |
| **Agent** | `quality-playbook.md` | `.agents/agents/quality-playbook.md` | Multi-phase quality engineering audit orchestrator (explore, generate, review, audit, reconcile, verify). |
| **Agent** | `qa-subagent.md` | `.agents/agents/qa-subagent.md` | Meticulous QA specialist for test planning, bug hunting, and edge-case verification. |
| **Skill** | `kb-playwright-testing` | `.agents/skills/kb-playwright-testing/SKILL.md` | Reference data for Playwright accessibility testing with @axe-core/playwright, keyboard scans, and a11y trees. |
| **Skill** | `test-gap-audit` | `.agents/skills/test-gap-audit/SKILL.md` | Maps source files against tests using import scanning (`scripts/coverage_map.py`) to uncover genuine test coverage gaps. |
| **Skill** | `chrome-devtools` | `.agents/skills/chrome-devtools/SKILL.md` | Browser automation, visual inspection, console/network debugging, and performance tracing via Chrome DevTools MCP. |

#### 3.2. Model Context Protocol Browser Engine (MCP)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **MCP** | `playwright` | `.agents/mcp.json` (`@playwright/mcp@latest`) | Official Playwright MCP server for browser automation, web testing, and accessibility snapshot workflows. Guide: [playwright-mcp-guide.md](../guides/playwright-mcp-guide.md). |
| **MCP** | `chrome-devtools` | `.agents/mcp.json` (`chrome-devtools-mcp@latest`) | Official Chrome DevTools MCP server for live Chrome browser inspection, debugging, console/network analysis, and performance profiling via CDP. Guide: [chrome-devtools-mcp-guide.md](../guides/chrome-devtools-mcp-guide.md). |

#### 3.3. Test Engineering Standards & Specifications (Instructions)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **Instruction** | `playwright-typescript.md` | `.agents/instructions/playwright-typescript.md` | Playwright TypeScript test generation rules, robust locators, and assertions (`applyTo: '**/tests/**/*.ts'`). |
| **Instruction** | `nodejs-javascript-vitest.md` | `.agents/instructions/nodejs-javascript-vitest.md` | Guidelines for Node.js and JavaScript development with Vitest unit/integration testing (`applyTo: '**/*.js, **/*.mjs, **/*.cjs'`). |
| **Instruction** | `qa-engineering-best-practices.md` | `.agents/instructions/qa-engineering-best-practices.md` | Comprehensive QA engineering best practices covering test strategy, test pyramid, assertions, and bug reporting. |

#### 3.4. Runtime Regression & Diagnostic Specialists (Agents)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **Agent** | `devtools-regression-investigator.md` | `.agents/agents/devtools-regression-investigator.md` | Browser regression specialist diagnosing broken flows, failed submissions, and root causes via Chrome DevTools. |

#### 3.5. Runtime Accessibility Testing (Agents)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **Agent** | `accessibility-runtime-tester.md` | `.agents/agents/accessibility-runtime-tester.md` | Runtime accessibility specialist for keyboard flows, focus management, dialog behavior, and evidence-backed WCAG validation. |

---

### 4. 📝 Documentation, Technical Writing & Visual Diagramming
*Technical documentation architecture, Markdown accessibility standards, Architectural Decision Records (ADRs), codebase onboarding, and visual diagramming.*

#### 4.1. Technical Documentation Frameworks & Architectural Records (Skills)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **Skill** | `documentation-writer` | `.agents/skills/documentation-writer/SKILL.md` | Diátaxis documentation authoring framework (Tutorials, How-Tos, Technical References, Concept Explanations). |
| **Skill** | `docs-sync-audit` | `.agents/skills/docs-sync-audit/SKILL.md` | Read-only documentation drift auditor checking code implementation vs. documentation claims. |
| **Skill** | `create-readme` | `.agents/skills/create-readme/SKILL.md` | Scaffolds comprehensive, standardized project `README.md` documents. |
| **Skill** | `writing-guidelines` | `.agents/skills/writing-guidelines/SKILL.md` | Vercel upstream: reviews docs and prose against the Writing Guidelines (style, voice and tone). |
| **Skill** | `create-architectural-decision-record` | `.agents/skills/create-architectural-decision-record/SKILL.md` | Creates Architectural Decision Record (ADR) documents for AI-optimized architecture decision documentation. |
| **Skill** | `acquire-codebase-knowledge` | `.agents/skills/acquire-codebase-knowledge/SKILL.md` | Maps, documents, and onboards into an existing codebase with multi-language scanner (`scripts/scan.py`) and templates. |

#### 4.2. Visual Diagramming & Document Review (Skills)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **Skill** | `excalidraw-diagram-generator` | `.agents/skills/excalidraw-diagram-generator/SKILL.md` | Generates visual Excalidraw diagrams (.excalidraw JSON) from natural language descriptions for flowcharts, mind maps, and DFDs. |
| **Skill** | `eyeball` | `.agents/skills/eyeball/SKILL.md` | Visual document review skill generating inline screenshots from PDFs, DOCX, PPTX, and HTML (`tools/eyeball.py`). |
| **Skill** | `plantuml-ascii` | `.agents/skills/plantuml-ascii/SKILL.md` | Generates terminal- and PR-friendly ASCII/Unicode art diagrams using PlantUML text mode. |
| **Instruction** | `draw-io` | `.agents/instructions/draw-io.md` | Guidelines for authoring Draw.io architecture and system diagrams. |
| **Instruction** | `update-docs-on-code-change` | `.agents/instructions/update-docs-on-code-change.md` | Rules for keeping project documentation synchronized whenever code or interfaces change. |

#### 4.3. LLM Context Standards: llms.txt (Skills)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **Skill** | `create-llms` | `.agents/skills/create-llms/SKILL.md` | Generates standardized `llms.txt` and `llms-full.txt` files compliant with the llmstxt.org specification. |
| **Skill** | `update-llms` | `.agents/skills/update-llms/SKILL.md` | Keeps `llms.txt` synchronized with ongoing repository, specification, and documentation changes. |

#### 4.4. Markdown Syntax & Accessibility Standards (Instructions)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **Instruction** | `markdown-gfm.md` | `.agents/instructions/markdown-gfm.md` | GitHub-Flavored Markdown syntax rules, callout alerts, tables, and Mermaid diagram constraints. |
| **Instruction** | `markdown-accessibility.md` | `.agents/instructions/markdown-accessibility.md` | Markdown accessibility standards adhering to WCAG and GitHub's 5 best practices. |

#### 4.5. Documentation Quality & Accessibility Specialists (Agents)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **Agent** | `markdown-accessibility-assistant.md` | `.agents/agents/markdown-accessibility-assistant.md` | Specialized persona for auditing and improving accessibility across Markdown documentation. |

#### 4.6. Prose Clarity, Humanization & AI-Pattern Auditing (Skills)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **Skill** | `humanizer` | `.agents/skills/humanizer/SKILL.md` | Rewrites AI-sounding prose so it reads like a human writer without altering the underlying meaning. |
| **Skill** | `writing-clearly-and-concisely` | `.agents/skills/writing-clearly-and-concisely/SKILL.md` | Applies William Strunk Jr.'s *The Elements of Style* rules and AI-tell avoidance when drafting clear, concise prose for human readers. |
| **Skill** | `avoid-ai-writing` | `.agents/skills/avoid-ai-writing/SKILL.md` | Audits and flags AI writing patterns ("AI-isms") via deterministic JS detectors (`scripts/detect.js`, `scripts/check-style.js`); primarily used here in **detect-only / audit-before-rewriting** mode without automatic rewriting. |
| **Skill** | `communication-coach` | `.agents/skills/communication-coach/SKILL.md` | Analyzes conversations and drafts natural, tactful messages in the user's voice (defaulting drafts to US English while keeping explanations in the user's language). |

---

### 5. ⚙️ AgentOps, Governance & Developer Workflows
*Core infrastructure, lifecycle custodians, prompt optimization, AI safety guardrails, code review, Git workflows, and formatting standards.*

#### 5.1. Resource Architecture & Lifecycle Custodians (Agents & Skills)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **Agent** | `pr-reviewer.md` | `.agents/agents/pr-reviewer.md` | Read-only reviewer for one pull request: reads the diff, CI logs and repo rules and reports findings by severity. Never edits, approves, comments or merges (ADR-0002). |
| **Agent** | `agents-manager.md` | `.agents/agents/agents-manager.md` | Custodian agent for resource lifecycle: discovery, import, neutralization, verification, and MCP management. |
| **Agent** | `repo-sync-watchdog.md` | `.agents/agents/repo-sync-watchdog.md` | Proactive drift, profile-gap, and IP-safety watchdog operating agentically with confirmation (or manual fallback) for `ai-core pull` and `profile add\|remove`. |
| **Agent** | `core-sync-runner.md` | `.agents/agents/core-sync-runner.md` | Minimal runner for `auto-core-pull`: executes one script and reports; intended for the lowest-cost model tier. |
| **Agent** | `auto-commit-runner.md` | `.agents/agents/auto-commit-runner.md` | Minimal runner for `auto-commit`: checks, verifies, stages surgically, and commits locally on the lowest-cost model tier. |
| **Agent** | `context-sync-agent.md` | `.agents/agents/context-sync-agent.md` | Proactive bidirectional context synchronization agent keeping `docs/adr/`, `.agents/context/`, local `AGENTS.md`, and assistant memory/context stores synchronized across all AI tools. |
| **Skill** | `auto-core-pull` | `.agents/skills/auto-core-pull/SKILL.md` | Hub-only, deterministic (LLM-free) drift detector that runs `ai-core pull` on attached repos whose recorded `hub_commit` is behind the hub HEAD; optional `--git-pull` (ff-only), launchd/cron generators, and lock file. Triggered by `.husky/post-commit` and `.husky/post-merge` (git and python3 only). An optional cron timer (`--print-cron`, macOS and Linux) covers remote changes. |
| **Skill** | `auto-commit` | `.agents/skills/auto-commit/SKILL.md` | Deterministic, IP-safe Conventional Commit workflow (`scripts/auto_commit.py`) for any repository; supports `--check`, `--dry-run`, surgical staging, and project test checks. |
| **Skill** | `session-commit` | `.agents/skills/session-commit/SKILL.md` | Commits, in logical batches and immediately, only the files edited in the current session (via `auto-commit --only`). Vendor-neutral; never pushes. |
| **Skill** | `context-sync` | `.agents/skills/context-sync/SKILL.md` | Bidirectionally synchronizes project decisions (`docs/adr/`), local AI context (`.agents/context/`), local `AGENTS.md` links, and vendor memory/context files across all AI assistants. |
| **Skill** | `context-manage` | `.agents/skills/context-manage/SKILL.md` | Open, close, and audit local context topics under `.agents/context/` (`README.md`, `environment.md`, `handoff.md`, `archive/<yyyy-mm>/`). |
| **Skill** | `repo-conform` | `.agents/skills/repo-conform/SKILL.md` | Conform an existing repository to governance rules (`AGENTS.md` to `PROJECT.md`, `.agents/context/`, and `docs/`) with report mode, per-file approval, and undo manifest. |
| **Skill** | `manage-agent-resources` | `.agents/skills/manage-agent-resources/SKILL.md` | Universal toolkit for discovering, scaffolding, verifying, updating, and exporting `.agents/` assets. |
| **Skill** | `audit-skill` | `.agents/skills/audit-skill/SKILL.md` | Audits existing and new AI Agent Skills against agentskills.io specification, description quality, and Cross-Agent Neutrality. |
| **Skill** | `create-agentsmd` | `.agents/skills/create-agentsmd/SKILL.md` | Generates a standardized AGENTS.md file for a repository adhering to the open format standard. |
| **Skill** | `mcp-builder` | `.agents/skills/mcp-builder/SKILL.md` | Guide and evaluation scripts for building MCP (Model Context Protocol) servers in TypeScript/Node or Python. |
| **Skill** | `typescript-mcp-server-generator` | `.agents/skills/typescript-mcp-server-generator/SKILL.md` | Scaffolds TypeScript/Node MCP servers with MCP SDK 2.x, Vitest tests, and client configs. |
| **Skill** | `mcp-release-qa` | `.agents/skills/mcp-release-qa/SKILL.md` | Pre-release protocol QA for MCP servers exercising real sessions, runtime capabilities, and failure paths. |
| **Skill** | `mcp-security-audit` | `.agents/skills/mcp-security-audit/SKILL.md` | Security audit workflow for MCP servers, tools, inputs, and transport boundaries. |
| **Skill** | `codebase-memory-mcp` | `.agents/skills/codebase-memory-mcp/SKILL.md` | Architecture mapping, symbol relationships, caller/callee tracing, and data-flow discovery in large codebases. |
| **Instruction** | `typescript-mcp-server` | `.agents/instructions/typescript-mcp-server.md` | Best-practice engineering guidelines for building MCP servers in TypeScript. |
| **Instruction** | `ai-prompt-engineering-safety-best-practices` | `.agents/instructions/ai-prompt-engineering-safety-best-practices.md` | Prompt engineering and AI safety best practices for LLM-powered workflows. |
| **Instruction** | `agents` | `.agents/instructions/agents.md` | Standards and best practices for authoring and structuring specialized AI agents. |
| **Instruction** | `agent-skills` | `.agents/instructions/agent-skills.md` | Authoring conventions and quality standards for portable Agent Skills. |
| **Instruction** | `object-calisthenics` | `.agents/instructions/object-calisthenics.md` | Object Calisthenics rules for clean, cohesive, low-complexity code. |
| **Instruction** | `oop-design-patterns` | `.agents/instructions/oop-design-patterns.md` | Object-oriented design patterns and clean architecture principles. |
| **Skill** | `refactor-method-complexity-reduce` | `.agents/skills/refactor-method-complexity-reduce/SKILL.md` | Guided method refactoring to reduce cognitive complexity by extracting cohesive helpers. |
| **Skill** | `agent-owasp-compliance` | `.agents/skills/agent-owasp-compliance/SKILL.md` | Evaluates AI agent codebases against the OWASP Agentic Security Initiative (ASI) Top 10 risks. |
| **Skill** | `agentic-eval` | `.agents/skills/agentic-eval/SKILL.md` | Evaluation, self-critique, and LLM-as-judge patterns for improving AI agent outputs. |
| **Skill** | `verify-agent-action` | `.agents/skills/verify-agent-action/SKILL.md` | Reviews proposed consequential AI-agent actions or approval packets before execution. |
| **Skill** | `mcp-cli` | `.agents/skills/mcp-cli/SKILL.md` | CLI interface workflow for inspecting and calling MCP server tools. |
| **Skill** | `mcp-implementation-security-review` | `.agents/skills/mcp-implementation-security-review/SKILL.md` | Deep implementation security review for custom MCP server codebases. |
| **Skill** | `ai-prompt-engineering-safety-review` | `.agents/skills/ai-prompt-engineering-safety-review/SKILL.md` | Analyzes AI prompts for safety, bias, injection vulnerabilities, and clarity. |
| **Skill** | `boost-prompt` | `.agents/skills/boost-prompt/SKILL.md` | Interactive prompt refinement workflow clarifying scope, deliverables, and constraints. |
| **Skill** | `sandbox-npm-install` | `.agents/skills/sandbox-npm-install/SKILL.md` | Installs npm packages safely on local ext4 inside virtiofs Docker sandboxes. |
| **Instruction** | `sandbox` | `.agents/instructions/sandbox.md` | Containment rules for AI agents: threat model, isolation tiers, filesystem, egress, secrets, third-party code, and verification. |
| **Script** | `verify-sandbox.sh` | `.agents/scripts/verify-sandbox.sh` | Containment checks for host secrets, Docker socket, outside writes, secret-like variables, network egress, metadata endpoint, and Git access. |
| **Agent** | `prompt-builder.md` | `.agents/agents/prompt-builder.md` | Specialist agent for structuring, refining, and validating reusable prompts. |
| **Agent** | `meta-agentic-project-scaffold.md` | `.agents/agents/meta-agentic-project-scaffold.md` | Bootstraps and validates agentic project folder hierarchies, instructions, skills, and prompts. |
| **Agent** | `janitor.md` | `.agents/agents/janitor.md` | Universal codebase janitor for cleanup, dead-code removal, and tech-debt remediation. |
| **Agent** | `principal-software-engineer.md` | `.agents/agents/principal-software-engineer.md` | Principal-level engineering guidance focused on architecture, pragmatism, and quality. |

#### 5.2. Workspace Automation & Operational Tooling (Scripts)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **Script** | `agents-manager.py` | `.agents/scripts/agents-manager.py` | Backward-compatible CLI entrypoint delegating to `.agents/scripts/ai_core/` for registry provenance, MCP sync, health audits, and multi-project core distribution (`attach`, `detach`, `pull`, `promote`, `status`). |
| **Script** | `check-document-locations.py` | `.agents/scripts/check-document-locations.py` | Reports Markdown files and folder names outside the locations defined in `docs/reference/document-locations.md`. Exits 1 on findings. |
| **Script** | `orca-worktree-setup.sh` | `.agents/scripts/orca-worktree-setup.sh` | Orca setup command for a new worktree: links `.agents/context/` to the primary checkout and attaches the same profiles and mode. Guide: [orca-guide.md](../guides/orca-guide.md). |
| **Script** | `ai_core` | `.agents/scripts/ai_core/` | Modular stdlib Python package (`config`, `manifest`, `registry`, `mcp`, `ignore`, `verify`, `discover`, `doctor`, `attach`, `sync`, `cli`) powering the core orchestration engine. |
| **Script** | `ai-core` | `.agents/scripts/ai-core` | Global `PATH` CLI launcher for `ai-frontend-core` resolving `AI_CORE_HOME` or `~/.config/ai-core/config.json` while preserving target repository `cwd`. |
| **Script** | `bootstrap-core.sh` | `.agents/scripts/bootstrap-core.sh` | Multi-machine and remote-agent bootstrapper that clones/updates the private core hub, installs `ai-core`, and optionally attaches to a target repository. |
| **Script** | `sync-version.py` | `.agents/scripts/sync-version.py` | Syncs `package.json` version into `.agents/core.json` and moves `[Unreleased]` entries in `CHANGELOG.md` under the new version. |

#### 5.3. Provenance Schemas, Injection Profiles & Resource Registry
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **Schema** | `registry.schema.json` | `.agents/schemas/registry.schema.json` | JSON Schema validating the structure, metadata, `layer` (`base` \| `domain`), and provenance of `.agents/registry.json`. |
| **Schema** | `mcp.schema.json` | `.agents/schemas/mcp.schema.json` | JSON Schema validating MCP configuration formats and tool definitions. |
| **Schema** | `profiles.schema.json` | `.agents/schemas/profiles.schema.json` | JSON Schema validating `.agents/profiles.json` selective injection profiles (`minimal`, `design-tokens`, `accessibility`, `figma`, `web-components`, `qa-testing`, `docs-writing`, `cicd-security`, `full-frontend`, `sdd`, `all`). |
| **Schema** | `core.schema.json` | `.agents/schemas/core.schema.json` | JSON Schema validating `.agents/core.json` multi-core manifest contracts, precedence (`priority`), dependencies (`requires`), and `extra_verify_commands`. |
| **Schema** | `governance.schema.json` | `.agents/schemas/governance.schema.json` | JSON Schema validating `.agents/governance.json` canonical governance lists (`folders`, `adapters`, `tools`, `documentTypes`). |
| **Manifest** | `core.json` | `.agents/core.json` | Formal multi-core contract declaring `name: "frontend"`, `version`, `engine`, `requires: ["base"]`, `priority: 20`, and domain verify hooks. |
| **Config** | `profiles.json` | `.agents/profiles.json` | Composable injection profiles selecting domain-scoped skills, agents, instructions, prompts, and MCP servers for `ai-core attach --profile`. |
| **Registry** | `registry.json` | `.agents/registry.json` | Single source of provenance tracking all 141 local and imported resources with `layer` classification (`base` vs. `domain`). |

#### 5.4. Workspace Execution Environment Tools (MCP)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **MCP** | `filesystem` | `.agents/mcp.json` | Local filesystem MCP server enabling safe file reading and editing in workspace paths. |

#### 5.5. Core Governance, Safety Guardrails & Prompt Tuning (Governance, Instructions & Skills)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **Governance** | `AGENTS.md` | `AGENTS.md` | Universal Single Source of Truth (SSOT) defining conventions for all 12 AI coding assistants. |
| **Governance** | `GEMINI.md` | `GEMINI.md` | Antigravity & Gemini CLI entry point routing instructions to `AGENTS.md`. |
| **Governance** | `CLAUDE.md` | `CLAUDE.md` | Claude Code entry point routing instructions to `AGENTS.md`. |
| **Governance** | `QWEN.md` | `QWEN.md` | Qwen Code entry point routing instructions to `AGENTS.md`. |
| **Governance** | `.cursorrules` | `.cursorrules` | Cursor entry point routing instructions to `AGENTS.md`. |
| **Governance** | `.windsurfrules` | `.windsurfrules` | Windsurf (Cascade) entry point routing instructions to `AGENTS.md`. |
| **Governance** | `copilot-instructions.md` | `.github/copilot-instructions.md` | GitHub Copilot entry point routing instructions to `AGENTS.md`. |
| **MCP Adapter** | `opencode.json` | `opencode.json` | OpenCode MCP adapter automatically synced from `.agents/mcp.json`. |
| **MCP Adapter** | `.qwen/settings.json` | `.qwen/settings.json` | Qwen Code MCP adapter automatically synced from `.agents/mcp.json` (`httpUrl` mapping). |
| **Exclusions** | `aiignore` | `.agents/aiignore` | Universal context exclusion rules kept synchronized with `.cursorignore`, `.claudeignore`, and `.qwenignore`. |
| **Instruction** | `taming.md` | `.agents/instructions/taming.md` | Core directives to prevent AI coding assistants from wreaking havoc, enforcing user scope and factual verification. |
| **Skill** | `doublecheck` | `.agents/skills/doublecheck/SKILL.md` | Three-layer verification pipeline extracting verifiable claims and checking for hallucination patterns. |
| **Skill** | `prompt-optimizer` | `.agents/skills/prompt-optimizer/SKILL.md` | Turns rough prompts into polished, ready-to-send prompts optimized for chat interfaces across any LLM model. |
| **Skill** | `caveman` | `.agents/skills/caveman/SKILL.md` | Terse caveman voice mode: answer first, fluff gone, preserving all exact technical facts. |

#### 5.6. Code Review, PR Triage & Refactoring (Skills & Instructions)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **Instruction** | `code-review-generic.md` | `.agents/instructions/code-review-generic.md` | Generic code review instructions for AI coding assistants that can be customized for any project. |
| **Instruction** | `delivery-workflow` | `.agents/instructions/delivery-workflow.md` | The plan, specify, implement, review and merge flow that every change follows. |
| **Skill** | `pr-address-feedback` | `.agents/skills/pr-address-feedback/SKILL.md` | Walks through PR review comments one-by-one to triage and build an approvable resolution plan. |
| **Skill** | `refactor-plan` | `.agents/skills/refactor-plan/SKILL.md` | Creates a concrete multi-phase plan before executing multi-file refactoring. |
| **Skill** | `ub-mode` | `.agents/skills/ub-mode/SKILL.md` | Enforces disciplined engineering principles: First Make it Work, Then Make it Right, Follow Practice (TDD, CRAP, Dryer, Mutator). |

#### 5.7. Git Version Control, Changelogs & Branch Management (Skills & Root History)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **Skill** | `git-commit` | `.agents/skills/git-commit/SKILL.md` | Examines diff, stages files, writes Conventional Commits message, and commits safely. |
| **Skill** | `commit-message-storyteller` | `.agents/skills/commit-message-storyteller/SKILL.md` | Generates narrative Conventional Commit messages explaining *why* changes were made. |
| **Skill** | `changelog-manager` | `.agents/skills/changelog-manager/SKILL.md` | Maintains `CHANGELOG.md` in Keep a Changelog 1.1.0 format via `ai-core changelog` and Conventional Commit synchronization. |
| **Changelog** | `CHANGELOG.md` | `CHANGELOG.md` | Canonical Keep a Changelog 1.1.0 release and `[Unreleased]` history maintained under Rule 11. |
| **Skill** | `conventional-branch` | `.agents/skills/conventional-branch/SKILL.md` | Creates Git branches following the Conventional Branch specification with standard prefixes. |
| **Skill** | `rebase-current-branch` | `.agents/skills/rebase-current-branch/SKILL.md` | Rebases current feature branch onto latest upstream default branch with safe conflict handling. |

#### 5.8. Workspace Environment & Formatting Config (Skills)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **Skill** | `editorconfig` | `.agents/skills/editorconfig/SKILL.md` | Generates a comprehensive and best-practice-oriented .editorconfig file based on project analysis. |

#### 5.9. Memory & Context (Skills)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **Skill** | `remember` | `.agents/skills/remember/SKILL.md` | Transforms lessons learned into domain-organized memory instructions. |
| **Skill** | `memory-merger` | `.agents/skills/memory-merger/SKILL.md` | Merges mature lessons from a domain memory file into its consolidated instruction file. |

---

### 6. ☁️ CI/CD, GitHub Actions & Release Automation
*Automated GitHub Actions pipelines, security hardening, workflow specifications, Dependabot maintenance, and automated package publishing.*

#### 6.0. GitHub & Cloud Platform MCP Engines (MCP)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **MCP** | `github` | `.agents/mcp.json` (`https://api.githubcopilot.com/mcp/`) | Official GitHub remote MCP server (`github/github-mcp-server`) for repositories, issues, pull requests, actions, and code security. |
| **MCP** | `vercel` | `.agents/mcp.json` (`https://mcp.vercel.com`) | Official Vercel remote MCP server for deployments, build/runtime logs, analytics, docs, and AI Gateway. |
| **MCP** | `cloudflare` | `.agents/mcp.json` (`https://mcp.cloudflare.com/mcp`) | Official Cloudflare remote MCP server for Workers, DNS, R2, Zero Trust, and Cloudflare developer docs. |

#### 6.1. Workflow Specifications & Release Pipelines (Skills)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **Skill** | `create-github-action-workflow-specification` | `.agents/skills/create-github-action-workflow-specification/SKILL.md` | Creates formal specifications for GitHub Actions CI/CD workflows optimized for AI consumption. |
| **Skill** | `github-release` | `.agents/skills/github-release/SKILL.md` | Guides end-to-end releases of GitHub libraries with SemVer versioning and Keep a Changelog. |
| **Skill** | `npm-trusted-publishing` | `.agents/skills/npm-trusted-publishing/SKILL.md` | Configures and troubleshoots npm trusted publishing (OIDC) in GitHub Actions without long-lived tokens. |
| **Skill** | `vercel-deploy` | `.agents/skills/vercel-deploy/SKILL.md` | Deploys web applications and preview/production builds to Vercel. |
| **Skill** | `openspec` | `.agents/skills/openspec/SKILL.md` | The starting point for anything OpenSpec. |
| **Skill** | `openspec-explore` | `.agents/skills/openspec-explore/SKILL.md` | Enter OpenSpec explore mode - a thinking partner for exploring ideas, investigating problems, and clarifying requirements in a project that uses OpenSpec. |
| **Skill** | `openspec-propose` | `.agents/skills/openspec-propose/SKILL.md` | Propose a new OpenSpec change with all artifacts generated in one step. |
| **Skill** | `openspec-new-change` | `.agents/skills/openspec-new-change/SKILL.md` | Start a new OpenSpec change using the experimental artifact workflow. |
| **Skill** | `openspec-continue-change` | `.agents/skills/openspec-continue-change/SKILL.md` | Continue working on an OpenSpec change by creating the next artifact. |
| **Skill** | `openspec-ff-change` | `.agents/skills/openspec-ff-change/SKILL.md` | Fast-forward through OpenSpec artifact creation. |
| **Skill** | `openspec-apply-change` | `.agents/skills/openspec-apply-change/SKILL.md` | Implement tasks from an OpenSpec change. |
| **Skill** | `openspec-update-change` | `.agents/skills/openspec-update-change/SKILL.md` | Update an OpenSpec change by revising its existing planning artifacts and keeping them coherent with one another. |
| **Skill** | `openspec-sync-specs` | `.agents/skills/openspec-sync-specs/SKILL.md` | Sync delta specs from an OpenSpec change to main specs. |
| **Skill** | `openspec-verify-change` | `.agents/skills/openspec-verify-change/SKILL.md` | Verify implementation matches OpenSpec change artifacts. |
| **Skill** | `openspec-archive-change` | `.agents/skills/openspec-archive-change/SKILL.md` | Archive a completed OpenSpec change in the experimental workflow. |
| **Skill** | `openspec-bulk-archive-change` | `.agents/skills/openspec-bulk-archive-change/SKILL.md` | Archive multiple completed OpenSpec changes at once. |
| **Skill** | `openspec-onboard` | `.agents/skills/openspec-onboard/SKILL.md` | Guided onboarding for OpenSpec - walk through a complete workflow cycle with narration and real codebase work. |
| **Skill** | `deploy-to-vercel` | `.agents/skills/deploy-to-vercel/SKILL.md` | Vercel upstream: deploys apps and websites to Vercel and returns the link (production or preview). |
| **Skill** | `vercel-cli-with-tokens` | `.agents/skills/vercel-cli-with-tokens/SKILL.md` | Vercel upstream: manages projects with the Vercel CLI using access tokens (no interactive login), including environment variables. |
| **Skill** | `vercel-sandbox` | `.agents/skills/vercel-sandbox/SKILL.md` | Vercel upstream: creates isolated Linux MicroVMs with the Vercel Sandbox SDK for untrusted code, dev servers and computer-use desktops. Single 1,423-line `SKILL.md`, kept upstream (over the 500-line audit guideline). |
| **Skill** | `vercel-optimize` | `.agents/skills/vercel-optimize/SKILL.md` | Vercel upstream: cost and performance optimization for deployed Next.js, SvelteKit, Nuxt and Astro apps, grounded in metrics and code scans. Heavy: large context footprint. |

#### 6.2. Dependency Automation & Supply Chain (Skills)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **Skill** | `dependabot` | `.agents/skills/dependabot/SKILL.md` | Configures and maintains Dependabot version updates, security updates, and triage commands. |

#### 6.3. CI/CD Hardening, Performance & Efficiency (Skills)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **Skill** | `github-actions-hardening` | `.agents/skills/github-actions-hardening/SKILL.md` | Security hardening reviewer for GitHub Actions workflows: script injection, action pinning, least privilege. |
| **Skill** | `github-actions-efficiency` | `.agents/skills/github-actions-efficiency/SKILL.md` | Audits GitHub Actions workflow efficiency and recommends fixes to reduce CI minutes and costs. |
| **Skill** | `github-actions-expert` | `.agents/skills/github-actions-expert/SKILL.md` | GitHub Actions specialist focused on secure CI/CD workflows, action pinning, OIDC, and least privilege. |
| **Skill** | `diagnose-ci-gate` | `.agents/skills/diagnose-ci-gate/SKILL.md` | Diagnoses failing PR CI checks by inspecting real logs and base-branch history to recommend a single concrete action. |
| **Agent** | `github-actions-node-upgrade.md` | `.agents/agents/github-actions-node-upgrade.md` | Automates upgrading GitHub Actions JavaScript/TypeScript actions to newer Node runtimes with CI validation. |
| **Instruction** | `github-actions-ci-cd-best-practices` | `.agents/instructions/github-actions-ci-cd-best-practices.md` | Comprehensive CI/CD workflow architecture, caching, matrix, and security best practices for GitHub Actions. |
| **Skill** | `github-actions-runtime-upgrade-conventions` | `.agents/skills/github-actions-runtime-upgrade-conventions/SKILL.md` | Safe action version selection and validation conventions for GitHub Actions Node runtime upgrades. |
| **Skill** | `github-issues` | `.agents/skills/github-issues/SKILL.md` | Creates, updates, and triages GitHub Issues via MCP/CLI tools. |
| **Skill** | `create-github-issues-feature-from-implementation-plan` | `.agents/skills/create-github-issues-feature-from-implementation-plan/SKILL.md` | Generates GitHub feature/chore issues directly from implementation plan phases. |
| **Skill** | `gh-attach` | `.agents/skills/gh-attach/SKILL.md` | Uploads and embeds local screenshots, PDFs, or videos into GitHub PRs and issues. |
| **Skill** | `pr-screenshots` | `.agents/skills/pr-screenshots/SKILL.md` | Guidelines and patterns for embedding before/after screenshots in pull request descriptions. |
| **Skill** | `gh-fix-ci` | `.agents/skills/gh-fix-ci/SKILL.md` | Inspects failing GitHub Actions PR checks via `gh`, summarizes failure logs, and drafts a fix plan. |

---

### 7. 🛡️ Security, SAST & Vulnerability Management
*Deep codebase vulnerability scanning, secret detection, push protection, and static application security testing (SAST).*

#### 7.1. Codebase Security & Vulnerability Auditing (Skills)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **Skill** | `security-review` | `.agents/skills/security-review/SKILL.md` | Deep codebase security review tracing data flows, injection flaws, secrets, and auth vulnerabilities. |
| **Skill** | `security-audit` | `.agents/skills/security-audit/SKILL.md` | Defensive, source-first security guidance and vulnerability review for codebases, APIs, services, and daemons. |
| **Skill** | `security-threat-model` | `.agents/skills/security-threat-model/SKILL.md` | Repository-grounded threat modeling enumerating trust boundaries, assets, abuse paths, and mitigations. |
| **Agent** | `se-security-reviewer.md` | `.agents/agents/se-security-reviewer.md` | Security-focused code review specialist covering OWASP Top 10, Zero Trust, and LLM security. |

#### 7.2. Secret Scanning & Static Analysis (Skills)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **Skill** | `secret-scanning` | `.agents/skills/secret-scanning/SKILL.md` | Configures GitHub Secret Scanning, push protection, custom regex patterns, and alert remediation. |
| **Skill** | `codeql` | `.agents/skills/codeql/SKILL.md` | Configures and troubleshoots GitHub CodeQL code scanning, SARIF outputs, and alert triage. |

---

### 8. 📐 Spec-Driven Development (SDD), Specifications & Architecture
*Intent clarification, capability planning, AI-optimized specifications, contract-first design, story lifecycle tracking, TDD, verification loops, ADRs, change-impact analysis, living documentation governance, and brownfield spec extraction.*

#### 8.1. Specifications, Intent & Capability Planning (Skills)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **Skill** | `intent-driven-development` | `.agents/skills/intent-driven-development/SKILL.md` | Turns ambiguous or high-impact product and engineering requests into scoped, verifiable acceptance criteria before or alongside implementation. |
| **Skill** | `product-capability` | `.agents/skills/product-capability/SKILL.md` | Translates PRD intent or roadmap asks into an implementation-ready capability plan exposing constraints, invariants, interfaces, and unresolved decisions. |
| **Skill** | `create-specification` | `.agents/skills/create-specification/SKILL.md` | Creates a new specification file for the solution, optimized for Generative AI consumption. |
| **Skill** | `update-specification` | `.agents/skills/update-specification/SKILL.md` | Updates an existing AI-optimized specification file based on new requirements or existing code changes. |
| **Skill** | `contract-first` | `.agents/skills/contract-first/SKILL.md` | Coordinates service or frontend/backend work through one authoritative machine-checkable contract (OpenAPI, AsyncAPI, Protobuf, or JSON Schema). |
| **Skill** | `blueprint` | `.agents/skills/blueprint/SKILL.md` | Turns a one-line objective into a multi-PR, multi-session construction plan with self-contained context briefs, dependency graphs, and adversarial review gates. |
| **Skill** | `create-implementation-plan` | `.agents/skills/create-implementation-plan/SKILL.md` | Creates structured implementation plan files for features, refactors, upgrades, or infrastructure. |
| **Skill** | `update-implementation-plan` | `.agents/skills/update-implementation-plan/SKILL.md` | Updates existing implementation plan files with new or revised requirements. |
| **Skill** | `breakdown-plan` | `.agents/skills/breakdown-plan/SKILL.md` | Breaks down project plans into Epic > Feature > Story/Enabler > Test hierarchies with dependencies. |
| **Skill** | `architecture-blueprint-generator` | `.agents/skills/architecture-blueprint-generator/SKILL.md` | Analyzes codebases to generate detailed architectural documentation and visual blueprints. |
| **Skill** | `build-evidence-map` | `.agents/skills/build-evidence-map/SKILL.md` | Builds auditable evidence maps preserving supporting, contradicting, and missing evidence for key decisions. |
| **Instruction** | `spec-driven-workflow-v1` | `.agents/instructions/spec-driven-workflow-v1.md` | Spec-driven engineering workflow conventions from requirements to verification. |
| **Instruction** | `task-implementation` | `.agents/instructions/task-implementation.md` | Structured task execution and verification guidelines. |
| **Agent** | `se-system-architecture-reviewer.md` | `.agents/agents/se-system-architecture-reviewer.md` | System architecture review specialist for design validation and scalability analysis. |
| **Agent** | `repo-architect.md` | `.agents/agents/repo-architect.md` | Bootstraps and validates agentic repository folder hierarchies, instructions, agents, skills, and prompts. |
| **Agent** | `prd.md` | `.agents/agents/prd.md` | Generates comprehensive Product Requirements Documents (PRDs) with user stories and acceptance criteria. |
| **Agent** | `task-researcher.md` | `.agents/agents/task-researcher.md` | Task research specialist for comprehensive project and requirement analysis. |

#### 8.2. Story Lifecycle, TDD & Verification Loops (Skills)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **Skill** | `story-lifecycle` | `.agents/skills/story-lifecycle/SKILL.md` | Manages a file-based epic → story → sprint development loop with structured delivery tracking and deterministic ledger helper (`scripts/ledger.js`). |
| **Skill** | `tdd-workflow` | `.agents/skills/tdd-workflow/SKILL.md` | Enforces test-driven development: write a failing test first, implement the minimal change to pass, and refactor with 80%+ coverage across unit, integration, and E2E tests. |
| **Skill** | `verification-loop` | `.agents/skills/verification-loop/SKILL.md` | Runs a six-phase verification workflow (build, type check, lint, tests with coverage, security grep, and diff review) producing a PASS/FAIL report. |

#### 8.3. Architecture Decisions, Change Impact & Living Docs Governance (Skills)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **Skill** | `architecture-decision-records` | `.agents/skills/architecture-decision-records/SKILL.md` | Captures architectural decisions as numbered ADR markdown files in `docs/adr/` with context, alternatives, consequences, and an index `README`. |
| **Skill** | `change-impact` | `.agents/skills/change-impact/SKILL.md` | Performs evidence-backed pre-change blast-radius analysis across code, contracts, data, tests, and docs, and compares planned impact with the post-implementation diff. |
| **Skill** | `living-docs-governance` | `.agents/skills/living-docs-governance/SKILL.md` | Keeps long-lived project documentation synchronized by assigning existing docs clear constitution, map, status, and history roles wired to `AGENTS.md`. |

#### 8.4. Brownfield Specification Extraction (Agents)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **Agent** | `spec-miner.md` | `.agents/agents/spec-miner.md` | Extracts behavioral specifications (Requirement and Invariant blocks with structured metadata and test anchors) from existing codebases into `openspec/specs/<capability>/spec.md`. |

---

### 9. 🔌 Extensibility Points (Hooks, Plugins & Prompts)
*Reserved canonical directories for expanding workspace functionality:*

#### 9.1. Tool Execution & Lifecycle Interceptors (Hooks)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **Hook** | `.husky/post-commit`, `.husky/post-merge` | `.husky/` | Hub-local hooks that run `auto-core-pull` silently in the background so attached repos follow the hub after every commit or merge. |
| **Hook** | `prevent-ai-ip-leak` | `.agents/hooks/prevent-ai-ip-leak` | Git `pre-commit` guardrail installed into attached target repositories to block staging or committing private AI orchestration files. |
| **Hook** | `auto-version-component-tokens` | `.agents/hooks/auto-version-component-tokens` | Git `pre-commit` hook that auto-versions and validates staged 4-tier DTCG token files (`foundations`, `semantics`, `themes`, `components`) via `version_tokens.py` and `validate_tokens.py`. |
| **Hook** | `session-ledger` | `.agents/hooks/session-ledger` | Vendor-neutral per-session change ledger (state kept outside the repo). Records files an AI session edits and commits only those, opt-in via `AI_CORE_HUB_AUTOCOMMIT=1`, never pushes. |
| **Hook** | `ai-hook-adapter` | `.agents/hooks/ai-hook-adapter` | Normalizes vendor hook payloads (Claude Code, Gemini CLI, Cursor) into `session-ledger` calls. Fail-safe. |

#### 9.2. Namespaced Multi-Resource Bundles (Plugins)
| Type | Location | Purpose & Extension Protocol |
| :--- | :--- | :--- |
| **Plugins** | `.agents/plugins/` | Reusable, namespaced packages combining skills, agents, rules, and MCP servers into single units. |

#### 9.3. Prompt Engineering & Reusable Templates (Prompts)
| Type | Resource / File | Location | Specialization & Functional Description |
| :--- | :--- | :--- | :--- |
| **Prompt** | `new-web-component` | `.agents/prompts/new-web-component.md` | Scaffolds an accessible Lit 3 Web Component with semantic design tokens, ARIA/keyboard contracts, and Vitest/Playwright tests. |
| **Prompt** | `token-audit` | `.agents/prompts/token-audit.md` | Audits W3C DTCG design tokens, tier boundaries, WCAG contrast/focus metrics, and Figma variable drift. |
| **Prompt** | `frontend-pr-review` | `.agents/prompts/frontend-pr-review.md` | Guides evidence-backed frontend PR reviews across correctness, accessibility, XSS/security, tests, and IP leak safety. |
| **Prompt** | `a11y-audit-report` | `.agents/prompts/a11y-audit-report.md` | Structures static + Playwright/axe runtime WCAG 2.2 AA accessibility audit reports. |
| **Prompt** | `release-checklist` | `.agents/prompts/release-checklist.md` | Guides SemVer releases, Keep a Changelog updates, OIDC npm trusted publishing, and docs sync verification. |

---

## 3. Category Management & Future Expansion Protocol

The workspace uses a **two-tier hierarchical taxonomy** to organize agent capabilities cleanly without context bloat:
1. **Tier 1 — Primary Domain Categories**: Broad technical domains numbered with emoji identifiers (e.g., `1. 🎨 Design Systems`, `2. 💻 Front End`, `3. 🧪 Web App Testing`).
2. **Tier 2 — Functional Subcategories**: Specific operational groupings numbered hierarchically (`X.Y`), classifying resources by technical role (e.g., `3.1. E2E Automation Skills`, `3.2. MCP Engines`, `3.3. Test Instructions`, `3.4. Diagnostic Agents`).

### Active Workspace Categories
1. **🎨 1. Design Systems & Figma Integration (Design ↔ Code)** — 8 Subcategories (30 Skills, 1 Instruction, 1 MCP)
2. **💻 2. Front End Development** — 6 Subcategories (13 Skills, 1 MCP, 1 Instruction, 1 Agent)
3. **🧪 3. Web App Testing, Playwright & Browser QA** — 5 Subcategories (6 Skills, 1 MCP, 3 Instructions, 2 Agents)
4. **📝 4. Documentation, Technical Writing & Visual Diagramming** — 6 Subcategories (13 Skills, 2 Instructions, 1 Agent)
5. **⚙️ 5. AgentOps, Governance & Developer Workflows** — 9 Subcategories (16 Skills, 2 Instructions, 2 Agents, 4 Scripts, 4 Schemas, 1 MCP, Core Manifest, Registry, Profiles & Policies)
6. **☁️ 6. CI/CD, GitHub Actions & Release Automation** — 3 Subcategories (7 Skills)
7. **🛡️ 7. Security, SAST & Vulnerability Management** — 2 Subcategories (4 Skills)
8. **📐 8. Spec-Driven Development (SDD), Specifications & Architecture** — 4 Subcategories (12 Skills, 1 Agent)
9. **🔌 9. Extensibility Points** — 3 Subcategories (3 Hooks, 5 Prompts, Plugins)

---

### Overlap Disambiguation & Profile Mapping

When multiple skills share adjacent domains, use this disambiguation matrix (enforced automatically by `--profile` in `.agents/profiles.json`):

| Domain | Skills | When to Use Each | Included in Profiles |
| :--- | :--- | :--- | :--- |
| **Security** | `security-review` vs. `security-audit` | Use `security-review` for fast PR/branch data-flow & XSS/secret checks; use `security-audit` for deep full-repo/daemon threat-model audits. | `security-review` in `minimal`+; `security-audit` in `cicd-security` & `all`. |
| **GitHub Actions** | `github-actions-expert` vs. `github-actions-hardening` vs. `github-actions-efficiency` | Use `github-actions-expert` as the primary CI authoring/review skill; invoke `hardening` or `efficiency` for deep supply-chain or CI-cost optimization. | `github-actions-expert` in `full-frontend`; all 3 in `cicd-security` & `all`. |
| **Design Tokens** | `design-tokens` vs. `design-tokens-workflow` vs. `cc-figma-tokens` vs. `sync-figma-token` | `design-tokens` holds spec & validators; `design-tokens-workflow` defines edit procedures; `cc-figma-tokens` / `sync-figma-token` handle Figma variable sync. | `design-tokens` & `full-frontend`. |
| **Architecture Decision Records** | `create-architectural-decision-record` vs. `architecture-decision-records` | Use `create-architectural-decision-record` to generate a single AI-optimized ADR document; use `architecture-decision-records` to manage numbered `docs/adr/` records with an index `README`. | `create-architectural-decision-record` in `design-tokens`; `architecture-decision-records` in `sdd`, `full-frontend` & `all`. |
| **Documentation Drift & Governance** | `docs-sync-audit` vs. `living-docs-governance` | Use `docs-sync-audit` for a read-only code-vs-docs drift audit; use `living-docs-governance` to establish ongoing 4-role (constitution, map, status, history) documentation governance. | `docs-sync-audit` in `minimal`+; both in `all`. |
| **Prose Quality & AI-Writing Cleanup** | `writing-clearly-and-concisely` vs. `humanizer` vs. `avoid-ai-writing` | Use `writing-clearly-and-concisely` when drafting clear, concise prose for humans (Strunk's *Elements of Style*); use `humanizer` to rewrite AI-sounding prose into natural human voice; use `avoid-ai-writing` specifically for its **detect-only / audit-before-rewriting** mode (with deterministic JS detectors) to flag AI-isms without rewriting. | All three in `docs-writing` & `all`. |
| **WAI-ARIA & APG** | `aria-specialist` vs. `wai-aria-apg` | Use `aria-specialist` for quick PR/component ARIA checklists; use `wai-aria-apg` as the normative WAI-ARIA 1.2/1.3 & APG reference (`references/patterns/*.md`, `references/practices/*.md`) for widget patterns and keyboard contracts. | Both in `accessibility`, `web-components`, `full-frontend` & `all`. |

---

### Expansion Criteria: When to Create a New Category vs. Subcategory

| Action | Criterion | Threshold & Examples |
| :--- | :--- | :--- |
| **Add a Subcategory (`X.Y`)** | A new functional cluster belongs to an existing domain. | ≥ 1 new resource enhancing an existing domain (e.g., adding `3.5. Visual Regression Testing` under Testing). |
| **Create a New Category (`N.`)** | A distinctly new technical ecosystem or engineering discipline is introduced. | ≥ 2-3 dedicated resources spanning multiple types (e.g., Web Performance, Accessibility, PWA/Mobile). |

---

### Planned & Recommended Future Categories (Frontend & Web-Ecosystem Focused)

As frontend technologies and toolchains evolve in this workspace, future domain categories must prioritize client-side engineering, user experience, and modern web application standards:

- **⚡ Web Performance, Core Web Vitals (CWV) & Bundle Optimization**: Client-side runtime profiling, Lighthouse CI auditing, bundle size analysis, tree-shaking & code-splitting strategies, resource hints (`preload`, `prefetch`, `fetchpriority`), image/font optimization pipelines, and LCP/INP/CLS metric optimization.
- **♿ Web Accessibility (a11y) & Inclusive Design**: Automated accessibility engines (axe-core, pa11y), keyboard focus management and trap handling, screen reader testing (ARIA roles, accessible names), color contrast verification, and WCAG 2.2 AA/AAA compliance auditing.
- **🔄 Client State Architecture, Data Fetching & Offline-First**: Client vs. server state management (TanStack Query, SWR, Zustand), optimistic UI updates, local database persistence (IndexedDB, Dexie), offline synchronization, and resilient network caching.
- **📱 Progressive Web Apps (PWA) & Hybrid Mobile Web**: Web App Manifests, Service Worker lifecycles, offline fallbacks, background synchronization, Web Push notifications, mobile viewport handling, and hybrid runtimes (Capacitor, Tauri).
- **🧩 Component Storybooks, Sandboxes & Visual Regression**: Storybook / Histoire component-driven development, visual regression testing (Chromatic, Percy, Playwright visual diffs), interactive prop sandboxes, and living component documentation.
- **🎨 Motion, Scroll-Driven Animations & 3D WebGL**: Physics-based UI animations (Framer Motion, GSAP), CSS scroll-driven animations, View Transitions API, 3D interactive graphics (Three.js, WebGL, WebGPU), and SVG micro-interactions.
- **🔒 Client-Side Security & Frontend Hardening**: Content Security Policy (CSP) authoring, Cross-Site Scripting (XSS) prevention, HTML sanitization (DOMPurify), secure client-side token storage, and Subresource Integrity (SRI).

---

### Step-by-Step Protocol for Adding a New Category

When adding or expanding categories, AI assistants and contributors must strictly execute the following steps:

1. **Verify Canonical Storage**: Ensure all associated files live strictly under `.agents/<type>/` (never in vendor folders).
2. **Track in Provenance Registry**: Record every new asset in [`.agents/registry.json`](../../.agents/registry.json) with `python3 .agents/scripts/agents-manager.py sync` or `add`.
3. **Assign Tier 1 Category & Numbered Subcategories**: Select an icon, descriptive title, and scope summary. Break it down into numbered subcategories (`X.1`, `X.2`, etc.) by resource type.
4. **Populate Standard Markdown Table**: Use the four canonical columns:
   ```markdown
   | Type | Resource / File | Location | Specialization & Functional Description |
   | :--- | :--- | :--- | :--- |
   ```
5. **Update Top ASCII Diagram & Resource Counts**: Reflect the new category and increment the resource counters in Section 1.
6. **Audit Health & Invariants**: Run `python3 .agents/scripts/agents-manager.py verify` to ensure zero errors and complete invariant compliance.

---

## 4. Maintenance & Synchronization Rule

Per **Rule 6 in [AGENTS.md](../../AGENTS.md)**:
> **Mandatory Catalog Update**: Whenever an agent resource (`agent`, `hook`, `instruction`, `plugin`, `prompt`, `schema`, `script`, `skill`, `mcp`, or other AI asset) is created, imported, recategorized, or deleted, this document MUST be updated in lockstep.

Furthermore, per **Rule 1 in [AGENTS.md](../../AGENTS.md)**:
> **Absolute SSOT & Immutable Assistant Adapters**: All architectural guidelines, conventions, rules, and workflows must reside exclusively within `AGENTS.md`. Assistant-specific entry points (`GEMINI.md`, `CLAUDE.md`, `QWEN.md`, `.cursorrules`, `.windsurfrules`, `.github/copilot-instructions.md`) are strictly immutable, read-only forwarders and must NEVER be modified directly by AI assistants.

### Full Governance Hierarchy Reference

| # | Rule | Scope / Domain | Key Invariant |
| :-: | :--- | :--- | :--- |
| **1** | **Absolute SSOT & Immutable Assistant Adapters** | 🏛️ Governance | All guidelines live in `AGENTS.md`; assistant adapters (`GEMINI.md`, `CLAUDE.md`, `QWEN.md`, `.cursorrules`, `.windsurfrules`, `.github/copilot-instructions.md`) are read-only. |
| **2** | **Cross-Agent Neutrality & Mandatory User Confirmation** | 🌐 Neutrality | Zero model locks; user approval required before neutralizing. |
| **3** | **English for All AI Artifacts** | 🔤 Standard | All configurations, prompts, and skills written in English. |
| **4** | **AI Exclusions & Security SSOT** | 🔒 Security | `.agents/aiignore` is SSOT synced to `.cursorignore`, `.claudeignore`, and `.qwenignore`. |
| **5** | **Agentic Mode MCP Synchronization** | 🔌 Tooling | `.agents/mcp.json` canonical SSOT synced to `.vscode/mcp.json`, `.mcp.json`, `opencode.json`, and `.qwen/settings.json` (plus `mcp export --format hermes`). |
| **6** | **Mandatory Documentation & Taxonomy Synchronization** | 📚 Living Docs | Immediate lockstep updates to `docs/reference/agent-resources-catalog.md`. |
| **7** | **Provenance Tracking: User Resources (`origin: "user"`)** | 🏷️ Provenance | Author, timestamp, and target path recorded in `registry.json`. |
| **8** | **Provenance Tracking: Remote Resources (`origin: "remote"`)** | 🔗 Provenance | Upstream Git URL, commit SHA, and subpath recorded in `registry.json`. |
| **9** | **Canonical Automation Tooling & Specialized Agent** | ⚙️ Tooling | Lifecycle operations executed via `agents-manager.py` (`ai-core`) and `agents-manager.md`. |
| **10** | **Private Core Distribution & IP Leak Protection** | 🛡️ Multi-Project IP | Mount private cores via `ai-core attach --profile <name>`, isolate in `.git/info/exclude`, and enforce `.agents/hooks/prevent-ai-ip-leak`. |
| **11** | **Hybrid Verified Auto-Commit & Automated Changelog** | 📝 Release & Git | Update `CHANGELOG.md` (`ai-core changelog add\|sync`) after Quality Gate; auto-commit surgically (no push) in hub, propose & confirm in target repos. |
