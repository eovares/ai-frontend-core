# Design Tokens Standards

Rules for design tokens in this workspace. Concepts live in the `design-tokens` skill; procedures live in `design-tokens-workflow` (both under `.agents/skills/`).

Spec references (paths under `.agents/skills/design-tokens/`):
- **Principal (default and official):** the 2025.10 Final Community Group Report in `.agents/skills/design-tokens/references/2025.10/{format,color,resolver}/` (`CG-FINAL-*-20251028`).
- **Support and preview:** the working draft in `.agents/skills/design-tokens/references/drafts/{format,color,resolver}/` (https://www.designtokens.org/tr/drafts/format/, https://www.designtokens.org/tr/drafts/color/, https://www.designtokens.org/tr/drafts/resolver/).
- **When anything contradicts, verify it in 2025.10 first and use what it says.** If 2025.10 is silent or self-contradictory, check the `designtokens.org/tr/2025.10/` support pages and the working draft. The procedure and known cases are in the skill under "Resolving contradictions".
- **Never modify `.agents/skills/design-tokens/references/`.** 2025.10 changes only through `.agents/skills/design-tokens/scripts/import_stable.py`, drafts only through `.agents/skills/design-tokens/scripts/sync_spec.py`.

## Why this workflow (Fowler, "Should I use design tokens?")

The full pipeline is justified when the conditions below hold. Fowler gives no numeric thresholds; the conditions are qualitative.

- [x] **Several platforms or applications.** The project has several consumers: a tokens repository, a components repository, and applications in React and Angular.
- [x] **Designers and engineers work on the same decisions.** The Figma export and the pull request flow exist for this.
- [x] **Existing CI/CD.** This repository has CI, and the tokens repository will have its own.
- [ ] **Frequent design changes.** Not measured yet. Revisit once the first release cycle has run.
- [ ] **Team size.** Not defined yet. The article names "many designers and developers" without a number.

The article's drawbacks apply here and are accepted: the initial effort to automate, and designers interacting with Git through pull requests.

## Source of truth

- For token values, token JSON files (`*.tokens.json`, DTCG format) are the only source.
- Decided: the token source format is DTCG in JSON. YAML and other formats are not used as sources; convert to DTCG JSON before validating. Do not hand-edit generated CSS or other outputs.
- **The Git repository is the source of truth for token values, names, and structure.** Figma is where tokens are authored, not where they are kept.
- Changes enter the repository only through a pull request. A Figma export (a plugin or script) is one way to open that pull request; it does not write to the main branch.
- A value that exists only in Figma is not a token. Every token Figma uses must exist in the merged JSON.
- Figma receives tokens from the repository (for example through `cc-figma-tokens` or a manual workflow), not the other way around, except through an export that goes through a pull request.
- Do not edit generated outputs (CSS, Swift, JSON for platforms). Change the token JSON through a pull request.

## Tiers

1. **Primitive**: raw values, e.g. `color.palette.blue.500`. Components never reference primitives directly.
2. **Semantic**: roles, e.g. `color.action.primary`, `color.text.muted`. Aliases of primitives. Used by components.
3. **Component** (optional): per-component tokens, e.g. `button.background.default`. Alias semantic tokens only.

Themes (light/dark, brands) change semantic values through a Resolver modifier, not by renaming tokens.

Add the component tier only when a semantic token cannot express the difference (for example, "primary" rendering differently on a button, a badge, and a focus ring). Two tiers are enough for most projects. Several brands or tenants make the three-tier hierarchy necessary.

## Visibility: private vs. published

- Primitives are private by default. Applications and components consume only published decision (semantic) and component tokens, so the design team can change which blue is "primary" without breaking consumers.
- Mark visibility in `$extensions`, e.g. `"com.example.visibility": "private"`. Unmarked tokens are published. This key is a local convention, not part of the spec.
- Publish a token when a downstream team must make a decision with it. Keep it private when it is a raw value downstream only uses indirectly.
- Enforcement is by filter at build time, not by convention alone. Private tokens are excluded from published outputs (the build procedure is in `design-tokens-workflow`).
- Figma's `hiddenFromPublishing` is the equivalent in the design tool; it does not replace the repository flag.
- Changing a private token does not need a major version. Changing a published token does, so a rename of a published token needs the deprecation step below.

## Themes and brands (multi-brand)

- Brand values live in a brand layer selected by a Resolver modifier (for example `brand`), with the shared semantic tokens as the base. Do not duplicate whole token files per brand.
- Define a theme contract: a versioned list of semantic token names every brand must supply. Adding a name is a minor change; renaming or removing one is a major change.
- Brand and tenant overrides may only set tokens in the contract. Reject unknown keys at validation time.
- Brand teams do not edit primitives; tenant overrides do not change brand decisions.
- Dark mode is a modifier, independent of brand. If brand and mode set the same token, the later entry in `resolutionOrder` wins, so order them deliberately.
- Pick one prefix scheme for generated CSS custom properties and document it in the project. The CSS Architecture article mixes `--brand-*` and `--ds-*` names; do not copy that mix.
- Collections and modes come from Figma Variables, not from the standard. A collection groups variables, and each variable has one value per mode (for example a `Primitives` collection with a `Value` mode, or a typography collection with `desktop`, `tablet`, and `mobile` modes). The W3C DTCG 2025.10 format defines neither collections nor themes. In this workspace the Resolver's `sets` and `modifiers` play that role; the mapping is our interpretation, not part of the specification. Source: Contentful, "Design token system" (2024), which describes the Figma model.

## Naming

- Lowercase, dot-separated paths. Use kebab-case within a segment only when the segment is a multi-word concept (`font-size`), otherwise single words.
- The dot notation is a path, not a JSON key. `color.action.primary` means the token `primary` nested in the groups `action` and `color`. In the JSON file each segment is a nested object, and a `.` is never part of a name. The spec forbids `.` in names (2025.10 §5.1.1), and token paths are formed by joining group and token names with periods (draft `format/groups.md`, Path Construction). Use the dotted form only in aliases such as `{color.action.primary}`, in documentation, and in the validator's messages.
- Semantic tokens use `category.role.variant[.state]`, e.g. `color.action.primary`, `color.text.muted`. Primitives (`color.palette.blue.500`) and component tokens (`button.background.default`, which starts with the component) are the exceptions. Each tier's pattern is applied everywhere.
- Order from general to specific.
- A name is either a token or a group, never both. When a token needs states, make it a group with `$root` for the base: `color.action.primary.$root` and `color.action.primary.hover`.
- Spell words out. Avoid abbreviations that hide meaning (`btn.bg.dflt` is wrong; `button.background.default` is right).
- Semantic tokens alias primitives only, never other semantic tokens. Chained aliases are hard to maintain.
- Do not encode a value in a semantic name (`color.blue.button` is wrong; `color.action.primary` is right).
- Do not start names with `$` or include `{`, `}`, or `.` inside a segment.

## Descriptions and deprecation

- Every semantic and component token has `$description`.
- Documentation is required to complete a new token or component. A change is not ready to merge until its description is written and its usage is documented, following the Figma design-systems guidance. Usage guidelines and examples are part of the documentation, not a later task.
- Deprecate with `$deprecated` and name the replacement. Remove only after usages are migrated and the user confirms.

## Usage in components

- Prefer an existing shared component before using tokens directly (Spectrum, GitLab).
- Components use semantic tokens, never primitives. If none fits, add a semantic token. Use component tokens only within their own component.
- Choose a token by its meaning, never because its value looks right. A token that matches a color by accident can break in another theme (Atlassian).
- Reserve status and emphasis colors for their meaning. Do not use a danger color for decoration (Red Hat reserves red-orange for danger and error states).
- Use canvas tokens for page backgrounds and surface tokens for contained sections (Red Hat).
- No hardcoded color, spacing, radius, or typography values in components when a token exists.
- Reference tokens through the generated custom properties, not through raw JSON.
- A new hardcoded value that is needed once may stay local, but add a token if it appears twice.

## Types

- Set `$type` on the nearest group when all children share it.
- Never infer a type from a value.
- Use only types defined in the Format and Color modules. Read `.agents/skills/design-tokens/references/2025.10/format/` before using a composite type, and `.agents/skills/design-tokens/references/2025.10/color/` before writing a color.

## Anti-patterns

- Magic numbers and undocumented values in components (for example arbitrary z-index or spacing values).
- Hand-copying values into platform code (CSS, Swift, Android). Generate them from the token source.
- Identical tokens with different meanings, or different tokens with the same meaning, across teams.
- Token sprawl: a long list of tokens with no clear use. Keep the palette small and add a component token only when a semantic token cannot express the difference.
- Adding tokens for a single-platform product with one small team when plain CSS variables would do. Use the full token workflow only when several platforms, brands, or teams need it.

## Governance

- Git is the source of truth for tokens. Figma is the authoring tool; a merged pull request is what makes a change official.
- The pipeline stages (check, build, test, publish, notify) and their steps are in `design-tokens-workflow`, section "Publish and preview".
- Chosen variant: pull request with manual approval (not trunk-based publishing). Changes reach the main branch only through an approved pull request.
- Documentation: the pipeline generates HTML documentation and publishes it to a preview environment. Approval happens after the preview is reviewed.
- Return to Figma: explicit and manual, started by a person. It is never automatic and never runs on merge.
- Release notes: every published version has a running list of changes. The tool that writes it is pending with the versioning decision (changesets or semantic-release).
- Versioning: the scope of each release is communicated with semantic versioning. Pending: the versioning tool that enforces it.
- Packaging: tokens are distributed as a library. Consumers adopt a new version by updating their dependency, not by copying files. Pending the decision on a separate tokens repository.
- Changes to high-risk tokens (for example the primary brand color) require a manual approval step.
- Breaking renames require a deprecation step first.
- Tokens generated by AI tools (for example Figma's agent) are drafts. Review them against these rules, validate them, and commit them through git like any other change. AI does not fix gaps in the design system itself.
- Record new token-related skills and instructions in `.agents/registry.json` and `docs/reference/agent-resources-catalog.md`.

## Token Lifecycle & Automatic Versioning Across All Four Tiers

Every token module across all 4 tiers (`foundations`, `semantics`, `themes`, `components`) tracks its own SemVer and lifecycle status inside `$extensions["com.design-system.lifecycle"]` (override namespace via `DTOKENS_LIFECYCLE_NS`), paired with a tier-aware global package rollup (`--rollup`):

| Tier | Folder | Where `$extensions` lives | Module SemVer role | Global Rollup Impact |
| :--- | :--- | :--- | :--- | :--- |
| **Foundations** | `tokens/base/` | Single root group (or document root) | Internal scale revisions (`draft`/`stable`) | Capped at global `minor` / `patch` (private layer) |
| **Semantics** | `tokens/semantic/` | Document root (multi-group files) or single root group | Public role API contract | Drives global `major` on `stable` breaking changes |
| **Themes** | `tokens/themes/` | Document root (avoids colliding on shared `brand` root) | Independent mode and brand maturity (one file per brand) | Drives global `major` on `stable` breaking changes |
| **Components** | `tokens/components/` | Component root group | Independent per-component contract | Drives global `major` on `stable` breaking changes |

- **Allowed `status` values**: `draft` (`0.y.z`), `beta` (`0.y.z` or `>=1.0.0`), `stable` (`>=1.0.0`), `deprecated` (paired with native DTCG `$deprecated`).
- **Leaf-token overrides**: Individual tokens may optionally declare `$extensions["com.design-system.lifecycle"]` with `status`, `since` (`YYYY-MM-DD` or SemVer), and `replacement` without needing a per-token `version` counter.
- **Automatic activation**: `.agents/hooks/auto-version-component-tokens` (installed into target repos via `ai-core attach` / `ai-core pull`) runs `.agents/skills/design-tokens-workflow/scripts/version_tokens.py --tokens tokens --tier all --auto --stage` and `validate_tokens.py` on staged `tokens/` changes, idempotently diffing against the base branch (`main`/`HEAD`). Use `--rollup` for release version calculation.

## Proposals under review

Not adopted. Each needs a decision before it becomes a rule.

- **Semantic categories** (Contentful, 2024): Role (background, text, icon, border), Interactive (default, hover, active, disabled), Emphasis (bold, subtle, minimal), Variation (inverted), Brand (primary, secondary), Feedback (warning, danger, success). The question is whether this list becomes a closed vocabulary for the `role` segment of semantic names. Contentful's pattern for these is `--[role]-[x-axis]-[y-axis]`; ours is `category.role.variant[.state]`.
- **Typography modes per breakpoint** (Figma collection with `desktop`, `tablet`, `mobile`): our rules do not cover responsive values. The question is whether they map to a Resolver modifier and how that affects the theme contract.

## Sources

Company examples. They show how teams apply the tiers, naming, and modes. They are not rules; a rule must come from the specification or from a decision in this file.

- Adobe Spectrum, Design data and tokens (guidance, fully read): https://spectrum.adobe.com/foundations/design-data/design-tokens
- Atlassian Design System, Tokens (guidance, fully read): https://atlassian.design/foundations/tokens/design-tokens
- eBay Playbook, Tokens (guidance, fully read): https://playbook.ebay.com/design-system/tokens
- GitLab Pajamas, Design tokens (guidance, partially read; about half of the page, the rest from a summary): https://design.gitlab.com/product-foundations/design-tokens/
- Red Hat Design System, Design tokens (reference docs, partially read; about 60% of the page): https://red-hat-design-tokens.netlify.app/
- Dell Design System, Tokens (partially read; only the introduction loaded): https://www.delldesignsystem.com/getting-started/tokens
- Material Design 3, Design tokens overview (not read; the page returned only its title): https://m3.material.io/foundations/design-tokens/overview
- SAP Design System, Design tokens (not read; the server returned HTTP 403): https://www.sap.com/design-system/digital/foundations/tokens/design-tokens
- Project Wallace, Design tokens (a CSS analysis tool, not guidance): https://www.projectwallace.com/design-tokens
- design.dev, Design systems guide (a third-party educational guide with promotional content, not a company system): https://design.dev/guides/design-systems/

Other sources:

- W3C DTCG 2025.10 official reports (principal / default; mirrored in the skill's `.agents/skills/design-tokens/references/2025.10/`): https://www.w3.org/community/reports/design-tokens/CG-FINAL-format-20251028/, https://www.w3.org/community/reports/design-tokens/CG-FINAL-color-20251028/, https://www.w3.org/community/reports/design-tokens/CG-FINAL-resolver-20251028/
- W3C DTCG working draft (support / preview; mirrored in the skill's `.agents/skills/design-tokens/references/drafts/`): https://www.designtokens.org/tr/drafts/
- W3C DTCG 2025.10 support pages: https://www.designtokens.org/tr/2025.10/
- Fowler, Design token-based UI architecture: https://martinfowler.com/articles/design-token-based-ui-architecture.html
- Figma, Design token architecture: https://www.figma.com/resource-library/design-token-architecture/
- Figma, Design tokens: https://www.figma.com/resource-library/design-tokens/
- Contentful, Design token system (2024; secondary source for structure and examples; the page is promotional and its final sections were not read in full): https://www.contentful.com/blog/design-token-system/
- UXPin, What are design tokens: https://www.uxpin.com/studio/blog/what-are-design-tokens/
- The Design System Guide, Design tokens: https://thedesignsystem.guide/design-tokens
- Figma, AI design token generator (marketing page, not technical documentation): https://www.figma.com/solutions/ai-design-token-generator/
- CSS Architecture, Multi-brand theming and white-label token architecture: https://www.css-architecture.com/multi-brand-theming-white-label-token-architecture/ (secondary source; some of its naming examples are internally inconsistent, so it is used for structure only)
