# Orca guide

How to use [Orca](https://orca.dev/) with projects attached to `ai-frontend-core`. Orca runs coding agents (Claude Code, Codex, Gemini CLI, Copilot CLI, Qwen Code and others) side by side, each task in its own git worktree.

## 1. What changes with worktrees

A new worktree only contains files tracked by Git. Everything that `ai-core attach` adds is excluded from Git, so a new Orca worktree starts without:

- `.agents/` (skills, agents, instructions, prompts, MCP source)
- the local `AGENTS.md` and the adapters (`CLAUDE.md`, `GEMINI.md`, `QWEN.md`, `.cursorrules`, `.windsurfrules`, `.github/copilot-instructions.md`)
- `.mcp.json`, `opencode.json`, `.qwen/settings.json`, `.vscode/mcp.json` and the AI ignore files
- `.agents/context/` (local AI context)

The setup script below restores all of this in each new worktree.

## 2. Set up each new worktree

Use the hub script `.agents/scripts/orca-worktree-setup.sh` as the repository's Orca setup command.

1. In Orca, open **Settings > Project Settings**, choose the project, then **Hooks & cleanup**.
2. Set **Setup script** to:

   ```bash
   "$ORCA_ROOT_PATH/.agents/scripts/orca-worktree-setup.sh"
   ```

3. Set **When to run** to **Run by default** (or **Ask every time**).
4. Turn on **Wait for setup to complete before starting agent**, so agents start with the rules loaded.
5. Open **Advanced > Command source** and choose **Local only**, so the hub is not mentioned in the project's committed files (`orca.yaml`). If **orca.yaml only** is selected, Orca ignores the local script. According to [Orca's documentation](https://github.com/stablyai/orca/blob/main/docs/site/content/docs/model/orca-yaml.mdx), when no source has been chosen, a non-empty local script selects **Local only** by itself; check the value anyway.

Settings of the three projects, checked in Orca on 2026-12-13:

| Project | Setup script | When to run | Wait for setup | Command source |
|---|---|---|---|---|
| `ai-frontend-core` | `"$ORCA_ROOT_PATH/.agents/scripts/orca-worktree-setup.sh"` | Run by default | On | Local only |
| `design-tokens` | `npm install && "$ORCA_ROOT_PATH/.agents/scripts/orca-worktree-setup.sh"` | Run by default | On | Local only |
| `design-system-web-components` | `npm install && "$ORCA_ROOT_PATH/.agents/scripts/orca-worktree-setup.sh"` | Run by default | On | Local only |

In a repository that uses npm, put `npm install &&` before the script, so the new worktree can run its tests. Tested on 2026-12-13 with a `design-tokens` worktree: the script ran after `npm install`, `.agents/` was linked to the hub and `context/` to the primary checkout, the tree stayed clean, and `npm test`, `test:tokens`, `lint` and `build` passed. npm blocked the install scripts of `@parcel/watcher`, `esbuild` and `fsevents` without breaking those commands (`npm install-scripts ls` lists them). `design-system-web-components` has not been tested.

The script reads the primary checkout's `.agents/.core-state.json` and attaches the same profiles and mode. It needs `ai-core` on `PATH` (`python3 .agents/scripts/agents-manager.py install-cli`). It does nothing when the primary checkout is not attached, and running it twice gives the same result.

`$ORCA_ROOT_PATH` and `$ORCA_WORKTREE_PATH` exist only when Orca runs the command. To run it by hand from a worktree, write the paths out:

```bash
ORCA_ROOT_PATH=/path/to/primary ORCA_WORKTREE_PATH="$PWD" /path/to/primary/.agents/scripts/orca-worktree-setup.sh
```

### In the `ai-frontend-core` hub

Use the same setup command in the hub. Its rules and resources are tracked by Git, so the script only links `.agents/context/` to the primary checkout. The hub's `.gitignore` ignores `/.agents/context` (only its `.gitkeep` is tracked), so the link never shows in `git status`. Worktrees created from commits before this rule show the link as untracked until they are updated.

## 3. Shared local context

The script links the worktree's `.agents/context/` to the primary checkout's `.agents/context/`. Every worktree of a project then reads and writes the same local context, including the session hand-off notes.

- Work in the folder or file of your task's topic, and write the worktree name next to your entry in a shared hand-off note, so parallel agents do not overwrite each other.
- `ai-core detach` and `detach --purge` in a worktree remove only the link, never the shared files.
- If a worktree already has its own `.agents/context/` folder, the script leaves it as it is and prints a warning: that worktree does not share context.

## 4. Permissions

Orca starts new agents with each CLI's permission-bypass flag pre-filled (for example `--dangerously-skip-permissions` for Claude Code). Orca's documentation states that a worktree is an isolated checkout, not a security sandbox.

- Set **Settings > Agents > Agent Permissions** to **Manual**.
- Use bypass only for a task you have reviewed, and never for a task that moves, renames or deletes files outside its own worktree.

## 5. MCP servers

Orca keeps its own MCP server list (**Settings > MCP servers**) and shows the repository's `.mcp.json` read-only. `.agents/mcp.json` stays the single source. Add a server to Orca only when an agent needs it and cannot read the project's MCP file.

## 6. Parallel work

- One worktree is one task, with its spec in `spec/<feature>/` or `openspec/changes/<change>/`, or a topic in `.agents/context/`.
- Do not run repository-wide moves, renames or clean-ups while other worktrees of the same project are active. Check with `git worktree list`.
- Each worktree reaches `main` through its own pull request (see `AGENTS.md`, rule 11).

## 7. Closing a worktree

- Merge or close its pull request first.
- Delete the worktree from Orca. Orca removes the folder and the branch after confirmation, and keeps branches with unmerged commits for review.
- Run the `prune-merged-branches` skill to find other local branches that are already merged. It never deletes a branch checked out in a worktree.

## 8. Bot team configuration

Settings of the Orca bots as of 2026-12-13. Role definitions are in `.agents/agents/`.

| Bot | Agent and model | Effort | Bound project | State |
|---|---|---|---|---|
| Bot Product Owner | Claude Code, Haiku 5.5 | Low | None (standalone) | Active |
| Bot Reviewer | Claude Code, Haiku 5.5 | Medium | None (standalone) | Active |
| Bot Design Systems Engineer | Antigravity, Gemini 4 Hydrogen | Low | `design-tokens` | Active |
| Bot UI Engineer | Antigravity, Gemini 4 Hydrogen | Low | `design-system-web-components` | Active |
| Bot Analyst | Claude Code, Haiku 5.5 | Medium | `design-tokens` | Paused |
| Bot Tech Writer | Claude Code, Haiku 5.5 | Low | `design-tokens` | Paused |

All bots use **Ask for approval** permissions and have **Look around** off. Set permissions in **Settings > Bots**, choose the bot, then **Permissions**.

- The engineers write code with Gemini and the reviewer checks it with Claude, so one model does not review its own work.
- After changing a bot's agent, check the effort in the chat bar. Switching to Antigravity set it to High.
- Start a new chat for each task. Haiku 5.5 costs five times more on prompts over 100,000 tokens ([pricing](https://platform.claude.com/docs/en/about-claude/pricing)).
- Claude and Antigravity have separate quotas. Google publishes no numbers for Antigravity; check it in Orca's usage bar or with `agy usage`.

### Who does what

| Work | Bot | Engine |
|---|---|---|
| Planning and triage | Product Owner | Claude |
| Analysis and specs | Analyst (paused) | Claude |
| Code implementation | Design Systems Engineer and UI Engineer | Antigravity |
| Pull request review | Reviewer | Claude |
| Documentation | Tech Writer (paused) | Claude |

The flow is: **Claude plans → Gemini implements → Claude reviews → the owner merges**. Which changes need a spec first is defined in [`sdd-spec-tracks.md`](sdd-spec-tracks.md).

## 9. Not verified yet

- Whether the Antigravity engineer bots complete an Issue at Low effort, and whether Memory upkeep runs for them.
- Whether Orca's `worktree.sharedDirectories` and `.worktreeinclude` accept paths ignored only through `.git/info/exclude`. The setup script does not depend on them.
- Orca's skills registry, hooks and memory pages were not reviewed. Orca's own skills (`orca-cli`, `orchestration`, `orca-computer-use`) are installed per user in `~/.agents/skills/` and are not part of this hub.

## Sources

- [Orca documentation](https://orca.dev/docs)
- [Worktrees](https://orca.dev/docs/model/worktrees)
- [`orca.yaml`](https://orca.dev/docs/model/orca-yaml)
- [Supported agents](https://orca.dev/docs/agents/supported)
- [MCP servers](https://orca.dev/docs/agents/mcp-servers)
