#!/usr/bin/env python3
"""Deterministic SemVer and lifecycle manager for 4-tier W3C DTCG token files.

Tracks per-module version, status (draft|beta|stable|deprecated), and updated date
inside `$extensions["com.design-system.lifecycle"]` across all 4 tiers:
  - foundations (tokens/base/ or tokens/foundations/)
  - semantics   (tokens/semantic/ or tokens/semantics/)
  - themes      (tokens/themes/)
  - components  (tokens/components/)

A `$extensions["<reverse-domain>.component"]` block that already carries a
`version` on the same node is kept equal to the lifecycle version, which is the
source of truth. The block is never created.

Also supports `--rollup` for tier-aware global package SemVer calculation.
Standard library only. Python 3.9+.
"""

from __future__ import annotations

import argparse
import datetime as _dt
import json
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

DEFAULT_NAMESPACE = os.environ.get("DTOKENS_LIFECYCLE_NS", "com.design-system.lifecycle")
VALID_STATUSES = ("draft", "beta", "stable", "deprecated")
TIERS = ("foundations", "semantics", "themes", "components")
TIER_FOLDERS = {
    "foundations": ("base", "foundations"),
    "semantics": ("semantic", "semantics"),
    "themes": ("themes",),
    "components": ("components",),
}
SEMVER_RE = re.compile(
    r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"
    r"(?:-[0-9A-Za-z.-]+)?(?:\+[0-9A-Za-z.-]+)?$"
)
BUMP_ORDER = {"none": 0, "patch": 1, "minor": 2, "major": 3}


def today_iso() -> str:
    return _dt.date.today().isoformat()


def parse_semver(ver: str) -> Tuple[int, int, int]:
    m = SEMVER_RE.fullmatch(ver.strip())
    if not m:
        raise ValueError(f"invalid SemVer '{ver}'")
    return int(m.group(1)), int(m.group(2)), int(m.group(3))


def find_token_files(tokens_dir: Path, tier_filter: str = "all") -> List[Tuple[str, Path]]:
    """Return sorted (tier, path) pairs for matching DTCG JSON files."""
    selected = TIERS if tier_filter == "all" else (tier_filter,)
    results: List[Tuple[str, Path]] = []
    seen: set[Path] = set()
    for tier in selected:
        for folder_name in TIER_FOLDERS[tier]:
            folder = tokens_dir / folder_name
            if not folder.is_dir():
                continue
            for p in sorted(folder.rglob("*.json")):
                if p.is_file() and not p.name.startswith(".") and not p.name.endswith(".resolver.json"):
                    rp = p.resolve()
                    if rp not in seen:
                        seen.add(rp)
                        results.append((tier, p))
    return results


def top_level_groups(doc: dict) -> List[str]:
    return [
        k
        for k, v in doc.items()
        if not k.startswith("$") and isinstance(v, dict) and "$value" not in v and "$ref" not in v
    ]


def find_component_root_key(doc: dict) -> Optional[str]:
    groups = top_level_groups(doc)
    return groups[0] if groups else None


def lifecycle_holder(doc: dict, tier: str = "components", namespace: str = DEFAULT_NAMESPACE) -> dict:
    """Return the dict node that owns $extensions[namespace] for this file."""
    doc_ext = doc.get("$extensions")
    if isinstance(doc_ext, dict) and namespace in doc_ext:
        return doc
    groups = top_level_groups(doc)
    if len(groups) == 1:
        grp = doc[groups[0]]
        grp_ext = grp.get("$extensions")
        if isinstance(grp_ext, dict) and namespace in grp_ext:
            return grp
        if tier != "themes":
            return grp
    if groups or any(not k.startswith("$") for k in doc):
        return doc
    raise ValueError("no token groups or tokens found in document")


def extract_tokens(doc: dict, namespace: str = DEFAULT_NAMESPACE) -> Dict[str, dict]:
    """Flatten all tokens in a DTCG document, ignoring lifecycle metadata."""
    out: Dict[str, dict] = {}

    def walk(node: dict, path: List[str], inherited_type: Optional[str]) -> None:
        if "$value" in node or "$ref" in node:
            ext = node.get("$extensions")
            docs_ext = ext.get("docs") if isinstance(ext, dict) else None
            out[".".join(path)] = {
                "$type": node.get("$type", inherited_type),
                "$value": node.get("$value"),
                "$ref": node.get("$ref"),
                "$description": node.get("$description", ""),
                "$deprecated": node.get("$deprecated"),
                "docs": docs_ext,
            }
            return
        group_type = node.get("$type", inherited_type)
        root_tok = node.get("$root")
        if isinstance(root_tok, dict) and ("$value" in root_tok or "$ref" in root_tok):
            walk(root_tok, path + ["$root"], group_type)
        for key, child in node.items():
            if key.startswith("$") or not isinstance(child, dict):
                continue
            walk(child, path + [key], group_type)

    walk(doc, [], None)
    return out


def _holder_meta(doc: dict, tier: str, namespace: str) -> Tuple[str, Any]:
    holder = lifecycle_holder(doc, tier, namespace)
    return str(holder.get("$description", "")), holder.get("$deprecated")


def classify_change(
    old_doc: Optional[dict],
    new_doc: dict,
    namespace: str = DEFAULT_NAMESPACE,
    tier: str = "components",
) -> Optional[str]:
    """Classify semantic change between old_doc and new_doc as 'init'|'major'|'minor'|'patch'|None."""
    if old_doc is None:
        return "init"
    old_tokens = extract_tokens(old_doc, namespace)
    new_tokens = extract_tokens(new_doc, namespace)

    old_keys = set(old_tokens)
    new_keys = set(new_tokens)

    if old_keys - new_keys:
        return "major"
    for k in old_keys & new_keys:
        if old_tokens[k]["$type"] != new_tokens[k]["$type"]:
            return "major"

    if new_keys - old_keys:
        return "minor"
    old_desc, old_dep = _holder_meta(old_doc, tier, namespace)
    new_desc, new_dep = _holder_meta(new_doc, tier, namespace)
    if old_dep != new_dep:
        return "minor"
    for k in old_keys & new_keys:
        if old_tokens[k]["$deprecated"] != new_tokens[k]["$deprecated"]:
            return "minor"

    if old_desc != new_desc:
        return "patch"
    for k in old_keys & new_keys:
        ot, nt = old_tokens[k], new_tokens[k]
        if (
            ot["$value"] != nt["$value"]
            or ot["$ref"] != nt["$ref"]
            or ot["$description"] != nt["$description"]
            or ot["docs"] != nt["docs"]
        ):
            return "patch"

    return None


def compute_next_version(
    base_version: str,
    current_status: str,
    change_kind: Optional[str],
) -> str:
    """Compute target SemVer from base_version given current_status and AST change_kind."""
    maj, min_, pat = parse_semver(base_version)
    if current_status == "stable" and maj == 0:
        return "1.0.0"
    if change_kind is None:
        return f"{maj}.{min_}.{pat}"
    if change_kind == "init":
        return "1.0.0" if current_status == "stable" else "0.1.0"

    if maj == 0:
        if change_kind in ("major", "minor"):
            return f"0.{min_ + 1}.0"
        return f"0.{min_}.{pat + 1}"

    if change_kind == "major":
        return f"{maj + 1}.0.0"
    if change_kind == "minor":
        return f"{maj}.{min_ + 1}.0"
    return f"{maj}.{min_}.{pat + 1}"


def get_lifecycle(
    doc: dict,
    namespace: str = DEFAULT_NAMESPACE,
    tier: str = "components",
) -> Optional[dict]:
    try:
        holder = lifecycle_holder(doc, tier, namespace)
    except ValueError:
        return None
    ext = holder.get("$extensions")
    if not isinstance(ext, dict):
        return None
    lc = ext.get(namespace)
    return lc if isinstance(lc, dict) else None


def component_blocks(holder: dict) -> List[dict]:
    """Return the `*.component` extension blocks of a node that carry a version."""
    ext = holder.get("$extensions")
    if not isinstance(ext, dict):
        return []
    return [
        block
        for key, block in ext.items()
        if key.endswith(".component") and isinstance(block, dict) and "version" in block
    ]


def set_lifecycle(
    doc: dict,
    version: str,
    status: str,
    updated: str,
    namespace: str = DEFAULT_NAMESPACE,
    deprecated_reason: Optional[Any] = None,
    tier: str = "components",
) -> dict:
    holder = lifecycle_holder(doc, tier, namespace)
    ext = holder.setdefault("$extensions", {})
    if not isinstance(ext, dict):
        raise ValueError("$extensions must be a JSON object")
    lc = ext.get(namespace)
    new_lc = dict(lc) if isinstance(lc, dict) else {}
    new_lc["version"] = version
    new_lc["status"] = status
    new_lc["updated"] = updated
    ext[namespace] = new_lc
    for block in component_blocks(holder):
        block["version"] = version

    if status == "deprecated":
        if deprecated_reason is not None:
            holder["$deprecated"] = deprecated_reason
        elif "$deprecated" not in holder:
            holder["$deprecated"] = True
    elif deprecated_reason is False:
        holder.pop("$deprecated", None)
    return doc


def _git_root(start: Path) -> Optional[Path]:
    try:
        r = subprocess.run(
            ["git", "rev-parse", "--show-toplevel"],
            cwd=str(start),
            capture_output=True,
            text=True,
        )
        if r.returncode == 0:
            return Path(r.stdout.strip())
    except OSError:
        pass
    return None


def _resolve_base_ref(repo_root: Path, base: str) -> Optional[str]:
    if base != "auto":
        r = subprocess.run(
            ["git", "rev-parse", "--verify", "--quiet", base],
            cwd=str(repo_root),
            capture_output=True,
            text=True,
        )
        return base if r.returncode == 0 else None

    for candidate in ("origin/main", "main", "origin/master", "master", "HEAD"):
        r = subprocess.run(
            ["git", "rev-parse", "--verify", "--quiet", candidate],
            cwd=str(repo_root),
            capture_output=True,
            text=True,
        )
        if r.returncode == 0:
            return candidate
    return None


def _read_git_json(repo_root: Path, ref: str, file_path: Path) -> Optional[dict]:
    try:
        rel = file_path.resolve().relative_to(repo_root.resolve()).as_posix()
    except ValueError:
        return None
    r = subprocess.run(
        ["git", "show", f"{ref}:{rel}"],
        cwd=str(repo_root),
        capture_output=True,
        text=True,
    )
    if r.returncode != 0:
        return None
    try:
        data = json.loads(r.stdout)
        return data if isinstance(data, dict) else None
    except json.JSONDecodeError:
        return None


def _write_json(path: Path, data: dict) -> None:
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def _module_name(tier: str, file_path: Path, tokens_dir: Path) -> str:
    stem = file_path.name
    for suffix in (".tokens.json", ".json"):
        if stem.endswith(suffix):
            stem = stem[: -len(suffix)]
            break
    if tier == "themes":
        rel_parts = file_path.relative_to(tokens_dir).parts
        if len(rel_parts) >= 3:
            return f"{rel_parts[1]}/{stem}"
    return stem


def _component_drift(holder: dict, version: str) -> bool:
    return any(block["version"] != version for block in component_blocks(holder))


def _evaluate_file(
    tier: str,
    file_path: Path,
    repo_root: Optional[Path],
    base_ref: Optional[str],
    namespace: str,
) -> Tuple[dict, str, str, Optional[str], bool, str]:
    """Return (doc, target_version, target_status, change_kind, needs_update, base_status)."""
    doc = json.loads(file_path.read_text(encoding="utf-8"))
    if not isinstance(doc, dict):
        raise ValueError(f"{file_path}: top-level must be a JSON object")
    holder = lifecycle_holder(doc, tier, namespace)

    cur_lc = get_lifecycle(doc, namespace, tier)
    cur_ver = str(cur_lc.get("version", "")) if cur_lc else ""
    cur_status = str(cur_lc.get("status", "")) if cur_lc else ""
    if cur_status not in VALID_STATUSES:
        cur_status = "deprecated" if holder.get("$deprecated") else "draft"

    base_doc = _read_git_json(repo_root, base_ref, file_path) if (repo_root and base_ref) else None
    base_lc = get_lifecycle(base_doc, namespace, tier) if base_doc else None
    base_status = str(base_lc.get("status", "draft")) if base_lc else "draft"

    if base_doc is None:
        change_kind = "init" if not cur_lc else None
        if not cur_lc:
            target_ver = "1.0.0" if cur_status == "stable" else "0.1.0"
        else:
            try:
                parse_semver(cur_ver)
                target_ver = "1.0.0" if (cur_status == "stable" and parse_semver(cur_ver)[0] == 0) else cur_ver
            except ValueError:
                target_ver = "1.0.0" if cur_status == "stable" else "0.1.0"
        needs_update = (cur_lc is None) or (cur_ver != target_ver) or (cur_lc.get("status") != cur_status)
        needs_update = needs_update or _component_drift(holder, target_ver)
        return doc, target_ver, cur_status, change_kind, needs_update, base_status

    change_kind = classify_change(base_doc, doc, namespace, tier)
    base_ver = str(base_lc.get("version", "0.1.0")) if base_lc else "0.1.0"
    try:
        parse_semver(base_ver)
    except ValueError:
        base_ver = "0.1.0"

    target_ver = compute_next_version(base_ver, cur_status, change_kind)

    try:
        cur_tuple = parse_semver(cur_ver)
        tgt_tuple = parse_semver(target_ver)
        if cur_tuple >= tgt_tuple:
            target_ver = cur_ver
    except ValueError:
        pass

    needs_update = (
        cur_lc is None
        or cur_ver != target_ver
        or cur_lc.get("status") != cur_status
        or not cur_lc.get("updated")
        or _component_drift(holder, target_ver)
    )
    return doc, target_ver, cur_status, change_kind, needs_update, base_status


def cmd_auto_or_check(args: argparse.Namespace, check_only: bool) -> int:
    tokens_dir = Path(args.tokens)
    files = find_token_files(tokens_dir, args.tier)
    if not files:
        if check_only:
            print("check: no token files found; ok")
        else:
            print("auto: no token files found")
        return 0

    repo_root = _git_root(tokens_dir.resolve())
    base_ref = _resolve_base_ref(repo_root, args.base) if repo_root else None

    updated_paths: List[Path] = []
    out_of_date: List[str] = []

    for tier, f in files:
        doc, target_ver, target_status, change_kind, needs_update, _ = _evaluate_file(
            tier, f, repo_root, base_ref, args.namespace
        )
        if not needs_update:
            continue
        if check_only:
            out_of_date.append(f"{tier}/{f.name}: expected v{target_ver} · {target_status} (change={change_kind})")
        else:
            set_lifecycle(doc, target_ver, target_status, today_iso(), args.namespace, tier=tier)
            _write_json(f, doc)
            updated_paths.append(f)
            print(f"updated: {tier}/{f.name} -> v{target_ver} · {target_status} ({change_kind or 'metadata'})")

    if check_only:
        if out_of_date:
            for msg in out_of_date:
                print(f"stale: {msg}", file=sys.stderr)
            return 1
        print(f"check: {len(files)} token file(s) up to date")
        return 0

    if args.stage and updated_paths and repo_root:
        rel_paths = [str(p.resolve().relative_to(repo_root.resolve())) for p in updated_paths]
        subprocess.run(["git", "add", "--", *rel_paths], cwd=str(repo_root), check=True)
        print(f"staged: {len(rel_paths)} file(s)")
    elif not updated_paths:
        print(f"auto: {len(files)} token file(s) already up to date")
    return 0


def _resolve_target_file(tokens_dir: Path, raw_target: str, tier_filter: str) -> Tuple[Optional[str], Optional[Path], int]:
    files = find_token_files(tokens_dir, tier_filter)
    matches: List[Tuple[str, Path]] = []
    norm = raw_target.strip().strip("/")
    for tier, p in files:
        mod = _module_name(tier, p, tokens_dir)
        short = mod.split("/")[-1]
        qualified = f"{tier}/{mod}"
        qualified_short = f"{tier}/{short}"
        if norm in (qualified, qualified_short, mod, short):
            matches.append((tier, p))

    if not matches:
        print(f"error: token file not found for '{raw_target}' in {tokens_dir}", file=sys.stderr)
        return None, None, 1
    if len(matches) > 1:
        options = ", ".join(f"{t}/{_module_name(t, p, tokens_dir)}" for t, p in matches)
        print(f"error: ambiguous target '{raw_target}'; specify one of: {options}", file=sys.stderr)
        return None, None, 2
    return matches[0][0], matches[0][1], 0


def cmd_set_status(args: argparse.Namespace) -> int:
    raw_target, new_status = args.set_status
    if new_status not in VALID_STATUSES:
        print(f"error: status must be one of {', '.join(VALID_STATUSES)}", file=sys.stderr)
        return 2

    tokens_dir = Path(args.tokens)
    tier, target, err_code = _resolve_target_file(tokens_dir, raw_target, args.tier)
    if err_code != 0 or target is None or tier is None:
        return err_code

    doc = json.loads(target.read_text(encoding="utf-8"))
    cur_lc = get_lifecycle(doc, args.namespace, tier) or {}
    cur_ver = str(cur_lc.get("version", "0.1.0"))
    cur_status = str(cur_lc.get("status", "draft"))
    try:
        maj, min_, pat = parse_semver(cur_ver)
    except ValueError:
        maj, min_, pat = 0, 1, 0

    if cur_status == "stable" and new_status == "draft" and not args.force:
        print("error: cannot demote 'stable' directly to 'draft' without --force", file=sys.stderr)
        return 2

    next_ver = f"{maj}.{min_}.{pat}"
    if new_status == "stable" and maj == 0:
        next_ver = "1.0.0"

    dep_arg: Optional[Any] = None
    if new_status == "deprecated":
        dep_arg = args.reason if args.reason else True
    elif cur_status == "deprecated" and new_status != "deprecated":
        dep_arg = False

    set_lifecycle(doc, next_ver, new_status, today_iso(), args.namespace, deprecated_reason=dep_arg, tier=tier)
    _write_json(target, doc)
    print(f"status: {tier}/{target.name} -> v{next_ver} · {new_status}")
    return 0


def _global_impact_for(tier: str, change_kind: Optional[str], base_status: str, target_ver: str) -> str:
    if change_kind is None:
        return "none"
    if change_kind == "init":
        return "minor"
    if tier == "foundations":
        # Private base tier: additions/removals never directly force a public major unless semantics break
        return "minor" if change_kind in ("major", "minor") else "patch"
    if change_kind == "major":
        return "major" if base_status in ("stable", "deprecated") else "minor"
    if change_kind == "minor":
        return "minor"
    return "patch"


def _bump_package_version(cur: str, impact: str) -> str:
    maj, min_, pat = parse_semver(cur)
    if impact == "major":
        return f"{maj + 1}.0.0"
    if impact == "minor":
        return f"{maj}.{min_ + 1}.0"
    if impact == "patch":
        return f"{maj}.{min_}.{pat + 1}"
    return f"{maj}.{min_}.{pat}"


def cmd_rollup(args: argparse.Namespace) -> int:
    tokens_dir = Path(args.tokens)
    files = find_token_files(tokens_dir, args.tier)
    repo_root = _git_root(tokens_dir.resolve())
    base_ref = _resolve_base_ref(repo_root, args.base) if repo_root else None

    pkg_ver = args.package_version
    if not pkg_ver:
        pkg_json = (repo_root / "package.json") if repo_root else (tokens_dir.parent / "package.json")
        if pkg_json.is_file():
            try:
                pkg_ver = str(json.loads(pkg_json.read_text(encoding="utf-8")).get("version", "0.1.0"))
            except (OSError, ValueError):
                pkg_ver = "0.1.0"
        else:
            pkg_ver = "0.1.0"

    changes = []
    highest = "none"
    for tier, f in files:
        _, target_ver, target_status, change_kind, _, base_status = _evaluate_file(
            tier, f, repo_root, base_ref, args.namespace
        )
        impact = _global_impact_for(tier, change_kind, base_status, target_ver)
        if BUMP_ORDER[impact] > BUMP_ORDER[highest]:
            highest = impact
        if change_kind is not None:
            changes.append({
                "tier": tier,
                "module": _module_name(tier, f, tokens_dir),
                "file": f.name,
                "change": change_kind,
                "module_version": target_ver,
                "status": target_status,
                "global_impact": impact,
            })

    next_pkg = _bump_package_version(pkg_ver, highest)
    payload = {
        "current_package_version": pkg_ver,
        "recommended_bump": highest,
        "next_package_version": next_pkg,
        "changed_modules": changes,
    }
    if args.format == "json":
        print(json.dumps(payload, indent=2))
        return 0

    print(f"Current package: {pkg_ver} | Global bump: {highest} | Next package: {next_pkg}")
    if changes:
        print("| Tier | Module | Change | Module Version | Status | Global Impact |")
        print("|---|---|---|---|---|---|")
        for c in changes:
            print(
                f"| {c['tier']} | {c['module']} | {c['change']} | `{c['module_version']}` | "
                f"{c['status']} | {c['global_impact']} |"
            )
    else:
        print("No token changes detected against base.")
    return 0


def cmd_summary(args: argparse.Namespace) -> int:
    tokens_dir = Path(args.tokens)
    files = find_token_files(tokens_dir, args.tier)
    rows = []
    for tier, f in files:
        doc = json.loads(f.read_text(encoding="utf-8"))
        lc = get_lifecycle(doc, args.namespace, tier) or {}
        rows.append({
            "tier": tier,
            "module": _module_name(tier, f, tokens_dir),
            "file": f.name,
            "version": lc.get("version", "—"),
            "status": lc.get("status", "—"),
            "updated": lc.get("updated", "—"),
        })
    if args.format == "json":
        print(json.dumps(rows, indent=2))
        return 0
    print("| Tier | Module | File | Version | Status | Updated |")
    print("|---|---|---|---|---|---|")
    for r in rows:
        print(f"| {r['tier']} | {r['module']} | `{r['file']}` | `{r['version']}` | {r['status']} | {r['updated']} |")
    return 0


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tokens", default="tokens", help="Path to tokens/ directory.")
    parser.add_argument("--tier", choices=["all", *TIERS], default="all", help="Token tier to target (default: all).")
    parser.add_argument("--namespace", default=DEFAULT_NAMESPACE, help="$extensions lifecycle namespace key.")
    parser.add_argument("--base", default="auto", help="Git ref to diff against (default: auto).")

    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--auto", action="store_true", help="Initialize and bump changed token files.")
    mode.add_argument("--check", action="store_true", help="Fail if any token file needs a version bump.")
    mode.add_argument("--set-status", nargs=2, metavar=("TARGET", "STATUS"), help="Set lifecycle status (e.g. button or semantics/color).")
    mode.add_argument("--rollup", action="store_true", help="Compute tier-aware global package SemVer bump.")
    mode.add_argument("--summary", action="store_true", help="Print 4-tier lifecycle summary.")

    parser.add_argument("--stage", action="store_true", help="With --auto, git add updated files.")
    parser.add_argument("--reason", help="With --set-status deprecated, set $deprecated message.")
    parser.add_argument("--force", action="store_true", help="Allow demoting stable -> draft.")
    parser.add_argument("--package-version", help="With --rollup, override current package SemVer.")
    parser.add_argument("--format", choices=["table", "json"], default="table", help="With --summary/--rollup, output format.")

    args = parser.parse_args(argv)
    if args.auto:
        return cmd_auto_or_check(args, check_only=False)
    if args.check:
        return cmd_auto_or_check(args, check_only=True)
    if args.set_status:
        return cmd_set_status(args)
    if args.rollup:
        return cmd_rollup(args)
    return cmd_summary(args)


if __name__ == "__main__":
    sys.exit(main())
