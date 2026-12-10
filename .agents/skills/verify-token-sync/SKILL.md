---
name: verify-token-sync
description: Checks that the Tokens tables of the component templates and the Figma component pages match the built design token values in tokens/ (dist/json). Reports every hex difference and every row without a source, without changing anything. Use when asked to verify, audit or check that Figma, templates and token sources are in sync, after a change in tokens/, or before a release of the design system. Do not use to edit tokens (use design-tokens-workflow), to export docs (use generate-design-token-docs), or to write variables into Figma (use sync-figma-token).
compatibility: Python 3.9+ (standard library only). Needs built token JSON (dist/json/*.json) and the component templates folder. Figma checks need the figma MCP server for a read-only export.
metadata:
  author: Edward Ovares
  version: "1.0"
---

# Verify token sync

Compares three sources for the component **Tokens** tables and reports differences. It is read-only: it never edits templates, docs or Figma.

| Source | Where | Role |
| :--- | :--- | :--- |
| Token build | `dist/json/<light>.json`, `dist/json/<dark>.json` | Authority (built from `tokens/`) |
| Templates | `.agents/templates/components/component-*.html`, table `aria-label="Tokens"` | Documentation templates |
| Figma | Components pages, table `Tokens table` | Design file, read with `use_figma` |

The script `scripts/check_token_sync.py` compares hex values. Row names are matched by component and token name. Rows that name a group (no leaf in the build, for example `typography.body.default`) are counted and not compared.

## Procedure

1. **Confirm the build is current.** Run the project's token build so `dist/json` reflects `tokens/`. If the build is missing or older than `tokens/`, stop and report it. Never check against stale output.
2. **Check templates against the build.** Run:
   ```bash
   python3 <skill>/scripts/check_token_sync.py --dist-dir dist/json --light <light>.json --dark <dark>.json --templates .agents/templates/components
   ```
   Exit `0` means no differences. Exit `1` lists each difference as `<source> <component> <token> <side>: <found> != <expected>`. Exit `2` means bad input (missing build or folder).
3. **Check Figma (optional, read-only).** Run `references/figma-read-tokens.js` with `use_figma` (read only, never write; load the `figma-use` skill first). It returns one object per Tokens row: `{"component", "token", "light", "dark"}`. Save the returned array as JSON in a scratch folder, not in the repository (format: `references/figma-rows.example.json`). Then run step 2 with `--figma <file.json>`.
   A future option is the Figma REST API with a personal token from an environment variable. It is not set up, and tokens expire after 90 days, so it stays optional.
4. **Report.** Give the summary: rows per source, rows checked against the build, group rows not checked, and the number of differences. Quote each difference line. Do not describe a result you did not run.
5. **Fix only after approval.** If differences exist, list them and ask which source to correct. Token values change only in `tokens/` (use `design-tokens-workflow`). Template and Figma changes follow the project rules for component tables.

## Output rules

- The script output is JSON followed by one line per difference. Report both.
- A difference means a hex value differs between two sources for the same component and token. Empty values are not compared.
- Group rows and rows without a template match are reported as counts, not as failures. A count above zero is a reason to review, not an automatic failure.
- Dimension rows (px and ms) are checked when the value is a plain number with a unit. Font, motion curve and other composite rows are not checked. Say so in the report.
- Output is in English.

## Verify the skill

Run the tests before reporting that the checker works:

```bash
python3 -m unittest discover -s <skill>/scripts -p 'test_*.py'
```
