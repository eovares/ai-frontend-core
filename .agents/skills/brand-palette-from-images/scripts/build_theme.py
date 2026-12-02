#!/usr/bin/env python3
"""Build brand theme data (scales, roles, contrast, hue collisions) from a spec.

Usage: build_theme.py spec.json [--outdir DIR] [--out theme-data.json] [--md report.md] [--tokens tokens.json]
  --outdir DIR  one file per theme (documents format): DIR/<id>.theme.json, <id>.md, <id>.tokens.json
  --out/--md/--tokens  combined files with every theme (comparison use only)

spec.json:
{ "project": "My design system",
  "default": "optional theme id (defaults to the first theme)",
  "autoshift": true,          # nudge status hues away from the brand hues (default true)
  "themes": [ {"name": "Dusk", "seed": "#4A4E9C", "why": "optional rationale",
               "family": "optional hue family name", "hue": null, "cmax": null} ],
  "system": null }            # optional override of assets/system-families.json
Theme names must be English. Nothing here is tied to a specific project: seeds, names,
status families and neutrals all come from the spec or from generic defaults.
"""
import argparse, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from oklch import (gamut_scale, scale_from_seed, contrast, hue_gap, hue_family_name,
                   hex_to_oklch, STEP_KEYS, HUE_ANCHORS)

DARK_TEXT = "#0E1117"


def load_system(spec):
    p = os.path.join(HERE, "..", "assets", "system-families.json")
    sysd = spec.get("system") or json.load(open(p))
    fams = {}
    for f in sysd["families"]:
        fams[f["key"]] = {"hue": f["hue"], "cmax": f["cmax"], "roles": f["roles"],
                          "bold": f.get("bold"), "shift_max": f.get("shift_max", SHIFT_MAX.get(f["key"], 15))}
    return sysd, fams


SHIFT_MAX = {"red": 8, "amber": 12, "green": 20, "teal": 25, "purple": 25}
TARGET_GAP = 30


def autoshift(fams, brand_hues, enabled=True):
    """Nudge each status hue (within its semantic range) to keep >= TARGET_GAP from every brand hue."""
    for k, f in fams.items():
        f["base_hue"] = f["hue"]
        cur = min(hue_gap(f["hue"], h) for h in brand_hues)
        if enabled and cur < TARGET_GAP:
            best = (cur, 0)
            for off in range(-f["shift_max"], f["shift_max"] + 1):
                g = min(hue_gap((f["base_hue"] + off) % 360, h) for h in brand_hues)
                if g > best[0] + 0.01 or (abs(g - best[0]) < 0.01 and abs(off) < abs(best[1]) and g > cur):
                    best = (g, off)
            f["hue"] = (f["base_hue"] + best[1]) % 360
        f["scale"] = gamut_scale(f["hue"], f["cmax"])
    return fams


def brand_roles(scale, seed_step=None):
    W = "#FFFFFF"
    if seed_step in (600, 700, 800) and contrast(scale[seed_step], W) >= 4.5:
        rest = seed_step  # the user's chosen seed is the rest color
    else:
        rest = next((k for k in (600, 700, 800) if contrast(scale[k], W) >= 4.5), 800)
    li = STEP_KEYS.index(rest)
    light = {"rest": scale[rest], "hover": scale[STEP_KEYS[li + 1]], "pressed": scale[STEP_KEYS[li + 2]],
             "subtle": scale[100], "text": scale[700 if rest <= 700 else 800], "on": W}
    dark = {"rest": scale[400], "hover": scale[300], "pressed": scale[200],
            "subtle": scale[900], "text": scale[300], "on": DARK_TEXT}
    checks = {
        "light_rest_on_white": round(contrast(light["rest"], W), 2),
        "light_text_on_white": round(contrast(light["text"], W), 2),
        "light_rest_vs_subtle": round(contrast(light["rest"], light["subtle"]), 2),
        "dark_rest_vs_text_on": round(contrast(dark["rest"], DARK_TEXT), 2),
        "dark_text_on_950": round(contrast(dark["text"], "#0E1117"), 2),
    }
    return {"rest_step": rest, "light": light, "dark": dark, "contrast": checks}


def status_roles(key, fam):
    s = fam["scale"]
    bold_l = s[400] if fam.get("bold") == "dark" else s[600 if key not in ("green", "teal") else 700]
    on_l = DARK_TEXT if fam.get("bold") == "dark" else "#FFFFFF"
    return {"light": {"subtle": s[100], "text": s[700], "icon": s[600], "bold": bold_l, "on": on_l},
            "dark": {"subtle": s[900], "text": s[300], "icon": s[400], "bold": s[400], "on": DARK_TEXT}}


def collisions(hue, fams):
    out = []
    for k, f in fams.items():
        gap = hue_gap(hue, f["hue"])
        out.append({"family": k, "roles": f["roles"], "gap": round(gap),
                    "level": "ok" if gap >= 45 else ("watch" if gap >= 25 else "clash")})
    return sorted(out, key=lambda r: r["gap"])


def build(spec):
    sysd, fams = load_system(spec)
    pre = []
    for t in spec["themes"]:
        scale, step, hue, cmax = scale_from_seed(t["seed"], t.get("hue"), t.get("cmax"))
        pre.append((t, scale, step, hue, cmax))
    fams = autoshift(fams, [p[3] for p in pre], spec.get("autoshift", True))
    themes, used = [], set(fams)
    for t, scale, step, hue, cmax in pre:
        fam = t.get("family") or hue_family_name(hue)
        key = fam if fam not in used else fam + "-brand"
        used.add(key)
        r = brand_roles(scale, step)
        col = collisions(hue, fams)
        notes = []
        for c in col:
            if c["level"] == "clash":
                notes.append(f"Hue gap to {c['family']} ({'/'.join(c['roles'])}) is only {c['gap']} deg: never rely on color alone.")
            elif c["level"] == "watch":
                notes.append(f"Hue gap to {c['family']} ({'/'.join(c['roles'])}) is {c['gap']} deg: pair status colors with icon + text.")
        L, C, _ = hex_to_oklch(t["seed"])
        themes.append({"id": t["name"].lower().replace(" ", "-"), "name": t["name"], "seed": t["seed"].upper(),
                       "family": fam, "family_key": key, "hue": round(hue), "cmax": cmax, "seed_step": step,
                       "oklch": [round(L, 3), round(C, 3), round(hue)], "why": t.get("why", ""),
                       "scale": scale, "roles": r, "collisions": col, "notes": notes})
    status = {k: {"hue": round(f["hue"]), "base_hue": f["base_hue"], "cmax": f["cmax"], "roles": f["roles"],
                  "scale": f["scale"], "pattern": status_roles(k, f),
                  "shifted": round(f["hue"]) != f["base_hue"]} for k, f in fams.items()}
    return {"project": spec.get("project", "Brand themes"), "themes": themes, "status": status,
            "neutral": sysd["neutral"], "white": sysd["white"], "black": sysd["black"],
            "default_theme": spec.get("default") or themes[0]["id"], "has_default": bool(spec.get("default"))}


def to_markdown(d):
    o = [f"# {d['project']}: brand themes", "", (f"Default theme: **{d['default_theme']}**" if d.get("has_default") else "No default theme chosen yet."), "",
         "| Theme | Seed | Family | Hue | Rest (light) | Rest (dark) |", "|---|---|---|---|---|---|"]
    for t in d["themes"]:
        o.append(f"| {t['name']} | `{t['seed']}` | {t['family']} | {t['hue']} | `{t['roles']['light']['rest']}` | `{t['roles']['dark']['rest']}` |")
    for t in d["themes"]:
        o += ["", f"## {t['name']} (`{t['seed']}`)", "", t["why"] or "", "",
              "| " + " | ".join(str(k) for k in STEP_KEYS) + " |", "|" + "---|" * len(STEP_KEYS),
              "| " + " | ".join(f"`{t['scale'][k]}`" for k in STEP_KEYS) + " |", "",
              "| Role | Light | Dark |", "|---|---|---|"] + [
                  f"| {r} | `{t['roles']['light'][r]}` | `{t['roles']['dark'][r]}` |"
                  for r in ("rest", "hover", "pressed", "subtle", "text", "on")] + ["",
              "Contrast: " + ", ".join(f"{k} {v}:1" for k, v in t["roles"]["contrast"].items()), "",
              "Hue gaps to system families: " + ", ".join(f"{c['family']} {c['gap']} deg ({c['level']})" for c in t["collisions"])]
        o += [f"- {n}" for n in t["notes"]]
    o += ["", "## System families", "", "| Family | Roles | Hue | " + " | ".join(str(k) for k in STEP_KEYS) + " |",
          "|---|---|---|" + "---|" * len(STEP_KEYS)]
    for k, f in d["status"].items():
        o.append(f"| {k} | {', '.join(f['roles'])} | {f['hue']}{' (shifted from ' + str(f['base_hue']) + ')' if f.get('shifted') else ''} | " + " | ".join(f"`{f['scale'][s]}`" for s in STEP_KEYS) + " |")
    o += ["", "Neutral: " + " ".join(f"`{v}`" for v in d["neutral"].values()), "", "White `#FFFFFF`, Black `#000000`."]
    return "\n".join(o) + "\n"


def to_tokens(d):
    """DTCG color tokens: base families + per-theme light/dark role values."""
    def c(h):
        return {"$type": "color", "$value": h}
    base = {k: {str(s): c(v) for s, v in f["scale"].items()} for k, f in d["status"].items()}
    base["neutral"] = {k: c(v) for k, v in d["neutral"].items()}
    base["white"], base["black"] = c(d["white"]), c(d["black"])
    steps = {r: {} for r in ("rest", "hover", "pressed", "subtle", "text")}
    brands = {}
    for t in d["themes"]:
        base[t["family_key"]] = {str(s): c(v) for s, v in t["scale"].items()}
        sc = {int(k): v for k, v in t["scale"].items()}
        brands[t["id"]] = {}
        for mode in ("light", "dark"):
            vals = t["roles"][mode]
            brands[t["id"]][mode] = {}
            for role in ("rest", "hover", "pressed", "subtle", "text"):
                step = next((k for k, v in sc.items() if v == vals[role]), None)
                brands[t["id"]][mode][role] = {"$type": "color", "$value": "{color.%s.%s}" % (t["family_key"], step)}
            brands[t["id"]][mode]["on"] = c(vals["on"])
    return {"color": base, "theme": {"brand": brands}}


def subset(d, theme):
    """Single-theme view of the build data (shares status families, neutral, white, black)."""
    sub = dict(d)
    sub["themes"] = [theme]
    sub["default_theme"] = theme["id"]
    sub["has_default"] = d.get("has_default", False) and d["default_theme"] == theme["id"]
    return sub


def write_per_theme(d, outdir):
    """One file per theme: <id>.theme.json, <id>.md, <id>.tokens.json. Returns written paths."""
    os.makedirs(outdir, exist_ok=True)
    written = []
    for t in d["themes"]:
        sub = subset(d, t)
        for suffix, payload in ((".theme.json", sub), (".tokens.json", to_tokens(sub))):
            path = os.path.join(outdir, t["id"] + suffix)
            json.dump(payload, open(path, "w"), indent=1)
            written.append(path)
        path = os.path.join(outdir, t["id"] + ".md")
        open(path, "w").write(to_markdown(sub))
        written.append(path)
    return written


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("--out"), ap.add_argument("--md"), ap.add_argument("--tokens")
    ap.add_argument("--outdir", help="write one file per theme (<id>.theme.json, .md, .tokens.json) into this folder")
    a = ap.parse_args()
    d = build(json.load(open(a.spec)))
    if a.outdir:
        for w in write_per_theme(d, a.outdir):
            print("wrote", w)
        if not (a.out or a.md or a.tokens):
            sys.exit(0)
    json.dump(d, open(a.out, "w") if a.out else sys.stdout, indent=1)
    if a.md: open(a.md, "w").write(to_markdown(d))
    if a.tokens: json.dump(to_tokens(d), open(a.tokens, "w"), indent=1)
