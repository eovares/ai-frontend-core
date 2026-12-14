# Adapter verification (shared rules, T4)

Results of checking whether each assistant loads the rules delivered in an attached repository's `AGENTS.md`.

## Method

1. Create a throwaway git repository with a `PROJECT.md`.
2. Run `ai-core attach . --profile minimal --mode copy`.
3. Ask the tool, in its own non-interactive mode, to quote the sentence the rules require before a commit ("Present the verified files and the proposed Conventional Commit message.").
4. Control: run the same question in an empty repository. The expected answer is `NONE`.

## Results

| Tool | Installed | Quoted the sentence | Control | Notes |
| --- | --- | --- | --- | --- |
| Claude Code | yes | yes | `NONE` | Probe ran in print mode with file reads not forbidden by the tool. |
| GitHub Copilot CLI | yes | yes | `NONE` | Probe ran with `--allow-all-tools`, so it could read the file. |
| Antigravity (`agy`) | yes | yes | not run | Probe ran in `plan` mode; no control. |
| Gemini, Qwen Code, Codex, OpenCode, Cursor, Windsurf, Kimi, Hermes | no | not tested | not tested | Not installed on the verification machine. |

## Limits

The probes cannot separate "rules loaded into context" from "the tool read `AGENTS.md` itself", because file reads were not disabled. A result is evidence that the rules reach the tool, not proof of how.

## Next steps

- Re-run with file reads disabled for Claude Code, Copilot and Antigravity, and add the control for Antigravity.
- Test the remaining tools once installed.
- Only then change `verified` flags in `.agents/governance.json`.
