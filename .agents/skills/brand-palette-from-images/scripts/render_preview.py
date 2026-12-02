#!/usr/bin/env python3
"""Render theme data (from build_theme.py) as one self-contained HTML preview.

Usage: render_preview.py theme-data.json --out preview.html [--fragment]
  --fragment  emit a body-only fragment (no <html>/<head>) for chat widgets.
       render_preview.py theme-data.json --outdir DIR   one HTML file per theme (documents format)

Sections: 1 options · 2 explanation · 3 components, LIGHT and DARK always shown side by
side for every theme · 4 role tokens (light vs dark) · 5 full palette in one view.
Generic: nothing is tied to a specific project. No external requests, no JS required.
"""
import argparse, html, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oklch import contrast, STEP_KEYS

e = html.escape
STATUS_ORDER = ("info", "success", "warning", "danger", "discovery")


def role_of(st, name):
    return next((k for k, f in st.items() if name in f["roles"]), None)


def vars_for(t, st, mode, ne):
    dark = mode == "dark"
    b = t["roles"][mode]
    v = {"bg": ne["950"] if dark else "#FFFFFF", "surf": ne["900"] if dark else ne["50"],
         "raise": ne["800"] if dark else "#FFFFFF", "bd": ne["700"] if dark else ne["200"],
         "tx": ne["50"] if dark else ne["900"], "mut": ne["400"] if dark else ne["600"],
         "b": b["rest"], "bh": b["hover"], "bp": b["pressed"], "bs": b["subtle"], "bt": b["text"], "bon": b["on"]}
    for r in STATUS_ORDER:
        k = role_of(st, r)
        if not k:
            continue
        p = st[k]["pattern"][mode]
        v.update({f"{r}-s": p["subtle"], f"{r}-t": p["text"], f"{r}-i": p["icon"], f"{r}-b": p["bold"], f"{r}-on": p["on"]})
    return ";".join(f"--{k}:{x}" for k, x in v.items())


CSS = """
.bp{font:14px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif;color:#1A1E26;max-width:1040px;margin:0 auto;padding:8px}
.bp *{box-sizing:border-box}.bp h2{font-size:20px;font-weight:500;margin:36px 0 2px;letter-spacing:-.01em}
.bp h3{font-size:16px;font-weight:500;margin:0}.bp p.s{margin:0 0 14px;color:#6B7280}
.bp .grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:14px}
.bp .card{border:1px solid #E3E6EA;border-radius:16px;overflow:hidden;background:#fff}
.bp .hero{height:96px;display:flex;align-items:flex-end;justify-content:space-between;padding:12px 16px;color:#fff;font-weight:500;font-size:22px}
.bp .hero small{font-size:12px;font-weight:400;opacity:.9}
.bp .duo{display:grid;grid-template-columns:1fr 1fr}.bp .duo div{padding:10px 16px;font-size:12px;display:flex;gap:8px;align-items:center}
.bp .dot{width:14px;height:14px;border-radius:50%;box-shadow:inset 0 0 0 1px rgba(128,128,128,.35)}
.bp .meta{padding:10px 16px;font-size:13px;color:#4B5260;border-top:1px solid #E3E6EA}.bp code{font:12px ui-monospace,Menlo,monospace}
.bp .strip{display:flex;height:20px}.bp .strip i{flex:1}
.bp .pill{display:inline-block;font-size:11px;padding:1px 9px;border-radius:99px;background:#F1F3F5;margin-right:4px}
.bp table{border-collapse:collapse;font-size:12px;width:100%}.bp td,.bp th{padding:4px 8px;border-bottom:1px solid #E3E6EA;text-align:left;font-weight:400}
.bp th{color:#6B7280}.bp .ok{color:#026A2F}.bp .watch{color:#986607}.bp .clash{color:#A01F1E}
.bp .cmp{display:grid;grid-template-columns:repeat(auto-fit,minmax(340px,1fr));gap:14px;margin-top:8px}
.bp .lab{font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:#6B7280;margin:0 0 6px}
.bp .ui{background:var(--bg);color:var(--tx);border:1px solid var(--bd);border-radius:16px;padding:14px;display:flex;flex-direction:column;gap:12px}
.bp .nav{display:flex;align-items:center;gap:12px;padding:8px 12px;background:var(--surf);border:1px solid var(--bd);border-radius:12px;font-size:13px}
.bp .logo{width:22px;height:22px;border-radius:7px;background:var(--b)}.bp .nav a{color:var(--mut)}.bp .nav a.on{color:var(--bt);font-weight:500;box-shadow:0 2px 0 var(--b)}
.bp .sp{flex:1}.bp .av{width:24px;height:24px;border-radius:50%;background:var(--bs);color:var(--bt);display:grid;place-items:center;font-size:11px;font-weight:500}
.bp .panel{background:var(--raise);border:1px solid var(--bd);border-radius:12px;padding:14px}
.bp .panel h4{margin:0 0 2px;font-size:15px;font-weight:500}.bp .panel p{margin:0 0 10px;color:var(--mut);font-size:13px}
.bp .row{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.bp .btn{border:0;border-radius:8px;padding:7px 14px;font-size:13px;font-weight:500;background:var(--b);color:var(--bon);cursor:default}
.bp .btn.h{background:var(--bh)}.bp .btn.p{background:var(--bp)}
.bp .btn.o{background:transparent;color:var(--bt);box-shadow:inset 0 0 0 1px var(--b)}
.bp .btn.g{background:var(--bs);color:var(--bt)}.bp .btn.d{opacity:.4}
.bp .lnk{color:var(--bt);text-decoration:underline;font-size:13px}
.bp .stats{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.bp .stat{background:var(--raise);border:1px solid var(--bd);border-radius:12px;padding:10px}
.bp .stat span{font-size:11px;color:var(--mut)}.bp .stat b{display:block;font-size:20px;font-weight:500}
.bp .bars{display:flex;gap:3px;align-items:flex-end;height:26px;margin-top:4px}.bp .bars i{flex:1;background:var(--b);border-radius:2px;opacity:.85}
.bp .bdg{font-size:11px;padding:2px 9px;border-radius:99px;font-weight:500;display:inline-flex;gap:4px;align-items:center}
.bp .fld{display:flex;flex-direction:column;gap:3px;flex:1;min-width:140px;align-self:flex-start;font-size:12px;color:var(--mut)}
.bp .inp{border:1px solid var(--bd);background:var(--surf);color:var(--tx);border-radius:8px;padding:6px 10px;font-size:13px}
.bp .inp.f{border-color:var(--b);box-shadow:0 0 0 3px var(--bs)}.bp .inp.e{border-color:var(--danger-i)}
.bp .ctl{display:flex;flex-wrap:wrap;gap:14px;align-items:center;font-size:13px}
.bp .cb{width:16px;height:16px;border-radius:4px;background:var(--b);color:var(--bon);font-size:11px;display:inline-grid;place-items:center;margin-right:6px;vertical-align:-3px}
.bp .rd{width:16px;height:16px;border-radius:50%;border:5px solid var(--b);background:var(--raise);display:inline-block;margin-right:6px;vertical-align:-3px}
.bp .sw2{width:32px;height:18px;border-radius:99px;background:var(--b);display:inline-block;position:relative;vertical-align:-4px;margin-right:6px}
.bp .sw2::after{content:"";position:absolute;right:2px;top:2px;width:14px;height:14px;border-radius:50%;background:var(--bon)}
.bp .tabs{display:flex;gap:16px;border-bottom:1px solid var(--bd);font-size:13px}.bp .tabs span{padding:4px 0;color:var(--mut)}
.bp .tabs span.on{color:var(--bt);font-weight:500;box-shadow:0 2px 0 var(--b)}
.bp .prog{height:8px;border-radius:99px;background:var(--bs);overflow:hidden}.bp .prog i{display:block;height:100%;width:64%;background:var(--b)}
.bp .al{display:flex;gap:8px;border-radius:10px;padding:8px 12px;font-size:12.5px;background:var(--s);color:var(--t);align-items:flex-start}
.bp .al b{font-weight:500}.bp .al .ic{color:var(--i);font-weight:500;width:14px;text-align:center}
.bp .tbl{width:100%;font-size:12.5px}.bp .tbl td,.bp .tbl th{border-bottom:1px solid var(--bd);padding:6px 4px;color:var(--tx)}.bp .tbl th{color:var(--mut)}
.bp .toast{align-self:flex-start;display:flex;gap:10px;align-items:center;background:var(--tx);color:var(--bg);border-radius:10px;padding:8px 12px;font-size:12.5px}
.bp .toast u{color:var(--b);text-decoration:none;font-weight:500;filter:brightness(1.15)}
.bp .rt{display:grid;grid-template-columns:90px repeat(6,1fr);gap:4px;align-items:center;margin:3px 0;font-size:11px}
.bp .rt i{height:28px;border-radius:6px;box-shadow:inset 0 0 0 1px rgba(128,128,128,.25);display:grid;place-items:center;font-style:normal;font-size:10px}
.bp .pal{display:grid;grid-template-columns:110px repeat(11,1fr);gap:2px;align-items:stretch;margin:2px 0}
.bp .hd{display:grid;grid-template-columns:110px repeat(11,1fr);gap:2px;font-size:10px;color:#6B7280;text-align:center}
.bp .pal b{font-weight:500;font-size:12px;align-self:center}
.bp .sw{height:34px;border-radius:4px;cursor:pointer;position:relative;box-shadow:inset 0 0 0 1px rgba(0,0,0,.08)}
.bp .sw:hover::after{content:attr(data-t);position:absolute;bottom:38px;left:0;background:#1A1E26;color:#fff;font-size:11px;padding:3px 6px;border-radius:4px;white-space:nowrap;z-index:2}
@media(max-width:640px){.bp .pal,.bp .hd{grid-template-columns:70px repeat(11,1fr)}.bp .stats{grid-template-columns:1fr}.bp .cmp{grid-template-columns:1fr}}
"""

JS = "document.querySelectorAll('.bp .sw').forEach(function(s){s.addEventListener('click',function(){try{navigator.clipboard.writeText(s.dataset.h)}catch(e){}})});"
GLYPH = {"info": "i", "success": "✓", "warning": "!", "danger": "✕", "discovery": "★"}


def _norm(d):
    for t in d["themes"]:
        t["scale"] = {int(k): v for k, v in t["scale"].items()}
    for f in d["status"].values():
        f["scale"] = {int(k): v for k, v in f["scale"].items()}
    return d


def swatch(h, label=""):
    return (f'<div class="sw" data-h="{h}" data-t="{label} {h} · {contrast(h, "#FFFFFF"):.1f}:1 on white" style="background:{h}"></div>')


def pal_row(label, scale):
    return f'<div class="pal"><b>{e(label)}</b>' + "".join(swatch(scale[k] if k in scale else scale[str(k)], f"{label} {k}") for k in STEP_KEYS) + "</div>"


def ui(t, st, mode, ne):
    n = e(t["name"])
    badges = "".join(f'<span class="bdg" style="background:var(--{r}-s);color:var(--{r}-t)"><span style="color:var(--{r}-i)">{GLYPH[r]}</span>{r}</span>' for r in STATUS_ORDER if role_of(st, r))
    alerts = "".join(f'<div class="al" style="background:var(--{r}-s);color:var(--{r}-t)"><span class="ic" style="color:var(--{r}-i)">{GLYPH[r]}</span><span><b>{lab}</b> {txt}</span></div>'
                     for r, lab, txt in (("info", "Heads up.", "A new version is available."), ("success", "Saved.", "Your changes are live."),
                                         ("warning", "Check this.", "Contrast is close to the limit."), ("danger", "Failed.", "The request could not be sent.")) if role_of(st, r))
    return (f'<div class="ui" style="{vars_for(t, st, mode, ne)}">'
            f'<div class="nav"><span class="logo"></span><b style="font-weight:500">{n}</b><a class="on">Overview</a><a>Projects</a><a>Settings</a><span class="sp"></span><span class="av">AB</span></div>'
            f'<div class="panel"><h4>Build something distinctive</h4><p>Primary actions use the brand color; everything else stays quiet.</p>'
            f'<div class="row"><button class="btn">Primary</button><button class="btn h">Hover</button><button class="btn p">Pressed</button>'
            f'<button class="btn o">Outline</button><button class="btn g">Subtle</button><button class="btn d">Disabled</button><a class="lnk">Learn more</a></div></div>'
            f'<div class="stats"><div class="stat"><span>Visitors</span><b>12.4k</b><div class="bars"><i style="height:40%"></i><i style="height:65%"></i><i style="height:50%"></i><i style="height:85%"></i><i style="height:100%"></i></div></div>'
            f'<div class="stat"><span>Conversion</span><b>3.8%</b><span class="bdg" style="background:var(--success-s);color:var(--success-t)">▲ 0.4</span></div>'
            f'<div class="stat"><span>Errors</span><b>17</b><span class="bdg" style="background:var(--danger-s);color:var(--danger-t)">▼ 2</span></div></div>'
            f'<div class="panel"><div class="tabs"><span class="on">Details</span><span>Activity</span><span>Access</span></div>'
            f'<div class="row" style="margin-top:12px"><label class="fld">Name<input class="inp" value="Default"></label>'
            f'<label class="fld">Email<input class="inp f" value="focus@example.com"></label>'
            f'<label class="fld">Token<input class="inp e" value="invalid"><span style="color:var(--danger-t)">Required format: abc-123</span></label></div>'
            f'<div class="ctl" style="margin-top:12px"><span><span class="cb">✓</span>Checkbox</span><span><span class="rd"></span>Radio</span><span><span class="sw2"></span>Switch</span></div>'
            f'<div class="prog" style="margin-top:12px"><i></i></div></div>'
            f'<div class="row">{badges}<span class="bdg" style="background:var(--bs);color:var(--bt)">{n}</span></div>'
            f'<div style="display:flex;flex-direction:column;gap:6px">{alerts}</div>'
            f'<div class="panel" style="padding:8px 12px"><table class="tbl"><tr><th>Item</th><th>Owner</th><th>Status</th></tr>'
            f'<tr><td>Landing page</td><td>Ana</td><td><span class="bdg" style="background:var(--success-s);color:var(--success-t)">Live</span></td></tr>'
            f'<tr><td>Pricing update</td><td>Luis</td><td><span class="bdg" style="background:var(--warning-s);color:var(--warning-t)">Review</span></td></tr>'
            f'<tr><td>Checkout flow</td><td>Mia</td><td><span class="bdg" style="background:var(--danger-s);color:var(--danger-t)">Blocked</span></td></tr></table></div>'
            f'<div class="row"><button class="btn" style="background:var(--success-b);color:var(--success-on)">Confirm</button>'
            f'<button class="btn" style="background:var(--danger-b);color:var(--danger-on)">Delete</button>'
            f'<div class="toast">Theme applied <u>Undo</u></div></div></div>')


def render(d, fragment=False):
    d = _norm(d)
    th, st, ne = d["themes"], d["status"], d["neutral"]
    o = ['<div class="bp">']
    # 1 options
    o.append(f'<h2>1 · Theme options</h2><p class="s">{e(d["project"])} · {len(th)} option{"s" if len(th) != 1 else ""} · each shown in light and dark</p><div class="grid">')
    for t in th:
        L, C, H = t["oklch"]
        lr, dr = t["roles"]["light"]["rest"], t["roles"]["dark"]["rest"]
        strip = "".join('<i style="background:%s"></i>' % t["scale"][k] for k in STEP_KEYS)
        default = ' <span class="pill">default</span>' if d.get("has_default") and t["id"] == d["default_theme"] else ""
        o.append(f'<div class="card"><div class="hero" style="background:{t["seed"]}"><span>{e(t["name"])}</span><small>{t["seed"]}</small></div>'
                 f'<div class="strip">{strip}</div>'
                 f'<div class="duo"><div style="background:#fff;color:#1A1E26"><span class="dot" style="background:{lr}"></span>Light {lr}</div>'
                 f'<div style="background:#0E1117;color:#F8F9FA"><span class="dot" style="background:{dr}"></span>Dark {dr}</div></div>'
                 f'<div class="meta">Family <b style="font-weight:500">{e(t["family"])}</b> · OKLCH {L} / {C} / {H}° · step {t["seed_step"]}{default}</div></div>')
    o.append("</div>")
    # 2 explanation
    o.append('<h2>2 · Explanation</h2><p class="s">Why each option works and how it coexists with status colors.</p><div class="grid">')
    for t in th:
        c = t["roles"]["contrast"]
        rows = "".join(f'<tr><td>{e(x["family"])}</td><td>{e(", ".join(x["roles"]))}</td><td>{x["gap"]}°</td><td class="{x["level"]}">{x["level"]}</td></tr>' for x in t["collisions"][:4])
        notes = "".join(f'<p class="s" style="margin:6px 0 0;font-size:12px">• {e(n)}</p>' for n in t["notes"])
        o.append(f'<div class="card" style="padding:14px 16px"><span class="pill" style="background:{t["seed"]};color:#fff">{e(t["name"])}</span>'
                 f'<p style="margin:8px 0 6px">{e(t["why"] or "Derived from the selected seed color.")}</p>'
                 f'<p class="s" style="margin:0 0 8px;font-size:12px">Rest step {t["roles"]["rest_step"]} · {c["light_rest_on_white"]}:1 on white · text {c["light_text_on_white"]}:1 · dark rest vs label {c["dark_rest_vs_text_on"]}:1</p>'
                 f'<table><tr><th>Status family</th><th>Roles</th><th>Hue gap</th><th></th></tr>{rows}</table>{notes}</div>')
    o.append("</div>")
    shifted = [f"{k} {f['base_hue']}° → {f['hue']}°" for k, f in st.items() if f.get("shifted")]
    if shifted:
        o.append(f'<p class="s" style="margin-top:10px">Status hues nudged away from the brand hues: {e(", ".join(shifted))}.</p>')
    # 3 components, light and dark side by side
    o.append('<h2>3 · Components</h2><p class="s">Every theme is shown in light and dark, side by side.</p>')
    for t in th:
        o.append(f'<h3 style="margin-top:20px"><span class="pill" style="background:{t["seed"]};color:#fff">{e(t["name"])}</span></h3><div class="cmp">'
                 f'<div><p class="lab">Light</p>{ui(t, st, "light", ne)}</div><div><p class="lab">Dark</p>{ui(t, st, "dark", ne)}</div></div>')
    # 4 role tokens
    o.append('<h2>4 · Role tokens</h2><p class="s">The same roles resolve to different steps in light and dark.</p><div class="grid">')
    for t in th:
        rr = ""
        for mode in ("light", "dark"):
            r = t["roles"][mode]
            rr += f'<div class="rt"><span>{mode}</span>' + "".join(
                f'<i style="background:{r[k]};color:{"#fff" if contrast(r[k], "#FFFFFF") >= contrast(r[k], "#0E1117") else "#0E1117"}">{k}</i>'
                for k in ("rest", "hover", "pressed", "subtle", "text", "on")) + "</div>"
        o.append(f'<div class="card" style="padding:12px 14px"><b style="font-weight:500">{e(t["name"])}</b>{rr}</div>')
    o.append("</div>")
    # 5 palette
    o.append('<h2>5 · Full palette</h2><p class="s">Click a swatch to copy its hex. Hover shows contrast on white.</p>'
             '<div class="hd"><span></span>' + "".join(f"<span>{k}</span>" for k in STEP_KEYS) + "</div>")
    for t in th:
        o.append(pal_row(f'{t["name"]} · {t["family"]}', t["scale"]))
    for k, f in st.items():
        o.append(pal_row(f'{k} · {"/".join(f["roles"])}', f["scale"]))
    o.append(pal_row("neutral", ne))
    o.append('<div class="pal"><b>white / black</b>' + swatch(d["white"], "white") + swatch(d["black"], "black") + "</div></div>")
    body = "".join(o)
    title_theme = th[0]["name"] if len(th) == 1 else "brand themes"
    style = f"<style>{CSS}</style>"
    if fragment:
        return style + body + f"<script>{JS}</script>"
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{e(d["project"])} · {e(title_theme)}</title>{style}</head><body style="margin:0">{body}<script>{JS}</script></body></html>')


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("data"), ap.add_argument("--out"), ap.add_argument("--outdir"), ap.add_argument("--fragment", action="store_true")
    a = ap.parse_args()
    if not (a.out or a.outdir):
        ap.error("give --outdir (one file per theme) or --out (combined)")
    data = json.load(open(a.data))
    if a.outdir:
        from build_theme import subset
        os.makedirs(a.outdir, exist_ok=True)
        for t in data["themes"]:
            path = os.path.join(a.outdir, t["id"] + ".html")
            open(path, "w").write(render(subset(data, t), a.fragment))
            print("wrote", path)
    if a.out:
        open(a.out, "w").write(render(data, a.fragment))
        print("wrote", a.out)
