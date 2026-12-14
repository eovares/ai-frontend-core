#!/usr/bin/env python3
"""
Automated unit & integration tests for ai-frontend-core (agents-manager.py & ai-core CLI).

Covers:
1. MCP translations (OpenCode opencode.json, Qwen Code .qwen/settings.json httpUrl, Hermes YAML export).
2. JSON schema validators & selective injection profile inheritance/cycle detection.
3. Global `ai-core` CLI `--core` flag parsing.
4. End-to-end hub lifecycle: attach (--profile, symlink), pre-commit IP-leak blocking,
   downstream pull (--profile minimal --mode copy), and clean detach / detach --purge.
"""

import argparse
import contextlib
import importlib
import importlib.machinery
import importlib.util
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

# Git exports GIT_DIR / GIT_INDEX_FILE to hooks; fixtures must not inherit them.
for _name in subprocess.run(["git", "rev-parse", "--local-env-vars"], capture_output=True, text=True, check=True).stdout.split():
    os.environ.pop(_name, None)

REPO_ROOT = Path(__file__).resolve().parent.parent
MANAGER_PATH = REPO_ROOT / ".agents" / "scripts" / "agents-manager.py"
AI_CORE_PATH = REPO_ROOT / ".agents" / "scripts" / "ai-core"


def _load_module(name: str, path: Path):
    loader = importlib.machinery.SourceFileLoader(name, str(path))
    spec = importlib.util.spec_from_loader(name, loader)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


mgr = _load_module("agents_manager", MANAGER_PATH)
ai_core_cli = _load_module("ai_core_cli", AI_CORE_PATH)


def _git(cwd: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["git", "-C", str(cwd), *args],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        check=False,
    )


class TestMcpTranslations(unittest.TestCase):
    def test_opencode_translation(self) -> None:
        servers = {
            "filesystem": {"command": "npx", "args": ["-y", "@modelcontextprotocol/server-filesystem", "."], "env": {}},
            "figma": {"type": "http", "url": "https://mcp.figma.com/mcp"},
            "custom": {"command": "node", "args": ["srv.js"], "env": {"TOKEN": "abc"}},
        }
        payload = mgr._build_opencode_mcp_payload(servers)
        self.assertEqual(payload["$schema"], "https://opencode.ai/config.json")
        self.assertEqual(payload["mcp"]["filesystem"]["type"], "local")
        self.assertEqual(payload["mcp"]["filesystem"]["command"], ["npx", "-y", "@modelcontextprotocol/server-filesystem", "."])
        self.assertNotIn("environment", payload["mcp"]["filesystem"])
        self.assertEqual(payload["mcp"]["figma"], {"type": "remote", "url": "https://mcp.figma.com/mcp", "enabled": True})
        self.assertEqual(payload["mcp"]["custom"]["environment"], {"TOKEN": "abc"})

    def test_qwen_http_to_httpurl_translation(self) -> None:
        servers = {
            "filesystem": {"command": "npx", "args": ["-y", "fs"]},
            "figma": {"type": "http", "url": "https://mcp.figma.com/mcp", "description": "Figma MCP"},
        }
        qwen = mgr._build_qwen_mcp_servers(servers)
        self.assertEqual(qwen["filesystem"], {"command": "npx", "args": ["-y", "fs"]})
        self.assertEqual(qwen["figma"], {"httpUrl": "https://mcp.figma.com/mcp", "description": "Figma MCP"})
        self.assertNotIn("type", qwen["figma"])
        self.assertNotIn("url", qwen["figma"])

    def test_hermes_yaml_export(self) -> None:
        yaml_text = mgr._format_hermes_mcp_yaml(
            {
                "filesystem": {"command": "npx", "args": ["-y", "fs"], "env": {"FOO": "bar"}},
                "figma": {"type": "http", "url": "https://mcp.figma.com/mcp"},
            }
        )
        self.assertIn("mcp_servers:", yaml_text)
        self.assertIn('command: "npx"', yaml_text)
        self.assertIn('FOO: "bar"', yaml_text)
        self.assertIn('url: "https://mcp.figma.com/mcp"', yaml_text)


class TestSchemaAndProfiles(unittest.TestCase):
    def test_hub_schemas_and_profiles_valid(self) -> None:
        self.assertEqual(mgr._validate_registry_schema(mgr.load_registry()), [])
        self.assertEqual(mgr._validate_mcp_schema(mgr.load_mcp_config()), [])
        self.assertEqual(mgr._validate_profiles_schema(mgr.load_profiles()), [])

    def test_invalid_registry_and_mcp_detected(self) -> None:
        bad_reg = {"version": "1.0.0", "resources": {"bad": {"name": "bad name!", "type": "unknown", "origin": "alien"}}}
        reg_errs = mgr._validate_registry_schema(bad_reg)
        self.assertGreaterEqual(len(reg_errs), 3)

        bad_mcp = {"mcpServers": {"broken": {"args": [123]}}}
        mcp_errs = mgr._validate_mcp_schema(bad_mcp)
        self.assertGreaterEqual(len(mcp_errs), 2)

    def test_profile_inheritance_and_cycle_rejection(self) -> None:
        cfg = mgr.load_profiles()
        minimal = mgr._resolve_profile("minimal", cfg)
        wc = mgr._resolve_profile("web-components", cfg)
        full = mgr._resolve_profile("full-frontend", cfg)
        self.assertLess(len(minimal["skills"]), len(wc["skills"]))
        self.assertLess(len(wc["skills"]), len(full["skills"]))
        self.assertIn("git-commit", wc["skills"])
        self.assertIn("lit-web-components", wc["skills"])
        self.assertNotIn("figma", wc["mcp_servers"])
        self.assertIn("figma", full["mcp_servers"])

        cyclic = {
            "version": "1.0.0",
            "profiles": {
                "a": {"description": "A", "extends": "b"},
                "b": {"description": "B", "extends": "a"},
            },
        }
        with self.assertRaises(ValueError):
            mgr._resolve_profile("a", cyclic)

    def test_core_manifest_valid_and_invalid(self) -> None:
        core = mgr.load_core_manifest()
        self.assertEqual(mgr._validate_core_manifest(core), [])
        self.assertEqual(core["name"], "frontend")
        self.assertEqual(core["requires"], ["base"])

        bad_core = {
            "name": "Invalid Name!",
            "version": "1.0",
            "engine": "",
            "requires": ["base", "base"],
            "priority": True,
            "description": "",
            "extra_verify_commands": [{"name": "", "command": []}],
        }
        errs = mgr._validate_core_manifest(bad_core)
        self.assertGreaterEqual(len(errs), 7)

    def test_registry_layer_taxonomy_complete(self) -> None:
        reg = mgr.load_registry()
        resources = reg["resources"]
        self.assertIn("core", resources)
        self.assertIn("ai_core", resources)
        self.assertEqual(resources["core"]["layer"], "base")
        self.assertEqual(resources["ai_core"]["layer"], "base")

        layers = set()
        for rname, entry in resources.items():
            layer = entry.get("layer")
            self.assertIn(layer, {"base", "domain"}, msg=f"Resource '{rname}' missing/invalid layer: {layer}")
            layers.add(layer)
        self.assertEqual(layers, {"base", "domain"})

        bad_layer_reg = {
            "version": "1.0.0",
            "resources": {
                "sample": {
                    "name": "sample",
                    "type": "skill",
                    "layer": "other",
                    "origin": "user",
                    "target_path": ".agents/skills/sample",
                }
            },
        }
        self.assertNotEqual(mgr._validate_registry_schema(bad_layer_reg), [])

    def test_no_legacy_keys_in_hub_registry_and_rejected(self) -> None:
        reg = mgr.load_registry()
        for rname, entry in reg["resources"].items():
            self.assertNotIn("repo_url", entry, msg=f"Legacy key 'repo_url' in {rname}")
            self.assertNotIn("subpath", entry, msg=f"Legacy key 'subpath' in {rname}")

        legacy_reg = {
            "version": "1.0.0",
            "resources": {
                "old": {
                    "name": "old",
                    "type": "skill",
                    "origin": "remote",
                    "repo_url": "https://example.com/repo.git",
                    "subpath": "skills/old",
                    "target_path": ".agents/skills/old",
                }
            },
        }
        self.assertGreaterEqual(len(mgr._validate_registry_schema(legacy_reg)), 2)

    def test_sdd_profile_and_token_budget_estimation(self) -> None:
        cfg = mgr.load_profiles()
        sdd = mgr._resolve_profile("sdd", cfg)
        self.assertIn("intent-driven-development", sdd["skills"])
        self.assertIn("blueprint", sdd["skills"])
        self.assertIn("spec-miner", sdd["agents"])

        minimal_est = mgr._estimate_profile_tokens(mgr._resolve_profile("minimal", cfg))
        wc_est = mgr._estimate_profile_tokens(mgr._resolve_profile("web-components", cfg))
        full_est = mgr._estimate_profile_tokens(mgr._resolve_profile("full-frontend", cfg))
        self.assertGreater(minimal_est["total_tokens"], 0)
        self.assertLess(minimal_est["total_tokens"], wc_est["total_tokens"])
        self.assertLess(wc_est["total_tokens"], full_est["total_tokens"])

    def test_auto_profile_detection_matrix(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_str:
            root = Path(tmp_str)

            tok_repo = root / "tok"
            tok_repo.mkdir()
            (tok_repo / "package.json").write_text(json.dumps({"devDependencies": {"style-dictionary": "^4.0.0"}}))
            self.assertEqual(mgr._detect_recommended_profile(tok_repo)[0], "design-tokens")

            lit_repo = root / "lit"
            lit_repo.mkdir()
            (lit_repo / "package.json").write_text(json.dumps({"dependencies": {"lit": "^3.2.0"}}))
            self.assertEqual(mgr._detect_recommended_profile(lit_repo)[0], "web-components")

            app_repo = root / "app"
            app_repo.mkdir()
            (app_repo / "package.json").write_text(
                json.dumps({"dependencies": {"react": "^19.0.0"}, "devDependencies": {"@playwright/test": "^1.50.0"}})
            )
            self.assertEqual(mgr._detect_recommended_profile(app_repo)[0], "full-frontend")

            sdd_repo = root / "sdd"
            (sdd_repo / "openspec").mkdir(parents=True)
            self.assertEqual(mgr._detect_recommended_profile(sdd_repo)[0], "sdd")

            empty_repo = root / "empty"
            empty_repo.mkdir()
            self.assertEqual(mgr._detect_recommended_profile(empty_repo)[0], "minimal")

    def test_upstream_dry_run_check_deduplicated(self) -> None:
        fake_resources = {
            "s1": {
                "name": "s1",
                "type": "skill",
                "origin": "remote",
                "source_url": "https://github.com/org/repo.git",
                "ref": "main",
                "commit": "aaaa1111",
            },
            "s2": {
                "name": "s2",
                "type": "skill",
                "origin": "remote",
                "source_url": "https://github.com/org/repo.git",
                "ref": "main",
                "commit": "bbbb2222",
            },
        }
        with mock.patch("ai_core.registry.run_cmd", return_value=(0, "aaaa1111\trefs/heads/main", "")) as mocked_run:
            results = mgr._check_upstream_updates(fake_resources)
        self.assertEqual(mocked_run.call_count, 1)
        by_name = {r["name"]: r for r in results}
        self.assertEqual(by_name["s1"]["status"], "up_to_date")
        self.assertEqual(by_name["s2"]["status"], "outdated")


class TestModularPackageParity(unittest.TestCase):
    def test_ai_core_package_parity_and_workspace_root(self) -> None:
        self.assertEqual(mgr.WORKSPACE_ROOT, REPO_ROOT)
        scripts_dir = str(REPO_ROOT / ".agents" / "scripts")
        if scripts_dir not in sys.path:
            sys.path.insert(0, scripts_dir)
        ai_core = importlib.import_module("ai_core")
        self.assertEqual(ai_core.WORKSPACE_ROOT, REPO_ROOT)
        self.assertTrue(callable(ai_core.main))
        self.assertTrue(callable(ai_core.load_core_manifest))
        self.assertTrue(callable(ai_core._validate_core_manifest))
        self.assertGreater(len(ai_core.MODEL_LOCK_PATTERNS), 0)
        self.assertGreater(len(ai_core.VENDOR_PATTERNS), 0)


class TestAiCoreCliParser(unittest.TestCase):
    def test_parse_core_flag(self) -> None:
        core, rest = ai_core_cli.parse_core_flag(["--core", "backend", "attach", "--mode", "copy"])
        self.assertEqual(core, "backend")
        self.assertEqual(rest, ["attach", "--mode", "copy"])

        core2, rest2 = ai_core_cli.parse_core_flag(["status", "--core=database"])
        self.assertEqual(core2, "database")
        self.assertEqual(rest2, ["status"])

        core3, rest3 = ai_core_cli.parse_core_flag(["verify"])
        self.assertIsNone(core3)
        self.assertEqual(rest3, ["verify"])


class TestHubLifecycleAndIpProtection(unittest.TestCase):
    def test_attach_profile_guard_pull_and_detach(self) -> None:
        prev_cfg_env = os.environ.get("AI_CORE_CONFIG_FILE")
        with tempfile.TemporaryDirectory() as tmp_str:
            base_tmp = Path(tmp_str)
            os.environ["AI_CORE_CONFIG_FILE"] = str(base_tmp / "ai-core-config.json")
            target = base_tmp / "repo"
            target.mkdir()
            try:
                self.assertEqual(_git(target, "init", "-q").returncode, 0)
                _git(target, "config", "user.name", "Test User")
                _git(target, "config", "user.email", "test@example.com")

                (target / "README.md").write_text("# Public App\n", encoding="utf-8")
                (target / ".vscode").mkdir()
                (target / ".vscode" / "settings.json").write_text('{"editor.tabSize": 2}\n', encoding="utf-8")
                _git(target, "add", ".")
                self.assertEqual(_git(target, "commit", "-q", "-m", "init").returncode, 0)

                # Local MCP overlay (.agents/mcp.local.json) must merge without being deleted on detach
                (target / ".agents").mkdir(exist_ok=True)
                (target / ".agents" / "mcp.local.json").write_text(
                    json.dumps({"mcpServers": {"local-db": {"command": "uvx", "args": ["sqlite"]}}}),
                    encoding="utf-8",
                )

                # 1. Attach with selective profile 'web-components' in symlink mode
                attach_buf = io.StringIO()
                with contextlib.redirect_stdout(attach_buf):
                    mgr.cmd_attach(
                        argparse.Namespace(
                            target=str(target),
                            mode="symlink",
                            profile="web-components",
                            force=False,
                            allow_non_git=False,
                            no_hook=False,
                        )
                    )
                self.assertIn("[IP SAFE]", attach_buf.getvalue())
                self.assertEqual(_git(target, "status", "--porcelain").stdout.strip(), "")
                self.assertTrue((target / ".agents" / "skills" / "lit-web-components").is_symlink())
                self.assertFalse((target / ".agents" / "skills" / "figma-shaders").exists())
                self.assertFalse((target / ".agents" / "instructions" / "web-components-memory.md").exists())
                self.assertTrue((target / "QWEN.md").is_symlink())
                self.assertTrue((target / ".qwenignore").exists())
                self.assertTrue((target / "opencode.json").exists())
                self.assertTrue((target / ".qwen" / "settings.json").exists())

                oc_data = json.loads((target / "opencode.json").read_text(encoding="utf-8"))
                self.assertIn("playwright", oc_data["mcp"])
                self.assertIn("local-db", oc_data["mcp"])
                self.assertNotIn("figma", oc_data["mcp"])

                fleet_cfg = mgr._load_core_registry_config()
                self.assertIn(str(target.resolve()), fleet_cfg["attached_repos"])

                # 2. Pre-commit IP-leak guard blocks forced staging of private adapters
                _git(target, "add", "-f", "opencode.json")
                blocked = _git(target, "commit", "-m", "leak test")
                self.assertNotEqual(blocked.returncode, 0)
                self.assertIn("AI-CORE IP GUARD", blocked.stdout)
                _git(target, "reset", "-q", "HEAD", "--", "opencode.json")

                # Normal public commit succeeds
                (target / "index.js").write_text("export const ok = true;\n", encoding="utf-8")
                _git(target, "add", "index.js")
                self.assertEqual(_git(target, "commit", "-q", "-m", "add code").returncode, 0)

                # 3. Fleet status --all and pull --all + pull switching to narrower profile 'minimal' in copy mode
                status_buf = io.StringIO()
                with contextlib.redirect_stdout(status_buf):
                    mgr.cmd_status(argparse.Namespace(target=None, all=True))
                self.assertIn("IP Clean", status_buf.getvalue())

                pull_all_buf = io.StringIO()
                with contextlib.redirect_stdout(pull_all_buf):
                    mgr.cmd_pull(argparse.Namespace(target=None, mode=None, profile=None, git_pull=False, all=True))
                self.assertIn("Fleet pull complete", pull_all_buf.getvalue())

                with contextlib.redirect_stdout(io.StringIO()):
                    mgr.cmd_pull(
                        argparse.Namespace(
                            target=str(target),
                            mode="copy",
                            profile="minimal",
                            git_pull=False,
                            all=False,
                        )
                    )
                self.assertEqual(_git(target, "status", "--porcelain").stdout.strip(), "")
                self.assertFalse((target / ".agents" / "skills" / "lit-web-components").exists())
                self.assertTrue((target / ".agents" / "skills" / "git-commit").is_dir())
                self.assertFalse((target / ".agents" / "skills" / "git-commit").is_symlink())
                oc_min = json.loads((target / "opencode.json").read_text(encoding="utf-8"))
                self.assertNotIn("playwright", oc_min["mcp"])
                self.assertIn("filesystem", oc_min["mcp"])
                self.assertIn("local-db", oc_min["mcp"])

                # 4. Detach preserves project-local memory, mcp.local.json & .vscode/settings.json; --purge cleans all
                local_mem = target / ".agents" / "instructions" / "app-memory.md"
                local_mem.write_text("## Local\nKeep local.\n", encoding="utf-8")
                detach_buf = io.StringIO()
                with contextlib.redirect_stdout(detach_buf):
                    mgr.cmd_detach(argparse.Namespace(target=str(target), purge=False))
                self.assertIn("Detached cleanly", detach_buf.getvalue())
                self.assertTrue(local_mem.exists())
                self.assertTrue((target / ".agents" / "mcp.local.json").exists())
                self.assertTrue((target / ".vscode" / "settings.json").exists())
                self.assertFalse((target / "opencode.json").exists())
                self.assertFalse((target / ".qwen" / "settings.json").exists())
                self.assertNotIn(str(target.resolve()), mgr._load_core_registry_config()["attached_repos"])

                auto_buf = io.StringIO()
                with contextlib.redirect_stdout(auto_buf):
                    mgr.cmd_attach(
                        argparse.Namespace(
                            target=str(target),
                            mode="symlink",
                            profile="auto",
                            force=False,
                            allow_non_git=False,
                            no_hook=False,
                        )
                    )
                self.assertIn("Auto-detected profile 'minimal'", auto_buf.getvalue())
                self.assertEqual(mgr._load_target_state(target)["profile"], "minimal")
                with contextlib.redirect_stdout(io.StringIO()):
                    mgr.cmd_detach(argparse.Namespace(target=str(target), purge=True))
                self.assertFalse((target / ".agents").exists())
                self.assertEqual(_git(target, "status", "--porcelain").stdout.strip(), "")
            finally:
                if prev_cfg_env is None:
                    os.environ.pop("AI_CORE_CONFIG_FILE", None)
                else:
                    os.environ["AI_CORE_CONFIG_FILE"] = prev_cfg_env


class TestChangelogAutomation(unittest.TestCase):
    def test_hub_changelog_and_skill_registered(self) -> None:
        changelog = REPO_ROOT / "CHANGELOG.md"
        self.assertTrue(changelog.exists())
        text = changelog.read_text(encoding="utf-8")
        self.assertIn("## [Unreleased]", text)
        self.assertIn("## [1.0.0]", text)

        reg = mgr.load_registry()
        self.assertIn("changelog-manager", reg["resources"])
        self.assertEqual(reg["resources"]["changelog-manager"]["layer"], "base")

        minimal = mgr._resolve_profile("minimal", mgr.load_profiles())
        self.assertIn("changelog-manager", minimal["skills"])

    def test_parse_conventional_commit(self) -> None:
        feat = mgr.parse_conventional_commit("feat(skills): add changelog-manager")
        self.assertIsNotNone(feat)
        assert feat is not None
        self.assertEqual(feat["section"], "Added")
        self.assertEqual(feat["scope"], "skills")
        self.assertFalse(feat["breaking"])

        breaking_fix = mgr.parse_conventional_commit("fix!: drop legacy parser")
        self.assertIsNotNone(breaking_fix)
        assert breaking_fix is not None
        self.assertEqual(breaking_fix["section"], "Fixed")
        self.assertTrue(breaking_fix["breaking"])

        self.assertIsNone(mgr.parse_conventional_commit("random non-conventional message"))

    def test_add_dedup_sync_and_release_changelog(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_str:
            repo = Path(tmp_str)
            self.assertEqual(_git(repo, "init", "-q").returncode, 0)
            _git(repo, "config", "user.name", "Test User")
            _git(repo, "config", "user.email", "test@example.com")

            (repo / "a.txt").write_text("1\n", encoding="utf-8")
            _git(repo, "add", "a.txt")
            self.assertEqual(_git(repo, "commit", "-q", "-m", "feat(ui): add card").returncode, 0)

            (repo / "b.txt").write_text("2\n", encoding="utf-8")
            _git(repo, "add", "b.txt")
            self.assertEqual(_git(repo, "commit", "-q", "-m", "fix(auth)!: tighten token check").returncode, 0)

            (repo / "c.txt").write_text("3\n", encoding="utf-8")
            _git(repo, "add", "c.txt")
            self.assertEqual(_git(repo, "commit", "-q", "-m", "chore(changelog): internal sync").returncode, 0)

            (repo / "d.txt").write_text("4\n", encoding="utf-8")
            _git(repo, "add", "d.txt")
            self.assertEqual(_git(repo, "commit", "-q", "-m", "wip non conventional").returncode, 0)

            cl_path = repo / "CHANGELOG.md"
            added_cnt, _ = mgr.sync_changelog_from_git(cl_path, repo_path=repo)
            self.assertEqual(added_cnt, 2)
            # Second sync must deduplicate cleanly
            self.assertEqual(mgr.sync_changelog_from_git(cl_path, repo_path=repo)[0], 0)

            self.assertTrue(mgr.add_changelog_entry(cl_path, "security", "block staged leaks", scope="hooks"))
            self.assertFalse(mgr.add_changelog_entry(cl_path, "security", "block staged leaks", scope="hooks"))

            cl_text = cl_path.read_text(encoding="utf-8")
            self.assertIn("- **ui**: add card", cl_text)
            self.assertIn("- **auth**: **BREAKING**: tighten token check", cl_text)
            self.assertIn("- **hooks**: block staged leaks", cl_text)
            self.assertNotIn("internal sync", cl_text)

            core_path = repo / "core.json"
            core_path.write_text(json.dumps({"name": "demo", "version": "1.0.0"}), encoding="utf-8")
            self.assertTrue(
                mgr.release_changelog(
                    cl_path,
                    "1.1.0",
                    release_date="2026-12-02",
                    bump_core=True,
                    core_manifest_path=core_path,
                )
            )
            released_text = cl_path.read_text(encoding="utf-8")
            self.assertIn("## [1.1.0] - 2026-12-02", released_text)
            self.assertEqual(json.loads(core_path.read_text(encoding="utf-8"))["version"], "1.1.0")

            with self.assertRaises(ValueError):
                mgr.release_changelog(cl_path, "1.1.0")
            with self.assertRaises(ValueError):
                mgr.release_changelog(cl_path, "1.2.0")

    def test_multi_profile_attach_add_remove_and_pull(self) -> None:
        cfg = mgr.load_profiles()
        merged = mgr._resolve_profiles(["design-tokens", "accessibility"], cfg)
        self.assertEqual(merged["names"], ["design-tokens", "accessibility"])
        self.assertIn("design-tokens", merged["skills"])
        self.assertIn("wai-aria-apg", merged["skills"])
        self.assertIn("figma", merged["mcp_servers"])
        self.assertIn("playwright", merged["mcp_servers"])

        with tempfile.TemporaryDirectory() as tmp_str:
            repo = Path(tmp_str)
            self.assertEqual(_git(repo, "init", "-q").returncode, 0)
            self.assertEqual(_git(repo, "config", "user.email", "test@example.com").returncode, 0)
            self.assertEqual(_git(repo, "config", "user.name", "Test User").returncode, 0)
            (repo / "README.md").write_text("# Target\n", encoding="utf-8")
            self.assertEqual(_git(repo, "add", "README.md").returncode, 0)
            self.assertEqual(_git(repo, "commit", "-q", "-m", "chore: init").returncode, 0)

            # 1. Attach with initial profile 'design-tokens' in copy mode
            mgr.cmd_attach(
                argparse.Namespace(
                    target=str(repo),
                    mode="copy",
                    profile="design-tokens",
                    add_profile=None,
                    remove_profile=None,
                    force=False,
                    allow_non_git=False,
                    no_hook=False,
                )
            )
            self.assertTrue((repo / ".agents" / "skills" / "design-tokens" / "SKILL.md").exists())
            self.assertFalse((repo / ".agents" / "skills" / "wai-aria-apg").exists())

            # 2. Add 'accessibility' profile incrementally via `profile add`
            mgr.cmd_profile(
                argparse.Namespace(
                    profile_action="add",
                    names="accessibility",
                    target=str(repo),
                    mode="copy",
                )
            )
            state = mgr._load_target_state(repo)
            self.assertEqual(state["profiles"], ["design-tokens", "accessibility"])
            self.assertEqual(state["profile"], "design-tokens,accessibility")
            self.assertTrue((repo / ".agents" / "skills" / "wai-aria-apg" / "SKILL.md").exists())
            self.assertTrue((repo / ".agents" / "skills" / "design-tokens" / "SKILL.md").exists())

            # 3. Pull preserves multi-profile list
            mgr.cmd_pull(
                argparse.Namespace(
                    target=str(repo),
                    mode="copy",
                    profile=None,
                    git_pull=False,
                    all=False,
                )
            )
            state_after_pull = mgr._load_target_state(repo)
            self.assertEqual(state_after_pull["profiles"], ["design-tokens", "accessibility"])

            # 4. Remove 'accessibility' profile -> prunes accessibility-only assets while keeping design-tokens
            mgr.cmd_profile(
                argparse.Namespace(
                    profile_action="remove",
                    names="accessibility",
                    target=str(repo),
                    mode="copy",
                )
            )
            state_after_rm = mgr._load_target_state(repo)
            self.assertEqual(state_after_rm["profiles"], ["design-tokens"])
            self.assertFalse((repo / ".agents" / "skills" / "wai-aria-apg").exists())
            self.assertTrue((repo / ".agents" / "skills" / "design-tokens" / "SKILL.md").exists())
            self.assertEqual(_git(repo, "status", "--porcelain").stdout.strip(), "")

    def test_npm_pack_leak_detection(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_str:
            pkg_dir = Path(tmp_str)
            self.assertIsNone(mgr._check_target_npm_leaks(pkg_dir))

            (pkg_dir / "package.json").write_text(json.dumps({"name": "demo", "version": "1.0.0"}))
            self.assertIsNotNone(mgr._check_target_npm_leaks(pkg_dir))

            (pkg_dir / "package.json").write_text(json.dumps({"name": "demo", "private": True}))
            self.assertIsNone(mgr._check_target_npm_leaks(pkg_dir))

            (pkg_dir / "package.json").write_text(json.dumps({"name": "demo", "files": ["dist"]}))
            self.assertIsNone(mgr._check_target_npm_leaks(pkg_dir))

            (pkg_dir / "package.json").write_text(json.dumps({"name": "demo", "version": "1.0.0"}))
            (pkg_dir / ".mcp.json").write_text("{}\n")
            (pkg_dir / ".npmignore").write_text(".agents/\n")
            self.assertIsNotNone(mgr._check_target_npm_leaks(pkg_dir))
            (pkg_dir / ".npmignore").write_text(".agents/\n.mcp.json\n")
            self.assertIsNone(mgr._check_target_npm_leaks(pkg_dir))

    def test_attach_auto_manages_npmignore_for_npm_package(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_str:
            repo = Path(tmp_str) / "npm-target"
            repo.mkdir(parents=True)
            _git(repo, "init")
            _git(repo, "config", "user.email", "test@example.com")
            _git(repo, "config", "user.name", "Test")
            (repo / "package.json").write_text(json.dumps({"name": "demo-pkg", "version": "1.0.0"}))
            _git(repo, "add", "package.json")
            _git(repo, "commit", "-m", "init")

            mgr.cmd_attach(
                argparse.Namespace(
                    target=str(repo),
                    mode="copy",
                    profile="minimal",
                    add_profile=None,
                    remove_profile=None,
                    force=False,
                    allow_non_git=False,
                    no_hook=True,
                )
            )
            npmignore = repo / ".npmignore"
            self.assertTrue(npmignore.is_file())
            content = npmignore.read_text(encoding="utf-8")
            for expected in [
                ".agents/",
                "AGENTS.md",
                "CLAUDE.md",
                "GEMINI.md",
                "QWEN.md",
                ".cursorrules",
                ".windsurfrules",
                ".github/copilot-instructions.md",
                ".mcp.json",
                ".vscode/mcp.json",
                "opencode.json",
                ".qwen/settings.json",
                ".claude/",
                ".gemini/",
                ".codex/",
            ]:
                self.assertIn(expected, content)
            self.assertIsNone(mgr._check_target_npm_leaks(repo, mgr._load_target_state(repo)))
            self.assertEqual(_git(repo, "status", "--porcelain").stdout.strip(), "")

            mgr.cmd_detach(argparse.Namespace(target=str(repo), purge=False))
            self.assertFalse(npmignore.exists())

    def test_attach_excludes_untracked_preserved_agents_md(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_str:
            repo = Path(tmp_str) / "untracked-agents"
            repo.mkdir(parents=True)
            _git(repo, "init")
            _git(repo, "config", "user.email", "test@example.com")
            _git(repo, "config", "user.name", "Test")
            (repo / "README.md").write_text("# Demo\n", encoding="utf-8")
            _git(repo, "add", "README.md")
            _git(repo, "commit", "-m", "init")

            custom_agents = "# Custom Local Agents\nDo not overwrite.\n"
            (repo / "AGENTS.md").write_text(custom_agents, encoding="utf-8")

            mgr.cmd_attach(
                argparse.Namespace(
                    target=str(repo),
                    mode="copy",
                    profile="minimal",
                    add_profile=None,
                    remove_profile=None,
                    force=False,
                    allow_non_git=False,
                    no_hook=True,
                )
            )

            self.assertEqual((repo / "AGENTS.md").read_text(encoding="utf-8"), custom_agents)
            exclude_content = (repo / ".git" / "info" / "exclude").read_text(encoding="utf-8")
            self.assertIn("AGENTS.md", exclude_content)
            self.assertEqual(_git(repo, "status", "--porcelain").stdout.strip(), "")

            mgr.cmd_pull(
                argparse.Namespace(
                    target=str(repo),
                    all=False,
                    git_pull=False,
                    profile=None,
                    force=False,
                )
            )
            self.assertEqual((repo / "AGENTS.md").read_text(encoding="utf-8"), custom_agents)
            exclude_content = (repo / ".git" / "info" / "exclude").read_text(encoding="utf-8")
            self.assertIn("AGENTS.md", exclude_content)
            self.assertEqual(_git(repo, "status", "--porcelain").stdout.strip(), "")

            # If exclude is removed, leak check should report untracked AGENTS.md
            (repo / ".git" / "info" / "exclude").write_text("", encoding="utf-8")
            leaks = mgr._check_target_git_leaks(repo, mgr._load_target_state(repo))
            self.assertIn("AGENTS.md", leaks)

    def test_attach_does_not_exclude_tracked_agents_md(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_str:
            repo = Path(tmp_str) / "tracked-agents"
            repo.mkdir(parents=True)
            _git(repo, "init")
            _git(repo, "config", "user.email", "test@example.com")
            _git(repo, "config", "user.name", "Test")
            tracked_agents = "# Tracked Agents\n"
            (repo / "AGENTS.md").write_text(tracked_agents, encoding="utf-8")
            _git(repo, "add", "AGENTS.md")
            _git(repo, "commit", "-m", "init")

            mgr.cmd_attach(
                argparse.Namespace(
                    target=str(repo),
                    mode="copy",
                    profile="minimal",
                    add_profile=None,
                    remove_profile=None,
                    force=False,
                    allow_non_git=False,
                    no_hook=True,
                )
            )

            self.assertEqual((repo / "AGENTS.md").read_text(encoding="utf-8"), tracked_agents)
            exclude_content = (repo / ".git" / "info" / "exclude").read_text(encoding="utf-8")
            self.assertNotIn("AGENTS.md", exclude_content)
            self.assertEqual(_git(repo, "status", "--porcelain").stdout.strip(), "")


if __name__ == "__main__":
    unittest.main()
