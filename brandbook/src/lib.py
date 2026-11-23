"""Shared helpers for the Albert Green brand book: tokens, colour math, marks, motifs, icons.

Standard library only. Paths are resolved relative to the handbook repository root.
"""
import base64
import json
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]          # handbook/
TOKENS = ROOT / "tokens"
LOGOS = ROOT / "public" / "assets" / "logo"
FONTS = ROOT / "src" / "assets" / "fonts"

# ---------------------------------------------------------------- tokens

def _load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))

PRIM = _load(TOKENS / "primitive" / "color.tokens.json")
SEM = {"dark": _load(TOKENS / "semantic" / "dark.tokens.json"),
       "light": _load(TOKENS / "semantic" / "light.tokens.json")}


def scale(name):
    """Return [(step, hex)] for a primitive colour ramp, in numeric order."""
    ramp = PRIM["color"][name]
    out = [(k, v["$value"]) for k, v in ramp.items()
           if not k.startswith("$") and isinstance(v, dict) and k.isdigit()]
    return sorted(out, key=lambda kv: int(kv[0]))


def ref(path):
    """Resolve '{color.green.500}' or 'color.green.500' to a hex value."""
    path = path.strip("{}")
    node = PRIM
    for part in path.split("."):
        node = node[part]
    v = node["$value"] if isinstance(node, dict) else node
    return ref(v) if isinstance(v, str) and v.startswith("{") else v


def sem(theme, path):
    node = SEM[theme]
    for part in path.split("."):
        node = node[part]
    v = node["$value"]
    return ref(v) if v.startswith("{") else v


C = {k: ref("color." + v) for k, v in {
    "canvas": "ink.950", "surface": "ink.900", "raised": "ink.850", "plate": "ink.875",
    "text": "ink.100", "text2": "ink.400", "text3": "ink.500", "paper": "ink.0", "paper2": "ink.25",
    "paper3": "ink.50", "ink": "ink.text-light", "ink600": "ink.600", "ink200": "ink.200", "ink300": "ink.300",
    "ink700": "ink.700", "ink800": "ink.800",
    "green": "green.500", "green400": "green.400", "green600": "green.600", "green700": "green.700",
    "green800": "green.800", "green900": "green.900", "green950": "green.950", "green50": "green.50",
    "green100": "green.100", "green200": "green.200", "green300": "green.300",
    "mint": "mint.500", "mint300": "mint.300", "mint400": "mint.400", "mint800": "mint.800",
    "rose": "rose.500", "rose700": "rose.700", "cyan": "cyan.500", "cyan700": "cyan.700",
    "danger": "danger.400", "danger700": "danger.700",
}.items()}

GRAD = {
    "signature": "linear-gradient(120deg,#ffffff 0%,#d4ffec 22%,#2dffb3 60%,#1faa72 100%)",
    "onlight": f"linear-gradient(120deg,{C['green800']} 0%,{C['green600']} 100%)",
    "bar": f"linear-gradient(90deg,{C['mint']} 0%,{C['green']} 100%)",
    "accent": f"linear-gradient(135deg,{C['mint400']} 0%,{C['green400']} 100%)",
}

# ---------------------------------------------------------------- colour math (WCAG 2.x)

def rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def rgba(h):
    h = h.lstrip("#")
    a = int(h[6:8], 16) / 255 if len(h) == 8 else 1.0
    return rgb(h[:6]) + (a,)


def over(fg, bg):
    """Composite a (possibly translucent) hex-8 colour over an opaque background."""
    r, g, b, a = rgba(fg)
    R, G, B = rgb(bg)
    return "#%02x%02x%02x" % tuple(round(x * a + y * (1 - a)) for x, y in ((r, R), (g, G), (b, B)))


def lum(h):
    def ch(v):
        v /= 255
        return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(v) for v in rgb(h))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    x, y = lum(a), lum(b)
    return (max(x, y) + 0.05) / (min(x, y) + 0.05)


def cr(a, b):
    """Formatted ratio, e.g. '6.84:1' (truncated, never rounded up)."""
    v = math.floor(contrast(a, b) * 100) / 100
    return f"{v:.2f}:1"


def cmyk(h):
    """Naive RGB -> CMYK, rounded to 5 %. Marked as approximate in the book."""
    r, g, b = (v / 255 for v in rgb(h))
    k = 1 - max(r, g, b)
    if k >= 1:
        return (0, 0, 0, 100)
    f = lambda v: int(round((1 - v - k) / (1 - k) * 100 / 5) * 5)
    return (f(r), f(g), f(b), int(round(k * 100 / 5) * 5))


def hexrgb(h):
    return "{} {} {}".format(*rgb(h))

# ---------------------------------------------------------------- fonts (base64, local)

FONT_FACES = [
    # family, file, weight range, unicode-range
    ("Bebas Neue", "bebasneue-400-latin.woff2", "400", "latin"),
    ("Oswald", "oswald-500-cyrillic.woff2", "200 700", "cyrillic"),
    ("Outfit", "outfit-400-latin.woff2", "100 900", "latin"),
    ("Manrope", "manrope-400-cyrillic.woff2", "200 800", "cyrillic"),
    ("JetBrains Mono", "jetbrainsmono-400-latin.woff2", "100 800", "latin"),
    ("JetBrains Mono", "jetbrainsmono-400-cyrillic.woff2", "100 800", "cyrillic"),
]
RANGES = {
    "latin": "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,"
             "U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD",
    "cyrillic": "U+0301,U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116",
}


def font_css():
    out = []
    for fam, file, w, rng in FONT_FACES:
        data = base64.b64encode((FONTS / file).read_bytes()).decode()
        out.append(f'@font-face{{font-family:"{fam}";font-style:normal;font-weight:{w};font-display:block;'
                   f'src:url(data:font/woff2;base64,{data}) format("woff2");unicode-range:{RANGES[rng]}}}')
    return "\n".join(out)

# ---------------------------------------------------------------- logos (outlined SVG from the handbook)

_uid = [0]


def _uniq(svg):
    _uid[0] += 1
    n = _uid[0]
    for i in set(re.findall(r'id="([^"]+)"', svg)):
        svg = svg.replace(f'id="{i}"', f'id="{i}-{n}"').replace(f"url(#{i})", f"url(#{i}-{n})")
    return svg


def logo(name, style="", cls="lg"):
    """Inline one of handbook/public/assets/logo/<name>.svg, sized by CSS."""
    svg = (LOGOS / f"{name}.svg").read_text(encoding="utf-8")
    svg = re.sub(r"<title>.*?</title>", "", svg)
    svg = re.sub(r'(<svg[^>]*?)\s(width|height)="[^"]*"', r"\1", svg, count=1)
    svg = re.sub(r'(<svg[^>]*?)\s(width|height)="[^"]*"', r"\1", svg, count=1)
    svg = svg.replace("<svg ", f'<svg class="{cls}" style="{style}" aria-hidden="true" ', 1)
    return _uniq(svg)


def _paths(name):
    svg = (LOGOS / f"{name}.svg").read_text(encoding="utf-8")
    vb = re.search(r'viewBox="([^"]+)"', svg).group(1)
    ds = re.findall(r'<path[^>]*\sd="([^"]+)"', svg)
    tr = re.search(r'<g transform="([^"]+)"', svg)
    return vb, ds, (tr.group(1) if tr else "")


WM_H = _paths("wordmark-horizontal-dark")       # viewBox, [letters, dot]
WM_S = _paths("wordmark-stacked-dark")
MONO = _paths("monogram-dark")                  # [AG, dot] under a transform
FAV = _paths("favicon-16")


def wm(fill="currentColor", dot=None, kind="h", style="", cls="lg", extra=""):
    """Re-coloured wordmark built from the outlined master paths (for mono, foil, emboss, misuse)."""
    vb, ds, _ = WM_H if kind == "h" else WM_S
    dot = dot or fill
    return (f'<svg class="{cls}" viewBox="{vb}" style="{style}" aria-hidden="true">{extra}'
            f'<path fill="{fill}" d="{ds[0]}"/><path fill="{dot}" d="{ds[1]}"/></svg>')


def monogram(plate=None, stroke=None, fill="currentColor", dot=None, style="", cls="lg", with_dot=True):
    vb, ds, tr = MONO
    dot = dot or fill
    s = f'<svg class="{cls}" viewBox="{vb}" style="{style}" aria-hidden="true">'
    if plate:
        s += f'<rect width="64" height="64" rx="14" fill="{plate}"/>'
    if stroke:
        s += f'<rect x="1" y="1" width="62" height="62" rx="13" fill="none" stroke="{stroke}" stroke-opacity=".7" stroke-width="2"/>'
    s += f'<g transform="{tr}"><path fill="{fill}" d="{ds[0]}"/>'
    if with_dot:
        s += f'<path fill="{dot}" d="{ds[1]}"/>'
    return s + "</g></svg>"


def glyph_boxes(d):
    """Crude bbox per glyph for absolute M/L/H/V/Q/Z paths (the outlined Bebas wordmark)."""
    tok = re.findall(r"[MLHVQZ]|-?\d+(?:\.\d+)?", d)
    subs, cur, x, y, cmd, i = [], None, 0, 0, None, 0
    while i < len(tok):
        t = tok[i]
        if t in "MLHVQZ":
            cmd = t
            i += 1
            if t == "Z":
                continue
            if t == "M":
                cur = {"x": [], "y": []}
                subs.append(cur)
            continue
        if cmd in "ML":
            x, y = float(tok[i]), float(tok[i + 1]); i += 2
        elif cmd == "H":
            x = float(t); i += 1
        elif cmd == "V":
            y = float(t); i += 1
        elif cmd == "Q":
            cur["x"].append(float(tok[i])); cur["y"].append(float(tok[i + 1]))
            x, y = float(tok[i + 2]), float(tok[i + 3]); i += 4
        cur["x"].append(x); cur["y"].append(y)
    boxes = []
    for s in subs:
        b = [min(s["x"]), min(s["y"]), max(s["x"]), max(s["y"])]
        if boxes and b[0] >= boxes[-1][0] - 1 and b[2] <= boxes[-1][2] + 1:
            continue  # counter inside previous glyph
        boxes.append(b)
    return boxes

# ---------------------------------------------------------------- small vector bits

def heart(color=None, size="0.82em"):
    color = color or "var(--rose)"
    return (f'<svg class="heart" viewBox="0 0 24 22" style="width:{size};height:{size};display:inline-block;'
            f'vertical-align:-0.08em" aria-label="love"><path fill="{color}" d="M12 21.2 10.3 19.7C4.2 14.2 0 10.4 0 '
            f'6.1 0 2.6 2.7 0 6.2 0c1.9 0 3.8.9 5.8 2.6C14 .9 15.9 0 17.8 0 21.3 0 24 2.6 24 6.1c0 4.3-4.2 8.1-10.3 '
            f'13.6z"/></svg>')


def arrow(color="currentColor", size="0.9em"):
    return (f'<svg viewBox="0 0 16 16" style="width:{size};height:{size};display:inline-block;vertical-align:-0.1em" '
            f'aria-hidden="true"><path d="M2 8h11M9 4l4 4-4 4" fill="none" stroke="{color}" stroke-width="1.6" '
            f'stroke-linecap="round" stroke-linejoin="round"/></svg>')


def cross(color, size="6mm"):
    return (f'<svg viewBox="0 0 24 24" style="width:{size};height:{size}" aria-hidden="true">'
            f'<circle cx="12" cy="12" r="11" fill="{color}"/><path d="M8 8l8 8M16 8l-8 8" stroke="#fff" '
            f'stroke-width="2.2" stroke-linecap="round"/></svg>')


def check(color, size="6mm", ink="#020604"):
    return (f'<svg viewBox="0 0 24 24" style="width:{size};height:{size}" aria-hidden="true">'
            f'<circle cx="12" cy="12" r="11" fill="{color}"/><path d="M7 12.5l3.2 3.2L17 9" fill="none" '
            f'stroke="{ink}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>')

# ---------------------------------------------------------------- node network motif

def _rng(seed):
    s = [seed * 9301 + 49297]
    def r():
        s[0] = (s[0] * 9301 + 49297) % 233280
        return s[0] / 233280
    return r


def network(w, h, n=26, seed=3, rose=1, mint=6, link=2.2, edge="#3fc48b", edge_op=.32, scale=1.0,
            pad=0.06, packets=True, labels=None, style=""):
    """Node-network motif. Green nodes = services, mint = signals, rose = the human touchpoint."""
    r = _rng(seed)
    pts = []
    tries = 0
    while len(pts) < n and tries < 5000:
        tries += 1
        x = w * (pad + (1 - 2 * pad) * r())
        y = h * (pad + (1 - 2 * pad) * r())
        if all((x - a) ** 2 + (y - b) ** 2 > (min(w, h) / (n ** .5) * .62) ** 2 for a, b in pts):
            pts.append((x, y))
    edges = set()
    for i, (x, y) in enumerate(pts):
        near = sorted(range(len(pts)), key=lambda j: (pts[j][0] - x) ** 2 + (pts[j][1] - y) ** 2)[1:1 + int(link + r())]
        for j in near:
            edges.add(tuple(sorted((i, j))))
    s = f'<svg viewBox="0 0 {w} {h}" style="{style}" aria-hidden="true">'
    sw = 0.9 * scale
    for i, j in sorted(edges):
        (x1, y1), (x2, y2) = pts[i], pts[j]
        s += (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{edge}" '
              f'stroke-opacity="{edge_op}" stroke-width="{sw:.2f}"/>')
    if packets:
        for k, (i, j) in enumerate(sorted(edges)):
            if k % 5 == 1:
                (x1, y1), (x2, y2) = pts[i], pts[j]
                t = .3 + .4 * r()
                s += (f'<circle cx="{x1 + (x2 - x1) * t:.1f}" cy="{y1 + (y2 - y1) * t:.1f}" r="{1.5 * scale:.2f}" '
                      f'fill="#2dffb3"/>')
    order = list(range(len(pts)))
    mint_ids = set(order[1:1 + mint])
    rose_ids = set(order[-rose:]) if rose else set()
    for i, (x, y) in enumerate(pts):
        if i in rose_ids:
            s += (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{9 * scale:.1f}" fill="#ff6b9d" fill-opacity=".14"/>'
                  f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{4.2 * scale:.1f}" fill="#ff6b9d"/>')
        elif i in mint_ids:
            s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{2.6 * scale:.1f}" fill="#2dffb3"/>'
        else:
            s += (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{7.5 * scale:.1f}" fill="#1faa72" fill-opacity=".10"/>'
                  f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{4.4 * scale:.1f}" fill="#07100c" stroke="#1faa72" '
                  f'stroke-width="{1.6 * scale:.2f}"/>')
    return s + "</svg>"

# ---------------------------------------------------------------- icon set (24 grid, 1.5 stroke, round)

ICONS = {
    "architecture": '<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="8.5" y="14" width="7" height="7" rx="1.5"/><path d="M6.5 10v2h11v-2M12 12v2"/>',
    "database": '<ellipse cx="12" cy="5.5" rx="7.5" ry="2.5"/><path d="M4.5 5.5v13c0 1.4 3.4 2.5 7.5 2.5s7.5-1.1 7.5-2.5v-13M4.5 12c0 1.4 3.4 2.5 7.5 2.5s7.5-1.1 7.5-2.5"/>',
    "server": '<rect x="3.5" y="3.5" width="17" height="7" rx="1.5"/><rect x="3.5" y="13.5" width="17" height="7" rx="1.5"/><path d="M7 7h.01M7 17h.01M11 7h6M11 17h6"/>',
    "shield": '<path d="M12 3 5 5.8v5.4c0 4.6 2.9 8.2 7 9.8 4.1-1.6 7-5.2 7-9.8V5.8z"/><path d="m9 12 2.2 2.2L15.5 10"/>',
    "lock": '<rect x="4.5" y="10.5" width="15" height="10" rx="2"/><path d="M8 10.5V7.5a4 4 0 0 1 8 0v3M12 14.5v2.5"/>',
    "key": '<circle cx="8" cy="15" r="4.5"/><path d="m11.2 11.8 8.3-8.3M16.5 6.5l2.5 2.5M14.5 8.5l2 2"/>',
    "network": '<circle cx="12" cy="5" r="2"/><circle cx="5" cy="18" r="2"/><circle cx="19" cy="18" r="2"/><circle cx="12" cy="12.5" r="2"/><path d="M12 7v3.5M10.4 13.7 6.6 16.8M13.6 13.7l3.8 3.1M7 18h10"/>',
    "terminal": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="m7 9 3 3-3 3M12.5 15H17"/>',
    "code": '<path d="m8.5 7-5 5 5 5M15.5 7l5 5-5 5M13.5 4.5l-3 15"/>',
    "cloud": '<path d="M7 18.5h10.5a4 4 0 0 0 .6-7.95A6 6 0 0 0 6.4 9.6 4.5 4.5 0 0 0 7 18.5z"/>',
    "branch": '<circle cx="6.5" cy="5.5" r="2"/><circle cx="6.5" cy="18.5" r="2"/><circle cx="17.5" cy="7.5" r="2"/><path d="M6.5 7.5v9M17.5 9.5c0 4-11 2.5-11 7"/>',
    "edge": '<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.4 2.4 3.5 5.2 3.5 8.5s-1.1 6.1-3.5 8.5c-2.4-2.4-3.5-5.2-3.5-8.5s1.1-6.1 3.5-8.5z"/>',
    "chart": '<path d="M4 4v16h16"/><path d="m7.5 14 3.5-4 3 2.5 5-6"/>',
    "automation": '<rect x="6" y="6" width="12" height="12" rx="2"/><rect x="9.5" y="9.5" width="5" height="5" rx="1"/><path d="M9.5 3v3M14.5 3v3M9.5 18v3M14.5 18v3M3 9.5h3M3 14.5h3M18 9.5h3M18 14.5h3"/>',
    "private": '<path d="M3 12s3.3-6 9-6c1.6 0 3 .5 4.2 1.1M21 12s-3.3 6-9 6c-1.6 0-3-.5-4.2-1.1"/><path d="M9.9 14.1a3 3 0 0 1 4.2-4.2M4 20 20 4"/>',
    "message": '<path d="M4.5 5.5h15a1.5 1.5 0 0 1 1.5 1.5v9a1.5 1.5 0 0 1-1.5 1.5H10l-4.5 3.5V17.5h-1A1.5 1.5 0 0 1 3 16V7a1.5 1.5 0 0 1 1.5-1.5z"/><path d="M8 10h8M8 13h5"/>',
    "calendar": '<rect x="3.5" y="5" width="17" height="15.5" rx="2"/><path d="M3.5 9.5h17M8 3v4M16 3v4M8 13.5h2M14 13.5h2M8 17h2"/>',
    "done": '<circle cx="12" cy="12" r="8.5"/><rect x="10.5" y="10.5" width="3" height="3" rx=".3" fill="currentColor" stroke="none"/>',
}
ICON_NAMES = list(ICONS)


def icon(name, size="6mm", color="currentColor", sw=1.5):
    return (f'<svg viewBox="0 0 24 24" style="width:{size};height:{size};flex:none" fill="none" stroke="{color}" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
            f'{ICONS[name].replace("currentColor", color)}</svg>')
