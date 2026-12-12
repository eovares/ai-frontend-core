---
name: generate-design-token-docs
description: Exports a repository's design tokens (W3C DTCG JSON in tokens/) as documentation, Markdown under the docs folder or one HTML file under dist/, and updates existing exports when the tokens change. Use when asked to document, export, render or update the design tokens as docs or HTML. Do not use to edit token JSON, to validate token files, or to sync Figma variables.
compatibility: Works in any repository that has a tokens/ folder and an npm script named docs:export that runs the exporter. The exporter needs Python 3.9+ and only the standard library.
metadata:
  author: Edward Ovares
  version: "2.0"
---

# Generate design token docs

This skill runs the repository's own export command. It does not contain the exporter, the templates or the page rules. Those live in the repository that owns the tokens.

## Procedure

Run every command from the root of the repository that has `tokens/`.

1. **Check the repository.** Confirm that `tokens/` exists and has JSON token files, and that `package.json` has a `docs:export` script. If either is missing, stop and report it. Never invent tokens or change the script.
2. **Ask the output mode first:** `docs` (Markdown) or `html` (one file). Do not start before the answer, unless the user already named the mode.
3. **Ask for the parts** only in `html` mode, where the base part is always included. In `docs` mode, export every part.
4. **Dry run first:** `npm run docs:export -- --mode <docs|html> [--parts <list>] --dry-run`. Show the new, updated, unchanged and stale files to the user.
5. **Export:** the same command without `--dry-run`.
6. **Update mode:** re-running rewrites only the files whose content changed. Files no longer generated are reported as `stale` and kept. Pass `-- --prune` only after the user confirms they can be deleted.
7. **Verify:** run the repository's test command for the exporter, if it has one, and open one generated file to check its tokens and aliases. Report the counts per part, new, updated, unchanged and stale files, and the warnings.
8. **Stop at the export.** This skill never writes to Figma, and it never publishes or commits. Any next step belongs to the user.

## Output rules

- Exported files are generated. Never edit them by hand. Change the source tokens and export again.
- Aliases appear as the reference followed by the resolved value. An alias that cannot be resolved is marked as unresolved and reported as a warning.
- Deprecated tokens keep their row and say so.
- Definition and meaning text come from `$description` in the token files. A missing description is reported as a count, not invented.

## Limits

- The exporter reads one token per DTCG object (a node with `$value`). It does not evaluate resolver modifiers.
- Repeated names across brand or mode files are reported as warnings, not merged. Check them before trusting the export.
- Page layout, table columns and brand choices belong to the repository, not to this skill.
