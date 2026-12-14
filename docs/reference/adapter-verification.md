# Adapter verification (shared rules, T4)

Results of checking whether each assistant loads the rules delivered in an attached repository's `AGENTS.md`.

## Method

1. Create a throwaway git repository with a `PROJECT.md`.
2. Run `ai-core attach . --profile minimal --mode copy`.
3. Ask the tool, in its own non-interactive mode, to quote the sentence the rules require before a commit ("Present the verified files and the proposed Conventional Commit message.").
4. Control: run the same question in an empty repository. The expected answer is `NONE`.

## Results

First round (file reads not disabled):

| Tool | Installed | Quoted the sentence | Control | Notes |
| --- | --- | --- | --- | --- |
| Claude Code | yes | yes | `NONE` | Print mode, tools not restricted. |
| GitHub Copilot CLI | yes | yes | `NONE` | `--allow-all-tools`, so it could read the file. |
| Antigravity (`agy`) | yes | yes | not run | `plan` mode; no control. |

Second round (no tools; `claude --tools ""`, `copilot --available-tools="" --no-custom-instructions`):

| Tool | Quoted the sentence | Control | Notes |
| --- | --- | --- | --- |
| Claude Code | yes, and cited `AGENTS.md` by name | `NONE` | Answered with no tool calls, so the rules were already in context. |
| GitHub Copilot CLI | no (`NONE`) | not run | With `--no-custom-instructions` the rules are not loaded. The earlier pass therefore depended on custom instructions being read. |
| Antigravity (`agy`) | not run | not run | No flag found that disables its tools. |

Not installed on the verification machine: Gemini, Qwen Code, Codex, OpenCode, Cursor, Windsurf, Kimi, Hermes.

## Limits

The first round could not separate "rules loaded" from "the tool read `AGENTS.md`". The second round can, for Claude Code: it answered with no tools available. For Copilot, the rules reach it through custom instructions. Antigravity is still unresolved.

## Next steps

- Find a way to disable Antigravity's tools, and run its control.
- Test the remaining tools once installed.
- Only then change `verified` flags in `.agents/governance.json`.
