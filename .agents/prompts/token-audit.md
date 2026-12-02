# Prompt: Design Tokens Audit & W3C DTCG Compliance

## Purpose
Audit design token definitions, aliases, modes/resolvers, contrast ratios, and Figma synchronization against the W3C Design Tokens Community Group (DTCG) 2025.10 specification and workspace governance.

## Inputs
- `tokens_root`: Path to token source files or resolver configuration.
- `target_themes`: List of modes/themes to validate (e.g., `light`, `dark`, `high-contrast`).
- `figma_sync_required`: `true` or `false`.

## Checklist / Execution Steps
1. Read `.agents/instructions/tokens.md` and `.agents/skills/design-tokens/SKILL.md`.
2. Verify token anatomy (`$value`, `$type`, `$description`), tier boundaries (primitive → semantic → component), alias chains, and naming conventions.
3. Run `.agents/skills/design-tokens/scripts/validate_tokens.py` (when applicable) and cross-check color contrast (WCAG AA/AAA), focus ring metrics (WCAG 2.4.13), and spacing increments using `.agents/skills/design-system-auditor/SKILL.md` and `.agents/skills/kb-design-system/SKILL.md`.
4. If `figma_sync_required` is `true`, follow `.agents/skills/sync-figma-token/SKILL.md` or `.agents/skills/audit-design-system/SKILL.md` to detect drift between code tokens and Figma variables.

## Expected Output
- Structured findings table grouped by severity (`ERROR`, `WARN`, `INFO`) with file paths and token names.
- Concrete remediation steps for broken aliases, missing `$type`, or contrast failures.
