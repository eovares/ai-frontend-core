#!/usr/bin/env python3
"""Shared color math: sRGB <-> OKLab/OKLCH, gamut-safe 50-950 scales, WCAG contrast.

Pure standard library. Imported by the other scripts in this folder.
"""
import math

STEPS = {50: .975, 100: .95, 200: .90, 300: .83, 400: .74, 500: .65,
         600: .55, 700: .46, 800: .38, 900: .30, 950: .22}
STEP_KEYS = list(STEPS)

HUE_ANCHORS = {"red": 27, "orange": 50, "amber": 75, "yellow": 100, "lime": 125,
               "green": 150, "teal": 195, "cyan": 225, "blue": 251,
               "indigo": 275, "purple": 300, "magenta": 352}


def hex_to_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def rgb_to_hex(rgb):
    return "#%02X%02X%02X" % tuple(int(round(v)) for v in rgb)


def _lin(c):
    c /= 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def _enc(x):
    x = max(0.0, min(1.0, x))
    return 12.92 * x if x <= 0.0031308 else 1.055 * x ** (1 / 2.4) - 0.055


def rgb_to_oklab(rgb):
    r, g, b = (_lin(v) for v in rgb)
    l = .4122214708 * r + .5363325363 * g + .0514459929 * b
    m = .2119034982 * r + .6806995451 * g + .1073969566 * b
    s = .0883024619 * r + .2817188376 * g + .6299787005 * b
    l, m, s = (math.copysign(abs(v) ** (1 / 3), v) for v in (l, m, s))
    return (.2104542553 * l + .7936177850 * m - .0040720468 * s,
            1.9779984951 * l - 2.4285922050 * m + .4505937099 * s,
            .0259040371 * l + .7827717662 * m - .8086757660 * s)


def hex_to_oklch(h):
    L, a, b = rgb_to_oklab(hex_to_rgb(h))
    return L, math.hypot(a, b), math.degrees(math.atan2(b, a)) % 360


def oklch_to_linear(L, C, h):
    a = C * math.cos(math.radians(h))
    b = C * math.sin(math.radians(h))
    l = (L + .3963377774 * a + .2158037573 * b) ** 3
    m = (L - .1055613458 * a - .0638541728 * b) ** 3
    s = (L - .0894841775 * a - 1.2914855480 * b) ** 3
    return (4.0767416621 * l - 3.3077115913 * m + .2309699292 * s,
            -1.2684380046 * l + 2.6097574011 * m - .3413193965 * s,
            -.0041960863 * l - .7034186147 * m + 1.7076147010 * s)


def oklch_to_hex(L, C, h):
    return rgb_to_hex(tuple(_enc(v) * 255 for v in oklch_to_linear(L, C, h)))


def chroma_profile(L, cmax):
    """Chroma used at lightness L for a family whose peak chroma is cmax."""
    if L < 0.97:
        return max(cmax * min(1, (1 - abs(L - 0.55) * 1.5)), 0.012)
    return max(cmax * 0.2, 0.012)


def gamut_scale(hue, cmax):
    """Return {step: '#RRGGBB'} for steps 50-950, chroma reduced to stay in sRGB."""
    out = {}
    for k, L in STEPS.items():
        c = chroma_profile(L, cmax)
        while True:
            r, g, b = oklch_to_linear(L, c, hue)
            if (min(r, g, b) >= -0.001 and max(r, g, b) <= 1.001) or c < 0.01:
                break
            c *= 0.97
        out[k] = oklch_to_hex(L, c, hue)
    return out


def nearest_step(L):
    return min(STEPS, key=lambda k: abs(STEPS[k] - L))


def scale_from_seed(seed, hue=None, cmax=None):
    """Build a scale anchored on a seed color. The seed replaces its nearest step."""
    L, C, h = hex_to_oklch(seed)
    step = nearest_step(L)
    hue = h if hue is None else hue
    if cmax is None:
        factor = chroma_profile(STEPS[step], 1.0)
        cmax = round(max(C / factor, 0.03), 3)
    scale = gamut_scale(hue, cmax)
    scale[step] = seed.upper()
    return scale, step, hue, cmax


def luminance(h):
    r, g, b = (_lin(v) for v in hex_to_rgb(h))
    return .2126 * r + .7152 * g + .0722 * b


def contrast(a, b):
    la, lb = luminance(a), luminance(b)
    if la < lb:
        la, lb = lb, la
    return (la + .05) / (lb + .05)


def hue_gap(a, b):
    d = abs(a - b) % 360
    return min(d, 360 - d)


def hue_family_name(h):
    return min(HUE_ANCHORS, key=lambda k: hue_gap(HUE_ANCHORS[k], h))
