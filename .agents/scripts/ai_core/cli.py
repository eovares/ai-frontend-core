"""
Argparse CLI parser and dispatcher for ai_core / agents-manager.py.
"""

import argparse

from .agents_md import cmd_generate_agents_md
from .attach import cmd_attach, cmd_detach, cmd_profile, cmd_status
from .changelog import cmd_changelog
from .config import cmd_cores, cmd_install_cli, cmd_register
from .conform import cmd_conform, cmd_context
from .discover import cmd_discover
from .doctor import cmd_doctor, cmd_init
from .ignore import cmd_ignore
from .manifest import cmd_profiles
from .mcp import cmd_mcp
from .registry import (
    cmd_add,
    cmd_export,
    cmd_info,
    cmd_list,
    cmd_neutralize,
    cmd_remove,
    cmd_sync,
    cmd_update,
)
from .sync import cmd_promote, cmd_pull
from .verify import cmd_analyze, cmd_verify


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Universal Agent Resource Manager & AI Frontend Core Hub CLI.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    # CORE HUB DISTRIBUTION & IP-PROTECTED INJECTION COMMANDS
    reg_p = subparsers.add_parser("register", help="Register a named AI core hub profile (e.g., frontend, backend, database).")
    reg_p.add_argument("--core-name", help="Profile name (defaults to inferred repo name, e.g., frontend)")
    reg_p.add_argument("--path", help="Optional explicit hub directory path (defaults to current core repo)")
    reg_p.add_argument("--default", action="store_true", help="Set this core profile as the default for `ai-core`")
    reg_p.set_defaults(func=cmd_register)

    cores_p = subparsers.add_parser("cores", help="List all registered AI core profiles (frontend, backend, database, etc.).")
    cores_p.set_defaults(func=cmd_cores)

    prof_p = subparsers.add_parser("profiles", help="List available selective injection profiles from .agents/profiles.json.")
    prof_p.add_argument("--tokens", action="store_true", help="Estimate approximate context token footprint per profile")
    prof_p.set_defaults(func=cmd_profiles)

    icli_p = subparsers.add_parser("install-cli", help="Install the global 'ai-core' CLI launcher into PATH and register this core.")
    icli_p.add_argument("--core-name", help="Profile name to register (defaults to inferred repo name, e.g., frontend)")
    icli_p.add_argument("--bin-dir", default="~/.local/bin", help="Target directory in PATH (default: ~/.local/bin)")
    icli_p.add_argument("--name", default="ai-core", help="Executable name (default: ai-core)")
    icli_p.set_defaults(func=cmd_install_cli)

    att_p = subparsers.add_parser("attach", help="Inject private ai-frontend-core layer into a target repo with IP protection.")
    att_p.add_argument("target", nargs="?", help="Target repository directory (defaults to current working directory)")
    att_p.add_argument("--mode", choices=["symlink", "copy"], default="symlink", help="Injection mode: symlink (local live sync) or copy (remote/container isolation)")
    att_p.add_argument("--profile", help="Selective resource profile(s), comma-separated (e.g. design-tokens,figma, qa-testing, docs-writing, cicd-security, or auto)")
    att_p.add_argument("--add-profile", help="Add profile(s) (comma-separated) to existing attached profiles")
    att_p.add_argument("--remove-profile", help="Remove profile(s) (comma-separated) from existing attached profiles")
    att_p.add_argument("--force", action="store_true", help="Overwrite existing tracked adapters if present")
    att_p.add_argument("--allow-non-git", action="store_true", help="Allow attaching to a directory without Git")
    att_p.add_argument("--no-hook", action="store_true", help="Skip installing the anti-leak pre-commit Git hook")
    att_p.set_defaults(func=cmd_attach)

    det_p = subparsers.add_parser("detach", help="Cleanly unmount ai-frontend-core files, exclusions, and hook from a target repo.")
    det_p.add_argument("target", nargs="?", help="Target repository directory (defaults to current working directory)")
    det_p.add_argument("--purge", action="store_true", help="Also delete project-local files under .agents/ (e.g., local memory)")
    det_p.set_defaults(func=cmd_detach)

    pull_p = subparsers.add_parser("pull", help="Downstream sync: refresh an attached target repo from ai-frontend-core.")
    pull_p.add_argument("target", nargs="?", help="Target repository directory (defaults to current working directory)")
    pull_p.add_argument("--mode", choices=["symlink", "copy"], help="Optionally switch injection mode during pull")
    pull_p.add_argument("--profile", help="Optionally switch selective injection profile during pull (or 'auto')")
    pull_p.add_argument("--git-pull", action="store_true", help="Run `git pull --ff-only` inside ai-frontend-core first")
    pull_p.add_argument("--all", action="store_true", help="Pull updates into every attached repository recorded in fleet config")
    pull_p.set_defaults(func=cmd_pull)

    prom_p = subparsers.add_parser("promote", help="Upstream sync: promote a new/updated resource from a target repo into ai-frontend-core.")
    prom_p.add_argument("name", help="Name of the resource to promote (e.g., skill or instruction name)")
    prom_p.add_argument("target", nargs="?", help="Target repository directory (defaults to current working directory)")
    prom_p.add_argument("--type", help="Optional resource type (skill, agent, instruction, prompt, hook, plugin, script, schema)")
    prom_p.add_argument("-y", "--yes", action="store_true", help="Apply promotion without interactive confirmation")
    prom_p.set_defaults(func=cmd_promote)

    stat_p = subparsers.add_parser("status", help="Inspect attachment state, hub parity, and Git IP leak safety for a target repo.")
    stat_p.add_argument("target", nargs="?", help="Target repository directory (defaults to current working directory)")
    stat_p.add_argument("--all", action="store_true", help="Show fleet status across all recorded attached repositories")
    stat_p.set_defaults(func=cmd_status)

    prof_p = subparsers.add_parser("profile", help="Add, remove, or list active profiles on an attached target repo.")
    prof_sub = prof_p.add_subparsers(dest="profile_action", required=False)

    prof_add_p = prof_sub.add_parser("add", help="Add one or more profiles (comma-separated) to an attached repo.")
    prof_add_p.add_argument("names", help="Profile name(s), comma-separated (e.g. figma or figma,sdd)")
    prof_add_p.add_argument("target", nargs="?", help="Target repository directory (defaults to current working directory)")
    prof_add_p.add_argument("--mode", choices=["symlink", "copy"], help="Optionally switch injection mode")
    prof_add_p.set_defaults(func=cmd_profile, profile_action="add")

    prof_rm_p = prof_sub.add_parser("remove", help="Remove one or more profiles (comma-separated) from an attached repo.")
    prof_rm_p.add_argument("names", help="Profile name(s), comma-separated (e.g. figma)")
    prof_rm_p.add_argument("target", nargs="?", help="Target repository directory (defaults to current working directory)")
    prof_rm_p.add_argument("--mode", choices=["symlink", "copy"], help="Optionally switch injection mode")
    prof_rm_p.set_defaults(func=cmd_profile, profile_action="remove")

    prof_ls_p = prof_sub.add_parser("list", help="List active profiles on an attached repo.")
    prof_ls_p.add_argument("target", nargs="?", help="Target repository directory (defaults to current working directory)")
    prof_ls_p.set_defaults(func=cmd_profile, profile_action="list")
    prof_p.set_defaults(func=cmd_profile, profile_action="list")

    # CONFORM & CONTEXT AUDIT
    conf_p = subparsers.add_parser("conform", help="Analyze or conform a repository to governance rules.")
    conf_p.add_argument("target", nargs="?", help="Target repository directory (defaults to current working directory)")
    conf_p.add_argument("--report", action="store_true", help="Report mode only (default; writes only the report under .agents/context/conform/)")
    conf_p.add_argument("--execute", action="store_true", help="Ask for approval per file, then execute approved moves on chore/conform-<date>")
    conf_p.add_argument("--migrate-agents", action="store_true", help="Include AGENTS.md -> PROJECT.md migration (preview and approval required)")
    conf_p.add_argument("--undo", help="Undo an executed conform run using its manifest JSON")
    conf_p.set_defaults(func=cmd_conform)

    ctx_p = subparsers.add_parser("context", help="Manage or audit .agents/context/ local memory.")
    ctx_sub = ctx_p.add_subparsers(dest="context_action", required=True)
    ctx_audit_p = ctx_sub.add_parser("audit", help="Audit .agents/context/ for missing headers, unindexed files, and stale topics.")
    ctx_audit_p.add_argument("target", nargs="?", help="Target repository directory (defaults to current working directory)")
    ctx_audit_p.set_defaults(func=cmd_context)

    # DISCOVER & SUGGEST
    disc_p = subparsers.add_parser("discover", help="Scan a remote repo and suggest best resources to import.")
    disc_p.add_argument("url", help="GitHub or Git repository URL to inspect")
    disc_p.add_argument("--ref", help="Branch, tag, or commit to inspect (defaults to main)")
    disc_p.add_argument("--import-recommended", action="store_true", help="Automatically import all recommended resources")
    disc_p.add_argument("--import-all", action="store_true", help="Automatically import all discovered resources")
    disc_p.add_argument("-y", "--yes", action="store_true", help="Automatically accept cross-agent neutralization")
    disc_p.set_defaults(func=cmd_discover)

    # MCP MANAGEMENT
    mcp_p = subparsers.add_parser("mcp", help="Manage Model Context Protocol (MCP) server configurations.")
    mcp_sub = mcp_p.add_subparsers(dest="mcp_action", required=False)

    mcp_list_p = mcp_sub.add_parser("list", help="List configured MCP servers.")
    mcp_list_p.set_defaults(func=cmd_mcp, mcp_action="list")

    mcp_tmpl_p = mcp_sub.add_parser("templates", help="List popular MCP server presets.")
    mcp_tmpl_p.set_defaults(func=cmd_mcp, mcp_action="templates")

    mcp_add_tmpl = mcp_sub.add_parser("add-template", help="Add a popular MCP server preset.")
    mcp_add_tmpl.add_argument("template_name", help="Preset name (e.g. filesystem, fetch, sqlite, github, memory)")
    mcp_add_tmpl.set_defaults(func=cmd_mcp, mcp_action="add-template")

    mcp_add_p = mcp_sub.add_parser("add", help="Register a custom MCP server.")
    mcp_add_p.add_argument("name", help="Unique identifier for the MCP server")
    mcp_add_p.add_argument("--cmd", required=True, help="Command executable (e.g. npx, uvx, python3, node)")
    mcp_add_p.add_argument("--args", nargs="*", help="Arguments passed to the command")
    mcp_add_p.add_argument("--env", nargs="*", help="Environment variables in KEY=VALUE format")
    mcp_add_p.add_argument("--description", help="Description of the MCP server tools")
    mcp_add_p.set_defaults(func=cmd_mcp, mcp_action="add")

    mcp_rm_p = mcp_sub.add_parser("remove", help="Remove an MCP server.")
    mcp_rm_p.add_argument("name", help="Identifier of the MCP server to remove")
    mcp_rm_p.set_defaults(func=cmd_mcp, mcp_action="remove")

    mcp_sync_p = mcp_sub.add_parser("sync", help="Synchronize .agents/mcp.json to .vscode/mcp.json, .mcp.json, opencode.json, and .qwen/settings.json.")
    mcp_sync_p.set_defaults(func=cmd_mcp, mcp_action="sync")

    mcp_exp_p = mcp_sub.add_parser("export", help="Export .agents/mcp.json in a tool-specific format (hermes, opencode, qwen).")
    mcp_exp_p.add_argument("--format", choices=["hermes", "opencode", "qwen"], default="hermes", help="Target tool format (default: hermes)")
    mcp_exp_p.set_defaults(func=cmd_mcp, mcp_action="export")

    mcp_p.set_defaults(func=cmd_mcp, mcp_action="list")

    # ADD / CREATE / IMPORT
    add_p = subparsers.add_parser("add", help="Add or scaffold an agent resource (alias: create).")
    add_p.add_argument("type", help="Resource type: skill, agent, instruction, plugin, prompt, schema, script, hook, mcp")
    add_p.add_argument("name", help="Name or identifier of the resource")
    add_p.add_argument("--url", help="GitHub or Git repository URL to clone from")
    add_p.add_argument("--ref", help="Branch, tag, or commit to checkout (defaults to main)")
    add_p.add_argument("--subpath", help="Folder or file path inside the remote repository")
    add_p.add_argument("--author", help="Author name for user-created resources")
    add_p.add_argument("--description", help="Description of the resource")
    add_p.add_argument("--raw", action="store_true", help="Preserve raw upstream content without neutralization check")
    add_p.add_argument("-y", "--yes", action="store_true", help="Automatically accept cross-agent neutralization without prompting")
    add_p.set_defaults(func=cmd_add)

    # CREATE (Alias for add without --url)
    create_p = subparsers.add_parser("create", help="Scaffold a new user-created agent resource.")
    create_p.add_argument("type", help="Resource type: skill, agent, instruction, plugin, prompt, schema, script, hook, mcp")
    create_p.add_argument("name", help="Name or identifier of the resource")
    create_p.add_argument("--author", help="Author name for user-created resources")
    create_p.add_argument("--description", help="Description of the resource")
    create_p.set_defaults(func=cmd_add, url=None, ref=None, subpath=None, raw=False, yes=False)

    # SYNC
    sync_p = subparsers.add_parser("sync", help="Register existing untracked workspace resources as user-created.")
    sync_p.add_argument("--author", help="Author name to attribute untracked items to")
    sync_p.set_defaults(func=cmd_sync)

    # UPDATE
    update_p = subparsers.add_parser("update", help="Update tracked remote resource(s) from remote GitHub.")
    update_p.add_argument("name", nargs="?", help="Specific resource name to update (updates all remote if omitted)")
    update_p.add_argument("--check", action="store_true", help="Dry-run: check if remote resources have newer upstream commits without modifying files")
    update_p.add_argument("--raw", action="store_true", help="Preserve raw upstream content without neutralization check")
    update_p.add_argument("-y", "--yes", action="store_true", help="Automatically accept cross-agent neutralization without prompting")
    update_p.set_defaults(func=cmd_update)

    # NEUTRALIZE
    neut_p = subparsers.add_parser("neutralize", help="Audit and prompt to neutralize model/vendor locks on an existing resource.")
    neut_p.add_argument("name", help="Resource name to neutralize")
    neut_p.add_argument("-y", "--yes", action="store_true", help="Automatically accept cross-agent neutralization without prompting")
    neut_p.set_defaults(func=cmd_neutralize)

    # VERIFY / VALIDATE
    verify_p = subparsers.add_parser("verify", help="Audit, lint, and verify health of all agent resources.")
    verify_p.add_argument("--fix", action="store_true", help="Automatically resolve repairable issues (such as executable permissions)")
    verify_p.add_argument("--run-core-hooks", action="store_true", help="Also execute domain extra_verify_commands declared in .agents/core.json")
    verify_p.set_defaults(func=cmd_verify)

    # GENERATE AGENTS.MD
    gen_agents_p = subparsers.add_parser("generate-agents-md", help="Generate or check AGENTS.md from shared-rules.md and PROJECT.md.")
    gen_agents_p.add_argument("--check", action="store_true", help="Exit non-zero if AGENTS.md differs from its sources")
    gen_agents_p.set_defaults(func=cmd_generate_agents_md)

    # ANALYZE / INSPECT
    analyze_p = subparsers.add_parser("analyze", help="Deep inspection of token size, line count, and cross-agent compatibility.")
    analyze_p.add_argument("name", nargs="?", help="Specific resource name to analyze (analyzes all if omitted)")
    analyze_p.add_argument("--summary", action="store_true", help="Print aggregated token & layer summary with top 10 heaviest resources")
    analyze_p.set_defaults(func=cmd_analyze)

    # EXPORT
    export_p = subparsers.add_parser("export", help="Package resource(s) into a portable bundle (.tar.gz or .zip).")
    export_p.add_argument("name", nargs="?", help="Resource name to export (or 'all' for complete library)")
    export_p.add_argument("--output", "-o", help="Target output file path")
    export_p.add_argument("--format", choices=["tar.gz", "zip"], default="tar.gz", help="Archive format")
    export_p.set_defaults(func=cmd_export)

    # INFO
    info_p = subparsers.add_parser("info", help="Display metadata card and files for a specific resource.")
    info_p.add_argument("name", help="Name of the resource")
    info_p.set_defaults(func=cmd_info)

    # LIST
    list_p = subparsers.add_parser("list", help="List all tracked and local agent resources.")
    list_p.set_defaults(func=cmd_list)

    # REMOVE
    remove_p = subparsers.add_parser("remove", help="Remove a resource and deregister it.")
    remove_p.add_argument("name", help="Name of the resource to remove")
    remove_p.set_defaults(func=cmd_remove)

    # DOCTOR (Diagnostics)
    doctor_p = subparsers.add_parser("doctor", help="Run comprehensive environment and configuration diagnostics.")
    doctor_p.set_defaults(func=cmd_doctor)

    # INIT (Workspace Scaffolding)
    init_p = subparsers.add_parser("init", help="Scaffold or initialize project context and stack in AGENTS.md.")
    init_p.add_argument("--name", help="Project name")
    init_p.add_argument("--stack", help="Target tech stack or framework")
    init_p.add_argument("--goal", help="Project objective or purpose")
    init_p.add_argument("--author", help="Author or maintainer name")
    init_p.add_argument("--non-interactive", action="store_true", help="Skip interactive prompts")
    init_p.set_defaults(func=cmd_init)

    # IGNORE (AI Exclusions)
    ignore_p = subparsers.add_parser("ignore", help="Manage AI assistant exclusion rules (.agents/aiignore).")
    ignore_sub = ignore_p.add_subparsers(dest="ignore_action", required=False)
    ignore_sync_p = ignore_sub.add_parser("sync", help="Synchronize .agents/aiignore to .cursorignore, .claudeignore, and .qwenignore.")
    ignore_sync_p.set_defaults(func=cmd_ignore, ignore_action="sync")
    ignore_check_p = ignore_sub.add_parser("check", help="Check parity between .agents/aiignore and adapter files.")
    ignore_check_p.set_defaults(func=cmd_ignore, ignore_action="check")
    ignore_p.set_defaults(func=cmd_ignore, ignore_action="sync")

    # CHANGELOG (Automated Keep a Changelog 1.1.0)
    cl_p = subparsers.add_parser("changelog", help="Manage CHANGELOG.md entries (show, add, sync, release).")
    cl_sub = cl_p.add_subparsers(dest="changelog_action", required=False)

    cl_show_p = cl_sub.add_parser("show", help="Print [Unreleased] entries from CHANGELOG.md.")
    cl_show_p.set_defaults(func=cmd_changelog, changelog_action="show")

    cl_add_p = cl_sub.add_parser("add", help="Add a categorized entry under ## [Unreleased].")
    cl_add_p.add_argument("message", help="Changelog entry description")
    cl_add_p.add_argument(
        "--type",
        dest="section_type",
        default="changed",
        choices=["added", "add", "feat", "changed", "change", "deprecated", "deprecate", "removed", "remove", "fixed", "fix", "security", "sec"],
        help="Keep a Changelog category (default: changed)",
    )
    cl_add_p.add_argument("--scope", help="Optional bold component/domain prefix (e.g., skills, cli, a11y)")
    cl_add_p.set_defaults(func=cmd_changelog, changelog_action="add")

    cl_sync_p = cl_sub.add_parser("sync", help="Populate CHANGELOG.md [Unreleased] from Conventional Commits.")
    cl_sync_p.add_argument("--since", help="Optional Git ref boundary (e.g., v1.0.0; defaults to latest tag or last 30 commits)")
    cl_sync_p.set_defaults(func=cmd_changelog, changelog_action="sync")

    cl_rel_p = cl_sub.add_parser("release", help="Promote [Unreleased] entries into a SemVer release heading.")
    cl_rel_p.add_argument("version", help="Release SemVer version (e.g., 1.1.0)")
    cl_rel_p.add_argument("--date", help="Release date YYYY-MM-DD (defaults to today)")
    cl_rel_p.add_argument("--bump-core", action="store_true", help="Also update .agents/core.json version field")
    cl_rel_p.set_defaults(func=cmd_changelog, changelog_action="release")

    cl_p.set_defaults(func=cmd_changelog, changelog_action="show")

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)
