#!/usr/bin/env python3
"""Render brand raster assets (logo PNGs, OG image, e-mail banner) with Chromium.

Run inside any image with Python Playwright + Chromium, offline:
  python3 scripts/render-assets.py <repo-root>
Outputs into public/assets/png/, public/assets/og.jpg, public/assets/email-banner.jpg.
Colours mirror tokens/primitive/color.tokens.json (brand v3 "Evergreen").
"""
import base64, random, re, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
LOGO, PNG, FONTS = ROOT / "public/assets/logo", ROOT / "public/assets/png", ROOT / "src/assets/fonts"
PNG.mkdir(parents=True, exist_ok=True)

def font(name, file, weight):
    b64 = base64.b64encode((FONTS / file).read_bytes()).decode()
    return f"@font-face{{font-family:'{name}';src:url(data:font/woff2;base64,{b64}) format('woff2');font-weight:{weight}}}"

FACES = "".join([font("Bebas Neue", "bebasneue-400-latin.woff2", 400), font("Outfit", "outfit-300-latin.woff2", 300),
                 font("Outfit", "outfit-600-latin.woff2", 600), font("JetBrains Mono", "jetbrainsmono-400-latin.woff2", 400),
                 font("JetBrains Mono", "jetbrainsmono-700-latin.woff2", 700)])

INK950, INK875, INK100, INK400 = "#020604", "#07100c", "#e4ece8", "#84918b"
GREEN, MINT, ROSE, STROKE = "#1faa72", "#2dffb3", "#ff6b9d", "#3fc48b"

def network(w, h, n, seed):
    random.seed(seed)
    pts = [(random.uniform(0.04, 0.96) * w, random.uniform(0.06, 0.94) * h, random.random()) for _ in range(n)]
    lines, dots = [], []
    for i, (x, y, c) in enumerate(pts):
        near = sorted(range(n), key=lambda j: (pts[j][0] - x) ** 2 + (pts[j][1] - y) ** 2)[1:3]
        for j in near:
            col = MINT if (i + j) % 3 == 0 else STROKE
            lines.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{pts[j][0]:.1f}" y2="{pts[j][1]:.1f}" stroke="{col}" stroke-opacity=".4" stroke-width="1"/>')
        col = ROSE if c > 0.9 else MINT if c > 0.5 else STROKE
        r = 3.2 if c > 0.5 else 2.4
        dots.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{col}"/>')
    return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg">{"".join(lines)}{"".join(dots)}</svg>'

BASE = f"""<style>{FACES}
*{{margin:0;box-sizing:border-box}}
body{{background:{INK950};color:{INK100};font-family:Outfit,sans-serif;overflow:hidden}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(#3fc48b12 1px,transparent 1px),linear-gradient(90deg,#3fc48b12 1px,transparent 1px);background-size:64px 64px}}
.glow{{position:absolute;inset:0;background:radial-gradient(ellipse at 8% 0%,#1faa7233,transparent 55%),radial-gradient(ellipse at 100% 100%,#2dffb31f,transparent 50%)}}
.eyebrow{{font-family:'JetBrains Mono';font-weight:700;letter-spacing:.32em;text-transform:uppercase;color:{MINT};display:flex;align-items:center;gap:20px}}
.eyebrow:before{{content:'';width:48px;height:2px;background:{MINT}}}
.name{{font-family:'Bebas Neue';line-height:.86;letter-spacing:.005em;background:linear-gradient(120deg,#ffffff 0%,#d4ffec 22%,{MINT} 60%,{GREEN} 100%);-webkit-background-clip:text;background-clip:text;color:transparent}}
.name b{{font-weight:400;color:{MINT};-webkit-text-fill-color:{MINT}}}
.mono{{font-family:'JetBrains Mono';color:{INK400}}}
.mono i{{font-style:normal;color:{MINT}}}
</style>"""

OG = BASE + f"""<body style="width:1200px;height:630px;position:relative">
<div class="glow"></div><div class="grid"></div>
<div style="position:absolute;left:80px;top:96px" class="eyebrow" ><span style="font-size:22px">Systems architect · Full-stack</span></div>
<div class="name" style="position:absolute;left:76px;top:146px;font-size:196px">ALBERT<br>GREEN<b>.</b></div>
<p style="position:absolute;left:80px;top:540px;width:760px;font-size:28px;font-weight:300;line-height:1.35;color:{INK100}">I design and build complex systems — <span style="font-weight:600;color:{ROSE}">from schema to edge</span>.</p>
<div style="position:absolute;left:816px;top:96px;width:304px;height:344px;border-radius:12px;border:2px solid {STROKE}b3;background:radial-gradient(ellipse at 40% 40%,#0c5c3d66,{INK875} 70%);box-shadow:0 0 80px #1faa7240;overflow:hidden">
  <div style="position:absolute;inset:0;opacity:.45">{network(304, 344, 22, 7)}</div>
  <div class="name" style="position:absolute;inset:0;display:grid;place-items:center;font-size:132px;white-space:nowrap;padding-top:10px"><span>AG<b>.</b></span></div>
</div>
<div class="mono" style="position:absolute;right:80px;top:547px;font-size:22px"><i>~/</i>albertgreen.life</div>
</body>"""

BANNER = BASE + f"""<body style="width:960px;height:256px;position:relative">
<div class="glow"></div><div class="grid" style="background-size:48px 48px"></div>
<div style="position:absolute;right:20px;top:0;opacity:.95">{network(300, 240, 15, 11)}</div>
<div class="mono" style="position:absolute;right:34px;top:24px;font-size:15px"><i>sys</i>.architecture()</div>
<div class="eyebrow" style="position:absolute;left:52px;top:50px"><span style="font-size:17px">Systems architect · Full-stack engineer</span></div>
<div class="name" style="position:absolute;left:48px;top:88px;font-size:112px;line-height:1">ALBERT GREEN<b>.</b></div>
<div style="position:absolute;left:0;right:0;bottom:0;height:6px;background:linear-gradient(90deg,{MINT},{GREEN})"></div>
</body>"""

JOBS = [("monogram-gradient-on-dark", "monogram-512", 512), ("monogram-gradient-on-dark", "monogram-180", 180), ("monogram-gradient-on-dark", "monogram-192", 192),
        ("monogram-gradient-on-dark", "monogram-168", 168),
        ("monogram-gradient-on-dark", "monogram-32", 32), ("favicon-16", "favicon-16", 16),
        ("monogram-white", "monogram-white-512", 512), ("monogram-dark", "monogram-dark-512", 512),
        ("wordmark-horizontal-gradient-on-dark", "wordmark-horizontal-gradient-on-dark@2x", 1600),
        ("wordmark-horizontal-gradient-on-light", "wordmark-horizontal-gradient-on-light@2x", 1600),
        ("wordmark-horizontal-white", "wordmark-horizontal-white@2x", 1600), ("wordmark-horizontal-dark", "wordmark-horizontal-dark@2x", 1600),
        ("wordmark-stacked-gradient-on-dark", "wordmark-stacked-gradient-on-dark@2x", 800), ("wordmark-stacked-dark", "wordmark-stacked-dark@2x", 800)]

with sync_playwright() as p:
    b = p.chromium.launch()
    for src, out, w in JOBS:
        svg = (LOGO / f"{src}.svg").read_text()
        iw, ih = (float(x) for x in re.search(r'width="([\d.]+)" height="([\d.]+)"', svg).groups())
        h = round(w * ih / iw)
        svg = re.sub(r'width="[\d.]+" height="[\d.]+"', f'width="{w}" height="{h}"', svg, count=1)
        pg = b.new_page(viewport={"width": w, "height": h})
        pg.set_content(f"<style>*{{margin:0}}html,body{{background:transparent}}svg{{display:block}}</style>{svg}")
        pg.screenshot(path=str(PNG / f"{out}.png"), omit_background=True)
        pg.close(); print("png", out, w, h)
    for html, out, w, h in [(OG, "og.jpg", 1200, 630), (BANNER, "email-banner.jpg", 960, 256)]:
        pg = b.new_page(viewport={"width": w, "height": h})
        pg.set_content(html); pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(300)
        pg.screenshot(path=str(ROOT / "public/assets" / out), type="jpeg", quality=90)
        pg.close(); print("img", out)
    b.close()
