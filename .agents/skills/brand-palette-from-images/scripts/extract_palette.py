#!/usr/bin/env python3
"""Extract dominant colors from images (numpy + Pillow only, no sklearn).

Usage: extract_palette.py IMG [IMG ...] [-k 8] [--top 6] > palette.json
Prints JSON: clusters (hex, share, OKLCH), hue histogram, brand candidates.
"""
import argparse, json, math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image
from oklch import rgb_to_hex, hue_family_name, hue_gap

M1 = np.array([[.4122214708, .5363325363, .0514459929],
               [.2119034982, .6806995451, .1073969566],
               [.0883024619, .2817188376, .6299787005]])
M2 = np.array([[.2104542553, .7936177850, -.0040720468],
               [1.9779984951, -2.4285922050, .4505937099],
               [.0259040371, .7827717662, -.8086757660]])


def to_oklab(rgb):
    c = rgb / 255.0
    lin = np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
    return np.cbrt(lin @ M1.T) @ M2.T


def from_oklab(lab):
    inv1, inv2 = np.linalg.inv(M2), np.linalg.inv(M1)
    lin = (lab @ inv1.T) ** 3 @ inv2.T
    lin = np.clip(lin, 0, 1)
    enc = np.where(lin <= .0031308, lin * 12.92, 1.055 * lin ** (1 / 2.4) - .055)
    return np.clip(enc * 255, 0, 255)


def load(paths, size=96):
    px = []
    for p in paths:
        im = Image.open(p).convert("RGB")
        im.thumbnail((size, size))
        px.append(np.asarray(im).reshape(-1, 3))
    return np.concatenate(px).astype(float)


def kmeans(x, k, iters=25, seed=7):
    rng = np.random.default_rng(seed)
    cent = x[rng.choice(len(x), k, replace=False)]
    for _ in range(iters):
        d = ((x[:, None, :] - cent[None]) ** 2).sum(-1)
        lab = d.argmin(1)
        new = np.array([x[lab == i].mean(0) if (lab == i).any() else cent[i] for i in range(k)])
        if np.allclose(new, cent, atol=1e-5):
            break
        cent = new
    return cent, np.bincount(lab, minlength=k) / len(x)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("images", nargs="+")
    ap.add_argument("-k", type=int, default=8)
    ap.add_argument("--top", type=int, default=6)
    a = ap.parse_args()
    lab = to_oklab(load(a.images))
    cent, share = kmeans(lab, a.k)
    rows = []
    for c, s in zip(cent, share):
        L, C = c[0], math.hypot(c[1], c[2])
        h = math.degrees(math.atan2(c[2], c[1])) % 360
        rows.append({"hex": rgb_to_hex(from_oklab(c[None])[0]), "share": round(float(s), 4),
                     "L": round(float(L), 3), "C": round(float(C), 3), "H": round(h),
                     "family": hue_family_name(h)})
    rows.sort(key=lambda r: -r["share"])
    # hue histogram over chromatic pixels
    C = np.hypot(lab[:, 1], lab[:, 2])
    mask = C > 0.04
    H = (np.degrees(np.arctan2(lab[mask, 2], lab[mask, 1])) % 360)
    hist = np.histogram(H, bins=12, range=(0, 360))[0]
    hist = (hist / max(hist.sum(), 1)).round(3).tolist()
    # candidates: chromatic, mid lightness, distinct hue (>=25 deg apart)
    cand = []
    for r in sorted(rows, key=lambda r: -(r["share"] * (r["C"] > .05))):
        if r["C"] < .05 or not .30 <= r["L"] <= .75:
            continue
        if all(hue_gap(r["H"], c["H"]) >= 25 for c in cand):
            cand.append(r)
    json.dump({"images": len(a.images), "chromatic_share": round(float(mask.mean()), 3),
               "clusters": rows, "hue_histogram_30deg_bins": hist,
               "candidates": cand[:a.top]}, sys.stdout, indent=1)


if __name__ == "__main__":
    main()
