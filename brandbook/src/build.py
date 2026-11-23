"""Build the Albert Green brand book v3 as one self-contained HTML file (fonts and logos inlined).

Usage:  python3 build.py [out.html]      (stdlib only; default: ../out/albert-green-brand-book-v3.html)
Then render it to PDF with render.py inside a Chromium + Python Playwright environment.
"""
import sys
from pathlib import Path

from lib import C, GRAD, font_css
from pages import P

HERE = Path(__file__).resolve().parent
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent / "out" / "albert-green-brand-book-v3.html"

N = len(P)
pad = lambda n: f"{n:02d}"

# ---- section numbers: content sections are numbered in order of their first page
secnum, parts = {}, []
for i, p in enumerate(P):
    if p["toc"] and p["toc"] != "Final":
        secnum[p["sec"]] = len(secnum) + 1
for i, p in enumerate(P):
    if not p["toc"]:
        continue
    if p["part"]:
        parts.append({"title": p["part"], "items": []})
    if p["toc"] == "Final":
        parts[-1]["items"].append(("—", "Final", i + 1))
    else:
        parts[-1]["items"].append((pad(secnum[p["sec"]]), p["toc"], i + 1))


def part_html(pt):
    num, title = pt["title"].split(" · ")
    items = "".join(
        f'<li style="display:grid;grid-template-columns:9mm 1fr auto;align-items:baseline;padding:2.6mm 0;'
        f'border-bottom:.2mm solid {C["ink200"]}"><span class="mono" style="color:{C["green700"]};font-size:6.4pt">{n}</span>'
        f'<span style="font:400 8.6pt/1.3 var(--body)">{t}</span><span class="mono tab" style="font-size:6.6pt">{pad(pg)}</span></li>'
        for n, t, pg in pt["items"])
    return (f'<div style="break-inside:avoid;margin-bottom:7mm"><div style="display:flex;align-items:baseline;gap:3mm;'
            f'border-bottom:.35mm solid {C["ink"]};padding-bottom:2mm"><span style="font:400 20pt/1 var(--display);'
            f'color:{C["green700"]};width:9mm">{num}</span><span style="font:600 9pt/1 var(--body)">{title}</span></div>'
            f'<ul>{items}</ul></div>')


toc = f"""<div class="g fill" style="grid-template-rows:1fr">
  <div style="grid-column:1/5" class="col">
    <div class="eyebrow">Contents</div>
    <h2 class="h1 mt1">What’s inside.</h2>
    <p class="body muted mt2">This book defines the identity of Albert Green — the personal brand of a systems architect and
    full-stack engineer. Version 3 «Evergreen», decided on 23 November 2026: green leads, matching the surname; Electric
    Indigo is retired.</p>
    <p class="body muted mt1">Source of truth for every value is the token set in the handbook repository. If this book and
    the tokens ever disagree, the tokens win.</p>
    <div style="width:30mm;margin-top:auto">__MONO__</div>
  </div>
  <div style="grid-column:6/13;column-count:2;column-gap:8mm">{''.join(part_html(pt) for pt in parts)}</div>
</div>"""

from lib import logo
toc = toc.replace("__MONO__", logo("monogram-gradient-on-dark")).replace("«", "“").replace("»", "”")

root = ":root{" + ";".join([
    f"--canvas:{C['canvas']}", f"--surface:{C['surface']}", f"--raised:{C['raised']}", f"--plate:{C['plate']}",
    f"--text:{C['text']}", f"--text2:{C['text2']}", f"--text3:{C['text3']}",
    f"--paper:{C['paper']}", f"--paper2:{C['paper2']}", f"--ink:{C['ink']}", f"--ink600:{C['ink600']}",
    f"--ink200:{C['ink200']}", f"--ink300:{C['ink300']}", f"--ink700:{C['ink700']}",
    f"--green:{C['green']}", f"--green400:{C['green400']}", f"--green700:{C['green700']}", f"--green800:{C['green800']}",
    f"--mint:{C['mint']}", f"--mint300:{C['mint300']}", f"--rose:{C['rose']}", f"--rose700:{C['rose700']}",
    f"--cyan:{C['cyan']}",
    "--card:rgba(255,255,255,.035)", "--line:rgba(63,196,139,.20)", "--line2:rgba(63,196,139,.32)",
    "--line3:rgba(63,196,139,.42)", "--hair:rgba(63,196,139,.16)", "--grid:rgba(63,196,139,.045)",
    f"--g-signature:{GRAD['signature']}", f"--g-onlight:{GRAD['onlight']}", f"--g-bar:{GRAD['bar']}",
    f"--g-accent:{GRAD['accent']}",
    '--display:"Bebas Neue","Oswald",sans-serif', '--body:"Outfit","Manrope",sans-serif',
    '--mono:"JetBrains Mono",monospace',
]) + "}"

body = []
for i, p in enumerate(P):
    html = toc if p["html"] == "__TOC__" else p["html"]
    folio = ""
    if i > 0:
        n = secnum.get(p["sec"])
        label = f"<i>§{pad(n)}</i>&nbsp; {p['sec']}" if n else p["sec"]
        folio = (f'<footer class="folio"><span>Albert Green<i>.</i> &nbsp;Brand book v3</span>'
                 f'<span>{label}</span><span>{pad(i + 1)} / {N}</span></footer>')
    body.append(f'<section class="page {p["cls"]}" data-page="{i + 1}">{html}{folio}</section>')

css = (HERE / "style.css").read_text(encoding="utf-8")
doc = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Albert Green — Brand book v3</title>'
       f'<style>{font_css()}\n{root}\n{css}</style></head><body>{"".join(body)}</body></html>')
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(doc, encoding="utf-8")
print(f"{OUT}  pages={N}  bytes={len(doc.encode())}")
