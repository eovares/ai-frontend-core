#!/usr/bin/env python3
"""Check the theme token files (modes and brands) of a design-tokens repo.

Usage:
    verify_theme_files.py --tokens-dir tokens --resolver tokens.resolver.json [--profile FILE]

Checks structure, not contrast. See references/theme-contract.md for the rules and
references/profile.md for the optional project profile (section "themes"). Without a profile the
modes and the brand slot set are derived from the files: every brand must match the first brand
file, and every mode file is checked against the semantic layer.

Exit status: 0 when no errors, 1 when errors exist, 2 when a file cannot be read.
Output: path: level: message
"""

import argparse
import json
import re
import sys
from pathlib import Path

DEFAULT_PROFILE_PATH = Path(".agents/token-skills.profile.json")
ALIAS_RE = re.compile(r"^\{([^{}]+)\}$")
# Roots a mode may not override (T3). A profile can replace these lists.
DEFAULT_GEOMETRY_ROOTS = ["space", "radius", "size", "layer", "typography", "opacity", "motion"]
DEFAULT_GEOMETRY_PREFIXES = ["border.width"]
DEFAULT_CHAIN = ["fill.$root", "fill.hover", "fill.pressed"]


def load_profile(path):
    """Return the "themes" section of the profile, or {} when there is no profile."""
    if path is None:
        path = DEFAULT_PROFILE_PATH if DEFAULT_PROFILE_PATH.exists() else None
    if path is None:
        return {}
    try:
        return json.loads(Path(path).read_text(encoding="utf-8")).get("themes", {})
    except (OSError, ValueError) as exc:
        raise Unreadable(f"{path}: cannot read the profile: {exc}")


class Config:
    def __init__(self, profile):
        profile = profile or {}
        self.brand_root = profile.get("brand_root", "brand")
        self.color_root = profile.get("base_color_root", "color")
        self.modes = profile.get("modes")  # None: derive from the mode files
        self.slots = profile.get("brand_slots")  # None: derive from the first brand file
        self.geometry_roots = set(profile.get("geometry_roots", DEFAULT_GEOMETRY_ROOTS))
        self.geometry_prefixes = tuple(profile.get("geometry_prefixes", DEFAULT_GEOMETRY_PREFIXES))
        # {"light": 1, "dark": -1}: +1 means hover and pressed get higher steps, -1 lower.
        # Absent: the step-direction warning (M3 proxy) is skipped.
        self.directions = profile.get("step_directions")
        self.chain = profile.get("state_chain", DEFAULT_CHAIN)
        self.family_re = re.compile(rf"^{re.escape(self.color_root)}\.([a-z0-9-]+)\.(\d+)$")

    def expected(self):
        if self.modes and self.slots:
            return {f"{self.brand_root}.{m}.{s}" for m in self.modes for s in self.slots}
        return None


class Unreadable(Exception):
    pass


def load_json(path):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise Unreadable(f"{path}: cannot read: {exc}")


def leaves(node, prefix=()):
    """Yield (dotted path, token dict) for every token. `$root` stays in the path."""
    if isinstance(node, dict):
        if "$value" in node:
            yield ".".join(prefix), node
            return
        for key, value in node.items():
            if key.startswith("$") and key != "$root":
                continue
            yield from leaves(value, prefix + (key,))


def token_paths(folder):
    paths = set()
    for file in sorted(Path(folder).rglob("*.tokens.json")):
        for path, _ in leaves(load_json(file)):
            paths.add(path)
    return paths


def alias_target(value):
    if isinstance(value, str):
        match = ALIAS_RE.match(value.strip())
        if match:
            return match.group(1)
    return None


def exists(path, known):
    return path in known or f"{path}.$root" in known


def collect_refs(node):
    if isinstance(node, dict):
        for key, value in node.items():
            if key == "$ref" and isinstance(value, str):
                yield value
            else:
                yield from collect_refs(value)
    elif isinstance(node, list):
        for item in node:
            yield from collect_refs(item)


def check_brand(file, data, base, errors, cfg):
    found = {}
    for path, token in leaves(data):
        found[path] = token
    keys = set(found)
    expected = cfg.expected()
    if expected is not None:
        for missing in sorted(expected - keys):
            errors.append((file, "error", f"missing slot `{missing}`"))
        for extra in sorted(keys - expected):
            msg = f"unexpected key `{extra}`"
            if not extra.startswith(cfg.brand_root + "."):
                msg += f" (a brand defines only `{cfg.brand_root}.*` keys, R2)"
            errors.append((file, "error", msg))
    else:
        for extra in sorted(k for k in keys if not k.startswith(cfg.brand_root + ".")):
            errors.append((file, "error", f"unexpected key `{extra}` (a brand defines only `{cfg.brand_root}.*` keys, R2)"))
    families, steps = set(), {}
    for path, token in found.items():
        target = alias_target(token.get("$value"))
        if target is None:
            errors.append((file, "error", f"`{path}` is not an alias; themes hold references only (R5)"))
            continue
        match = cfg.family_re.match(target)
        if not match:
            errors.append((file, "error", f"`{path}` points at `{{{target}}}`, expected `{{{cfg.color_root}.<family>.<step>}}`"))
            continue
        if target not in base:
            errors.append((file, "error", f"`{path}` points at `{{{target}}}`, which is not in the base layer"))
        families.add(match.group(1))
        steps[path] = int(match.group(2))
    if len(families) > 1:
        errors.append((file, "error", f"slots use more than one family: {', '.join(sorted(families))} (B1, B2)"))
    for mode, sign in (cfg.directions or {}).items():
        keys3 = [f"{cfg.brand_root}.{mode}.{slot}" for slot in cfg.chain]
        if all(k in steps for k in keys3):
            values = [steps[k] * sign for k in keys3]
            if not all(x < y for x, y in zip(values, values[1:])):
                errors.append((file, "warning",
                               f"{mode} {', '.join(cfg.chain)} do not move in the profile's step direction (M3 proxy)"))
    return keys


def check_mode(file, data, base, semantic, brand_slots, errors, cfg):
    for path, token in leaves(data):
        if path.startswith(cfg.brand_root + "."):
            errors.append((file, "error", f"mode defines `{path}`; only brands define `{cfg.brand_root}.*` (R2)"))
            continue
        root = path.split(".")[0]
        if root in cfg.geometry_roots or path.startswith(cfg.geometry_prefixes):
            errors.append((file, "error", f"mode overrides `{path}`, which is geometry or typography (T3)"))
        if not exists(path, semantic):
            errors.append((file, "error", f"`{path}` does not exist in the semantic layer; a theme never creates names (T1)"))
        target = alias_target(token.get("$value"))
        if target is None:
            if token.get("$type") == "color":
                errors.append((file, "error", f"`{path}` is a literal color; use an alias (R5)"))
            continue
        if not (exists(target, base) or exists(target, brand_slots) or exists(target, semantic)):
            errors.append((file, "error", f"`{path}` points at `{{{target}}}`, which does not exist"))


def check_resolver(resolver_path, themes_dir, errors):
    data = load_json(resolver_path)
    root = Path(resolver_path).parent
    refs = set()
    for ref in collect_refs(data.get("modifiers", {})):
        if ref.startswith("#"):
            errors.append((resolver_path, "error", f"modifier reference `{ref}` points inside the resolver; a modifier must not reference another modifier (R1)"))
    for ref in collect_refs(data):
        if ref.startswith("#"):
            continue
        target = (root / ref).resolve()
        refs.add(target)
        if not target.exists():
            errors.append((resolver_path, "error", f"referenced file does not exist: {ref}"))
    for file in sorted(Path(themes_dir).rglob("*.tokens.json")):
        if file.resolve() not in refs:
            errors.append((str(file), "error", "theme file is not referenced by the resolver"))


def check_tree(tokens_dir, resolver_path=None, profile=None):
    cfg = Config(profile)
    tokens = Path(tokens_dir)
    errors = []
    base = token_paths(tokens / "base")
    semantic = token_paths(tokens / "semantic")
    themes = tokens / "themes"
    brand_files = sorted((themes / "brands").glob("*.tokens.json"))
    mode_files = sorted((themes / "modes").glob("*.tokens.json"))
    if not brand_files:
        errors.append((str(themes / "brands"), "error", "no brand files found"))
    brand_slots = set()
    per_brand = {}
    for file in brand_files:
        keys = check_brand(str(file), load_json(file), base, errors, cfg)
        per_brand[file.name] = keys
        brand_slots |= keys
    reference = next(iter(per_brand.values()), set())
    for name, keys in per_brand.items():
        if keys != reference:
            errors.append((name, "error", "slot set differs from the other brands"))
    names = {f.stem.replace(".tokens", "") for f in mode_files}
    for mode in cfg.modes or []:
        if mode not in names:
            errors.append((str(themes / "modes"), "error", f"mode file `{mode}` is missing"))
    for file in mode_files:
        check_mode(str(file), load_json(file), base, semantic, brand_slots, errors, cfg)
    if resolver_path:
        check_resolver(resolver_path, themes, errors)
    return errors


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--tokens-dir", default="tokens")
    parser.add_argument("--resolver", default=None)
    parser.add_argument("--profile", default=None,
                        help="project profile JSON (default: .agents/token-skills.profile.json if present)")
    args = parser.parse_args(argv)
    try:
        problems = check_tree(args.tokens_dir, args.resolver, load_profile(args.profile))
    except Unreadable as exc:
        print(exc, file=sys.stderr)
        return 2
    for file, level, message in problems:
        print(f"{file}: {level}: {message}")
    errors = sum(1 for _, level, _ in problems if level == "error")
    warnings = len(problems) - errors
    print(f"{errors} error(s), {warnings} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
