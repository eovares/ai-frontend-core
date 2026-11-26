#!/usr/bin/env python3
"""Validate DTCG design token files and resolver documents.

Usage:
  validate_tokens.py [PATH ...]

PATH may be a file or a directory. Directories are searched for *.tokens,
*.tokens.json and *.resolver.json, skipping node_modules, .git, dist, build and
references (the mirrored specification). With no PATH, the current directory is used.

Checks what can be decided from the files alone:
  - JSON syntax, token and group structure, names, and reserved keys
  - $type presence and resolution, known types, and literal values of base and
    composite types
  - references: {group.token} and JSON Pointer $ref, their targets, type matches,
    and circular chains
  - $extends targets and circular inheritance
  - resolver structure: version, sets, modifiers, resolutionOrder, and modifier rules

Not checked: resolver inputs, resolved output, color gamut ranges, and whether a
unit is meaningful on a given platform.

Exit status: 0 when there are no errors, 1 when there are errors, 2 on usage problems.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

VERSION = "2025.10"
TOKEN_SUFFIXES = (".tokens", ".tokens.json")
RESOLVER_SUFFIX = ".resolver.json"
SKIP_DIRS = {".git", "node_modules", "dist", "build", "references"}

BASE_TYPES = {"color", "dimension", "fontFamily", "fontWeight", "duration", "cubicBezier", "number"}
COMPOSITE_TYPES = {"strokeStyle", "border", "transition", "shadow", "gradient", "typography"}
KNOWN_TYPES = BASE_TYPES | COMPOSITE_TYPES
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


def is_ref(value) -> bool:
    if isinstance(value, str):
        return CURLY.fullmatch(value) is not None
    return isinstance(value, dict) and "$ref" in value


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


def pointer_target(doc, ref: str):
    """Return (found, value) for a '#/...' JSON Pointer inside doc."""
    if not ref.startswith("#"):
        return False, None
    segs = [unescape(s) for s in ref[2:].split("/")] if ref.startswith("#/") else []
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


# --- literal values ----------------------------------------------------------

def check_value_unit(value, units, what):
    if not isinstance(value, dict):
        return [f"{what} must be an object with value and unit"]
    msgs = []
    extra = set(value) - {"value", "unit"}
    if extra:
        msgs.append(f"unknown keys in {what}: {', '.join(sorted(extra))}")
    if not is_num(value.get("value")):
        msgs.append(f"{what} value must be a number")
    if value.get("unit") not in units:
        msgs.append(f"{what} unit must be one of {', '.join(sorted(units))}")
    return msgs


def check_color(value):
    if not isinstance(value, dict):
        return ["color must be an object with colorSpace and components"]
    msgs = []
    extra = set(value) - {"colorSpace", "components", "alpha", "hex"}
    if extra:
        msgs.append(f"unknown keys in color: {', '.join(sorted(extra))}")
    space = value.get("colorSpace")
    if space not in COLOR_SPACES:
        msgs.append(f"unsupported colorSpace {space!r}")
    components = value.get("components")
    if not isinstance(components, list):
        msgs.append("components must be an array")
    else:
        if space in COLOR_SPACES and len(components) != COLOR_SPACES[space]:
            msgs.append(f"{space} needs {COLOR_SPACES[space]} components, got {len(components)}")
        for component in components:
            if not (is_num(component) or component == "none"):
                msgs.append(f"component {component!r} must be a number or 'none'")
    if "alpha" in value and not (is_num(value["alpha"]) and 0 <= value["alpha"] <= 1):
        msgs.append("alpha must be a number from 0 to 1")
    if "hex" in value and not (isinstance(value["hex"], str) and HEX.fullmatch(value["hex"])):
        msgs.append("hex must be a 6-digit CSS hex color")
    return msgs


def check_fields(value, fields: dict, required: set):
    if not isinstance(value, dict):
        return ["must be an object"]
    msgs = [f"unknown key '{key}'" for key in value if key not in fields]
    msgs += [f"missing required '{key}'" for key in sorted(required) if key not in value]
    for key, kind in fields.items():
        if key in value:
            msgs += [f"{key}: {m}" for m in check_literal(kind, value[key])]
    return msgs


def check_items(value, check_item, allow_single: bool):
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
        if not is_ref(item):
            msgs += [f"[{index}] {m}" for m in check_item(item)]
    return msgs


def check_stroke(value):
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
            if not is_ref(item):
                msgs += [f"dashArray: {m}" for m in check_value_unit(item, {"px", "rem"}, "dimension")]
    if value.get("lineCap") not in LINE_CAPS:
        msgs.append("lineCap must be round, butt or square")
    return msgs


def check_literal(kind: str, value):
    """Return the problems with a literal (non-reference) value of the given type."""
    if is_ref(value):
        return []
    if kind == "color":
        return check_color(value)
    if kind == "dimension":
        return check_value_unit(value, {"px", "rem"}, "dimension")
    if kind == "duration":
        return check_value_unit(value, {"ms", "s"}, "duration")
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
        if not (isinstance(value, list) and len(value) == 4 and all(is_num(v) for v in value)):
            return ["cubicBezier must be an array of four numbers"]
        if not (0 <= value[0] <= 1 and 0 <= value[2] <= 1):
            return ["cubicBezier x coordinates (1st and 3rd) must be between 0 and 1"]
        return []
    if kind == "number":
        return [] if is_num(value) else ["must be a JSON number"]
    if kind == "boolean":
        return [] if isinstance(value, bool) else ["must be true or false"]
    if kind == "strokeStyle":
        return check_stroke(value)
    if kind == "border":
        return check_fields(value, {"color": "color", "width": "dimension", "style": "strokeStyle"},
                            {"color", "width", "style"})
    if kind == "transition":
        return check_fields(value, {"duration": "duration", "delay": "duration",
                                    "timingFunction": "cubicBezier"},
                            {"duration", "delay", "timingFunction"})
    if kind == "shadow":
        return check_items(value, lambda item: check_fields(item, SHADOW_FIELDS, SHADOW_REQUIRED),
                           allow_single=True)
    if kind == "gradient":
        return check_items(value, lambda item: check_fields(item, {"color": "color", "position": "number"},
                                                            {"color", "position"}), allow_single=False)
    if kind == "typography":
        return check_fields(value, {"fontFamily": "fontFamily", "fontSize": "dimension",
                                    "fontWeight": "fontWeight", "letterSpacing": "dimension",
                                    "lineHeight": "number"},
                            {"fontFamily", "fontSize", "fontWeight", "letterSpacing", "lineHeight"})
    return [f"no literal rules for type '{kind}'"]


# --- token documents -----------------------------------------------------------

class Report:
    def __init__(self):
        self.items: list[tuple[str, str, str, str]] = []

    def add(self, level, file, where, message):
        self.items.append((level, file, where, message))

    def error_count(self) -> int:
        return sum(1 for item in self.items if item[0] == "error")


class Entry:
    __slots__ = ("kind", "node", "segs", "group_type")

    def __init__(self, kind, node, segs, group_type):
        self.kind, self.node, self.segs, self.group_type = kind, node, segs, group_type


class TokenDoc:
    """Checks one token document. prefix locates an inline document inside a resolver."""

    def __init__(self, report: Report, file: str, data, prefix: str = ""):
        self.report, self.file, self.data, self.prefix = report, file, data, prefix
        self.entries: dict[str, Entry] = {}
        self.extends: list[tuple[str, str]] = []
        self.owner: dict[str, tuple[str, bool]] = {}
        self.edges: dict[str, list[str]] = {}

    def err(self, segs, message, level="error", suffix=""):
        self.report.add(level, self.file, self.prefix + pointer(segs) + suffix, message)

    def run(self):
        if not isinstance(self.data, dict):
            self.err([], "document must be a JSON object")
            return
        if "$root" in self.data:
            self.err(["$root"], "$root is only valid inside a group")
        self.collect(self.data, [], None)
        self.check_extends()
        for name, entry in self.entries.items():
            if entry.kind == "token":
                self.resolve(name, entry)
        self.check_cycles()
        for name, entry in self.entries.items():
            if entry.kind == "token":
                self.check_token(name, entry)

    def meta(self, node, segs):
        if "$type" in node:
            kind = node["$type"]
            if not isinstance(kind, str):
                self.err(segs, "$type must be a string", suffix="/$type")
            elif kind not in KNOWN_TYPES:
                self.err(segs, f"unknown $type '{kind}'", suffix="/$type")
        if "$description" in node and not isinstance(node["$description"], str):
            self.err(segs, "$description must be a string", suffix="/$description")
        if "$deprecated" in node and not isinstance(node["$deprecated"], (bool, str)):
            self.err(segs, "$deprecated must be true, false, or a string", suffix="/$deprecated")
        if "$extensions" in node and not isinstance(node["$extensions"], dict):
            self.err(segs, "$extensions must be an object", suffix="/$extensions")

    def collect(self, node, segs, inherited):
        self.meta(node, segs)
        own = node["$type"] if isinstance(node.get("$type"), str) else inherited
        if "$value" in node or "$ref" in node:
            if "$value" in node and "$ref" in node:
                self.err(segs, "a token uses either $value or $ref, not both")
            if any(not key.startswith("$") for key in node):
                self.err(segs, "object has both a value and child tokens or groups; "
                               "use $root for a group's own value")
            self.entries[dot(segs)] = Entry("token", node, segs, inherited)
            return
        if segs and segs[-1] == "$root":
            self.err(segs, "$root must be a token with $value")
            return
        if segs:
            self.entries[dot(segs)] = Entry("group", node, segs, inherited)
        if "$extends" in node:
            self.extends_declared(node, segs)
        seen: dict[str, str] = {}
        for key, child in node.items():
            if key.startswith("$") and key != "$root":
                continue
            here = segs + [key]
            if key == "" or BAD_NAME_CHARS.search(key):
                self.err(here, "names must not be empty or contain { } .")
            lowered = key.lower()
            if lowered in seen and seen[lowered] != key:
                self.err(here, f"name differs only by case from '{seen[lowered]}'", level="warning")
            seen.setdefault(lowered, key)
            if not isinstance(child, dict):
                self.err(here, "must be an object (a token or a group)")
                continue
            self.collect(child, here, own)

    def extends_declared(self, node, segs):
        value = node["$extends"]
        match = CURLY.fullmatch(value) if isinstance(value, str) else None
        if not segs:
            self.err(segs, "the root group cannot use $extends", suffix="/$extends")
        elif not match:
            self.err(segs, 'the $extends value must be a group reference such as "{button}"',
                     suffix="/$extends")
        else:
            self.extends.append((dot(segs), match.group(1)))

    def check_extends(self):
        graph: dict[str, list[str]] = {}
        for name, target in self.extends:
            entry = self.entries[name]
            found = self.entries.get(target)
            if found is None:
                self.err(entry.segs, f"$extends target {{{target}}} does not exist", suffix="/$extends")
            elif found.kind != "group":
                self.err(entry.segs, "$extends must reference a group, not a token", suffix="/$extends")
            else:
                graph.setdefault(name, []).append(target)
        for name in cycle_members(graph):
            self.err(self.entries[name].segs, "$extends creates a circular inheritance chain",
                     suffix="/$extends")

    def locate(self, ref, segs, suffix):
        """Return (owner token name, whole_token) for a reference, or None after reporting."""
        if not isinstance(ref, str):
            self.err(segs, "reference must be a string", suffix=suffix)
            return None
        match = CURLY.fullmatch(ref)
        if match:
            target = match.group(1)
            entry = self.entries.get(target)
            if entry is None:
                self.err(segs, f"reference {{{target}}} does not exist", suffix=suffix)
            elif entry.kind != "token":
                self.err(segs, f"reference {{{target}}} points to a group; reference a token "
                               f"(for a group's own value use {{{target}.$root}})", suffix=suffix)
            else:
                return target, True
            return None
        if ref.startswith("#"):
            found, _ = pointer_target(self.data, ref)
            if not found:
                self.err(segs, f"JSON Pointer {ref} does not exist", suffix=suffix)
                return None
            parts = [unescape(s) for s in ref[2:].split("/")] if ref.startswith("#/") else []
            for index in range(len(parts), 0, -1):
                entry = self.entries.get(dot(parts[:index]))
                if entry is not None and entry.kind == "token":
                    whole = index == len(parts) or (index == len(parts) - 1 and parts[-1] == "$value")
                    return dot(parts[:index]), whole
            self.err(segs, f"JSON Pointer {ref} does not point into a token", suffix=suffix)
            return None
        self.err(segs, f"unsupported reference '{ref}'", suffix=suffix)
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
        if top is not None:
            located = self.locate(top, segs, suffix)
            if located is not None:
                self.owner[name] = located
                self.edges.setdefault(name, []).append(located[0])
        elif "$value" in node:
            for ref in nested_refs(value):
                located = self.locate(ref, segs, "/$value")
                if located is not None:
                    self.edges.setdefault(name, []).append(located[0])

    def check_cycles(self):
        for name in cycle_members(self.edges):
            entry = self.entries[name]
            self.err(entry.segs, "circular reference between tokens",
                     suffix="/$value" if "$value" in entry.node else "/$ref")

    def effective_type(self, name, stack=()):
        if name in stack:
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

    def check_token(self, name, entry):
        node, segs = entry.node, entry.segs
        kind = self.effective_type(name)
        if kind is None:
            self.err(segs, "type cannot be determined: set $type on the token or a parent group")
            return
        if kind not in KNOWN_TYPES:
            return
        own = node.get("$type")
        owner = self.owner.get(name)
        if owner and owner[1] and isinstance(own, str):
            target_type = self.effective_type(owner[0])
            if target_type and target_type != own:
                self.err(segs, f"$type '{own}' does not match the referenced token's type '{target_type}'")
        if "$value" in node:
            for message in check_literal(kind, node["$value"]):
                self.err(segs, message, suffix="/$value")


# --- resolver documents --------------------------------------------------------

class Checker:
    def __init__(self, report: Report):
        self.report = report
        self.seen: set[Path] = set()

    def check_file(self, path: Path):
        key = path.resolve()
        if key in self.seen:
            return
        self.seen.add(key)
        try:
            data = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=_object_hook)
        except (OSError, UnicodeDecodeError, ValueError) as error:
            self.report.add("error", str(path), "", f"cannot read or parse JSON: {error}")
            return
        self.report_duplicates(str(path), data, [])
        if path.name.endswith(RESOLVER_SUFFIX):
            self.check_resolver(path, data)
        else:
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

    def check_source(self, path: Path, doc, segs, source):
        file = str(path)

        def err(message, level="error"):
            self.report.add(level, file, pointer(segs), message)

        if isinstance(source, dict) and "$ref" in source:
            ref = source["$ref"]
            if not isinstance(ref, str):
                err("$ref must be a string")
            elif ref.startswith("#"):
                if ref.startswith(("#/modifiers", "#/resolutionOrder")):
                    err("sets and modifiers must not reference modifiers or resolutionOrder")
                elif not pointer_target(doc, ref)[0]:
                    err(f"{ref} does not exist")
            else:
                target = path.parent / ref.split("#")[0]
                if not target.is_file():
                    err(f"referenced file {ref} does not exist")
                elif target.name.endswith(RESOLVER_SUFFIX):
                    err("a resolver cannot be used as a source")
                else:
                    self.check_file(target)
            return
        if isinstance(source, dict):
            TokenDoc(self.report, file, source, prefix=pointer(segs)).run()
            return
        err("a source must be a token object or a $ref")

    def check_sources(self, path, doc, base, sources):
        if not isinstance(sources, list):
            self.report.add("error", str(path), pointer(base), "sources must be an array")
            return
        for index, source in enumerate(sources):
            self.check_source(path, doc, base + [str(index)], source)

    def check_contexts(self, path, doc, base, contexts):
        if not isinstance(contexts, dict) or not contexts:
            self.report.add("error", str(path), pointer(base), "contexts must be a non-empty object")
            return
        if len(contexts) == 1:
            self.report.add("warning", str(path), pointer(base),
                            "a modifier should have two or more contexts")
        for cname, sources in contexts.items():
            self.check_sources(path, doc, base + ["contexts", cname], sources)

    def check_resolver(self, path: Path, data):
        file = str(path)

        def err(segs, message, level="error"):
            self.report.add(level, file, pointer(segs), message)

        if not isinstance(data, dict):
            err([], "resolver must be a JSON object")
            return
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
        for name, item in sets.items():
            if not isinstance(item, dict):
                err(["sets", name], "set must be an object with sources")
                continue
            self.check_sources(path, data, ["sets", name, "sources"], item.get("sources"))
        for name, item in modifiers.items():
            base = ["modifiers", name]
            if not isinstance(item, dict):
                err(base, "modifier must be an object with contexts")
                continue
            self.check_contexts(path, data, base, item.get("contexts"))
            contexts = item.get("contexts")
            if "default" in item and not (isinstance(contexts, dict) and item["default"] in contexts):
                err(base + ["default"], "default must be one of the contexts")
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
            elif isinstance(item, dict) and "name" in item and "type" in item:
                if not isinstance(item["name"], str):
                    err(base + ["name"], "inline name must be a string")
                elif item["name"] in names:
                    err(base + ["name"], f"inline name '{item['name']}' is duplicated")
                else:
                    names.add(item["name"])
                if item["type"] == "set":
                    self.check_sources(path, data, base + ["sources"], item.get("sources"))
                elif item["type"] == "modifier":
                    self.check_contexts(path, data, base, item.get("contexts"))
                else:
                    err(base + ["type"], 'type must be "set" or "modifier"')
            else:
                err(base, "entry must be a $ref or an inline set or modifier with name and type")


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
    for target in targets:
        checker.check_file(target)
    for level, file, where, message in report.items:
        print(f"{file}:{where or '/'}: {level}: {message}")
    errors = report.error_count()
    warnings = len(report.items) - errors
    print(f"Checked {len(targets)} file(s): {errors} error(s), {warnings} warning(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
