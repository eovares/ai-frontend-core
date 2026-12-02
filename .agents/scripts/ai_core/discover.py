"""
Remote GitHub/Git repository discovery and interactive resource importer for ai_core.
"""

import argparse
import datetime
import json
import shutil
import sys
from pathlib import Path
from typing import Any, Dict, List

from .config import run_cmd
from .registry import install_from_repo, parse_github_url


def cmd_discover(args: argparse.Namespace) -> None:
    raw_url = args.url
    git_url, detected_ref, _ = parse_github_url(raw_url)
    ref = args.ref or detected_ref or "main"

    temp_clone_dir = Path("/tmp") / f"agents_discover_{int(datetime.datetime.now().timestamp())}"
    if temp_clone_dir.exists():
        shutil.rmtree(temp_clone_dir, ignore_errors=True)

    print(f"\n[*] Scanning repository: {git_url} (ref: {ref})...")
    clone_cmd = ["git", "clone", "--depth", "1", "--branch", ref, git_url, str(temp_clone_dir)]
    code, _, err = run_cmd(clone_cmd)
    if code != 0:
        clone_cmd = ["git", "clone", "--depth", "1", git_url, str(temp_clone_dir)]
        code, _, err = run_cmd(clone_cmd)
        if code != 0:
            print(f"[ERROR] Failed to clone {git_url}:\n{err}", file=sys.stderr)
            return

    try:
        discovered: List[Dict[str, Any]] = []

        # 1. Scan for Skills: directories containing SKILL.md
        for p in temp_clone_dir.rglob("SKILL.md"):
            if ".git" in p.parts:
                continue
            skill_dir = p.parent
            subpath = skill_dir.relative_to(temp_clone_dir)
            name = skill_dir.name
            desc = "Skill workflow"
            try:
                content = p.read_text(encoding="utf-8", errors="ignore")
                if content.startswith("---") and "---" in content[3:]:
                    fm = content[3:].split("---", 1)[0]
                    for line in fm.splitlines():
                        if line.startswith("description:"):
                            desc = line.split(":", 1)[1].strip().strip('"').strip("'")
                        elif line.startswith("name:"):
                            name = line.split(":", 1)[1].strip()
            except Exception:
                pass

            chars = sum(f.stat().st_size for f in skill_dir.rglob("*") if f.is_file())
            discovered.append({
                "type": "skill",
                "name": name,
                "subpath": str(subpath) if str(subpath) != "." else "",
                "description": desc,
                "tokens": chars // 4,
            })

        # 2. Scan for Agents: md files in agents/ or .agents/agents/
        for cand in [temp_clone_dir / "agents", temp_clone_dir / ".agents" / "agents"]:
            if cand.exists() and cand.is_dir():
                for af in cand.glob("*.md"):
                    subpath = af.relative_to(temp_clone_dir)
                    desc = "Specialized agent persona"
                    try:
                        first_lines = af.read_text(encoding="utf-8", errors="ignore").splitlines()[:5]
                        for line in first_lines:
                            if line.startswith(">"):
                                desc = line.lstrip(">").strip()
                                break
                    except Exception:
                        pass
                    discovered.append({
                        "type": "agent",
                        "name": af.stem,
                        "subpath": str(subpath),
                        "description": desc,
                        "tokens": af.stat().st_size // 4,
                    })

        # 3. Scan for Instructions: md files in instructions/
        for cand in [temp_clone_dir / "instructions", temp_clone_dir / ".agents" / "instructions"]:
            if cand.exists() and cand.is_dir():
                for inf in cand.glob("*.md"):
                    subpath = inf.relative_to(temp_clone_dir)
                    discovered.append({
                        "type": "instruction",
                        "name": inf.stem,
                        "subpath": str(subpath),
                        "description": f"Instruction set for {inf.stem}",
                        "tokens": inf.stat().st_size // 4,
                    })

        # 4. Scan for Prompts: md files in prompts/
        for cand in [temp_clone_dir / "prompts", temp_clone_dir / ".agents" / "prompts"]:
            if cand.exists() and cand.is_dir():
                for pf in cand.glob("*.md"):
                    subpath = pf.relative_to(temp_clone_dir)
                    discovered.append({
                        "type": "prompt",
                        "name": pf.stem,
                        "subpath": str(subpath),
                        "description": f"Prompt template for {pf.stem}",
                        "tokens": pf.stat().st_size // 4,
                    })

        # 5. Scan for Plugins: folders with plugin.json
        for pf in temp_clone_dir.rglob("plugin.json"):
            if ".git" in pf.parts:
                continue
            plug_dir = pf.parent
            subpath = plug_dir.relative_to(temp_clone_dir)
            pname = plug_dir.name
            pdesc = "Plugin bundle"
            try:
                pdata = json.loads(pf.read_text(encoding="utf-8"))
                pname = pdata.get("name", pname)
                pdesc = pdata.get("description", pdesc)
            except Exception:
                pass
            chars = sum(f.stat().st_size for f in plug_dir.rglob("*") if f.is_file())
            discovered.append({
                "type": "plugin",
                "name": pname,
                "subpath": str(subpath),
                "description": pdesc,
                "tokens": chars // 4,
            })

        # 6. Scan for MCP Configs in repo
        for mcpf in temp_clone_dir.rglob("mcp.json"):
            if ".git" in mcpf.parts:
                continue
            try:
                mcp_data = json.loads(mcpf.read_text(encoding="utf-8"))
                srvs = mcp_data.get("mcpServers", {})
                for sname, sdata in srvs.items():
                    discovered.append({
                        "type": "mcp-server",
                        "name": sname,
                        "subpath": str(mcpf.relative_to(temp_clone_dir)),
                        "description": sdata.get("description", f"MCP server '{sname}'"),
                        "tokens": 200,
                        "mcp_payload": sdata,
                    })
            except Exception:
                pass

        # 7. Scan for Schemas: json files in schemas/ or .agents/schemas/
        for cand in [temp_clone_dir / "schemas", temp_clone_dir / ".agents" / "schemas"]:
            if cand.exists() and cand.is_dir():
                for sf in cand.glob("*.json"):
                    subpath = sf.relative_to(temp_clone_dir)
                    sname = sf.stem
                    if sname.endswith(".schema"):
                        sname = sname[:-7]
                    discovered.append({
                        "type": "schema",
                        "name": sname,
                        "subpath": str(subpath),
                        "description": f"JSON Schema definition for {sname}",
                        "tokens": sf.stat().st_size // 4,
                    })

        # 8. Scan for Scripts: files in scripts/ or .agents/scripts/
        for cand in [temp_clone_dir / "scripts", temp_clone_dir / ".agents" / "scripts"]:
            if cand.exists() and cand.is_dir():
                for scf in cand.iterdir():
                    if scf.is_file() and not scf.name.startswith("."):
                        subpath = scf.relative_to(temp_clone_dir)
                        discovered.append({
                            "type": "script",
                            "name": scf.name,
                            "subpath": str(subpath),
                            "description": f"Automation script {scf.name}",
                            "tokens": scf.stat().st_size // 4,
                        })

        # 9. Scan for Hooks: files in hooks/ or .agents/hooks/
        for cand in [temp_clone_dir / "hooks", temp_clone_dir / ".agents" / "hooks"]:
            if cand.exists() and cand.is_dir():
                for hf in cand.iterdir():
                    if hf.is_file() and not hf.name.startswith("."):
                        subpath = hf.relative_to(temp_clone_dir)
                        discovered.append({
                            "type": "hook",
                            "name": hf.name,
                            "subpath": str(subpath),
                            "description": f"Lifecycle hook {hf.name}",
                            "tokens": hf.stat().st_size // 4,
                        })

        if not discovered:
            print(f"[WARN] No standard agent resources found in {git_url}.")
            return

        unique_disc = {}
        for d in discovered:
            key = (d["type"], d["name"])
            if key not in unique_disc:
                unique_disc[key] = d
        items = list(unique_disc.values())

        print(f"\n======================= Discovered Agent Resources ({len(items)}) =======================")
        print(f"Repository: {git_url}\n")

        for idx, item in enumerate(items, 1):
            tok = item["tokens"]
            if tok < 4000:
                rec_badge = "⭐ Highly Recommended (Lightweight & Focused)"
                item["recommended"] = True
            elif tok < 15000:
                rec_badge = "📦 Standard"
                item["recommended"] = False
            else:
                rec_badge = "⚠️  Heavy (Large context footprint)"
                item["recommended"] = False

            print(f"[{idx}] [{item['type'].upper()}] {item['name']}")
            print(f"    • Subpath : {item['subpath'] or '(root)'}")
            print(f"    • Tokens  : ~{tok:,} tokens | {rec_badge}")
            print(f"    • Desc    : {item['description']}")
            print()

        print("==========================================================================================")

        auto_recommended = getattr(args, "import_recommended", False)
        auto_all = getattr(args, "import_all", False)
        auto_yes = getattr(args, "yes", False)

        selected_indices: List[int] = []
        if auto_all:
            selected_indices = list(range(1, len(items) + 1))
        elif auto_recommended:
            selected_indices = [i + 1 for i, it in enumerate(items) if it.get("recommended")]
        else:
            try:
                choice = input("Enter resource numbers to import (e.g. '1,3', 'recommended', 'all', or 'q' to quit): ").strip().lower()
                if choice in ("q", "quit", "exit", ""):
                    print("[INFO] Import cancelled.")
                    return
                elif choice == "all":
                    selected_indices = list(range(1, len(items) + 1))
                elif choice == "recommended":
                    selected_indices = [i + 1 for i, it in enumerate(items) if it.get("recommended")]
                else:
                    for part in choice.split(","):
                        part = part.strip()
                        if part.isdigit():
                            val = int(part)
                            if 1 <= val <= len(items):
                                selected_indices.append(val)
            except (KeyboardInterrupt, EOFError):
                print("\n[INFO] Cancelled.")
                return

        if not selected_indices:
            print("[INFO] No resources selected for import.")
            return

        print(f"\n[*] Importing {len(selected_indices)} selected resource(s)...")
        for num in selected_indices:
            res = items[num - 1]
            target_res_type = "mcp" if res["type"] == "mcp-server" else res["type"]
            install_from_repo(
                res_type=target_res_type,
                name=res["name"],
                raw_url=git_url,
                ref=ref,
                subpath=res["subpath"],
                description=res["description"],
                raw=False,
                auto_yes=auto_yes,
            )

        print("\n🎉 [SUCCESS] Selected resources successfully imported and registered!")
    finally:
        if temp_clone_dir.exists():
            shutil.rmtree(temp_clone_dir, ignore_errors=True)
