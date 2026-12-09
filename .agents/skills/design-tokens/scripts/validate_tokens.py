#!/usr/bin/env python3
"""Validate DTCG design token files and resolver documents.

Usage:
  validate_tokens.py [PATH ...]

PATH may be a file or a directory. Directories are searched for *.tokens,
*.tokens.json and *.resolver.json, skipping node_modules, .git, dist, build and
references (the mirrored specification). With no PATH, the current directory is used.

Checks what can be decided from the files alone:
  - JSON syntax, duplicate keys, token and group structure, names, and reserved $ keys
  - $type presence and resolution, group $type consistency on aliases, known types, and
    literal and referenced sub-values of base and composite types
  - references: {group.token} and JSON Pointer $ref (including property-level pointers),
    their targets, type matches, and circular chains
  - $extends targets, circular inheritance (including ancestor/descendant cycles), and
    inherited tokens and group $type
  - resolver structure: version, sets, modifiers, resolutionOrder, $ref cycles, merged
    cross-file alias/type resolution, and cross-context token type consistency

Not checked: resolver runtime inputs, color gamut ranges, WCAG contrast ratios, and
whether a unit is meaningful on a given platform.

Exit status: 0 when there are no errors, 1 when there are errors, 2 on usage problems.
"""

from __future__ import annotations

import argparse
import itertools
import json
import os
import re
import sys
from pathlib import Path

VERSION = "2025.10"
TOKEN_SUFFIXES = (".tokens", ".tokens.json")
RESOLVER_SUFFIX = ".resolver.json"
SKIP_DIRS = {".git", "node_modules", "dist", "build", "references"}
MAX_RESOLVER_PERMUTATIONS = 64

BASE_TYPES = {"color", "dimension", "fontFamily", "fontWeight", "duration", "cubicBezier", "number"}
COMPOSITE_TYPES = {"strokeStyle", "border", "transition", "shadow", "gradient", "typography"}
KNOWN_TYPES = BASE_TYPES | COMPOSITE_TYPES
TOKEN_DOLLAR_KEYS = {"$value", "$ref", "$type", "$description", "$deprecated", "$extensions"}
GROUP_DOLLAR_KEYS = {"$type", "$description", "$extends", "$deprecated", "$extensions", "$root"}
ROOT_DOLLAR_KEYS = GROUP_DOLLAR_KEYS | {"$schema", "$defs"}
RESOLVER_ROOT_KEYS = {
    "name", "version", "description", "sets", "modifiers", "resolutionOrder",
    "$schema", "$defs", "$extensions",
}
SET_KEYS = {"description", "sources", "$extensions"}
MODIFIER_KEYS = {"description", "contexts", "default", "$extensions"}
LIFECYCLE_EXT_KEY = os.environ.get("DTOKENS_LIFECYCLE_NS", "com.design-system.lifecycle")
LIFECYCLE_STATUSES = {"draft", "beta", "stable", "deprecated"}
LIFECYCLE_KEYS = {"version", "status", "updated", "since", "replacement"}
SEMVER_RE = re.compile(
    r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"
    r"(?:-[0-9A-Za-z.-]+)?(?:\+[0-9A-Za-z.-]+)?$"
)
ISO_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

COLOR_SPACES = {
    "srgb": 3, "srgb-linear": 3, "hsl": 3, "hwb": 3, "lab": 3, "lch": 3, "oklab": 3,
    "oklch": 3, "display-p3": 3, "a98-rgb": 3, "prophoto-rgb": 3, "rec2020": 3,
    "xyz-d65": 3, "xyz-d50": 3,
}
FONT_WEIGHTS = {
    "thin", "hairline", "extra-light", "ultra-light", "light", "normal", "regular", "book",
    "medium", "semi-bold", "demi-bold", "bold", "extra-bold", "ultra-bold", "black", "heavy",
    "extra-black", "ultra-black",
}
STROKE_STYLES = {"solid", "dashed", "dotted", "double", "groove", "ridge", "outset", "inset"}
LINE_CAPS = {"round", "butt", "square"}
SHADOW_FIELDS = {
    "color": "color", "offsetX": "dimension", "offsetY": "dimension",
    "blur": "dimension", "spread": "dimension", "inset": "boolean",
}
SHADOW_REQUIRED = {"color", "offsetX", "offsetY", "blur", "spread"}
CURLY = re.compile(r"\{([^{}]+)\}")
HEX = re.compile(r"#[0-9a-fA-F]{6}")
BAD_NAME_CHARS = re.compile(r"[{}.]")


class DupDict(dict):
    """A JSON object that remembers keys which appeared more than once."""

    dups: list


def _object_hook(pairs):
    obj = DupDict()
    obj.dups = []
    for key, value in pairs:
        if key in obj:
            obj.dups.append(key)
        obj[key] = value
    return obj


def is_num(value) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def is_pointer_ref(value) -> bool:
    return isinstance(value, dict) and "$ref" in value


def is_ref(value) -> bool:
    if isinstance(value, str):
        return CURLY.fullmatch(value) is not None
    return is_pointer_ref(value)


def is_token_node(node) -> bool:
    return isinstance(node, dict) and ("$value" in node or "$ref" in node)


def nested_refs(value):
    """Yield every reference string inside a value."""
    if isinstance(value, str):
        if CURLY.fullmatch(value):
            yield value
    elif isinstance(value, dict):
        if isinstance(value.get("$ref"), str):
            yield value["$ref"]
        else:
            for child in value.values():
                yield from nested_refs(child)
    elif isinstance(value, list):
        for child in value:
            yield from nested_refs(child)


def dot(segs) -> str:
    return ".".join(segs)


def pointer(segs) -> str:
    if not segs:
        return ""
    return "/" + "/".join(str(s).replace("~", "~0").replace("/", "~1") for s in segs)


def unescape(segment: str) -> str:
    return segment.replace("~1", "/").replace("~0", "~")


def pointer_segs(ref: str) -> list[str]:
    return [unescape(s) for s in ref[2:].split("/")] if ref.startswith("#/") else []


def pointer_target(doc, ref: str):
    """Return (found, value) for a '#/...' JSON Pointer inside doc."""
    if not ref.startswith("#"):
        return False, None
    segs = pointer_segs(ref)
    current = doc
    for seg in segs:
        if isinstance(current, dict) and seg in current:
            current = current[seg]
        elif isinstance(current, list) and seg.isdigit() and int(seg) < len(current):
            current = current[int(seg)]
        else:
            return False, None
    return True, current


def cycle_members(graph: dict) -> set:
    """Return every node that sits on a cycle of the directed graph."""
    found: set = set()
    state: dict = {}

    def visit(node, stack):
        state[node] = 1
        stack.append(node)
        for nxt in graph.get(node, ()):
            if state.get(nxt) == 1:
                found.update(stack[stack.index(nxt):])
            elif nxt not in state:
                visit(nxt, stack)
        stack.pop()
        state[node] = 2

    for node in list(graph):
        if node not in state:
            visit(node, [])
    return found


def clone_value(value, origins: dict | None = None, src_origins: dict | None = None,
                fallback_types: dict | None = None, src_fallbacks: dict | None = None):
    """Deep-copy JSON values while preserving origin and fallback-type metadata."""
    if isinstance(value, dict):
        copied = {
            k: clone_value(v, origins, src_origins, fallback_types, src_fallbacks)
            for k, v in value.items()
        }
        if origins is not None and src_origins is not None and id(value) in src_origins:
            origins[id(copied)] = src_origins[id(value)]
        if fallback_types is not None and src_fallbacks is not None and id(value) in src_fallbacks:
            fallback_types[id(copied)] = src_fallbacks[id(value)]
        return copied
    if isinstance(value, list):
        return [clone_value(v, origins, src_origins, fallback_types, src_fallbacks) for v in value]
    return value


def stamp_origins(node, file: str, segs: list[str], origins: dict):
    """Record (file, json_pointer) for every dict in node."""
    if isinstance(node, dict):
        origins[id(node)] = (file, pointer(segs))
        for key, child in node.items():
            stamp_origins(child, file, segs + [key], origins)
    elif isinstance(node, list):
        for index, child in enumerate(node):
            stamp_origins(child, file, segs + [str(index)], origins)


def merge_token_trees(base: dict, override: dict, origins: dict, src_origins: dict) -> dict:
    """Merge override into base following DTCG resolver ordering / group deep-merge rules."""
    merged = clone_value(base, origins, origins)
    for key, over_val in override.items():
        if key in ("$schema", "$defs"):
            continue
        if key.startswith("$") and key != "$root":
            merged[key] = clone_value(over_val, origins, src_origins)
            continue
        if (
            key in merged
            and isinstance(merged[key], dict)
            and isinstance(over_val, dict)
            and not is_token_node(merged[key])
            and not is_token_node(over_val)
        ):
            merged[key] = merge_token_trees(merged[key], over_val, origins, src_origins)
        else:
            merged[key] = clone_value(over_val, origins, src_origins)
    if id(override) in src_origins:
        origins[id(merged)] = src_origins[id(override)]
    return merged


# --- literal values ----------------------------------------------------------

def _unwrap_scalar(value, unwrap):
    if unwrap is not None and is_pointer_ref(value):
        return unwrap(value)
    return True, value


def check_value_unit(value, units, what, unwrap=None):
    if not isinstance(value, dict):
        return [f"{what} must be an object with value and unit"]
    msgs = []
    extra = set(value) - {"value", "unit"}
    if extra:
        msgs.append(f"unknown keys in {what}: {', '.join(sorted(extra))}")
    if "value" not in value:
        msgs.append(f"{what} value must be a number")
    else:
        ok, num_val = _unwrap_scalar(value.get("value"), unwrap)
        if ok and not is_num(num_val):
            msgs.append(f"{what} value must be a number")
    if "unit" not in value:
        msgs.append(f"{what} unit must be one of {', '.join(sorted(units))}")
    else:
        ok, unit_val = _unwrap_scalar(value.get("unit"), unwrap)
        if ok and unit_val not in units:
            msgs.append(f"{what} unit must be one of {', '.join(sorted(units))}")
    return msgs


def check_color(value, unwrap=None):
    if not isinstance(value, dict):
        return ["color must be an object with colorSpace and components"]
    msgs = []
    extra = set(value) - {"colorSpace", "components", "alpha", "hex"}
    if extra:
        msgs.append(f"unknown keys in color: {', '.join(sorted(extra))}")
    ok_space, space = _unwrap_scalar(value.get("colorSpace"), unwrap)
    if ok_space and space not in COLOR_SPACES:
        msgs.append(f"unsupported colorSpace {space!r}")
    ok_comp, components = _unwrap_scalar(value.get("components"), unwrap)
    if ok_comp:
        if not isinstance(components, list):
            msgs.append("components must be an array")
        else:
            if ok_space and space in COLOR_SPACES and len(components) != COLOR_SPACES[space]:
                msgs.append(f"{space} needs {COLOR_SPACES[space]} components, got {len(components)}")
            for component in components:
                ok_c, resolved_c = _unwrap_scalar(component, unwrap)
                if ok_c and not (is_num(resolved_c) or resolved_c == "none"):
                    msgs.append(f"component {resolved_c!r} must be a number or 'none'")
    if "alpha" in value:
        ok_a, alpha = _unwrap_scalar(value["alpha"], unwrap)
        if ok_a and not (is_num(alpha) and 0 <= alpha <= 1):
            msgs.append("alpha must be a number from 0 to 1")
    if "hex" in value:
        ok_h, hex_val = _unwrap_scalar(value["hex"], unwrap)
        if ok_h and not (isinstance(hex_val, str) and HEX.fullmatch(hex_val)):
            msgs.append("hex must be a 6-digit CSS hex color")
    return msgs


def check_fields(value, fields: dict, required: set, check_ref=None, unwrap=None):
    if not isinstance(value, dict):
        return ["must be an object"]
    msgs = [f"unknown key '{key}'" for key in value if key not in fields]
    msgs += [f"missing required '{key}'" for key in sorted(required) if key not in value]
    for key, kind in fields.items():
        if key in value:
            sub = value[key]
            if is_ref(sub):
                sub_msgs = check_ref(kind, sub) if check_ref else []
            else:
                sub_msgs = check_literal(kind, sub, check_ref=check_ref, unwrap=unwrap)
            msgs += [f"{key}: {m}" for m in sub_msgs]
    return msgs


def check_items(value, item_kind: str, check_item, allow_single: bool, check_ref=None):
    if is_ref(value):
        return []
    if isinstance(value, dict) and allow_single:
        return check_item(value)
    if not isinstance(value, list):
        return ["must be an array"]
    if not value:
        return ["must not be an empty array"]
    msgs = []
    for index, item in enumerate(value):
        if is_ref(item):
            sub_msgs = check_ref(item_kind, item) if check_ref else []
        else:
            sub_msgs = check_item(item)
        msgs += [f"[{index}] {m}" for m in sub_msgs]
    return msgs


def check_stroke(value, check_ref=None, unwrap=None):
    if isinstance(value, str):
        return [] if value in STROKE_STYLES else [f"unknown stroke style {value!r}"]
    if not isinstance(value, dict):
        return ["strokeStyle must be a string or an object"]
    msgs = []
    if set(value) != {"dashArray", "lineCap"}:
        msgs.append("strokeStyle object needs exactly dashArray and lineCap")
    dash = value.get("dashArray")
    if not isinstance(dash, list) or not dash:
        msgs.append("dashArray must be a non-empty array")
    else:
        for item in dash:
            if is_ref(item):
                sub_msgs = check_ref("dimension", item) if check_ref else []
            else:
                sub_msgs = check_value_unit(item, {"px", "rem"}, "dimension", unwrap=unwrap)
            msgs += [f"dashArray: {m}" for m in sub_msgs]
    ok_cap, cap = _unwrap_scalar(value.get("lineCap"), unwrap)
    if ok_cap and cap not in LINE_CAPS:
        msgs.append("lineCap must be round, butt or square")
    return msgs


def check_literal(kind: str, value, check_ref=None, unwrap=None):
    """Return the problems with a literal (or sub-referenced) value of the given type."""
    if is_ref(value):
        return []
    if kind == "color":
        return check_color(value, unwrap=unwrap)
    if kind == "dimension":
        return check_value_unit(value, {"px", "rem"}, "dimension", unwrap=unwrap)
    if kind == "duration":
        return check_value_unit(value, {"ms", "s"}, "duration", unwrap=unwrap)
    if kind == "fontFamily":
        if isinstance(value, str):
            return [] if value.strip() else ["fontFamily must not be empty"]
        if isinstance(value, list) and value and all(isinstance(v, str) and v for v in value):
            return []
        return ["fontFamily must be a string or a non-empty array of strings"]
    if kind == "fontWeight":
        if is_num(value):
            return [] if 1 <= value <= 1000 else ["fontWeight must be between 1 and 1000"]
        if isinstance(value, str) and value in FONT_WEIGHTS:
            return []
        return ["fontWeight must be a number from 1 to 1000 or a named weight (case-sensitive)"]
    if kind == "cubicBezier":
        if not (isinstance(value, list) and len(value) == 4):
            return ["cubicBezier must be an array of four numbers"]
        coords = []
        for item in value:
            ok, resolved = _unwrap_scalar(item, unwrap)
            if not ok:
                return []
            if not is_num(resolved):
                return ["cubicBezier must be an array of four numbers"]
            coords.append(resolved)
        if not (0 <= coords[0] <= 1 and 0 <= coords[2] <= 1):
            return ["cubicBezier x coordinates (1st and 3rd) must be between 0 and 1"]
        return []
    if kind == "number":
        return [] if is_num(value) else ["must be a JSON number"]
    if kind == "boolean":
        return [] if isinstance(value, bool) else ["must be true or false"]
    if kind == "strokeStyle":
        return check_stroke(value, check_ref=check_ref, unwrap=unwrap)
    if kind == "border":
        return check_fields(
            value, {"color": "color", "width": "dimension", "style": "strokeStyle"},
            {"color", "width", "style"}, check_ref=check_ref, unwrap=unwrap,
        )
    if kind == "transition":
        return check_fields(
            value, {"duration": "duration", "delay": "duration", "timingFunction": "cubicBezier"},
            {"duration", "delay", "timingFunction"}, check_ref=check_ref, unwrap=unwrap,
        )
    if kind == "shadow":
        return check_items(
            value, "shadow",
            lambda item: check_fields(
                item, SHADOW_FIELDS, SHADOW_REQUIRED, check_ref=check_ref, unwrap=unwrap
            ),
            allow_single=True, check_ref=check_ref,
        )
    if kind == "gradient":
        return check_items(
            value, "gradient",
            lambda item: check_fields(
                item, {"color": "color", "position": "number"}, {"color", "position"},
                check_ref=check_ref, unwrap=unwrap,
            ),
            allow_single=False, check_ref=check_ref,
        )
    if kind == "typography":
        return check_fields(
            value,
            {"fontFamily": "fontFamily", "fontSize": "dimension", "fontWeight": "fontWeight",
             "letterSpacing": "dimension", "lineHeight": "number"},
            {"fontFamily", "fontSize", "fontWeight", "letterSpacing", "lineHeight"},
            check_ref=check_ref, unwrap=unwrap,
        )
    return [f"no literal rules for type '{kind}'"]


# --- token documents -----------------------------------------------------------

class Report:
    def __init__(self):
        self.items: list[tuple[str, str, str, str]] = []
        self._seen: set[tuple[str, str, str, str]] = set()

    def add(self, level, file, where, message):
        item = (level, file, where, message)
        if item not in self._seen:
            self._seen.add(item)
            self.items.append(item)

    def error_count(self) -> int:
        return sum(1 for item in self.items if item[0] == "error")


class Entry:
    __slots__ = ("kind", "node", "segs", "group_type")

    def __init__(self, kind, node, segs, group_type):
        self.kind, self.node, self.segs, self.group_type = kind, node, segs, group_type


def check_token_syntax(report: Report, file: str, data, prefix: str = "") -> bool:
    """Validate raw JSON syntax, reserved $ keys, names, and token/group boundaries."""

    def err(segs, message, level="error", suffix=""):
        report.add(level, file, prefix + pointer(segs) + suffix, message)

    def check_meta(node, segs, allowed_dollar: set[str]):
        for key in node:
            if key.startswith("$") and key not in allowed_dollar:
                err(segs + [key], f"unknown reserved key '{key}'")
        if "$type" in node:
            kind = node["$type"]
            if not isinstance(kind, str):
                err(segs, "$type must be a string", suffix="/$type")
            elif kind not in KNOWN_TYPES:
                err(segs, f"unknown $type '{kind}'", suffix="/$type")
        if "$description" in node and not isinstance(node["$description"], str):
            err(segs, "$description must be a string", suffix="/$description")
        if "$deprecated" in node and not isinstance(node["$deprecated"], (bool, str)):
            err(segs, "$deprecated must be true, false, or a string", suffix="/$deprecated")
        if "$extensions" in node:
            ext = node["$extensions"]
            if not isinstance(ext, dict):
                err(segs, "$extensions must be an object", suffix="/$extensions")
            elif LIFECYCLE_EXT_KEY in ext:
                lc = ext[LIFECYCLE_EXT_KEY]
                lc_suffix = f"/$extensions/{LIFECYCLE_EXT_KEY}"
                if not isinstance(lc, dict):
                    err(segs, f"{LIFECYCLE_EXT_KEY} must be an object", suffix=lc_suffix)
                else:
                    unknown_lc = sorted(set(lc) - LIFECYCLE_KEYS)
                    if unknown_lc:
                        err(segs, f"unknown lifecycle key(s): {', '.join(unknown_lc)}", suffix=lc_suffix)
                    tok_node = is_token_node(node)
                    ver = lc.get("version")
                    if not tok_node or "version" in lc:
                        if not isinstance(ver, str) or not SEMVER_RE.fullmatch(ver.strip()):
                            err(segs, "lifecycle 'version' must be a valid SemVer string", suffix=lc_suffix + "/version")
                    st = lc.get("status")
                    if not isinstance(st, str) or st not in LIFECYCLE_STATUSES:
                        err(
                            segs,
                            f"lifecycle 'status' must be one of {', '.join(sorted(LIFECYCLE_STATUSES))}",
                            suffix=lc_suffix + "/status",
                        )
                    if "updated" in lc:
                        dv = lc["updated"]
                        if not isinstance(dv, str) or not ISO_DATE_RE.fullmatch(dv):
                            err(segs, "lifecycle 'updated' must be YYYY-MM-DD", suffix=lc_suffix + "/updated")
                    if "since" in lc:
                        sv = lc["since"]
                        if not isinstance(sv, str) or not (ISO_DATE_RE.fullmatch(sv) or SEMVER_RE.fullmatch(sv.strip())):
                            err(segs, "lifecycle 'since' must be YYYY-MM-DD or SemVer", suffix=lc_suffix + "/since")
                    if "replacement" in lc:
                        rep = lc["replacement"]
                        if not isinstance(rep, str) or not rep.strip():
                            err(segs, "lifecycle 'replacement' must be a non-empty string", suffix=lc_suffix + "/replacement")
                    if isinstance(ver, str) and SEMVER_RE.fullmatch(ver.strip()) and st == "stable" and ver.strip().startswith("0."):
                        err(segs, "stable lifecycle status requires major version >= 1 (e.g. '1.0.0')", suffix=lc_suffix)
                    if st == "deprecated" and not node.get("$deprecated"):
                        err(
                            segs,
                            "lifecycle status is 'deprecated' without native DTCG '$deprecated' property",
                            level="warning",
                            suffix=lc_suffix,
                        )
                    elif node.get("$deprecated") and st in LIFECYCLE_STATUSES and st != "deprecated":
                        err(
                            segs,
                            "node has '$deprecated' set but lifecycle status is not 'deprecated'",
                            level="warning",
                            suffix=lc_suffix,
                        )
        if not segs:
            if "$schema" in node and not isinstance(node["$schema"], str):
                err(segs, "$schema must be a string", suffix="/$schema")
            if "$defs" in node and not isinstance(node["$defs"], dict):
                err(segs, "$defs must be an object", suffix="/$defs")

    def walk(node, segs):
        if is_token_node(node):
            if not segs:
                err([], "tokens must be named properties inside the root object")
                return
            check_meta(node, segs, TOKEN_DOLLAR_KEYS)
            if "$value" in node and "$ref" in node:
                err(segs, "a token uses either $value or $ref, not both")
            if any(not key.startswith("$") for key in node):
                err(segs, "object has both a value and child tokens or groups; "
                          "use $root for a group's own value")
            return

        if segs and segs[-1] == "$root":
            err(segs, "$root must be a token with $value")
            return

        check_meta(node, segs, ROOT_DOLLAR_KEYS if not segs else GROUP_DOLLAR_KEYS)
        if "$extends" in node:
            ext = node["$extends"]
            if not segs:
                err(segs, "the root group cannot use $extends", suffix="/$extends")
            elif not (isinstance(ext, str) and (CURLY.fullmatch(ext) or ext.startswith("#/"))):
                err(segs, 'the $extends value must be a group reference such as "{button}"',
                    suffix="/$extends")

        seen: dict[str, str] = {}
        for key, child in node.items():
            if key.startswith("$") and key != "$root":
                continue
            here = segs + [key]
            if key == "" or BAD_NAME_CHARS.search(key):
                err(here, "names must not be empty or contain { } .")
            lowered = key.lower()
            if lowered in seen and seen[lowered] != key:
                err(here, f"name differs only by case from '{seen[lowered]}'", level="warning")
            seen.setdefault(lowered, key)
            if not isinstance(child, dict):
                err(here, "must be an object (a token or a group)")
                continue
            walk(child, here)

    if not isinstance(data, dict):
        err([], "document must be a JSON object")
        return False
    if "$root" in data:
        err(["$root"], "$root is only valid inside a group")
    walk(data, [])
    return True


class TokenDoc:
    """Checks one token document (standalone or merged from a resolver)."""

    def __init__(self, report: Report, file: str, data, prefix: str = "",
                 origins: dict | None = None, check_syntax: bool = True):
        self.report, self.file, self.data, self.prefix = report, file, data, prefix
        self.origins: dict[int, tuple[str, str]] = origins if origins is not None else {}
        self.fallback_types: dict[int, str] = {}
        self.check_syntax = check_syntax
        self.entries: dict[str, Entry] = {}
        self.owner: dict[str, tuple[str, bool]] = {}
        self.edges: dict[str, list[str]] = {}

    def err(self, segs, message, level="error", suffix="", node=None):
        if node is not None and id(node) in self.origins:
            orig_file, orig_ptr = self.origins[id(node)]
            self.report.add(level, orig_file, orig_ptr + suffix, message)
        else:
            self.report.add(level, self.file, self.prefix + pointer(segs) + suffix, message)

    def run(self):
        if self.check_syntax:
            if not check_token_syntax(self.report, self.file, self.data, self.prefix):
                return
        elif not isinstance(self.data, dict):
            self.err([], "document must be a JSON object")
            return

        if not self.origins:
            stamp_origins(self.data, self.file, pointer_segs("#" + self.prefix) if self.prefix else [],
                          self.origins)

        self.data = self.expand_extends(self.data)
        self.collect(self.data, [], None)
        for name, entry in self.entries.items():
            if entry.kind == "token":
                self.resolve(name, entry)
        self.check_cycles()
        for name, entry in self.entries.items():
            if entry.kind == "token":
                self.check_token(name, entry)

    def _parse_extends_target(self, ext_val) -> str | None:
        if not isinstance(ext_val, str):
            return None
        match = CURLY.fullmatch(ext_val)
        if match:
            return match.group(1)
        if ext_val.startswith("#/"):
            return dot(pointer_segs(ext_val))
        return None

    def expand_extends(self, root: dict) -> dict:
        """Validate $extends targets/cycles and materialize inherited tokens and group types."""
        groups: dict[str, tuple[list[str], dict]] = {}
        tokens: set[str] = set()
        raw_extends: list[tuple[str, list[str], dict, str]] = []

        def index_tree(node: dict, segs: list[str]):
            if is_token_node(node):
                if segs:
                    tokens.add(dot(segs))
                return
            if segs and segs[-1] == "$root":
                return
            if segs:
                name = dot(segs)
                groups[name] = (segs, node)
                if "$extends" in node:
                    target = self._parse_extends_target(node["$extends"])
                    if target is not None:
                        raw_extends.append((name, segs, node, target))
            for key, child in node.items():
                if (key.startswith("$") and key != "$root") or not isinstance(child, dict):
                    continue
                index_tree(child, segs + [key])

        index_tree(root, [])
        if not raw_extends:
            return root

        valid_extends: dict[str, str] = {}
        containment_cycles: set[str] = set()
        for name, segs, node, target in raw_extends:
            if target in tokens:
                self.err(segs, "$extends must reference a group, not a token",
                         suffix="/$extends", node=node)
            elif target not in groups:
                self.err(segs, f"$extends target {{{target}}} does not exist",
                         suffix="/$extends", node=node)
            else:
                t_segs = groups[target][0]
                if segs[:len(t_segs)] == t_segs or t_segs[:len(segs)] == segs:
                    containment_cycles.add(name)
                    self.err(segs, "$extends creates a circular inheritance chain",
                             suffix="/$extends", node=node)
                else:
                    valid_extends[name] = target

        graph = {k: [v] for k, v in valid_extends.items()}
        for cyclic in cycle_members(graph):
            if cyclic not in containment_cycles:
                segs, node = groups[cyclic]
                self.err(segs, "$extends creates a circular inheritance chain",
                         suffix="/$extends", node=node)
            valid_extends.pop(cyclic, None)

        if not valid_extends:
            return root

        group_types: dict[str, str | None] = {}

        def resolved_group_type(name: str, stack=()) -> str | None:
            if not name or name in stack:
                return None
            if name in group_types:
                return group_types[name]
            segs, node = groups[name]
            own = node["$type"] if isinstance(node.get("$type"), str) else None
            if own:
                group_types[name] = own
                return own
            if name in valid_extends:
                ext_type = resolved_group_type(valid_extends[name], stack + (name,))
                if ext_type:
                    group_types[name] = ext_type
                    return ext_type
            parent = dot(segs[:-1])
            inherited = resolved_group_type(parent, stack + (name,)) if parent else None
            if inherited is None and isinstance(root.get("$type"), str):
                inherited = root["$type"]
            group_types[name] = inherited
            return inherited

        for g_name in groups:
            resolved_group_type(g_name)

        expanded_cache: dict[str, dict] = {}

        def merge_groups(inherited_grp: dict, local_grp: dict) -> dict:
            out = clone_value(inherited_grp, self.origins, self.origins,
                              self.fallback_types, self.fallback_types)
            for key, local_val in local_grp.items():
                if key == "$extends":
                    continue
                if key.startswith("$") and key != "$root":
                    out[key] = clone_value(local_val, self.origins, self.origins,
                                           self.fallback_types, self.fallback_types)
                    continue
                if (
                    key in out
                    and isinstance(out[key], dict)
                    and isinstance(local_val, dict)
                    and not is_token_node(out[key])
                    and not is_token_node(local_val)
                ):
                    out[key] = merge_groups(out[key], local_val)
                else:
                    out[key] = clone_value(local_val, self.origins, self.origins,
                                           self.fallback_types, self.fallback_types)
            if id(local_grp) in self.origins:
                self.origins[id(out)] = self.origins[id(local_grp)]
            return out

        def build_group(node: dict, segs: list[str]) -> dict:
            name = dot(segs)
            if name and name in expanded_cache:
                return clone_value(expanded_cache[name], self.origins, self.origins,
                                   self.fallback_types, self.fallback_types)
            eff_type = resolved_group_type(name) if name else (
                root["$type"] if isinstance(root.get("$type"), str) else None
            )
            local: dict = {}
            for key, val in node.items():
                if key.startswith("$") and key != "$root":
                    local[key] = clone_value(val, self.origins, self.origins,
                                             self.fallback_types, self.fallback_types)
                elif isinstance(val, dict):
                    if is_token_node(val):
                        tok = clone_value(val, self.origins, self.origins,
                                          self.fallback_types, self.fallback_types)
                        if not isinstance(tok.get("$type"), str) and eff_type:
                            self.fallback_types[id(tok)] = eff_type
                        local[key] = tok
                    else:
                        local[key] = build_group(val, segs + [key])
                else:
                    local[key] = val
            if id(node) in self.origins:
                self.origins[id(local)] = self.origins[id(node)]
            if name in valid_extends:
                t_segs, t_node = groups[valid_extends[name]]
                base_grp = build_group(t_node, t_segs)
                if "$type" not in local and eff_type:
                    local["$type"] = eff_type
                local = merge_groups(base_grp, local)
            if name:
                expanded_cache[name] = local
            return local

        return build_group(root, [])

    def collect(self, node, segs, inherited):
        own = node["$type"] if isinstance(node.get("$type"), str) else inherited
        if is_token_node(node):
            if not segs or any(not key.startswith("$") for key in node):
                return
            group_type = self.fallback_types.get(id(node)) or inherited
            self.entries[dot(segs)] = Entry("token", node, segs, group_type)
            return
        if segs and segs[-1] == "$root":
            return
        if segs:
            self.entries[dot(segs)] = Entry("group", node, segs, inherited)
        for key, child in node.items():
            if (key.startswith("$") and key != "$root") or not isinstance(child, dict):
                continue
            self.collect(child, segs + [key], own)

    def locate(self, ref, segs, suffix, node=None, emit_errors: bool = True):
        """Return (owner token name, whole_token) for a reference, or None."""
        if not isinstance(ref, str):
            if emit_errors:
                self.err(segs, "reference must be a string", suffix=suffix, node=node)
            return None
        match = CURLY.fullmatch(ref)
        if match:
            target = match.group(1)
            entry = self.entries.get(target)
            if entry is None:
                if emit_errors:
                    self.err(segs, f"reference {{{target}}} does not exist", suffix=suffix, node=node)
            elif entry.kind != "token":
                if emit_errors:
                    self.err(segs, f"reference {{{target}}} points to a group; reference a token "
                                   f"(for a group's own value use {{{target}.$root}})",
                             suffix=suffix, node=node)
            else:
                return target, True
            return None
        if ref.startswith("#"):
            found, _ = pointer_target(self.data, ref)
            if not found:
                if emit_errors:
                    self.err(segs, f"JSON Pointer {ref} does not exist", suffix=suffix, node=node)
                return None
            parts = pointer_segs(ref)
            for index in range(len(parts), 0, -1):
                entry = self.entries.get(dot(parts[:index]))
                if entry is not None and entry.kind == "token":
                    whole = index == len(parts) or (index == len(parts) - 1 and parts[-1] == "$value")
                    return dot(parts[:index]), whole
            if emit_errors:
                self.err(segs, f"JSON Pointer {ref} does not point into a token", suffix=suffix, node=node)
            return None
        if emit_errors:
            self.err(segs, f"unsupported reference '{ref}'", suffix=suffix, node=node)
        return None

    def resolve(self, name, entry):
        node, segs = entry.node, entry.segs
        value = node.get("$value")
        top = None
        if "$ref" in node:
            top = node["$ref"]
            suffix = "/$ref"
        elif isinstance(value, str) and CURLY.fullmatch(value):
            top = value
            suffix = "/$value"
        elif is_pointer_ref(value):
            top = value.get("$ref")
            suffix = "/$value/$ref"
        if top is not None:
            located = self.locate(top, segs, suffix, node=node)
            if located is not None:
                self.owner[name] = located
                self.edges.setdefault(name, []).append(located[0])
        elif "$value" in node:
            for ref in nested_refs(value):
                located = self.locate(ref, segs, "/$value", node=node)
                if located is not None:
                    self.edges.setdefault(name, []).append(located[0])

    def check_cycles(self):
        self._cyclic = cycle_members(self.edges)
        for name in self._cyclic:
            entry = self.entries[name]
            self.err(entry.segs, "circular reference between tokens",
                     suffix="/$value" if "$value" in entry.node else "/$ref",
                     node=entry.node)

    def effective_type(self, name, stack=()):
        if name in stack or name not in self.entries:
            return None
        entry = self.entries[name]
        own = entry.node.get("$type")
        if isinstance(own, str):
            return own
        owner = self.owner.get(name)
        if owner and owner[1]:
            from_reference = self.effective_type(owner[0], stack + (name,))
            if from_reference:
                return from_reference
        return entry.group_type

    def _unwrap_pointer_scalar(self, ref_obj, seen=()):
        if not is_pointer_ref(ref_obj):
            return True, ref_obj
        ref_str = ref_obj.get("$ref")
        if not isinstance(ref_str, str) or ref_str in seen:
            return False, None
        located = self.locate(ref_str, [], "", emit_errors=False)
        if located is None or located[0] in getattr(self, "_cyclic", ()):
            return False, None
        found, target_val = pointer_target(self.data, ref_str)
        if not found:
            return False, None
        if is_token_node(target_val) and "$value" in target_val:
            target_val = target_val["$value"]
        if is_pointer_ref(target_val):
            return self._unwrap_pointer_scalar(target_val, seen + (ref_str,))
        if isinstance(target_val, str) and CURLY.fullmatch(target_val):
            hop = self.locate(target_val, [], "", emit_errors=False)
            if hop is None or hop[0] in getattr(self, "_cyclic", ()):
                return False, None
            hop_node = self.entries[hop[0]].node
            if "$value" not in hop_node:
                return False, None
            return True, hop_node["$value"]
        return True, target_val

    def _check_sub_ref(self, expected_kind: str, ref_obj, seen=()) -> list[str]:
        ref_str = ref_obj if isinstance(ref_obj, str) else ref_obj.get("$ref")
        if not isinstance(ref_str, str) or ref_str in seen:
            return []
        located = self.locate(ref_str, [], "", emit_errors=False)
        if located is None or located[0] in getattr(self, "_cyclic", ()):
            return []
        target_name, is_whole = located
        if is_whole:
            target_type = self.effective_type(target_name)
            if target_type and target_type in KNOWN_TYPES and target_type != expected_kind:
                return [f"reference '{ref_str}' has type '{target_type}', expected '{expected_kind}'"]
            return []
        found, target_val = pointer_target(self.data, ref_str)
        if not found:
            return []
        if is_ref(target_val):
            return self._check_sub_ref(expected_kind, target_val, seen + (ref_str,))
        return check_literal(
            expected_kind, target_val,
            check_ref=lambda k, r: self._check_sub_ref(k, r, seen + (ref_str,)),
            unwrap=self._unwrap_pointer_scalar,
        )

    def check_token(self, name, entry):
        node, segs = entry.node, entry.segs
        kind = self.effective_type(name)
        if kind is None:
            self.err(segs, "type cannot be determined: set $type on the token or a parent group",
                     node=node)
            return
        if kind not in KNOWN_TYPES:
            return
        own = node.get("$type")
        owner = self.owner.get(name)
        if owner and owner[1]:
            target_type = self.effective_type(owner[0])
            if isinstance(own, str):
                if target_type and target_type != own:
                    self.err(segs, f"$type '{own}' does not match the referenced token's type "
                                   f"'{target_type}'", node=node)
            elif entry.group_type and target_type and target_type != entry.group_type:
                self.err(segs, f"inherited group $type '{entry.group_type}' does not match the "
                               f"referenced token's type '{target_type}'", node=node)
        if "$value" in node:
            for message in check_literal(
                kind, node["$value"],
                check_ref=self._check_sub_ref,
                unwrap=self._unwrap_pointer_scalar,
            ):
                self.err(segs, message, suffix="/$value", node=node)


# --- resolver documents --------------------------------------------------------

class Checker:
    def __init__(self, report: Report):
        self.report = report
        self.seen: set[Path] = set()
        self._parsed_cache: dict[Path, object] = {}
        self._syntax_checked: set[Path] = set()

    def _load_json(self, path: Path):
        key = path.resolve()
        if key in self._parsed_cache:
            return self._parsed_cache[key]
        try:
            data = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=_object_hook)
        except (OSError, UnicodeDecodeError, ValueError) as error:
            self.report.add("error", str(path), "", f"cannot read or parse JSON: {error}")
            self._parsed_cache[key] = None
            return None
        self.report_duplicates(str(path), data, [])
        self._parsed_cache[key] = data
        return data

    def check_files(self, paths: list[Path]):
        """Validate resolvers first so their referenced token files resolve as merged sets."""
        ordered = sorted(paths, key=lambda p: (not p.name.endswith(RESOLVER_SUFFIX), str(p)))
        for target in ordered:
            self.check_file(target)

    def check_file(self, path: Path):
        key = path.resolve()
        if key in self.seen:
            return
        self.seen.add(key)
        data = self._load_json(path)
        if data is None:
            return
        if path.name.endswith(RESOLVER_SUFFIX):
            self.check_resolver(path, data)
        else:
            self._syntax_checked.add(key)
            TokenDoc(self.report, str(path), data).run()

    def report_duplicates(self, file, node, segs):
        """JSON keeps only the last of repeated keys; report them so nothing is lost silently."""
        if isinstance(node, dict):
            for key in getattr(node, "dups", []):
                self.report.add("error", file, pointer(segs),
                                f"duplicate key '{key}': JSON keeps only the last value")
            for key, value in node.items():
                self.report_duplicates(file, value, segs + [key])
        elif isinstance(node, list):
            for index, value in enumerate(node):
                self.report_duplicates(file, value, segs + [str(index)])

    def _load_token_source_file(self, target: Path, fragment: str | None,
                                caller_file: str, caller_segs: list[str]):
        key = target.resolve()
        self.seen.add(key)
        data = self._load_json(target)
        if data is None:
            return None
        sub = data
        ptr_segs: list[str] = []
        if fragment is not None:
            ref_ptr = "#" + fragment
            found, sub = pointer_target(data, ref_ptr)
            if not found:
                self.report.add("error", caller_file, pointer(caller_segs),
                                f"{target.name}#{fragment} does not exist")
                return None
            ptr_segs = pointer_segs(ref_ptr)
        if fragment is None:
            if key not in self._syntax_checked:
                self._syntax_checked.add(key)
                if not check_token_syntax(self.report, str(target), sub):
                    return None
        elif not check_token_syntax(self.report, str(target), sub, prefix=pointer(ptr_segs)):
            return None
        origins: dict[int, tuple[str, str]] = {}
        stamp_origins(sub, str(target), ptr_segs, origins)
        return sub, origins

    def _expand_sources(self, path: Path, doc: dict, base: list[str], sources,
                        ref_stack: tuple[str, ...] = ()) -> list[tuple[dict, dict]]:
        file = str(path)
        if not isinstance(sources, list):
            self.report.add("error", file, pointer(base), "sources must be an array")
            return []
        collected: list[tuple[dict, dict]] = []
        for index, source in enumerate(sources):
            segs = base + [str(index)]
            if isinstance(source, dict) and "$ref" in source:
                ref = source["$ref"]
                if not isinstance(ref, str):
                    self.report.add("error", file, pointer(segs), "$ref must be a string")
                    continue
                if ref.startswith("#"):
                    if ref.startswith(("#/modifiers", "#/resolutionOrder")):
                        self.report.add("error", file, pointer(segs),
                                        "sets and modifiers must not reference modifiers or "
                                        "resolutionOrder")
                        continue
                    if ref in ref_stack:
                        self.report.add("error", file, pointer(segs),
                                        f"circular reference in resolver: {ref}")
                        continue
                    found, target_obj = pointer_target(doc, ref)
                    if not found:
                        self.report.add("error", file, pointer(segs), f"{ref} does not exist")
                        continue
                    if ref.startswith("#/sets/") and len(pointer_segs(ref)) == 2:
                        if isinstance(target_obj, dict):
                            collected += self._expand_sources(
                                path, doc, pointer_segs(ref) + ["sources"],
                                target_obj.get("sources"), ref_stack + (ref,),
                            )
                        continue
                    if isinstance(target_obj, dict):
                        ptr_segs = pointer_segs(ref)
                        if check_token_syntax(self.report, file, target_obj, prefix=pointer(ptr_segs)):
                            origins: dict[int, tuple[str, str]] = {}
                            stamp_origins(target_obj, file, ptr_segs, origins)
                            collected.append((target_obj, origins))
                    else:
                        self.report.add("error", file, pointer(segs),
                                        f"{ref} does not point to a token source object")
                else:
                    file_part, sep, fragment = ref.partition("#")
                    target = path.parent / file_part
                    if not target.is_file():
                        self.report.add("error", file, pointer(segs),
                                        f"referenced file {ref} does not exist")
                    elif target.name.endswith(RESOLVER_SUFFIX):
                        self.report.add("error", file, pointer(segs),
                                        "a resolver cannot be used as a source")
                    else:
                        loaded = self._load_token_source_file(
                            target, fragment if sep else None, file, segs
                        )
                        if loaded is not None:
                            collected.append(loaded)
            elif isinstance(source, dict):
                if check_token_syntax(self.report, file, source, prefix=pointer(segs)):
                    origins = {}
                    stamp_origins(source, file, segs, origins)
                    collected.append((source, origins))
            else:
                self.report.add("error", file, pointer(segs),
                                "a source must be a token object or a $ref")
        return collected

    def _check_set_obj(self, path: Path, doc: dict, base: list[str], item, inline: bool = False):
        file = str(path)
        if not isinstance(item, dict):
            self.report.add("error", file, pointer(base), "set must be an object with sources")
            return []
        allowed = SET_KEYS | ({"name", "type"} if inline else set())
        for key in item:
            if key not in allowed:
                self.report.add("error", file, pointer(base + [key]), f"unknown key '{key}' in set")
        if "description" in item and not isinstance(item["description"], str):
            self.report.add("error", file, pointer(base + ["description"]),
                            "description must be a string")
        if "$extensions" in item and not isinstance(item["$extensions"], dict):
            self.report.add("error", file, pointer(base + ["$extensions"]),
                            "$extensions must be an object")
        return self._expand_sources(path, doc, base + ["sources"], item.get("sources"))

    def _check_modifier_obj(self, path: Path, doc: dict, base: list[str], item,
                            inline: bool = False) -> dict[str, list[tuple[dict, dict]]]:
        file = str(path)
        if not isinstance(item, dict):
            self.report.add("error", file, pointer(base), "modifier must be an object with contexts")
            return {}
        allowed = MODIFIER_KEYS | ({"name", "type"} if inline else set())
        for key in item:
            if key not in allowed:
                self.report.add("error", file, pointer(base + [key]),
                                f"unknown key '{key}' in modifier")
        if "description" in item and not isinstance(item["description"], str):
            self.report.add("error", file, pointer(base + ["description"]),
                            "description must be a string")
        if "$extensions" in item and not isinstance(item["$extensions"], dict):
            self.report.add("error", file, pointer(base + ["$extensions"]),
                            "$extensions must be an object")
        contexts = item.get("contexts")
        ctx_base = base + ["contexts"]
        expanded: dict[str, list[tuple[dict, dict]]] = {}
        if not isinstance(contexts, dict) or not contexts:
            self.report.add("error", file, pointer(base), "contexts must be a non-empty object")
        else:
            if len(contexts) == 1:
                self.report.add("warning", file, pointer(base),
                                "a modifier should have two or more contexts")
            for cname, sources in contexts.items():
                expanded[cname] = self._expand_sources(path, doc, ctx_base + [cname], sources)
        if "default" in item and not (isinstance(contexts, dict) and item["default"] in contexts):
            self.report.add("error", file, pointer(base + ["default"]),
                            "default must be one of the contexts")
        return expanded

    def check_resolver(self, path: Path, data):
        file = str(path)

        def err(segs, message, level="error"):
            self.report.add(level, file, pointer(segs), message)

        if not isinstance(data, dict):
            err([], "resolver must be a JSON object")
            return
        errors_before = self.report.error_count()

        for key in data:
            if key not in RESOLVER_ROOT_KEYS:
                err([key], f"unknown key '{key}' in resolver")
        for str_key in ("name", "description", "$schema"):
            if str_key in data and not isinstance(data[str_key], str):
                err([str_key], f"{str_key} must be a string")
        for obj_key in ("$defs", "$extensions"):
            if obj_key in data and not isinstance(data[obj_key], dict):
                err([obj_key], f"{obj_key} must be an object")

        if data.get("version") != VERSION:
            err(["version"], f'version must be "{VERSION}"')
        order = data.get("resolutionOrder")
        if not isinstance(order, list):
            err(["resolutionOrder"], "resolutionOrder is required and must be an array")
            order = []
        for key in ("sets", "modifiers"):
            if key in data and not isinstance(data[key], dict):
                err([key], f"{key} must be an object")

        sets = data.get("sets") if isinstance(data.get("sets"), dict) else {}
        modifiers = data.get("modifiers") if isinstance(data.get("modifiers"), dict) else {}

        expanded_sets: dict[str, list[tuple[dict, dict]]] = {}
        for name, item in sets.items():
            expanded_sets[name] = self._check_set_obj(path, data, ["sets", name], item)

        expanded_modifiers: dict[str, dict[str, list[tuple[dict, dict]]]] = {}
        for name, item in modifiers.items():
            expanded_modifiers[name] = self._check_modifier_obj(path, data, ["modifiers", name], item)

        steps: list[tuple] = []
        names: set[str] = set()
        for index, item in enumerate(order):
            base = ["resolutionOrder", str(index)]
            if isinstance(item, dict) and "$ref" in item:
                ref = item["$ref"]
                if not isinstance(ref, str) or not ref.startswith("#/"):
                    err(base, "reference must be a JSON Pointer such as #/sets/name")
                elif ref.startswith("#/resolutionOrder"):
                    err(base, "resolutionOrder must not reference itself")
                elif not ref.startswith(("#/sets/", "#/modifiers/")):
                    err(base, "resolutionOrder must reference a set or a modifier")
                elif not pointer_target(data, ref)[0]:
                    err(base, f"{ref} does not exist")
                else:
                    segs = pointer_segs(ref)
                    if len(segs) != 2:
                        err(base, "resolutionOrder must reference a set or a modifier")
                    elif segs[0] == "sets" and segs[1] in expanded_sets:
                        steps.append(("set", expanded_sets[segs[1]]))
                    elif segs[0] == "modifiers" and segs[1] in expanded_modifiers:
                        mod_obj = modifiers.get(segs[1], {})
                        default_ctx = mod_obj.get("default") if isinstance(mod_obj, dict) else None
                        steps.append(("modifier", segs[1], expanded_modifiers[segs[1]], default_ctx))
            elif isinstance(item, dict) and "name" in item and "type" in item:
                mod_name = item["name"]
                if not isinstance(mod_name, str):
                    err(base + ["name"], "inline name must be a string")
                    mod_name = f"inline_{index}"
                elif mod_name in names:
                    err(base + ["name"], f"inline name '{mod_name}' is duplicated")
                else:
                    names.add(mod_name)
                if item["type"] == "set":
                    srcs = self._check_set_obj(path, data, base, item, inline=True)
                    steps.append(("set", srcs))
                elif item["type"] == "modifier":
                    ctxs = self._check_modifier_obj(path, data, base, item, inline=True)
                    steps.append(("modifier", mod_name, ctxs, item.get("default")))
                else:
                    err(base + ["type"], 'type must be "set" or "modifier"')
            else:
                err(base, "entry must be a $ref or an inline set or modifier with name and type")

        if self.report.error_count() > errors_before or not steps:
            return
        self._validate_resolutions(file, steps)

    def _validate_resolutions(self, resolver_file: str, steps: list[tuple]):
        mod_indices = [i for i, step in enumerate(steps) if step[0] == "modifier" and step[2]]
        choices_per_mod = [list(steps[i][2].keys()) for i in mod_indices]

        total = 1
        for choices in choices_per_mod:
            total *= len(choices)

        if not choices_per_mod:
            combos = [()]
        elif total <= MAX_RESOLVER_PERMUTATIONS:
            combos = list(itertools.product(*choices_per_mod))
        else:
            baseline = tuple(
                steps[idx][3] if steps[idx][3] in choices else choices[0]
                for idx, choices in zip(mod_indices, choices_per_mod)
            )
            seen_combos = {baseline}
            combos = [baseline]
            for pos, choices in enumerate(choices_per_mod):
                for choice in choices:
                    variant = baseline[:pos] + (choice,) + baseline[pos + 1:]
                    if variant not in seen_combos:
                        seen_combos.add(variant)
                        combos.append(variant)

        seen_types: dict[str, tuple[str, str]] = {}
        for combo in combos:
            mod_pick = dict(zip(mod_indices, combo))
            label = ", ".join(f"{steps[i][1]}={c}" for i, c in mod_pick.items()) or "default"
            merged: dict = {}
            origins: dict[int, tuple[str, str]] = {}
            for index, step in enumerate(steps):
                sources = step[1] if step[0] == "set" else step[2][mod_pick[index]]
                for src_tree, src_origins in sources:
                    merged = merge_token_trees(merged, src_tree, origins, src_origins)

            doc = TokenDoc(self.report, resolver_file, merged, origins=origins, check_syntax=False)
            doc.run()

            for tok_name, entry in doc.entries.items():
                if entry.kind != "token":
                    continue
                kind = doc.effective_type(tok_name)
                if not kind:
                    continue
                if tok_name in seen_types:
                    prev_kind, prev_label = seen_types[tok_name]
                    if prev_kind != kind:
                        doc.err(
                            entry.segs,
                            f"token '{tok_name}' resolves to type '{kind}' ({label}), "
                            f"conflicting with '{prev_kind}' ({prev_label})",
                            node=entry.node,
                        )
                else:
                    seen_types[tok_name] = (kind, label)


def is_target(path: Path) -> bool:
    return path.name.endswith(TOKEN_SUFFIXES) or path.name.endswith(RESOLVER_SUFFIX)


def find_targets(paths):
    for arg in paths:
        path = Path(arg)
        if path.is_dir():
            for candidate in sorted(path.rglob("*")):
                parents = set(candidate.relative_to(path).parts[:-1])
                if candidate.is_file() and is_target(candidate) and not (parents & SKIP_DIRS):
                    yield candidate
        elif path.is_file():
            yield path
        else:
            raise FileNotFoundError(arg)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Validate DTCG token files and resolver documents.")
    parser.add_argument("paths", nargs="*", default=["."], help="files or directories (default: .)")
    args = parser.parse_args(argv)
    try:
        targets = list(find_targets(args.paths))
    except FileNotFoundError as error:
        print(f"[ERROR] not found: {error}", file=sys.stderr)
        return 2
    if not targets:
        print("No token or resolver files found.")
        return 0

    report = Report()
    checker = Checker(report)
    checker.check_files(targets)
    for level, file, where, message in report.items:
        print(f"{file}:{where or '/'}: {level}: {message}")
    errors = report.error_count()
    warnings = len(report.items) - errors
    print(f"Checked {len(targets)} file(s): {errors} error(s), {warnings} warning(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
