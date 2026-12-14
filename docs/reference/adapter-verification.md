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

Third round (`copilot --available-tools=""`, default instructions; `copilot instruction list`; `agy` control):

| Tool | Quoted the sentence | Control | Notes |
| --- | --- | --- | --- |
| GitHub Copilot CLI | yes, with tools off | `NONE` (empty repo) | `copilot instruction list` names `AGENTS.md` as a repository instruction source. `--no-custom-instructions` removes it at runtime; `instruction list` ignores that flag. |
| Antigravity (`agy`) | yes | `NONE` (empty repo) | No flag found to disable tools; plan mode still permits reads. |

## Limits

Claude Code and Copilot CLI load `AGENTS.md` without tools (Claude Code cites it by name). Antigravity loads it and the empty control is `NONE`, but it cannot run with tools off, so loaded-versus-read stays open.

## Next steps

- Find a way to disable Antigravity's tools to close its open question.
- Test Gemini, Qwen Code, Codex, OpenCode, Cursor and Windsurf once installed.
- Test the remaining tools once installed.
- Only then change `verified` flags in `.agents/governance.json`.
