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
import importlib
import importlib.machinery
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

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
        with tempfile.TemporaryDirectory() as tmp_str:
            target = Path(tmp_str)
            self.assertEqual(_git(target, "init", "-q").returncode, 0)
            _git(target, "config", "user.name", "Test User")
            _git(target, "config", "user.email", "test@example.com")

            (target / "README.md").write_text("# Public App\n", encoding="utf-8")
            (target / ".vscode").mkdir()
            (target / ".vscode" / "settings.json").write_text('{"editor.tabSize": 2}\n', encoding="utf-8")
            _git(target, "add", ".")
            self.assertEqual(_git(target, "commit", "-q", "-m", "init").returncode, 0)

            # 1. Attach with selective profile 'web-components' in symlink mode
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
            self.assertNotIn("figma", oc_data["mcp"])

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

            # 3. Pull switching to narrower profile 'minimal' in copy mode prunes stale skills & MCP
            mgr.cmd_pull(
                argparse.Namespace(
                    target=str(target),
                    mode="copy",
                    profile="minimal",
                    git_pull=False,
                )
            )
            self.assertEqual(_git(target, "status", "--porcelain").stdout.strip(), "")
            self.assertFalse((target / ".agents" / "skills" / "lit-web-components").exists())
            self.assertTrue((target / ".agents" / "skills" / "git-commit").is_dir())
            self.assertFalse((target / ".agents" / "skills" / "git-commit").is_symlink())
            oc_min = json.loads((target / "opencode.json").read_text(encoding="utf-8"))
            self.assertNotIn("playwright", oc_min["mcp"])
            self.assertIn("filesystem", oc_min["mcp"])

            # 4. Detach preserves project-local memory & .vscode/settings.json; --purge cleans all
            local_mem = target / ".agents" / "instructions" / "app-memory.md"
            local_mem.write_text("## Local\nKeep local.\n", encoding="utf-8")
            mgr.cmd_detach(argparse.Namespace(target=str(target), purge=False))
            self.assertTrue(local_mem.exists())
            self.assertTrue((target / ".vscode" / "settings.json").exists())
            self.assertFalse((target / "opencode.json").exists())
            self.assertFalse((target / ".qwen" / "settings.json").exists())

            mgr.cmd_attach(
                argparse.Namespace(
                    target=str(target),
                    mode="symlink",
                    profile="minimal",
                    force=False,
                    allow_non_git=False,
                    no_hook=False,
                )
            )
            mgr.cmd_detach(argparse.Namespace(target=str(target), purge=True))
            self.assertFalse((target / ".agents").exists())
            self.assertEqual(_git(target, "status", "--porcelain").stdout.strip(), "")


if __name__ == "__main__":
    unittest.main()
