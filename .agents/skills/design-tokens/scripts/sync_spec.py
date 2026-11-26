#!/usr/bin/env python3
"""Mirror the DTCG draft Markdown sources into references/drafts/.

Usage:
  sync_spec.py            Sync references/drafts/{format,color,resolver}/*.md from upstream.
  sync_spec.py --check    Report drift from upstream without writing. Exits 1 on drift.
  sync_spec.py --verify   Offline: confirm references/drafts/ and references/2025.10/ match
                          their SOURCE.json and are indexed. Exits 1 if not.
  sync_spec.py --ref X    Use another upstream branch or tag (default: main).

The module folders are read-only mirrors and change only through this script:
local edits are overwritten, Markdown files that no longer exist upstream are
removed, and synced files are left without write permission.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path

REPO_URL = "https://github.com/design-tokens/community-group"
UPSTREAM_ROOT = "technical-reports"
MODULES = ("format", "color", "resolver")
LICENSE_SOURCE = "LICENSE.md"
LICENSE_TARGET = "UPSTREAM-LICENSE.md"
ROOT = Path(__file__).resolve().parent.parent
REFERENCES = ROOT / "references" / "drafts"
STABLE = ROOT / "references" / "2025.10"  # written by import_stable.py
MANIFEST = REFERENCES / "SOURCE.json"
SKILL = ROOT / "SKILL.md"


def git(*args: str, cwd: Path | None = None) -> str:
    result = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"git {args[0]} failed: {result.stderr.strip()}")
    return result.stdout.strip()


def read_regular_file(path: Path) -> bytes:
    if path.is_symlink() or not path.is_file():
        raise RuntimeError(f"Refusing non-regular upstream file: {path.name}")
    return path.read_bytes()


def fetch_upstream(ref: str, workdir: Path) -> tuple[dict[str, bytes], str, str]:
    """Return ({path relative to references: content}, commit sha, commit date)."""
    checkout = workdir / "upstream"
    git("clone", "--quiet", "--depth", "1", "--filter=blob:none", "--sparse",
        "--branch", ref, REPO_URL, str(checkout))
    git("sparse-checkout", "set", *(f"{UPSTREAM_ROOT}/{m}" for m in MODULES), cwd=checkout)

    files = {LICENSE_TARGET: read_regular_file(checkout / LICENSE_SOURCE)}
    for module in MODULES:
        sources = sorted((checkout / UPSTREAM_ROOT / module).glob("*.md"))
        if not sources:
            # An empty module means the upstream layout changed. Do not wipe local copies.
            raise RuntimeError(f"No Markdown found upstream for '{module}'. Nothing was changed.")
        for source in sources:
            files[f"{module}/{source.name}"] = read_regular_file(source)

    commit = git("rev-parse", "HEAD", cwd=checkout)
    date = git("show", "-s", "--format=%cI", "HEAD", cwd=checkout)
    return files, commit, date


def local_files() -> set[str]:
    found = {f"{m}/{p.name}" for m in MODULES for p in (REFERENCES / m).glob("*.md")}
    if (REFERENCES / LICENSE_TARGET).exists():
        found.add(LICENSE_TARGET)
    return found


def digest(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()


def verify_folder(folder: Path, local: set[str]) -> list[str]:
    """Return the problems found in one mirrored folder."""
    expected = json.loads((folder / "SOURCE.json").read_text(encoding="utf-8"))["files"]
    where = folder.name
    problems = [f"added by hand: {where}/{n}" for n in sorted(local - set(expected))]
    problems += [f"deleted: {where}/{n}" for n in sorted(set(expected) - local)]
    problems += [
        f"modified: {where}/{n}" for n in sorted(local & set(expected))
        if digest((folder / n).read_bytes()) != expected[n]
    ]
    skill = SKILL.read_text(encoding="utf-8")
    problems += [
        f"not listed in SKILL.md: {where}/{n}" for n in sorted(local)
        if n.split("/")[0] in MODULES and n.endswith(".md")
        and f"(references/{where}/{n})" not in skill
    ]
    return problems


def verify() -> int:
    """Compare local copies with their manifests. Needs no network."""
    try:
        stable = {
            p.relative_to(STABLE).as_posix() for p in STABLE.rglob("*")
            if p.is_file() and p.name != "SOURCE.json" and not p.name.startswith(".")
        }
        drafts = local_files()
        problems = verify_folder(REFERENCES, drafts) + verify_folder(STABLE, stable)
    except (OSError, ValueError, KeyError) as error:
        print(f"[ERROR] Cannot verify references: {error}", file=sys.stderr)
        return 2

    if not problems:
        print(f"[OK] {len(drafts)} draft and {len(stable)} 2025.10 reference files "
              "match their manifests and are indexed.")
        return 0

    for problem in problems:
        print(f"  {problem}", file=sys.stderr)
    print("[FAIL] references/ is read-only. Restore with sync_spec.py (drafts) or "
          "import_stable.py (2025.10), and list new files in SKILL.md.", file=sys.stderr)
    return 1


def write_protected(target: Path, content: bytes) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists():
        target.chmod(0o644)
    target.write_bytes(content)


def protect() -> None:
    """Drop write permission. Git does not store this, so it is re-applied on every sync."""
    for name in local_files() | {MANIFEST.name}:
        path = REFERENCES / name
        if path.exists():
            path.chmod(0o444)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="report upstream drift without writing")
    mode.add_argument("--verify", action="store_true", help="offline integrity check")
    parser.add_argument("--ref", default="main", help="upstream branch or tag")
    args = parser.parse_args()
    if args.verify:
        return verify()

    try:
        with tempfile.TemporaryDirectory() as tmp:
            upstream, commit, date = fetch_upstream(args.ref, Path(tmp))
    except (RuntimeError, OSError) as error:
        print(f"[ERROR] {error}", file=sys.stderr)
        return 2

    local = local_files()
    added = sorted(set(upstream) - local)
    removed = sorted(local - set(upstream))
    changed = sorted(
        name for name in set(upstream) & local
        if (REFERENCES / name).read_bytes() != upstream[name]
    )

    print(f"Upstream {args.ref} @ {commit} ({date})")
    for label, names in (("added", added), ("changed", changed), ("removed", removed)):
        for name in names:
            print(f"  {label}: {name}")

    drift = bool(added or changed or removed)
    if not drift and MANIFEST.exists():
        if not args.check:
            protect()
        print("References are up to date.")
        return 0
    if args.check:
        print("Drift detected. Run without --check to sync.")
        return 1

    for name in added + changed:
        write_protected(REFERENCES / name, upstream[name])
    for name in removed:
        (REFERENCES / name).unlink()

    manifest = {
        "repository": REPO_URL,
        "ref": args.ref,
        "commit": commit,
        "commit_date": date,
        "license": f"W3C Software and Document License (see {LICENSE_TARGET})",
        "files": {n: digest(c) for n, c in sorted(upstream.items())},
    }
    write_protected(MANIFEST, (json.dumps(manifest, indent=2) + "\n").encode("utf-8"))
    protect()
    print(f"Synced {len(upstream)} files. Review the git diff before committing.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
