#!/usr/bin/env python3
"""Generate the Albert Green logo set as font-independent SVG outlines.

Glyphs are taken from the self-hosted Bebas Neue subset in src/assets/fonts,
shaped with HarfBuzz (kerning applied) and converted to <path> outlines, so the
resulting SVGs render identically with no fonts installed.

Requirements: python3 -m pip install fonttools brotli uharfbuzz
Usage:        npm run logos
"""
from __future__ import annotations

import io
import math
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
FONT = ROOT / "src/assets/fonts/bebasneue-400-latin.woff2"
OUT = ROOT / "public/assets/logo"

# Brand values (mirrors tokens/primitive/color.tokens.json)
SIGNATURE = [("0", "#ffffff"), ("0.22", "#d4ffec"), ("0.6", "#2dffb3"), ("1", "#1faa72")]
ON_LIGHT = [("0", "#0c5c3d"), ("1", "#168f5f")]  # green.800 -> green.600
CYAN = "#2dffb3"
CYAN_ON_LIGHT = "#10744d"
WHITE = "#ffffff"
DARK = "#08110d"  # ink.text-light
PLATE = "#07100c"  # ink.875
PLATE_STROKE = "#3fc48b"

TRACKING = 5  # .005em in 1000 UPM, same as display.xl
LINE = 860  # line-height .86em for the stacked lockup

font = TTFont(str(FONT))
glyphset = font.getGlyphSet()
order = font.getGlyphOrder()
# HarfBuzz needs a plain sfnt; re-serialise the decompressed woff2.

buf = io.BytesIO()
font.flavor = None
font.save(buf)
hb_face = hb.Face(buf.getvalue())
hb_font = hb.Font(hb_face)


def shape(text: str):
    b = hb.Buffer()
    b.add_str(text)
    b.guess_segment_properties()
    hb.shape(hb_font, b, {"kern": True, "liga": False})
    x = 0
    out = []
    for info, pos in zip(b.glyph_infos, b.glyph_positions):
        name = order[info.codepoint]
        out.append((name, x + pos.x_offset, text[info.cluster]))
        x += pos.x_advance + TRACKING
    return out


def glyph_path(name: str, dx: float, dy: float) -> tuple[str, tuple]:
    """Return SVG path data in a y-down space, baseline at dy."""
    pen = SVGPathPen(glyphset, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    tpen = TransformPen(pen, (1, 0, 0, -1, dx, dy))
    glyphset[name].draw(tpen)
    bp = BoundsPen(glyphset)
    glyphset[name].draw(bp)
    xmin, ymin, xmax, ymax = bp.bounds
    return pen.getCommands(), (dx + xmin, dy - ymax, dx + xmax, dy - ymin)


def build_lines(lines: list[str]):
    """Return (letters_path, dot_path, bbox) for the given lines (y-down units)."""
    letters, dots = [], []
    bx0 = by0 = math.inf
    bx1 = by1 = -math.inf
    for i, line in enumerate(lines):
        baseline = 700 + i * LINE
        for name, x, ch in shape(line):
            if ch == " ":
                continue
            d, (x0, y0, x1, y1) = glyph_path(name, x, baseline)
            (dots if ch == "." else letters).append(d)
            bx0, by0, bx1, by1 = min(bx0, x0), min(by0, y0), max(bx1, x1), max(by1, y1)
    return " ".join(letters), " ".join(dots), (bx0, by0, bx1, by1)


def gradient(gid: str, stops, bbox, angle_deg: float = 120.0) -> str:
    """CSS-style linear-gradient(angle) over bbox, expressed in user space."""
    x0, y0, x1, y1 = bbox
    w, h = x1 - x0, y1 - y0
    a = math.radians(angle_deg)
    dx, dy = math.sin(a), -math.cos(a)
    length = abs(w * math.sin(a)) + abs(h * math.cos(a))
    cx, cy = x0 + w / 2, y0 + h / 2
    sx, sy = cx - dx * length / 2, cy - dy * length / 2
    ex, ey = cx + dx * length / 2, cy + dy * length / 2
    st = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return (
        f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" '
        f'x1="{sx:.1f}" y1="{sy:.1f}" x2="{ex:.1f}" y2="{ey:.1f}">{st}</linearGradient>'
    )


def fmt(v: float) -> str:
    return f"{v:.1f}".rstrip("0").rstrip(".")


def write(name: str, svg: str):
    (OUT / name).write_text(svg + "\n", encoding="utf-8")
    print("  ✓", name)


def wordmark(kind: str, lines: list[str]):
    letters, dot, bbox = build_lines(lines)
    x0, y0, x1, y1 = bbox
    vb = f"{fmt(x0)} {fmt(y0)} {fmt(x1 - x0)} {fmt(y1 - y0)}"
    title = "Albert Green"
    variants = {
        "gradient-on-dark": (gradient("ag-g", SIGNATURE, bbox), "url(#ag-g)", CYAN),
        "gradient-on-light": (gradient("ag-g", ON_LIGHT, bbox), "url(#ag-g)", CYAN_ON_LIGHT),
        "white": ("", WHITE, WHITE),
        "dark": ("", DARK, DARK),
    }
    for v, (defs, fill, dot_fill) in variants.items():
        d = f"<defs>{defs}</defs>" if defs else ""
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{fmt((x1 - x0) / 10)}" height="{fmt((y1 - y0) / 10)}" role="img" aria-label="{title}">'
            f"<title>{title}</title>{d}"
            f'<path fill="{fill}" d="{letters}"/><path fill="{dot_fill}" d="{dot}"/></svg>'
        )
        write(f"wordmark-{kind}-{v}.svg", svg)


def monogram():
    """64-unit square artboard. The plate is part of the colour version only."""
    size = 64.0
    for text, suffix in (("AG.", ""), ("AG", "-nodot")):
        letters, dot, (x0, y0, x1, y1) = build_lines([text])
        # Cap height 700 -> 30 units on the 64 grid (optically matches favicon).
        scale = 30 / 700 if suffix == "" else 34 / 700
        w = (x1 - x0) * scale
        tx = (size - w) / 2 - x0 * scale
        ty = (size - 700 * scale) / 2 + 0.5  # optical: sit a hair low
        tr = f"translate({tx:.2f} {ty:.2f}) scale({scale:.5f})"
        gbox = (x0, 0, x1, 700)
        plate = (
            f'<rect width="64" height="64" rx="14" fill="{PLATE}"/>'
            f'<rect x="1" y="1" width="62" height="62" rx="13" fill="none" '
            f'stroke="{PLATE_STROKE}" stroke-opacity=".7" stroke-width="2"/>'
        )
        variants = {
            "gradient-on-dark": (gradient("ag-m", SIGNATURE, gbox), plate, "url(#ag-m)", CYAN),
            "white": ("", "", WHITE, WHITE),
            "dark": ("", "", DARK, DARK),
        }
        if suffix:
            # Favicon-only exception (16 px): no dot. Colour version only.
            variants = {"gradient-on-dark": variants["gradient-on-dark"]}
        for v, (grad, bg, fill, dot_fill) in variants.items():
            defs = f"<defs>{grad}</defs>" if grad else ""
            dot_el = f'<path fill="{dot_fill}" d="{dot}"/>' if dot else ""
            svg = (
                f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64" role="img" aria-label="AG.">'
                f"<title>Albert Green monogram</title>{defs}{bg}"
                f'<g transform="{tr}"><path fill="{fill}" d="{letters}"/>{dot_el}</g></svg>'
            )
            name = f"monogram-{v}.svg" if not suffix else "favicon-16.svg"
            write(name, svg)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    print("Building logo outlines →", OUT.relative_to(ROOT))
    wordmark("horizontal", ["ALBERT GREEN."])
    wordmark("stacked", ["ALBERT", "GREEN."])
    monogram()
