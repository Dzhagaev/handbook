"""Page content for the Albert Green brand book v3 «Evergreen». Each page: dict(cls, sec, toc, part, html)."""
from lib import (C, GRAD, scale, sem, cr, contrast, cmyk, hexrgb, over, logo, wm, monogram, glyph_boxes,
                 WM_H, network, icon, ICON_NAMES, heart, arrow, cross, check)

P = []


def page(cls, sec, html, toc=None, part=None):
    P.append(dict(cls=cls, sec=sec, toc=toc, part=part, html=html))


def eb(t, style=""):
    return f'<div class="eyebrow" style="{style}">{t}</div>'


def best_ink(bg):
    return C["canvas"] if contrast(C["canvas"], bg) >= contrast("#ffffff", bg) else "#ffffff"


CREATED = f'Created with {heart()} by Albert Green'

# =====================================================================================  01 COVER
page("bp strong cover", None, f"""
<div class="bg">{network(1400, 990, n=40, seed=11, mint=9, rose=1, edge_op=.22, scale=1.25,
                         style="position:absolute;right:-92mm;top:-12mm;width:250mm;height:180mm;opacity:.9")}
  <div style="position:absolute;inset:0;background:radial-gradient(120mm 90mm at 18% 72%, rgba(31,170,114,.20), transparent 70%)"></div>
</div>
<div style="display:flex;justify-content:space-between;align-items:center">
  {eb("Brand book &nbsp;·&nbsp; v3 Evergreen")}
  <div class="lbl" style="color:var(--text2)">2026 &nbsp;·&nbsp; EN / RU</div>
</div>
<div style="position:absolute;left:18mm;top:44mm;width:158mm">{logo("wordmark-stacked-gradient-on-dark")}</div>
<div style="position:absolute;left:18mm;right:18mm;bottom:16mm;display:grid;grid-template-columns:repeat(12,1fr);column-gap:4mm;align-items:end">
  <div style="grid-column:1/7">
    <div class="bar" style="width:24mm;margin-bottom:5mm"></div>
    <p class="lead" style="font-size:14pt;color:var(--text)">Systems Architect &amp; Full-Stack Engineer, founder.</p>
    <p class="body muted mt05">The identity book of the personal brand: marks, color, type, voice and how it all ships.</p>
  </div>
  <div style="grid-column:9/13">
    <div class="term"><div class="tb"><i></i><i></i><i></i><span>~/albertgreen</span></div>
<pre><span class="p">~ $</span> whoami
albert green<span class="mint">.</span> systems architect
<span class="p">~ $</span> <span class="cursor"></span></pre></div>
  </div>
</div>
""")

# =====================================================================================  02 CONTENTS (filled by build.py)
page("light", "Contents", "__TOC__")

# =====================================================================================  03 IDEA
page("bp", "Brand idea", f"""
<div class="g">
  <div style="grid-column:1/13">{eb("01 &nbsp;Brand idea")}</div>
  <div style="grid-column:1/11;margin-top:12mm">
    <h1 class="d-lg" style="font-size:66pt">Systems where data and security are <span class="grad" style="white-space:nowrap">non-negotiable.</span></h1>
  </div>
  <div style="grid-column:1/7;margin-top:11mm">
    <p class="lead">The whole brand in one sentence. Everything else in this book — the green, the full stop,
    the grid, the terminal — is a way of saying it without adjectives.</p>
  </div>
  <div style="grid-column:8/13;margin-top:11mm">
    <div class="lbl">Character</div>
    <p class="lead-s mt05" style="color:var(--text)">Calm, exact, quietly confident. Speaks like someone who has already shipped the thing. Humor in terminal-sized doses.</p>
  </div>
  <div style="grid-column:1/13;margin-top:15mm" class="rule"></div>
  {''.join(f'''<div style="grid-column:{1 + i * 3}/{4 + i * 3};margin-top:6mm;padding-right:4mm">
      <div class="row" style="gap:3mm">{icon(ic, "6mm", "var(--mint)")}<span class="lbl" style="color:var(--mint)">0{i + 1}</span></div>
      <h3 class="h3 mt1" style="color:var(--text)">{t}</h3>
      <p class="body muted mt05">{d}</p></div>''' for i, (ic, t, d) in enumerate([
      ("chart", "Facts over adjectives", "Numbers, protocols and dates carry the message. If a claim can’t be checked, it doesn’t go in."),
      ("done", "Done means done", "The full stop in the name is a promise: shipped, tested, running in production. Not a demo."),
      ("private", "Private by default", "Data and security are designed in from the schema up, not bolted on before launch."),
      ("edge", "Schema to edge", "One person owns the whole path: database, backend, infrastructure and interface."),
  ]))}
</div>""", toc="Brand idea", part="I · Foundation")

# =====================================================================================  04 ORIGINS
def origin(n, title, text, visual):
    return f"""<div style="grid-column:span 3;display:flex;flex-direction:column">
  <div class="tile" style="height:82mm">{visual}</div>
  <div class="lbl mt1">0{n}</div>
  <h3 class="h3" style="margin-top:1mm">{title}</h3>
  <p class="body muted mt05">{text}</p></div>"""

vis_green = f"""<div style="position:absolute;inset:0;background:{C['green']}"></div>
<div style="position:absolute;left:5mm;bottom:5mm;font:400 34pt/.86 var(--display);letter-spacing:.01em;color:{C['canvas']}">GREEN<span style="color:{C['canvas']}">.</span></div>
<div style="position:absolute;right:5mm;top:5mm;font:500 6pt/1 var(--mono);letter-spacing:.14em;color:{C['canvas']}">#1FAA72</div>"""
vis_dot = f"""<div style="position:absolute;inset:0;background:{C['canvas']}"></div>
<div style="position:absolute;left:50%;top:50%;width:22mm;height:22mm;margin:-11mm 0 0 -11mm;background:{C['mint']};box-shadow:0 0 18mm rgba(45,255,179,.35)"></div>
<div style="position:absolute;left:5mm;bottom:5mm;font:500 6pt/1 var(--mono);letter-spacing:.14em;color:var(--text2)">EXIT 0</div>"""
vis_bp = f"""<div class="bp strong" style="position:absolute;inset:0;background:{C['canvas']}"></div>
<svg viewBox="0 0 240 240" style="position:absolute;inset:6mm;width:calc(100% - 12mm);height:calc(100% - 12mm)">
 <g fill="none" stroke="#3fc48b" stroke-width="1.2"><rect x="20" y="24" width="80" height="44" rx="6"/><rect x="140" y="24" width="80" height="44" rx="6"/>
 <rect x="80" y="150" width="80" height="56" rx="6"/><path d="M60 68v40h120V68M120 108v42" stroke-dasharray="3 4"/></g>
 <g font-family="JetBrains Mono" font-size="10" fill="#84918b"><text x="30" y="50">edge</text><text x="150" y="50">api</text><text x="92" y="182">postgres</text></g>
 <rect x="117" y="105" width="6" height="6" fill="#2dffb3"/></svg>"""
vis_term = f"""<div style="position:absolute;inset:0;background:{C['surface']}"></div>
<pre style="position:absolute;left:5mm;top:6mm;margin:0;font:400 8pt/1.9 var(--mono);color:var(--text)"><span class="mint">~ $</span> whoami
albert green
<span class="mint">~ $</span> ls ~/systems
<span style="color:var(--text2)">6 in production</span>
<span class="mint">~ $</span> <span class="cursor"></span></pre>"""

page("light", "Brand idea", f"""
<div class="g">
  <div style="grid-column:1/7">{eb("01 &nbsp;Brand idea — where the image comes from")}
    <h2 class="h1 mt1">Four sources, one system.</h2></div>
  <div style="grid-column:8/13;align-self:end"><p class="body muted">Nothing in the identity is decoration for its own sake. Each element comes from the name or from the work itself.</p></div>
  <div style="grid-column:1/13;display:grid;grid-template-columns:repeat(12,1fr);column-gap:4mm;margin-top:10mm">
  {origin(1, "The green", "The surname is the color. Version 3 makes Albert Green the lead: evergreen, like systems that keep running long after launch.", vis_green)}
  {origin(2, "The full stop", "Every mark ends in a square mint full stop. The dot means done: the build passed, the system is live, the sentence is finished.", vis_dot)}
  {origin(3, "The blueprint", "A hairline grid of 64 px cells, borrowed from technical drawings. Architecture is drawn before it is built.", vis_bp)}
  {origin(4, "The terminal", "The engineer’s native environment. Mono type, prompts and plain output stand in for stock imagery and slogans.", vis_term)}
  </div>
</div>""")

# =====================================================================================  05 POSITIONING & SERVICES
services = [
    ("architecture", "System architecture", "Service boundaries, data models and the decisions that are expensive to change later."),
    ("server", "Backend at scale", "APIs and data pipelines for millions of requests a day."),
    ("cloud", "DevOps &amp; SRE", "Multi-server infrastructure, deploys, monitoring and on-call."),
    ("key", "Fintech &amp; Web3", "Exchange and payment flows where every number has to reconcile."),
    ("shield", "Security &amp; privacy", "Encryption by default, least privilege, privacy-first products."),
    ("automation", "AI &amp; automation", "Agents and automation wired into real systems, with human review."),
]
page("bp", "Brand idea", f"""
<div class="g fill" style="grid-template-rows:1fr">
  <div style="grid-column:1/6" class="col">
    {eb("01 &nbsp;Brand idea — positioning")}
    <h2 class="h1 mt2">Systems Architect &amp; <span style="white-space:nowrap">Full-Stack</span> Engineer, founder.</h2>
    <p class="lead mt2" style="color:var(--text)">Designs and builds complex systems — from the database schema to the edge.</p>
    <div class="rule" style="margin-top:auto"></div>
    <div class="row mt1" style="align-items:flex-end;gap:5mm">
      <div style="font:400 96pt/.8 var(--display)" class="grad-a">6</div>
      <p class="body muted" style="padding-bottom:1mm">systems in production, designed, built and run by one engineer — on a private multi-server cloud he also runs.</p>
    </div>
  </div>
  <div style="grid-column:7/13">
    <div class="lbl" style="margin-top:1mm">Services</div>
    <ul class="mt1">
    {''.join(f'''<li style="display:grid;grid-template-columns:9mm 46mm 1fr;align-items:start;padding:4.4mm 0;border-top:.2mm solid var(--hair)">
        {icon(ic, "5.4mm", "var(--green400)")}<span class="h4" style="color:var(--text);padding-top:.6mm">{t}</span><span class="body muted">{d}</span></li>''' for ic, t, d in services)}
      <li style="display:grid;grid-template-columns:9mm 46mm 1fr;align-items:start;padding:4.4mm 0;border-top:.2mm solid var(--hair);border-bottom:.2mm solid var(--hair)">
        {icon("done", "5.4mm", "var(--rose)")}<span class="h4" style="color:var(--text);padding-top:.6mm">Corporate identity &amp; brand books</span>
        <span class="body muted"><span class="chip new" style="margin-right:2mm">New</span>Identity systems built the way software is: tokens, specs, QA.</span></li>
    </ul>
  </div>
</div>""")

# =====================================================================================  06 NAME
rules = [
    ("Albert Green", "albert green · Albert green · A. Green · AlbertGreen"),
    ("Альберт Грин — in Russian copy", "Albert Grin · Альберт Green · Алберт Грин"),
    ("ALBERT GREEN. — only as the outlined logo file", "Caps and a full stop retyped in live text"),
    ("Albert Green, mid-sentence, no full stop", "“…built by Albert Green. and shipped”"),
    ("albertgreen.life — all lowercase", "AlbertGreen.Life · www.albertgreen.life in print"),
    ("The public name only", "Any legal name — in footers, metadata, commits or PDFs"),
]
page("light", "Name & signature", f"""
<div class="g">
  <div style="grid-column:1/7">{eb("02 &nbsp;Name &amp; signature")}
    <h2 class="h1 mt1">One name, written one way.</h2>
    <p class="body muted mt1" style="max-width:112mm">The brand is the person. There is no studio name and no alternative names: just Albert Green, spelled the same everywhere — in English, in Russian and in the logo.</p>
    <div class="mt3" style="display:grid;grid-template-columns:34mm 1fr;row-gap:9mm;align-items:center">
      <div class="lbl">Running text · EN</div><div style="font:600 30pt/1 var(--body);letter-spacing:-.01em">Albert Green</div>
      <div class="lbl">Running text · RU</div><div lang="ru" style="font:600 30pt/1 var(--body);letter-spacing:-.01em">Альберт Грин</div>
      <div class="lbl">Logo</div><div style="width:110mm">{logo("wordmark-horizontal-gradient-on-light")}</div>
      <div class="lbl">Monogram</div><div class="row" style="gap:5mm"><div style="width:18mm">{logo("monogram-gradient-on-dark")}</div>
        <span class="small" style="max-width:62mm">AG. — where the wordmark won’t fit: avatars, favicons, app icons.</span></div>
    </div>
  </div>
  <div style="grid-column:8/13">
    <div class="card on-dark" style="background:{C['canvas']};border:none;padding:6mm">
      <div class="lbl" style="color:var(--mint)">The full stop</div>
      <p class="h2 mt1" style="font-size:24pt">The dot means done<span class="mint">.</span></p>
      <p class="body muted mt05">A statement that compiles. The square mint full stop closes the wordmark and the monogram — and only them. In sentences the name never carries it.</p>
    </div>
    <table class="mt2">
      <tr><th style="width:50%">Write</th><th>Don’t write</th></tr>
      {''.join(f'<tr><td class="body" style="font-weight:500">{a}</td><td class="small">{b}</td></tr>' for a, b in rules)}
    </table>
  </div>
</div>""", toc="Name &amp; signature")

# =====================================================================================  07 SIGNATURE & PRODUCTS
products = [
    ("РОСИНДАСТРИ", "rosindustry.pro", "National B2B industrial platform. Registry of tens of millions of companies, updated daily.", "Since May 2025"),
    ("iNCRYPTO", "incrypto.me", "Crypto exchange platform.", "2026"),
    ("Phantom VPN", "phantom.top", "VPN service.", "2026"),
    ("phantom.guide", "phantom.guide", "Privacy-first Matrix messenger, end-to-end encrypted by default.", "2026"),
    ("Ghostmark", "ghostmark.pro", "Catches deleted YouTube and Twitch comments in real time.", "2026"),
    ("Private cloud", "multi-server", "The infrastructure every system above runs on.", "Running"),
]
page("bp", "Name & signature", f"""
<div class="g">
  <div style="grid-column:1/6" class="col">
    {eb("02 &nbsp;Name &amp; signature — next to products")}
    <h2 class="h1 mt1">Products lead. The name signs.</h2>
    <p class="body muted mt1">Each product keeps its own identity. Albert Green appears once, quietly, as the maker’s signature — never merged into a product logo.</p>
    <ol class="mt2 stack" style="gap:3mm">
      {''.join(f'<li style="display:grid;grid-template-columns:7mm 1fr" class="body"><span class="mono mint">0{i + 1}</span><span>{t}</span></li>' for i, t in enumerate([
        "The product’s own mark always leads the page.",
        "The signature lives in the footer, links to albertgreen.life and uses the product’s palette.",
        "Never lock the AG. monogram to a product logo.",
        "In case studies: “Product — designed, built and run by Albert Green.”"]))}
    </ol>
    <div class="mt3">
      <div class="lbl">The footer line, on every site he builds</div>
      <div class="mt1" style="display:grid;grid-template-columns:1fr 1fr;gap:3mm">
        <div style="padding:4mm;border:.25mm solid var(--line);border-radius:2mm;font:400 7.4pt/1 var(--body);color:var(--text2);white-space:nowrap">{CREATED}</div>
        <div style="padding:4mm;border-radius:2mm;background:#fff;font:400 7.4pt/1 var(--body);color:{C['ink600']};white-space:nowrap">Created with {heart(C['rose700'])} by Albert Green</div>
      </div>
    </div>
  </div>
  <div style="grid-column:7/13;display:grid;grid-template-columns:1fr 1fr;gap:4mm;align-content:start;margin-top:1mm">
    {''.join(f'''<div class="card" style="padding:4.4mm;display:flex;flex-direction:column;height:52mm">
      <div class="row" style="justify-content:space-between"><span class="lbl">{dom}</span><span class="lbl" style="color:var(--green400)">{yr}</span></div>
      <div style="font:600 13pt/1.1 var(--body);margin-top:3.2mm;color:var(--text)">{n}</div>
      <p class="small mt05" style="flex:1">{d}</p>
      <div style="border-top:.2mm solid var(--hair);padding-top:2.4mm;font:400 6.2pt/1 var(--body);color:var(--text2)">{CREATED}</div></div>''' for n, dom, d, yr in products)}
  </div>
</div>""")

# =====================================================================================  08 WORDMARK CONSTRUCTION
boxes = glyph_boxes(WM_H[1][0])
guides = ""
for b in boxes:
    guides += f'<line x1="{b[0]}" y1="-150" x2="{b[0]}" y2="850" stroke="#3fc48b" stroke-opacity=".35" stroke-width="3" stroke-dasharray="10 12"/>'
    guides += f'<line x1="{b[2]}" y1="-150" x2="{b[2]}" y2="850" stroke="#3fc48b" stroke-opacity=".35" stroke-width="3" stroke-dasharray="10 12"/>'
ws = round(boxes[6][0] - boxes[5][2])
dot_gap = round(4485 - boxes[-1][2])
construct = f"""<svg viewBox="-120 -330 4830 1420" style="width:100%" aria-hidden="true">
 <g stroke="#3fc48b" stroke-width="3">
  <line x1="-120" y1="0" x2="4710" y2="0" stroke-opacity=".7"/><line x1="-120" y1="700" x2="4710" y2="700" stroke-opacity=".7"/>
  <line x1="-120" y1="594" x2="4710" y2="594" stroke-opacity=".3" stroke-dasharray="10 12"/>
  <line x1="-120" y1="-10" x2="4710" y2="-10" stroke-opacity=".25"/><line x1="-120" y1="710" x2="4710" y2="710" stroke-opacity=".25"/>
 </g>
 {guides}
 <path fill="#e4ece8" d="{WM_H[1][0]}"/>
 <path fill="#2dffb3" d="{WM_H[1][1]}"/>
 <rect x="4485" y="594" width="106" height="106" fill="none" stroke="#2dffb3" stroke-width="4"/>
  <g font-family="JetBrains Mono" font-size="44" fill="#84918b" letter-spacing="2">
  <text x="-120" y="-40">CAP LINE · 0</text><text x="-120" y="780">BASELINE · 700 U</text>
  <text x="2290" y="-160" fill="#2dffb3">WORD SPACE {ws} U</text>
  <text x="4100" y="-160" fill="#2dffb3">DOT 106 × 106 U</text>
  <text x="2505" y="800">G OVERSHOOTS 10 U</text>
  <text x="4060" y="880" fill="#84918b">DOT GAP {dot_gap} U</text>
 </g>
 <g stroke="#2dffb3" stroke-width="3"><line x1="2290" y1="-120" x2="2505" y2="-120"/><line x1="2290" y1="-140" x2="2290" y2="-100"/><line x1="2505" y1="-140" x2="2505" y2="-100"/></g>
</svg>"""
page("bp strong", "Mark", f"""
<div class="g">
  <div style="grid-column:1/8">{eb("03 &nbsp;Mark — wordmark construction")}
    <h2 class="h1 mt1">Bebas Neue, outlined. Ends in a square.</h2></div>
  <div style="grid-column:9/13;align-self:end"><p class="body muted">Measured in font units: the cap height is 700 u. Every distance below is a fraction of it, so the mark scales without a single re-drawn curve.</p></div>
  <div style="grid-column:1/13;margin-top:12mm">{construct}</div>
  <div style="grid-column:1/13;margin-top:8mm;display:grid;grid-template-columns:repeat(4,1fr);column-gap:4mm">
    {''.join(f'<div style="border-top:.2mm solid var(--hair);padding-top:3mm"><div class="h4" style="color:var(--text)">{t}</div><p class="small mt05">{d}</p></div>' for t, d in [
      ("Outlined, never typed", "Glyphs are converted to paths from the self-hosted Bebas Neue and kerned with HarfBuzz. The logo renders the same with no fonts installed."),
      ("The dot is a module", f"The full stop is 106 u square, 0.15 of the cap height, sitting on the baseline. The word space is {ws} u — two dots."),
      ("Honest optics", "The round G overshoots cap line and baseline by 10 u, so it reads as the same height as the flat letters."),
      ("Two lines, same parts", "The stacked version breaks after ALBERT. The second line starts 860 u below the first: a 160 u gap, under a quarter of the cap height."),
    ])}
  </div>
</div>""", toc="Mark", part="II · Marks")

# =====================================================================================  09 MONOGRAM CONSTRUCTION
mono_c = f"""<svg viewBox="-14 -14 92 92" style="width:100%" aria-hidden="true">
 <g stroke="#10744d" stroke-width=".18" stroke-opacity=".5">{''.join(f'<line x1="{i * 4}" y1="-6" x2="{i * 4}" y2="70"/><line x1="-6" y1="{i * 4}" x2="70" y2="{i * 4}"/>' for i in range(17))}</g>
 <rect width="64" height="64" rx="14" fill="#07100c"/>
 <rect x="1" y="1" width="62" height="62" rx="13" fill="none" stroke="#3fc48b" stroke-opacity=".7" stroke-width="2"/>
 {monogram(fill="#e4ece8", dot="#2dffb3", style="", cls="lg").replace('<svg class="lg" viewBox="0 0 64 64" style="" aria-hidden="true">', '<g>').replace('</svg>', '</g>')}
 <g fill="none" stroke="#2dffb3" stroke-width=".35">
  <rect x="11.96" y="17.07" width="40.08" height="30.86" stroke-dasharray="1 1"/>
  <circle cx="14" cy="14" r="14" stroke-opacity=".8"/>
  <line x1="32" y1="-8" x2="32" y2="72" stroke-opacity=".5"/><line x1="-8" y1="32" x2="72" y2="32" stroke-opacity=".5"/>
 </g>
 <g font-family="JetBrains Mono" font-size="2" fill="#46534d" letter-spacing=".15">
  <text x="0" y="-5">64 × 64 PLATE · INK 875</text><text x="0" y="74">R = 14 (22 %) · STROKE 2 · GREEN 400 @ 70 %</text>
  <text x="66" y="16">40 × 30</text><text x="66" y="19">GLYPH</text><text x="66" y="22">BLOCK</text>
  <text x="-12" y="31">12</text><text x="76" y="31" text-anchor="end">12</text>
 </g>
</svg>"""
page("light", "Mark", f"""
<div class="g">
  <div style="grid-column:1/6" class="col">
    {eb("03 &nbsp;Mark — monogram")}
    <h2 class="h1 mt1">AG. on a plate.</h2>
    <p class="body muted mt1">The monogram is the wordmark’s initials with the same full stop, centered on a 64-unit plate. The plate makes it work on any background, including photos and busy color.</p>
    <table class="mt2">
      <tr><th>Part</th><th>Value</th></tr>
      <tr><td class="body">Plate</td><td class="mono">64 × 64 · ink.875 #07100c</td></tr>
      <tr><td class="body">Corner radius</td><td class="mono">22 % of side · 14 on 64</td></tr>
      <tr><td class="body">Stroke</td><td class="mono">2 px inside · #3fc48b at 70 %</td></tr>
      <tr><td class="body">Glyph block</td><td class="mono">40 × 30 · 12 side margins</td></tr>
      <tr><td class="body">Full stop</td><td class="mono">mint.500 #2dffb3</td></tr>
      <tr><td class="body">16 px favicon</td><td class="mono">AG, no dot, larger glyphs</td></tr>
    </table>
    <div class="row mt3" style="align-items:flex-end;gap:6mm">
      <div style="width:25.4mm">{logo("monogram-gradient-on-dark")}</div>
      <div style="width:12.7mm">{logo("monogram-gradient-on-dark")}</div>
      <div style="width:8.47mm">{logo("monogram-gradient-on-dark")}</div>
      <div style="width:4.23mm">{logo("favicon-16")}</div>
      <span class="lbl" style="margin-left:auto;white-space:nowrap">96 · 48 · 32 · 16 px</span>
    </div>
  </div>
  <div style="grid-column:6/11">{mono_c}</div>
  <div style="grid-column:11/13" class="col">
    <div class="lbl">16 px master</div>
    <div class="mt1" style="position:relative;width:100%;aspect-ratio:1">
      {logo("favicon-16", style="position:absolute;inset:0;width:100%;height:100%;image-rendering:pixelated")}
      <svg viewBox="0 0 16 16" style="position:absolute;inset:0;width:100%;height:100%">{''.join(f'<line x1="{i}" y1="0" x2="{i}" y2="16" stroke="#2dffb3" stroke-opacity=".25" stroke-width=".04"/><line x1="0" y1="{i}" x2="16" y2="{i}" stroke="#2dffb3" stroke-opacity=".25" stroke-width=".04"/>' for i in range(1, 16))}</svg>
    </div>
    <p class="small mt1">At 16 px the dot turns into noise, so it is the one place the dot may be dropped. Everything from 32 px up uses AG.</p>
  </div>
</div>""")

# =====================================================================================  10 LOGO LOCKUPS
def ltile(content, bg, h, label, use, pad="10mm", col="", border=""):
    return f"""<div style="{col}">
  <div class="tile" style="background:{bg};height:{h}mm;display:grid;place-items:center;padding:{pad};{border}">{content}</div>
  <div class="row mt05" style="justify-content:space-between;gap:3mm"><span class="h4" style="color:inherit;font-size:8pt">{label}</span><span class="small" style="text-align:right">{use}</span></div></div>"""

page("", "Logo", f"""
<div class="g">
  <div style="grid-column:1/8">{eb("04 &nbsp;Logo — the family")}<h2 class="h1 mt1">Four marks. Pick by space.</h2></div>
  <div style="grid-column:9/13;align-self:end"><p class="body muted">Horizontal is the default. Stacked for square and narrow spaces, the monogram below the wordmark’s minimum size, the favicon only at 16 px.</p></div>
  <div style="grid-column:1/13;display:grid;grid-template-columns:repeat(12,1fr);column-gap:4mm;row-gap:5mm;margin-top:8mm">
    {ltile(f'<div style="width:150mm">{logo("wordmark-horizontal-gradient-on-dark")}</div>', C['surface'], 64, "Horizontal wordmark", "Default · headers, documents, slides", col="grid-column:1/9", border="border:.25mm solid var(--line)")}
    {ltile(f'<div style="width:52mm">{logo("wordmark-stacked-gradient-on-dark")}</div>', C['surface'], 64, "Stacked", "Profiles, posters, square frames", col="grid-column:9/13", border="border:.25mm solid var(--line)")}
    {ltile(f'<div style="width:24mm">{logo("monogram-gradient-on-dark")}</div>', C['surface'], 50, "Monogram AG.", "Avatars, app icons", col="grid-column:1/4", border="border:.25mm solid var(--line)")}
    {ltile(f'<div style="width:9mm">{logo("favicon-16")}</div>', C['surface'], 50, "Favicon AG", "16 px only", col="grid-column:4/6", border="border:.25mm solid var(--line)")}
    {ltile(f'<div style="width:64mm">{logo("wordmark-horizontal-gradient-on-light")}</div>', '#ffffff', 50, "On light", "Green 800 to 600, green 700 dot", col="grid-column:6/10")}
    {ltile(f'<div style="width:30mm">{logo("wordmark-stacked-gradient-on-light")}</div>', C['paper2'], 50, "Stacked on light", "Paper, print", col="grid-column:10/13")}
  </div>
</div>""", toc="Logo")

# =====================================================================================  11 CLEAR SPACE & MIN SIZE
cs_wm = f"""<svg viewBox="-260 -270 5100 1240" style="width:100%" aria-hidden="true">
 <rect x="-200" y="-212" width="5003" height="1124" fill="#10744d" fill-opacity=".06" stroke="#10744d" stroke-width="5" stroke-dasharray="20 16"/>
 <rect x="12" y="0" width="4579" height="700" fill="none" stroke="#10744d" stroke-opacity=".35" stroke-width="4"/>
 <path fill="#0c5c3d" d="{WM_H[1][0]}"/><path fill="#10744d" d="{WM_H[1][1]}"/>
 {''.join(f'<rect x="{x}" y="{y}" width="106" height="106" fill="#2dffb3" stroke="#10744d" stroke-width="3"/>' for x, y in [(-200, -212), (-200, -106), (4591, 806), (4697, 806)])}
</svg>"""
cs_mono = f"""<svg viewBox="-34 -34 132 132" style="width:100%" aria-hidden="true">
 <rect x="-28" y="-28" width="120" height="120" fill="#10744d" fill-opacity=".06" stroke="#10744d" stroke-width=".7" stroke-dasharray="3 2.4"/>
 {logo("monogram-gradient-on-dark").replace('<svg class="lg" style=""', '<svg x="0" y="0" width="64" height="64"')}
 <rect x="-28" y="-28" width="14" height="14" fill="#2dffb3" stroke="#10744d" stroke-width=".5"/><rect x="-14" y="-28" width="14" height="14" fill="#2dffb3" stroke="#10744d" stroke-width=".5"/>
</svg>"""
minsz = [("Wordmark, horizontal", "96 px", "25 mm", f'<div style="width:25mm">{logo("wordmark-horizontal-gradient-on-light")}</div>'),
         ("Wordmark, stacked", "64 px", "18 mm", f'<div style="width:18mm">{logo("wordmark-stacked-gradient-on-light")}</div>'),
         ("Monogram AG.", "24 px · 32 recommended", "8 mm", f'<div style="width:8mm">{logo("monogram-gradient-on-dark")}</div>'),
         ("Favicon AG", "16 px", "—", f'<div style="width:4.23mm">{logo("favicon-16")}</div>')]
page("light", "Clear space", f"""
<div class="g">
  <div style="grid-column:1/7">{eb("05 &nbsp;Clear space &amp; minimum size")}<h2 class="h1 mt1">Two dots of air.</h2></div>
  <div style="grid-column:8/13;align-self:end"><p class="body muted">The clear zone is two dot-heights on every side, measured from the outline. Nothing enters it: no text, no edges, no other logos.</p></div>
  <div style="grid-column:1/9;margin-top:10mm">{cs_wm}<p class="small" style="margin-top:2mm">Wordmark: two dot-heights = 212 units = 0.3 of the cap height.</p></div>
  <div style="grid-column:10/13;margin-top:6mm">{cs_mono}<p class="small" style="text-align:center">Monogram: two dot-heights = 28 units on a 64 plate.</p></div>
  <div style="grid-column:1/13;margin-top:8mm">
    <table>
      <tr><th style="width:26%">Mark</th><th style="width:22%">Screen minimum</th><th style="width:16%">Print minimum</th><th>Actual size in print</th></tr>
      {''.join(f'<tr><td class="body" style="font-weight:500">{a}</td><td class="mono">{b}</td><td class="mono">{c}</td><td style="height:12mm">{d}</td></tr>' for a, b, c, d in minsz)}
    </table>
    <p class="small mt1">Below the minimum, switch to the next smaller mark rather than shrinking further.</p>
  </div>
</div>""", toc="Clear space")

# =====================================================================================  12 COLOR VERSIONS
foil_defs = """<defs><linearGradient id="foilM" x1="0" y1="0" x2="1" y2=".35">
<stop offset="0" stop-color="#0aa874"/><stop offset=".25" stop-color="#9cffd9"/><stop offset=".42" stop-color="#eafff7"/>
<stop offset=".58" stop-color="#2dffb3"/><stop offset=".8" stop-color="#14d995"/><stop offset="1" stop-color="#6dffc8"/></linearGradient></defs>"""
busy = ("repeating-linear-gradient(115deg,#0c5c3d 0 7mm,#1faa72 7mm 9mm,#04281b 9mm 15mm,#3fc48b 15mm 16mm),"
        "radial-gradient(60mm 40mm at 30% 30%,#2dffb3,transparent)")
vers = [
    ("Signature gradient", "Primary · deep forest backgrounds", C['surface'], f'<div style="width:46mm">{logo("wordmark-horizontal-gradient-on-dark")}</div>', "border:.25mm solid var(--line2)"),
    ("On-light gradient", "Paper and white UI", "#ffffff", f'<div style="width:46mm">{logo("wordmark-horizontal-gradient-on-light")}</div>', "border:.25mm solid " + C['ink200']),
    ("Ink on Albert Green", f"{cr(C['canvas'], C['green'])} · never white ({cr('#ffffff', C['green'])})", C['green'], f'<div style="width:46mm">{wm(C["canvas"])}</div>', ""),
    ("Mono white", "Dark photos, video, single-ink", C['green900'], f'<div style="width:46mm">{wm("#ffffff")}</div>', ""),
    ("Mono ink", "Fax, laser, one-color print", C['paper2'], f'<div style="width:46mm">{wm(C["ink"])}</div>', "border:.25mm solid " + C['ink200']),
    ("Monogram on imagery", "Busy fields get the plate", busy, f'<div style="width:20mm">{logo("monogram-gradient-on-dark")}</div>', ""),
    ("Mint foil", "Hot foil on black board", "#050807", f'<div style="width:46mm">{wm("url(#foilM)", extra=foil_defs)}</div>', "border:.25mm solid var(--line2)"),
    ("Blind emboss", "Uncoated cotton paper, no ink", "#f2f1ec", f'<div style="width:46mm;filter:drop-shadow(-.25mm -.25mm 0 rgba(255,255,255,.95)) drop-shadow(.3mm .35mm .25mm rgba(0,0,0,.22))">{wm("#f2f1ec")}</div>', ""),
]
page("", "Color versions", f"""
<div class="g">
  <div style="grid-column:1/8">{eb("06 &nbsp;Color versions")}<h2 class="h1 mt1">Choose by background, not by taste.</h2></div>
  <div style="grid-column:9/13;align-self:end"><p class="body muted">The signature gradient starts at white, so it needs a dark field. Single-ink processes get a single color. On Albert Green itself the mark is ink — white fails contrast.</p></div>
  <div style="grid-column:1/13;display:grid;grid-template-columns:repeat(4,1fr);gap:5mm 4mm;margin-top:8mm">
  {''.join(f'''<div><div class="tile" style="background:{bg};height:50mm;display:grid;place-items:center;{bd}">{c}</div>
     <div class="h4 mt05" style="color:var(--text);font-size:8pt">{t}</div><div class="small">{u}</div></div>''' for t, u, bg, c, bd in vers)}
  </div>
</div>""", toc="Color versions")

# =====================================================================================  13 MISUSE
BAD_DOT = logo("wordmark-horizontal-gradient-on-dark").replace('fill="#2dffb3"', 'fill="#ff6b9d"')
mis = [
    ("Don’t stretch or squash", f'<div style="width:42mm;transform:scaleX(1.35) scaleY(.75)">{logo("wordmark-horizontal-gradient-on-light")}</div>', "#fff"),
    ("Don’t drop the full stop", f'<div style="width:46mm">{wm(C["green800"], dot="transparent")}</div>', "#fff"),
    ("Don’t use the signature gradient on light", f'<div style="width:46mm">{logo("wordmark-horizontal-gradient-on-dark")}</div>', "#fff"),
    ("Don’t retype the name", f'<div style="font:300 22pt/1 var(--body);color:{C["green700"]};letter-spacing:-.01em">albert green.</div>', "#fff"),
    ("Don’t recolor the dot", f'<div style="width:46mm">{BAD_DOT}</div>', C['canvas']),
    (f"Don’t set white on Albert Green — {cr('#ffffff', C['green'])}", f'<div style="width:46mm">{wm("#ffffff")}</div>', C['green']),
]
page("light", "Misuse", f"""
<div class="g">
  <div style="grid-column:1/8">{eb("07 &nbsp;Misuse")}<h2 class="h1 mt1">Six ways to break it.</h2></div>
  <div style="grid-column:9/13;align-self:end"><p class="body muted">Use the outlined files as they are. If a layout seems to need one of these, the layout is wrong, not the mark.</p></div>
  <div style="grid-column:1/13;display:grid;grid-template-columns:repeat(3,1fr);gap:6mm 4mm;margin-top:8mm">
  {''.join(f'''<div><div class="tile" style="background:{bg};height:54mm;display:grid;place-items:center;border:.25mm solid {C['ink200']}">{c}
     <div style="position:absolute;inset:0;background:linear-gradient(to top right,transparent calc(50% - .3mm),{C['danger700']} calc(50% - .3mm),{C['danger700']} calc(50% + .3mm),transparent calc(50% + .3mm));opacity:.75"></div></div>
     <div class="row mt05" style="gap:2.4mm">{cross(C['danger700'], "4.2mm")}<span class="h4" style="font-size:8pt">{t}</span></div></div>''' for t, c, bg in mis)}
  </div>
</div>""", toc="Misuse")

# =====================================================================================  14 PALETTE
PANTONE = {"canvas": "Black 6 C", "green": "3405 C", "mint": "3385 C · screen only", "text": "Cool Gray 1 C",
           "rose": "190 C", "cyan": "306 C", "green700": "7727 C"}
core = [
    ("canvas", "ink.950", "Deep forest", "Canvas. Most of every dark surface."),
    ("green", "green.500", "Albert Green", "The lead color. Fields, nodes, borders of controls."),
    ("mint", "mint.500", "Signature Mint", "The full stop, eyebrows, signals, the primary button on dark."),
    ("text", "ink.100", "Ink 100", "Text on dark. Never pure white for long copy."),
    ("green700", "green.700", "Green 700", "On light: buttons, links and the dot."),
    ("rose", "rose.500", "Accent Rose", "Emphasis and the ♥ only. Never a surface."),
    ("cyan", "cyan.500", "Signal Cyan", "Info callouts and data visualization only."),
]
page("", "Palette", f"""
<div class="g">
  <div style="grid-column:1/8">{eb("08 &nbsp;Palette")}<h2 class="h1 mt1">Deep forest, Albert Green, a mint signal.</h2></div>
  <div style="grid-column:9/13;align-self:end"><p class="body muted">Seven core colors from the token file. CMYK is a naive conversion and Pantone the nearest match — both approximate; proof against a physical swatch book before print.</p></div>
  <div style="grid-column:1/13;display:grid;grid-template-columns:repeat(7,1fr);gap:3mm;margin-top:8mm">
  {''.join(f'''<div class="col">
     <div class="sw" style="height:66mm;background:{C[k]};{'border:.25mm solid var(--line2);' if k == 'canvas' else ''}padding:3.5mm;display:flex;flex-direction:column;justify-content:space-between;color:{best_ink(C[k])}">
       <span style="font:500 5.6pt/1 var(--mono);letter-spacing:.14em">{tok.upper()}</span>
       <span style="font:400 17pt/.95 var(--display);letter-spacing:.03em">{name.upper()}</span></div>
     <div class="sw-meta mt1" style="color:var(--text)"><b>{C[k].upper()}</b><br>RGB {hexrgb(C[k])}<br>CMYK {" ".join(map(str, cmyk(C[k])))}<br><span class="muted">Pantone approx.</span> {PANTONE[k]}</div>
     <p class="small mt05">{role.replace("♥", heart(size=".8em"))}</p></div>''' for k, tok, name, role in core)}
  </div>
</div>""", toc="Palette", part="III · Color")

# =====================================================================================  15 SCALES
ramps = [("ink", "Ink — neutrals from paper to deep forest"), ("green", "Green — the lead"), ("mint", "Mint — signals"),
         ("rose", "Rose — emphasis"), ("cyan", "Cyan — info &amp; data viz")]
def ramp_row(name, title):
    steps = scale(name)
    if name == "ink":
        steps = steps + [("text", C["ink"])]
    cells = ''.join(f'''<div style="flex:1;min-width:0"><div style="height:15mm;background:{h};border-radius:1mm;{'box-shadow:inset 0 0 0 .25mm ' + C['ink200'] + ';' if contrast(h, '#ffffff') < 1.15 else ''}"></div>
        <div style="font:500 5.2pt/1.35 var(--mono);margin-top:1.2mm;color:{C['ink']}">{s}</div><div style="font:400 4.8pt/1.35 var(--mono);color:{C['ink600']}">{h[1:].upper()}</div></div>''' for s, h in steps)
    return f'<div style="margin-top:5mm"><div class="lbl" style="margin-bottom:2mm">{title}</div><div style="display:flex;gap:1.4mm">{cells}</div></div>'
page("light", "Palette", f"""
<div class="g">
  <div style="grid-column:1/7">{eb("08 &nbsp;Palette — full scales")}<h2 class="h1 mt1">Every step is a token.</h2></div>
  <div style="grid-column:8/13;align-self:end"><p class="body muted">Read straight from tokens/primitive/color.tokens.json. Designers pick steps, never new hex values. Semantic tokens map them to roles per theme.</p></div>
  <div style="grid-column:1/13;margin-top:1mm">{''.join(ramp_row(n, t) for n, t in ramps)}</div>
</div>""")

# =====================================================================================  16 PROPORTIONS & GRADIENTS
props = [("Deep forest &amp; surfaces", 62, C['canvas'], "ink 950 · 900 · 850"), ("Ink 100 text", 12, C['text'], "ink.100"),
         ("Secondary ink", 8, C['text2'], "ink.400"), ("Albert Green", 10, C['green'], "green.500"),
         ("Mint", 5, C['mint'], "mint.500"), ("Rose", 2, C['rose'], "rose.500"), ("Cyan", 1, C['cyan'], "cyan.500")]
grads = [("Signature", "120° · white, #D4FFEC, mint, green. Wordmark and hero name, dark only.", GRAD['signature']),
         ("On light", "120° · green 800 to green 600. The wordmark on paper.", GRAD['onlight']),
         ("Accent bar", "90° · mint to green. E-mail banner rule, progress, card top edge.", GRAD['bar']),
         ("Highlight", "135° · mint 400 to green 400. Highlighted words, stat numbers.", GRAD['accent'])]
page("bp", "Color proportions", f"""
<div class="g">
  <div style="grid-column:1/8">{eb("09 &nbsp;Color proportions")}<h2 class="h1 mt1">Mostly dark. Green leads. Mint signs.</h2></div>
  <div style="grid-column:9/13;align-self:end"><p class="body muted">Approximate share of a typical page. Mint and rose work because they are rare: one signal, one human touch.</p></div>
  <div style="grid-column:1/13;margin-top:9mm;display:flex;height:30mm;border-radius:2.5mm;overflow:hidden;border:.25mm solid var(--line2)">
    {''.join(f'<div style="flex:{v};background:{c}"></div>' for _, v, c, _ in props)}
  </div>
  <div style="grid-column:1/13;display:grid;grid-template-columns:repeat(7,1fr);gap:4mm;margin-top:4mm">
    {''.join(f'<div style="border-top:.8mm solid {c};padding-top:2.4mm"><div style="font:400 17pt/1 var(--display);color:var(--text)">{v}%</div><div class="small">{n}</div><div style="font:400 5.4pt/1.4 var(--mono);color:var(--text2)">{t}</div></div>' for n, v, c, t in props)}
  </div>
  <div style="grid-column:1/13;margin-top:10mm" class="lbl">Gradients</div>
  <div style="grid-column:1/13;display:grid;grid-template-columns:repeat(4,1fr);gap:4mm;margin-top:3mm">
    {''.join(f'<div><div style="height:32mm;border-radius:2.5mm;background:{g}"></div><div class="h4 mt05" style="color:var(--text)">{t}</div><p class="small">{d}</p></div>' for t, d, g in grads)}
  </div>
</div>""", toc="Color proportions")

# =====================================================================================  17 DARK & LIGHT THEMES
def ui_panel(theme):
    s = lambda p: sem(theme, p)
    dark = theme == "dark"
    bg = s("color.bg.canvas")
    card = over(s("color.bg.card"), bg) if dark else s("color.bg.surface")
    tag = lambda t: f'<span style="font:400 5pt/1 var(--mono);color:{s("color.text.secondary")};margin-left:2mm;letter-spacing:.04em">{t}</span>'
    return f"""<div style="background:{bg};border-radius:3mm;padding:7mm;height:100%;{'border:.25mm solid ' + C['ink200'] if not dark else ''}">
  <div class="row" style="justify-content:space-between"><div style="width:36mm">{logo("wordmark-horizontal-gradient-on-dark" if dark else "wordmark-horizontal-gradient-on-light")}</div>
    <span style="font:500 5.6pt/1 var(--mono);letter-spacing:.14em;color:{s('color.text.secondary')}">{theme.upper()} THEME</span></div>
  <div style="margin-top:7mm;display:flex;align-items:center;gap:3mm;font:500 6pt/1 var(--mono);letter-spacing:.32em;color:{s('color.text.signal')}"><span style="width:8mm;height:.3mm;background:currentColor"></span>~/CAPABILITIES</div>
  {tag("text.signal")}
  <div style="font:400 24pt/1 var(--display);letter-spacing:.03em;color:{s('color.text.primary')};margin-top:2.5mm">BACKEND AT SCALE</div>
  <p style="font:400 8pt/1.55 var(--body);color:{s('color.text.primary')};margin-top:2mm">APIs and data pipelines for heavy daily traffic. {tag("text.primary")}</p>
  <p style="font:400 7.4pt/1.5 var(--body);color:{s('color.text.secondary')};margin-top:1mm">Supporting copy and descriptions. {tag("text.secondary")}</p>
  <p style="font:400 7.4pt/1.5 var(--body);margin-top:1mm"><span style="color:{s('color.text.link')};text-decoration:underline;text-underline-offset:.6mm">Read the case study</span> {tag("text.link")} &nbsp; <span style="color:{s('color.text.emphasis')}">non-negotiable</span> {tag("text.emphasis")}</p>
  <div class="row" style="margin-top:5mm;gap:3mm">
    <span class="btn" style="background:{s('color.action.primary.bg')};color:{s('color.text.on-action')}">Book a consultation</span>
    <span class="btn" style="border:.3mm solid {s('color.border.strong')};color:{s('color.text.primary')}">See the work</span>
  </div>
  <div style="margin-top:5mm;background:{card};border:.25mm solid {s('color.border.subtle') if dark else C['ink200']};border-radius:2.5mm;overflow:hidden">
    <div style="height:.9mm;background:{GRAD['bar']}"></div>
    <div style="padding:3.5mm 4mm;display:flex;justify-content:space-between;align-items:center">
      <div><div style="font:600 8pt/1.2 var(--body);color:{s('color.text.primary')}">Card · bg.card</div><div style="font:400 6.6pt/1.4 var(--body);color:{s('color.text.secondary')}">Accent bar on the top edge</div></div>
      <span style="display:inline-flex;align-items:center;gap:1.4mm;font:500 5.6pt/1 var(--mono);letter-spacing:.14em;color:{s('color.status.online')}"><i style="width:1.6mm;height:1.6mm;border-radius:50%;background:{s('color.status.online')};display:block"></i>ONLINE</span>
    </div></div>
  <div style="margin-top:4mm;border:.3mm solid {s('color.border.control')};border-radius:1.6mm;padding:2.4mm 3mm;font:400 7pt/1 var(--body);color:{s('color.text.secondary')};box-shadow:0 0 0 .5mm {bg},0 0 0 .9mm {s('color.border.focus')}">you@company.com <span style="float:right;font:400 5pt/1.4 var(--mono)">border.control + focus</span></div>
</div>"""
page("light", "Dark theme", f"""
<div class="g">
  <div style="grid-column:1/7">{eb("10 &nbsp;Dark theme · light theme")}<h2 class="h1 mt1">Dark-first, light-ready.</h2></div>
  <div style="grid-column:8/13;align-self:end"><p class="body muted">Same components, two semantic token sets. Dark is the default everywhere; light exists for paper, documents and readers who ask for it.</p></div>
  <div style="grid-column:1/7;margin-top:7mm;height:118mm">{ui_panel("dark")}</div>
  <div style="grid-column:7/13;margin-top:7mm;height:118mm">{ui_panel("light")}</div>
</div>""", toc="Dark theme")

# =====================================================================================  18 ACCESSIBILITY
card_dark = over(sem("dark", "color.bg.card"), C['canvas'])
pairs_d = [("Ink 100 / canvas", C['text'], C['canvas'], "Body, headings"),
           ("Ink 100 / card", C['text'], card_dark, "Text in cards"),
           ("Ink 400 / canvas", C['text2'], C['canvas'], "Secondary copy"),
           ("Ink 400 / raised", C['text2'], C['raised'], "Secondary on code"),
           ("Ink 500 / canvas", C['text3'], C['canvas'], "Captions"),
           ("Mint 500 / canvas", C['mint'], C['canvas'], "Signals, eyebrows"),
           ("Mint 300 / canvas", C['mint300'], C['canvas'], "Links"),
           ("Green 500 / canvas", C['green'], C['canvas'], "Controls, large type"),
           ("Rose 500 / canvas", C['rose'], C['canvas'], "Emphasis"),
           ("Cyan 500 / canvas", C['cyan'], C['canvas'], "Data viz, info"),
           ("Canvas / mint 500", C['canvas'], C['mint'], "Primary button")]
pairs_l = [("Ink / white", C['ink'], "#ffffff", "Body, headings"),
           ("Ink 600 / white", C['ink600'], "#ffffff", "Secondary copy"),
           ("Ink 600 / ink 25", C['ink600'], C['paper2'], "Secondary on surface"),
           ("Green 700 / white", C['green700'], "#ffffff", "Links, the dot"),
           ("Green 800 / white", C['green800'], "#ffffff", "Eyebrows"),
           ("Rose 700 / white", C['rose700'], "#ffffff", "Emphasis"),
           ("Mint 800 / white", C['mint800'], "#ffffff", "Success"),
           ("White / green 700", "#ffffff", C['green700'], "Primary button"),
           ("Canvas / green 500", C['canvas'], C['green'], "Type on Albert Green"),
           ("Green 500 / white", C['green'], "#ffffff", "Decoration only"),
           ("White / green 500", "#ffffff", C['green'], "Never")]
def badge(ok, txt):
    col = C['green700'] if ok else C['danger700']
    return f'<span style="font:600 5.6pt/1 var(--mono);letter-spacing:.08em;color:{col}">{txt}</span>'
def ctable(rows):
    out = '<table><tr><th style="width:9mm"></th><th>Pair</th><th>Ratio</th><th>Text 4.5</th><th>Large / UI 3</th><th>Use</th></tr>'
    for name, fg, bg, use in rows:
        v = contrast(fg, bg)
        out += (f'<tr><td><div style="width:7mm;height:5.4mm;border-radius:1mm;background:{bg};color:{fg};font:600 7pt/5.4mm var(--body);text-align:center;box-shadow:inset 0 0 0 .2mm {C["ink200"]}">Aa</div></td>'
                f'<td class="body" style="font-size:7.6pt">{name}</td><td class="mono" style="font-weight:700">{cr(fg, bg)}</td>'
                f'<td>{badge(v >= 4.5, "PASS" if v >= 4.5 else "FAIL")}</td><td>{badge(v >= 3, "PASS" if v >= 3 else "FAIL")}</td><td class="small">{use}</td></tr>')
    return out + "</table>"
page("light", "Accessibility", f"""
<div class="g">
  <div style="grid-column:1/7">{eb("11 &nbsp;Accessibility")}<h2 class="h1 mt1">Checked by formula, not by eye.</h2></div>
  <div style="grid-column:8/13;align-self:end"><p class="body muted">Every ratio on this page is computed at build time with the WCAG 2.x relative-luminance formula from the token hex values. AA: 4.5:1 for text, 3:1 for large type and UI.</p></div>
  <div style="grid-column:1/7;margin-top:7mm"><div class="lbl" style="margin-bottom:2mm">Dark theme · canvas {C['canvas']}</div>{ctable(pairs_d)}</div>
  <div style="grid-column:7/13;margin-top:7mm"><div class="lbl" style="margin-bottom:2mm">Light theme · paper #FFFFFF</div>{ctable(pairs_l)}</div>
</div>""", toc="Accessibility")

# =====================================================================================  19 TYPEFACES
faces = [
    ("Display", "Bebas Neue · Oswald 500/600", "Tall, narrow caps from engineering signage. Oswald carries the same structure into Cyrillic.",
     f'<div style="font:400 74pt/.86 var(--display);letter-spacing:.01em">ALBERT GREEN<span class="mint">.</span></div><div lang="ru" style="font:600 30pt/1 var(--display);letter-spacing:.02em;margin-top:2mm;color:var(--text2)">АЛЬБЕРТ ГРИН</div>'),
    ("Body", "Outfit 300–700 · Manrope 300–700", "Geometric, open and calm at small sizes. Manrope matches its proportions in Russian.",
     '<div style="font:300 25pt/1.15 var(--body)">Designs and builds complex systems.</div><div lang="ru" style="font:300 18pt/1.2 var(--body);margin-top:2mm;color:var(--text2)">Проектирую и строю сложные системы.</div>'),
    ("Mono", "JetBrains Mono 400/700", "Eyebrows, labels, prompts and data. Latin and Cyrillic in one family.",
     '<div style="font:400 15pt/1.4 var(--mono)"><span class="mint">~ $</span> whoami <span class="muted">// albert green</span></div><div lang="ru" style="font:400 13pt/1.4 var(--mono);color:var(--text2)"><span class="mint">~ $</span> echo "от схемы до edge"</div>'),
]
page("bp", "Typefaces", f"""
<div class="g">
  <div style="grid-column:1/8">{eb("12 &nbsp;Typefaces")}<h2 class="h1 mt1">Three voices, five families.</h2></div>
  <div style="grid-column:9/13;align-self:end"><p class="body muted">All SIL Open Font License 1.1, self-hosted as WOFF2 subsets. No third-party font requests, ever. Latin and Cyrillic pairs share width and rhythm.</p></div>
  <div style="grid-column:1/13;margin-top:7mm">
  {''.join(f'''<div style="display:grid;grid-template-columns:repeat(12,1fr);column-gap:4mm;border-top:.2mm solid var(--hair);padding:9mm 0">
     <div style="grid-column:1/4"><div class="lbl" style="color:var(--mint)">{r}</div><div class="h4 mt05" style="color:var(--text)">{f}</div><p class="small mt05">{d}</p></div>
     <div style="grid-column:5/13;align-self:center">{s}</div></div>''' for r, f, d, s in faces)}
  </div>
</div>""", toc="Typefaces", part="IV · Type")

# =====================================================================================  20 SPECIMENS
SIGNS = ".,:;!?’“”()[]{}@#$%&amp;*+−=/&lt;&gt;~—·§©"
spec = [
    ("Bebas Neue · Latin", "display", "400", "ABCDEFGHIJKLMNOPQRSTUVWXYZ", "0123456789", SIGNS, "25pt", ".08em"),
    ("Oswald 600 · Cyrillic", "display", "600", "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ", "", "", "21pt", ".02em"),
    ("Outfit · Latin", "body", "400", "AaBbCcDdEeFfGgHhIiJjKkLlMmNnOoPpQqRrSsTtUuVvWwXxYyZz", "0123456789", SIGNS, "14.5pt", "0"),
    ("Manrope · Cyrillic", "body", "400", "АаБбВвГгДдЕеЁёЖжЗзИиЙйКкЛлМмНнОоПпРрСсТтУуФфХхЦцЧчШшЩщЪъЫыЬьЭэЮюЯя", "", "", "13.4pt", "0"),
    ("JetBrains Mono · Latin + Cyrillic", "mono", "400", "AaBbCcDdEeFfGgHhIiJjKkLlMm ЖжЩщЯяЁё", "0123456789", "{ } [ ] =&gt; != &lt;= ~ $ # (ligatures on)", "12pt", "0"),
]
weights = ''.join(f'<span style="font:{w} 13pt/1 var(--body)">{w}</span>' for w in (300, 400, 500, 600, 700))
page("light", "Typefaces", f"""
<div class="g">
  <div style="grid-column:1/7">{eb("12 &nbsp;Typefaces — specimens")}<h2 class="h1 mt1">Latin and Cyrillic, side by side.</h2></div>
  <div style="grid-column:8/13;align-self:end"><p class="body muted">The brand is bilingual. Every Russian line on this page is set in Manrope, Oswald or JetBrains Mono — never a system fallback.</p></div>
  <div style="grid-column:1/13;margin-top:5mm">
  {''.join(f'''<div style="display:grid;grid-template-columns:46mm 1fr;column-gap:4mm;border-top:.2mm solid {C['ink200']};padding:4.4mm 0">
     <div class="lbl" style="padding-top:1mm">{n}</div>
     <div lang="{'ru' if 'Cyrillic' in n and 'Latin' not in n else 'en'}" style="font-family:var(--{fam});font-weight:{w};font-size:{sz};line-height:1.25;letter-spacing:{ls};word-break:break-all">{a}{'<br>' + d if d else ''}{' &nbsp; ' + s if s else ''}</div></div>''' for n, fam, w, a, d, s, sz, ls in spec)}
  <div style="display:grid;grid-template-columns:46mm 1fr;column-gap:4mm;border-top:.2mm solid {C['ink200']};padding:3.2mm 0">
     <div class="lbl" style="padding-top:1mm">Body weights</div><div class="row" style="gap:7mm">{weights}<span lang="ru" style="font:300 13pt/1 var(--body)">Лёгкий</span><span lang="ru" style="font:700 13pt/1 var(--body)">Жирный</span></div></div>
  </div>
</div>""")

# =====================================================================================  21 SCALE & HIERARCHY
tscale = [("display-xl", "168 px", "92 pt", "Bebas Neue", "0.86", "+0.005em"),
          ("display-lg", "86 px", "60 pt", "Bebas Neue", "0.95", "+0.02em"),
          ("heading-1", "67 px", "44 pt", "Bebas Neue", "0.98", "+0.03em"),
          ("heading-2", "42 px", "28 pt", "Bebas Neue", "1.05", "+0.03em"),
          ("heading-3", "26 px", "11 pt", "Outfit 600", "1.15", "0"),
          ("body-lg", "20 px", "12.5 pt", "Outfit 300", "1.65", "0"),
          ("body-md", "16 px", "8.6 pt", "Outfit 400", "1.65", "0"),
          ("label", "12.5 px", "6.2 pt", "JetBrains Mono", "1.4", "+0.32em"),
          ("caption", "11 px", "5.6 pt", "JetBrains Mono", "1.5", "+0.04em")]
page("bp", "Type scale", f"""
<div class="g">
  <div style="grid-column:1/7">{eb("13 &nbsp;Scale &amp; hierarchy")}<h2 class="h1 mt1">Loud headline, quiet body.</h2>
    <table class="mt2"><tr><th>Token</th><th>Web max</th><th>Print</th><th>Face</th><th>Leading</th><th>Tracking</th></tr>
    {''.join(f'<tr><td class="mono" style="color:var(--mint);padding-top:2.5mm;padding-bottom:2.5mm">{a}</td><td class="mono">{b}</td><td class="mono">{c}</td><td class="small" style="color:var(--text)">{d}</td><td class="mono">{e}</td><td class="mono">{f}</td></tr>' for a, b, c, d, e, f in tscale)}
    </table>
    <p class="small mt1">Web sizes are fluid clamp() values; the maximum is shown. Russian headings use tracking 0.01em.</p>
  </div>
  <div style="grid-column:8/13">
    <div class="card" style="padding:7mm">
      {eb("~/capabilities")}
      <div style="font:400 36pt/.98 var(--display);letter-spacing:.03em;margin-top:3mm">BACKEND AT SCALE</div>
      <p class="lead-s mt1">I design and build systems — from the database schema to the edge.</p>
      <p class="body muted mt05">The national registry behind РОСИНДАСТРИ covers tens of millions of companies and sole proprietors and is updated every day.</p>
      <div class="lbl mt1">Label · JetBrains Mono</div>
    </div>
    <div class="card mt1" style="padding:7mm" lang="ru">
      {eb("~/услуги")}
      <div style="font:600 28pt/1 var(--display);letter-spacing:.01em;margin-top:3mm">АРХИТЕКТУРА СИСТЕМ</div>
      <p class="lead-s mt1">Проектирую и строю сложные системы — от схемы базы данных до edge.</p>
      <p class="body muted mt05">Данные и безопасность — не предмет торга.</p>
    </div>
  </div>
</div>""", toc="Scale &amp; hierarchy")

# =====================================================================================  22 GRAPHIC ELEMENTS
ge = [
    ("Blueprint grid", "64 px cells, 1 px lines, green 400 at 4.5 % opacity. Always behind content, never over it.",
     f'<div class="bp strong" style="position:absolute;inset:0;background:{C["canvas"]}"></div><div style="position:absolute;left:64px;top:64px;width:64px;height:64px;border:.3mm solid {C["mint"]}"></div><div style="position:absolute;left:66px;top:132px;font:500 5.6pt/1 var(--mono);color:var(--mint)">64 PX</div>'),
    ("Node network", "Green nodes are services, mint dots are signals in flight, one rose point is the human touchpoint.",
     network(400, 230, n=13, seed=5, mint=3, scale=1.2, edge_op=.4, style="position:absolute;inset:0;width:100%;height:100%")),
    ("Eyebrow", "Mono caps, tracking 0.32em, a leading 8 mm rule. Mint on dark, green 800 on light.",
     f'<div style="position:absolute;inset:0;display:grid;place-items:center"><div>{eb("~/capabilities")}<div style="font:400 22pt/1 var(--display);letter-spacing:.03em;margin-top:2.5mm">SECURITY &amp; PRIVACY</div></div></div>'),
    ("Accent bar", "Mint to green, 90°. Top edge of cards, the e-mail banner rule, progress.",
     f'<div style="position:absolute;inset:9mm 9mm;background:var(--card);border:.25mm solid var(--line);border-radius:2.5mm;overflow:hidden"><div style="height:1mm;background:{GRAD["bar"]}"></div><div style="padding:4mm"><div class="h4" style="color:var(--text)">Card title</div><div style="height:1.2mm;width:60%;background:var(--ink700);margin-top:3mm;border-radius:1mm"></div><div style="height:1.2mm;width:40%;background:var(--ink700);margin-top:2mm;border-radius:1mm"></div></div></div>'),
    ("Terminal block", "Window chrome, mint prompt, plain output. The brand’s answer to a hero photo.",
     f'<div style="position:absolute;inset:7mm"><div class="term"><div class="tb"><i></i><i></i><i></i><span>~/systems</span></div><pre><span class="p">~ $</span> ls ~/systems | wc -l\n6\n<span class="p">~ $</span> <span class="cursor"></span></pre></div></div>'),
    ("Frame ticks", "Corner ticks mark a drawing area: diagrams, screenshots, specimens.",
     f'<svg viewBox="0 0 200 116" style="position:absolute;inset:0;width:100%;height:100%"><g fill="none" stroke="#2dffb3" stroke-width="1.2"><path d="M30 30h-10v10M170 30h10v10M30 86h-10v-10M170 86h10v-10"/></g><g stroke="#3fc48b" stroke-opacity=".5" stroke-width=".6"><line x1="100" y1="44" x2="100" y2="72"/><line x1="86" y1="58" x2="114" y2="58"/></g><text x="100" y="98" text-anchor="middle" font-family="JetBrains Mono" font-size="5.5" fill="#84918b" letter-spacing="1">FIG. 01 — EDGE</text></svg>'),
]
page("", "Graphic elements", f"""
<div class="g">
  <div style="grid-column:1/8">{eb("14 &nbsp;Graphic elements")}<h2 class="h1 mt1">Drawn like a blueprint.</h2></div>
  <div style="grid-column:9/13;align-self:end"><p class="body muted">Six elements, all from the engineer’s desk. Use one or two per layout; the grid is the only one that can sit behind everything.</p></div>
  <div style="grid-column:1/13;display:grid;grid-template-columns:repeat(3,1fr);gap:5mm 4mm;margin-top:7mm">
  {''.join(f'''<div><div class="tile" style="height:52mm;background:{C['surface']};border:.25mm solid var(--line)">{v}</div>
    <div class="h4 mt05" style="color:var(--text)">{t}</div><p class="small">{d}</p></div>''' for t, d, v in ge)}
  </div>
</div>""", toc="Graphic elements", part="V · Language")

# =====================================================================================  23 ICONS
grid24 = ''.join(f'<line x1="{i}" y1="0" x2="{i}" y2="24" stroke="#10744d" stroke-opacity=".18" stroke-width=".05"/><line x1="0" y1="{i}" x2="24" y2="{i}" stroke="#10744d" stroke-opacity=".18" stroke-width=".05"/>' for i in range(25))
from lib import ICONS
big_icon = f"""<svg viewBox="-1 -1 26 26" style="width:100%" fill="none" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
 {grid24}<rect x="2" y="2" width="20" height="20" fill="#10744d" fill-opacity=".05" stroke="#10744d" stroke-opacity=".4" stroke-width=".08" stroke-dasharray=".4 .3"/>
 <circle cx="12" cy="12" r="10" stroke="#10744d" stroke-opacity=".35" stroke-width=".08"/>
 <g stroke="#08110d" stroke-width="1.5">{ICONS['shield']}</g></svg>"""
page("light", "Graphic elements", f"""
<div class="g">
  <div style="grid-column:1/5" class="col">
    {eb("14 &nbsp;Graphic elements — icons")}
    <h2 class="h1 mt1">Eighteen icons, one pen.</h2>
    <div class="mt2" style="width:66mm">{big_icon}</div>
    <ul class="mt1 stack" style="gap:1.4mm">
      {''.join(f'<li class="small" style="display:grid;grid-template-columns:24mm 1fr"><span class="mono" style="color:{C["ink"]}">{a}</span><span>{b}</span></li>' for a, b in [
        ("Grid", "24 × 24, 2 px live-area padding"), ("Stroke", "1.5 px, round caps and joins"), ("Corners", "1.5–2 px radii, no sharp boxes"),
        ("Fill", "None — except the square dot in done"), ("Color", "currentColor: ink, green 700 or mint")])}
    </ul>
  </div>
  <div style="grid-column:6/13;display:grid;grid-template-columns:repeat(6,1fr);gap:3mm;align-content:start;margin-top:2mm">
    {''.join(f'<div style="border:.25mm solid {C["ink200"]};border-radius:2mm;padding:8.5mm 0 4.4mm;display:flex;flex-direction:column;align-items:center;gap:4.4mm">{icon(n, "11mm", C["ink"])}<span style="font:400 5.2pt/1 var(--mono);color:{C["ink600"]};letter-spacing:.06em">{n}</span></div>' for n in ICON_NAMES)}
    <div style="grid-column:1/7;margin-top:3mm;background:{C['canvas']};border-radius:2.5mm;padding:7mm 7mm">
      <span class="lbl" style="color:var(--text2)">On dark · 24 px mint · 20 px green 400 · 16 px ink 100</span>
      <div style="display:flex;align-items:center;justify-content:space-between;margin-top:4mm">
      {''.join(icon(n, "6.35mm", C["mint"]) for n in ICON_NAMES[:5])}
      {''.join(icon(n, "5.3mm", C["green400"]) for n in ICON_NAMES[5:10])}
      {''.join(icon(n, "4.23mm", C["text"]) for n in ICON_NAMES[10:15])}</div>
    </div>
  </div>
</div>""")

# =====================================================================================  24 IMAGERY
schem = """<svg viewBox="0 0 300 200" style="position:absolute;inset:0;width:100%;height:100%" aria-hidden="true">
 <g fill="#07100c" stroke="#1faa72" stroke-width="1.2"><rect x="20" y="80" width="56" height="40" rx="5"/><rect x="122" y="30" width="56" height="40" rx="5"/><rect x="122" y="130" width="56" height="40" rx="5"/><rect x="224" y="80" width="56" height="40" rx="5"/></g>
 <g stroke="#3fc48b" stroke-opacity=".55" stroke-width="1" fill="none"><path d="M76 100h23v-50h23M76 100h23v50h23M178 50h23v50h23M178 150h23v-50h23"/></g>
 <g font-family="JetBrains Mono" font-size="8" fill="#e4ece8" text-anchor="middle"><text x="48" y="103">edge</text><text x="150" y="53">api</text><text x="150" y="153">queue</text><text x="252" y="103">db</text></g>
 <rect x="96" y="47" width="6" height="6" fill="#2dffb3"/><rect x="198" y="97" width="6" height="6" fill="#2dffb3"/>
 <circle cx="20" cy="100" r="4" fill="#ff6b9d"/></svg>"""
horizon = """<div style="position:absolute;inset:0;background:radial-gradient(120% 80% at 50% 120%,#1faa72 0%,#0c5c3d 30%,#04281b 55%,#020604 80%)"></div>
<div style="position:absolute;inset:0;background-image:linear-gradient(rgba(63,196,139,.12) 1px,transparent 1px),linear-gradient(90deg,rgba(63,196,139,.12) 1px,transparent 1px);background-size:32px 32px;-webkit-mask-image:linear-gradient(to top,#000,transparent 75%)"></div>
<div style="position:absolute;left:50%;bottom:38%;width:5mm;height:5mm;margin-left:-2.5mm;background:#2dffb3;box-shadow:0 0 12mm 3mm rgba(45,255,179,.5)"></div>"""
logs = """<pre style="position:absolute;inset:6mm;margin:0;font:400 6.6pt/1.75 var(--mono);color:#84918b;overflow:hidden">
<span style="color:#e4ece8">registry.sync</span>  started
  fetch     <span style="color:#3fc48b">ok</span>
  diff      <span style="color:#3fc48b">ok</span>
  upsert    <span style="color:#3fc48b">ok</span>
  reindex   <span style="color:#3fc48b">ok</span>
<span style="color:#e4ece8">health</span>         all systems <span style="color:#2dffb3">live</span>
<span style="color:#e4ece8">deploy</span>         exit 0<span style="color:#2dffb3">.</span></pre>"""
imgs = [("Network field", network(360, 230, n=22, seed=21, mint=5, scale=1.1, edge_op=.35, style="position:absolute;inset:0;width:100%;height:100%")),
        ("Architecture schematic", schem), ("Horizon", horizon), ("Output as image", logs)]
page("bp", "Imagery", f"""
<div class="g">
  <div style="grid-column:1/5" class="col">
    {eb("15 &nbsp;Imagery")}
    <h2 class="h1 mt1">Show the system, not a stock smile.</h2>
    <ol class="mt2 stack" style="gap:3.4mm">
      {''.join(f'<li style="display:grid;grid-template-columns:7mm 1fr"><span class="mono mint">0{i + 1}</span><span class="body">{t}</span></li>' for i, t in enumerate([
        "No stock photos of people, no fake portraits, no handshakes, no glowing brains.",
        "Images are built from the work: diagrams, schematics, real terminal output, real product screens.",
        "Light comes from the data. Mint signals glow on deep forest; the grid fades into the dark.",
        "At most one rose point per image: the human touchpoint.",
        "Real photos of Albert Green are allowed only as actual photos, on the plate or in a clean frame."]))}
    </ol>
  </div>
  <div style="grid-column:5/13;display:grid;grid-template-columns:1fr 1fr;gap:5mm 4mm;align-content:start;margin-top:1mm">
    {''.join(f'<div><div class="tile" style="height:70mm;background:{C["canvas"]};border:.25mm solid var(--line)">{v}</div><div class="lbl mt05">{t}</div></div>' for t, v in imgs)}
  </div>
</div>""", toc="Imagery")

# =====================================================================================  25 VOICE
voice = [
    ("I design and build systems — from the database schema to the edge.", "We deliver cutting-edge, end-to-end solutions."),
    ("The registry updates daily: tens of millions of companies and sole proprietors.", "World-class data at unprecedented scale."),
    ("Messages are end-to-end encrypted by default.", "Military-grade, bank-level, unhackable security."),
    ("Book a 40-minute consultation. We’ll look at your architecture together.", "Let’s hop on a quick call and create some magic!"),
    ("Changing this now is cheap. Changing it after launch is not. Here’s why.", "Don’t worry about the details — we’ll handle everything."),
    ("In production since May 2025.", "A revolutionary platform disrupting everything."),
    ("This isn’t a fit for me. Here’s what to look for.", "We can do absolutely anything you need."),
    ("Shipped. Notes below.", "Super excited to announce our amazing new launch!!!"),
]
page("light", "Voice", f"""
<div class="g">
  <div style="grid-column:1/5" class="col">
    {eb("16 &nbsp;Voice")}
    <h2 class="h1 mt1">An engineer talking to founders.</h2>
    <p class="body muted mt1">Readers are founders and CTOs with no time. The voice sounds like someone who has already shipped the thing and is explaining how it works, briefly.</p>
    <ol class="mt2 stack" style="gap:2.6mm">
      {''.join(f'<li style="display:grid;grid-template-columns:7mm 1fr"><span class="mono grn">0{i + 1}</span><span class="body"><b>{a}</b> {b}</span></li>' for i, (a, b) in enumerate([
        ("Facts over adjectives.", "Numbers, protocols, dates."), ("Plain American English.", "Written, not translated."),
        ("First person, active voice.", "“I built”, not “was built”."), ("One idea per sentence.", "Then stop."),
        ("No hype.", "The full stop is the only exclamation mark.")]))}
    </ol>
  </div>
  <div style="grid-column:6/13">
    <div class="dd" style="border-top:none">
      <div class="row" style="gap:2mm;border-bottom:.25mm solid {C['ink300']}">{check(C['green700'], "4.2mm", "#fff")}<span class="lbl" style="color:{C['green800']}">We say</span></div>
      <div class="row" style="gap:2mm;border-bottom:.25mm solid {C['ink300']}">{cross(C['danger700'], "4.2mm")}<span class="lbl" style="color:{C['danger700']}">We don’t say</span></div>
      {''.join(f'<div style="font-weight:500;padding-top:4.2mm;padding-bottom:4.2mm;font-size:9pt">{a}</div><div class="muted" style="padding-top:4.2mm;padding-bottom:4.2mm;font-size:9pt">{b}</div>' for a, b in voice)}
    </div>
  </div>
</div>""", toc="Voice")

# =====================================================================================  26 APPLICATION: albertgreen.life
nav = ''.join(f'<span>{t}</span>' for t in ("Work", "Services", "Handbook", "Contact"))
page("", "Application", f"""
<div class="g">
  <div style="grid-column:1/13;display:flex;justify-content:space-between;align-items:end">
    <div>{eb("17 &nbsp;Application — albertgreen.life")}<h2 class="h1 mt1">The first screen.</h2></div>
    <p class="body muted" style="width:96mm">Dark canvas, blueprint grid, stacked name in the signature gradient, one mint action. The terminal says the rest.</p></div>
  <div style="grid-column:1/13;margin-top:6mm" class="browser">
    <div class="bar-top"><i></i><i></i><i></i><div class="url"><span style="width:3mm">{logo("favicon-16")}</span>albertgreen.life</div></div>
    <div class="bp" style="position:relative;height:126mm;background:{C['canvas']};padding:7mm 12mm;overflow:hidden">
      {network(900, 520, n=26, seed=8, mint=6, scale=1.1, edge_op=.25, style="position:absolute;right:-20mm;top:6mm;width:170mm;height:110mm;opacity:.75")}
      <div style="position:absolute;inset:0;background:linear-gradient(90deg,{C['canvas']} 35%,transparent 80%)"></div>
      <div style="position:relative;display:flex;align-items:center;gap:8mm;font:400 7.4pt/1 var(--body);color:var(--text2)">
        <div style="width:8mm">{logo("monogram-gradient-on-dark")}</div><div style="display:flex;gap:7mm">{nav}</div>
        <span style="margin-left:auto;font:500 6pt/1 var(--mono);letter-spacing:.14em"><span style="color:var(--text)">EN</span> / RU</span></div>
      <div style="position:relative;display:grid;grid-template-columns:1.25fr 1fr;gap:10mm;margin-top:9mm;align-items:end">
        <div>
          {eb("Systems architect &nbsp;·&nbsp; founder")}
          <div style="width:74mm;margin-top:5mm">{logo("wordmark-stacked-gradient-on-dark")}</div>
          <p class="lead-s mt2" style="color:var(--text);max-width:110mm">I design and build complex systems — from the database schema to the edge.</p>
          <div class="row mt2"><span class="btn pri">Book a consultation</span><span class="btn sec">See the work</span></div>
        </div>
        <div class="term" style="margin-bottom:12mm"><div class="tb"><i></i><i></i><i></i><span>~/albertgreen</span></div>
<pre><span class="p">~ $</span> whoami
albert green<span class="mint">.</span>
<span class="p">~ $</span> ls ~/systems
rosindustry  incrypto  phantom-vpn
phantom.guide  ghostmark  cloud
<span class="p">~ $</span> <span class="cursor"></span></pre></div>
      </div>
      <div style="position:absolute;left:12mm;right:12mm;bottom:4mm;display:flex;justify-content:space-between;font:400 6pt/1 var(--body);color:var(--text2)"><span>{CREATED}</span><span style="font-family:var(--mono)">albertgreen.life</span></div>
    </div>
  </div>
</div>""", toc="Application in product", part="VI · In use")

# =====================================================================================  27 APPLICATION: handbook + case card
side = ["Overview", "Logo", "Color", "Typography", "Voice", "Imagery", "Components", "Tokens"]
page("paper", "Application", f"""
<div class="g">
  <div style="grid-column:1/8">{eb("17 &nbsp;Application — handbook &amp; case study")}<h2 class="h1 mt1">Light for reading, dark for proof.</h2></div>
  <div style="grid-column:9/13;align-self:end"><p class="body muted">The handbook reads on paper white. Case-study cards and terminal blocks stay dark, wherever they are placed.</p></div>
  <div style="grid-column:1/8;margin-top:6mm" class="browser light-ui">
    <div class="bar-top" style="background:{C['paper3']};border-color:{C['ink200']}"><i style="background:{C['ink200']}"></i><i style="background:{C['ink200']}"></i><i style="background:{C['ink200']}"></i><div class="url" style="background:#fff;color:{C['ink600']}">albertgreen.life/handbook</div></div>
    <div style="display:grid;grid-template-columns:36mm 1fr;height:112mm;background:#fff;color:{C['ink']}">
      <div style="background:{C['paper2']};border-right:.25mm solid {C['ink200']};padding:6mm 5mm">
        <div style="width:24mm">{logo("wordmark-horizontal-gradient-on-light")}</div>
        <div class="lbl" style="margin-top:7mm">Brand</div>
        {''.join(f'<div style="font:{"600" if t == "Color" else "400"} 7pt/1 var(--body);padding:2mm 0 2mm 2.4mm;margin-top:.6mm;border-left:.5mm solid {C["green700"] if t == "Color" else "transparent"};color:{C["green800"] if t == "Color" else C["ink600"]}">{t}</div>' for t in side)}
      </div>
      <div style="padding:7mm 8mm">
        <div class="eyebrow" style="color:{C['green800']}">Brand · color</div>
        <div style="font:400 26pt/.98 var(--display);letter-spacing:.03em;margin-top:3mm">Systems where data and security are <span style="white-space:nowrap">non-negotiable.</span></div>
        <p style="font:400 7.6pt/1.6 var(--body);color:{C['ink600']};margin-top:3mm;max-width:100mm">Green leads, matching the surname. Mint is the signal. Every value below is a token.</p>
        <div style="display:grid;grid-template-columns:repeat(5,1fr);gap:2mm;margin-top:5mm">
          {''.join(f'<div><div style="height:13mm;border-radius:1.5mm;background:{C[k]};box-shadow:inset 0 0 0 .2mm {C["ink200"]}"></div><div style="font:500 5pt/1.4 var(--mono);margin-top:1.2mm">{t}</div><div style="font:400 4.8pt/1.3 var(--mono);color:{C["ink600"]}">{C[k].upper()}</div></div>' for k, t in [("canvas", "ink.950"), ("green", "green.500"), ("mint", "mint.500"), ("green700", "green.700"), ("rose", "rose.500")])}
        </div>
        <div style="margin-top:5mm;display:flex;gap:3mm"><span class="btn pri-l">Download tokens</span><span class="btn sec-l">View on GitHub</span></div>
        <pre style="margin:5mm 0 0;background:{C['paper2']};border:.25mm solid {C['ink200']};border-radius:2mm;padding:3mm 4mm;font:400 6.4pt/1.75 var(--mono);color:{C['ink']}"><span style="color:{C['ink600']}">/* tokens/semantic/dark */</span>
--ag-color-ink-950:   #020604;
--ag-color-green-500: #1faa72;
--ag-color-mint-500:  #2dffb3;</pre>
      </div>
    </div>
  </div>
  <div style="grid-column:8/13;margin-top:6mm;display:flex;flex-direction:column;gap:4mm">
    <div class="on-dark" style="background:{C['canvas']};border-radius:3mm;overflow:hidden;border:.25mm solid {C['green900']}">
      <div style="height:1mm;background:{GRAD['bar']}"></div>
      <div style="padding:5mm">
        <div class="row" style="justify-content:space-between"><span class="lbl" style="color:var(--mint)">Case study</span><span class="lbl">Since May 2025</span></div>
        <div style="font:600 15pt/1.1 var(--body);margin-top:3mm">РОСИНДАСТРИ</div>
        <p class="small mt05">National B2B industrial platform. Designed, built and run by Albert Green. In active development.</p>
        <div style="display:grid;grid-template-columns:1fr 1fr;gap:3mm;margin-top:4mm;border-top:.2mm solid var(--hair);padding-top:3mm">
          <div><div style="font:400 15pt/1 var(--display);letter-spacing:.03em" class="grad-a">TENS OF MILLIONS</div><div class="small">companies and sole proprietors in the registry, updated daily</div></div>
          <div><div style="font:400 15pt/1 var(--display);letter-spacing:.03em" class="grad-a">580+</div><div class="small">regional subdomains · millions of requests a day</div></div>
        </div>
        <div class="row mt1" style="gap:2mm;font:500 6.6pt/1 var(--body);color:var(--mint300)">Read the case {arrow(C['mint300'])}</div>
      </div>
    </div>
    <div class="term"><div class="tb"><i></i><i></i><i></i><span>~/systems</span></div>
<pre><span class="p">~ $</span> systems --status
rosindustry.pro   <span class="mint">live</span>
incrypto.me       <span class="mint">live</span>
phantom.guide     <span class="mint">live</span>
ghostmark.pro     <span class="mint">live</span></pre></div>
  </div>
</div>""")

# =====================================================================================  28 APPLICATION: booking + app icon
days = ["M", "T", "W", "T", "F", "S", "S"]
cal = ''.join(f'<span style="font:500 5.4pt/1 var(--mono);color:var(--text2);text-align:center">{d}</span>' for d in days)
for d in range(1, 31):
    off = d + 6  # month starting on Sunday: 1st falls on column 7
    sel = d == 25
    avail = d in (2, 3, 4, 9, 10, 11, 16, 17, 18, 23, 24, 25, 26, 30)
    style = (f"background:{C['mint']};color:{C['canvas']};font-weight:700" if sel else
             (f"color:var(--text);border:.25mm solid var(--line2)" if avail else "color:var(--ink600)"))
    pre = '<span></span>' * 6 if d == 1 else ''
    cal += f'{pre}<span style="height:8mm;display:grid;place-items:center;border-radius:1.2mm;font:500 6.6pt/1 var(--body);{style}">{d}</span>'
slots = ["10:00", "11:30", "14:00", "16:30"]
page("bp", "Application", f"""
<div class="g">
  <div style="grid-column:1/8">{eb("17 &nbsp;Application — booking &amp; icons")}<h2 class="h1 mt1">One clear action.</h2></div>
  <div style="grid-column:9/13;align-self:end"><p class="body muted">A paid 40-minute consultation is the main conversion. The card is shown as UI only; dates are an example.</p></div>
  <div style="grid-column:1/7;margin-top:7mm">
    <div style="background:{C['surface']};border:.25mm solid var(--line2);border-radius:3.5mm;overflow:hidden;box-shadow:0 6mm 14mm rgba(0,0,0,.4)">
      <div style="height:1mm;background:{GRAD['bar']}"></div>
      <div style="padding:8mm 7mm;display:grid;grid-template-columns:1fr 1fr;gap:7mm">
        <div>
          <div class="row" style="gap:3mm"><div style="width:10mm">{logo("monogram-gradient-on-dark")}</div><div><div class="h4" style="color:var(--text)">Albert Green</div><div class="small">Systems Architect</div></div></div>
          <div style="font:400 22pt/1 var(--display);letter-spacing:.03em;margin-top:5mm">40 MIN CONSULTATION</div>
          <ul class="mt1 stack" style="gap:2mm">
            {''.join(f'<li class="row small" style="gap:2.4mm;color:var(--text2)">{icon(i, "4mm", C["green400"])}{t}</li>' for i, t in [("calendar", "40 minutes, video call"), ("architecture", "Architecture, backend, infrastructure, security"), ("message", "English or Russian")])}
          </ul>
          <div class="lbl mt2">Available times</div>
          <div style="display:grid;grid-template-columns:1fr 1fr;gap:2mm;margin-top:2mm">
            {''.join(f'<span style="padding:3mm 0;text-align:center;border-radius:1.4mm;font:500 6.8pt/1 var(--mono);{"background:rgba(45,255,179,.12);border:.3mm solid " + C["mint"] + ";color:" + C["mint"] if s == "14:00" else "border:.25mm solid var(--line2);color:var(--text)"}">{s}</span>' for s in slots)}
          </div>
        </div>
        <div>
          <div class="row" style="justify-content:space-between"><span class="h4" style="color:var(--text)">November</span><span class="lbl">2026</span></div>
          <div style="display:grid;grid-template-columns:repeat(7,1fr);gap:1.2mm;margin-top:3mm">{cal}</div>
          <div class="mt2" style="border-top:.2mm solid var(--hair);padding-top:3mm"><div class="small">Selected</div><div class="h4" style="color:var(--text)">Wed 25 Nov · 14:00</div></div>
          <span class="btn pri mt1" style="width:100%;justify-content:center">Request this slot</span>
        </div>
      </div>
    </div>
  </div>
  <div style="grid-column:8/13;margin-top:7mm">
    <div style="display:grid;grid-template-columns:50mm 1fr;gap:5mm;align-items:end">
      <div style="width:50mm;height:50mm;border-radius:11mm;background:{C['plate']};position:relative;overflow:hidden;box-shadow:0 5mm 12mm rgba(0,0,0,.5)">
        <div class="bp strong" style="position:absolute;inset:0"></div>
        <div style="position:absolute;inset:0;background:radial-gradient(30mm 30mm at 30% 20%,rgba(31,170,114,.35),transparent)"></div>
        <div style="position:absolute;inset:0;padding:0">{monogram(fill="url(#appg)", dot=C['mint'], style="width:100%;height:100%").replace('aria-hidden="true">', 'aria-hidden="true"><defs><linearGradient id="appg" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="947" y2="700"><stop offset="0" stop-color="#ffffff"/><stop offset=".22" stop-color="#d4ffec"/><stop offset=".6" stop-color="#2dffb3"/><stop offset="1" stop-color="#1faa72"/></linearGradient></defs>', 1)}</div>
      </div>
      <div><div class="h4" style="color:var(--text)">App icon</div><p class="small mt05">The monogram fills the system mask. The plate stroke is dropped — the OS draws the edge. A faint grid and a green glow add depth.</p></div>
    </div>
    <div class="row mt2" style="align-items:flex-end;gap:5mm">
      {''.join(f'<div class="col" style="align-items:center;gap:1.6mm"><div style="width:{w}mm">{logo("favicon-16" if px == 16 else "monogram-gradient-on-dark")}</div><span class="lbl">{px}</span></div>' for w, px in ((15.9, 180), (8.47, 64), (6, 32), (4.23, 16)))}
    </div>
    <div class="mt2" style="border:.25mm solid var(--line2);border-radius:2mm;overflow:hidden">
      <div style="background:{C['raised']};padding:2mm 3mm 0;display:flex;gap:1mm">
        <div style="background:{C['canvas']};border-radius:1.6mm 1.6mm 0 0;padding:2mm 3mm;display:flex;gap:2mm;align-items:center;font:400 6.4pt/1 var(--body);color:var(--text)"><span style="width:3.4mm">{logo("favicon-16")}</span>Albert Green — Systems Architect</div>
        <div style="padding:2mm 3mm;font:400 6.4pt/1 var(--body);color:var(--text2)">Handbook</div></div>
      <div style="background:{C['canvas']};height:12mm;padding:3mm;display:flex;align-items:center;gap:2mm;font:400 6pt/1 var(--mono);color:var(--text2)"><span style="width:3mm">{logo("favicon-16")}</span>albertgreen.life · favicon at 16 px, the only mark without the dot</div>
    </div>
  </div>
</div>""")

# =====================================================================================  29 MEDIA: business card + letterhead
card_front = f"""<div style="width:85mm;height:55mm;border-radius:1.5mm;background:{C['canvas']};position:relative;overflow:hidden;box-shadow:0 4mm 10mm rgba(0,0,0,.25)">
  <div class="bp strong" style="position:absolute;inset:0"></div>
  {network(340, 220, n=10, seed=4, mint=2, scale=1.1, edge_op=.3, style="position:absolute;right:-8mm;top:-4mm;width:60mm;height:40mm;opacity:.7")}
  <div style="position:absolute;left:6mm;bottom:6mm;width:34mm">{logo("wordmark-stacked-gradient-on-dark")}</div></div>"""
card_back = f"""<div style="width:85mm;height:55mm;border-radius:1.5mm;background:#fff;position:relative;overflow:hidden;box-shadow:0 4mm 10mm rgba(11,16,32,.16);color:{C['ink']}">
  <div style="position:absolute;left:0;right:0;top:0;height:1mm;background:{GRAD['bar']}"></div>
  <div style="position:absolute;left:6mm;top:7mm"><div style="font:600 10pt/1.1 var(--body)">Albert Green</div><div style="font:400 6.4pt/1.4 var(--body);color:{C['ink600']};margin-top:1mm">Systems Architect &amp; Full-Stack Engineer</div></div>
  <div style="position:absolute;left:6mm;bottom:6mm;font:400 6.2pt/1.7 var(--mono);color:{C['ink']}">albertgreen.life<br><span style="color:{C['green700']}">info@albertgreen.life</span></div>
  <div style="position:absolute;right:6mm;bottom:6mm;width:11mm">{logo("monogram-gradient-on-dark")}</div></div>"""
letter = f"""<div style="width:115.5mm;height:163.35mm;position:relative;box-shadow:0 5mm 12mm rgba(11,16,32,.18);background:#fff">
 <div style="position:absolute;left:0;top:0;width:210mm;height:297mm;transform:scale(.55);transform-origin:0 0;color:{C['ink']};padding:20mm 22mm">
  <div style="display:flex;justify-content:space-between;align-items:flex-start">
    <div style="width:58mm">{logo("wordmark-horizontal-gradient-on-light")}</div>
    <div style="font:400 7.6pt/1.7 var(--mono);text-align:right;color:{C['ink600']}">albertgreen.life<br>info@albertgreen.life</div></div>
  <div style="height:.8mm;background:{GRAD['bar']};margin-top:10mm;width:24mm"></div>
  <div style="margin-top:18mm;font:400 9pt/1.6 var(--body);color:{C['ink600']}">23 November 2026</div>
  <div style="margin-top:8mm;font:400 9.5pt/1.6 var(--body)">To: [Recipient name], [Company]</div>
  <div style="margin-top:10mm;font:400 24pt/1 var(--display);letter-spacing:.03em">ARCHITECTURE REVIEW — SUMMARY</div>
  <div style="margin-top:8mm;font:400 10pt/1.65 var(--body);max-width:150mm">
   <p>Thank you for the call. Below is a short summary of what we looked at and the next step I suggest.</p>
   <p style="margin-top:4mm">The data model is sound. The risk sits in two places: how the services share one database, and how secrets reach production. Both are cheap to fix now and expensive after launch.</p>
   <p style="margin-top:4mm">I suggest a two-part plan: separate ownership of the data first, then move secrets out of the build. I’ll send a written proposal with the order of work this week.</p>
  </div>
  <div style="margin-top:14mm;font:600 10pt/1.4 var(--body)">Albert Green</div>
  <div style="font:400 8.6pt/1.4 var(--body);color:{C['ink600']}">Systems Architect &amp; Full-Stack Engineer</div>
  <div style="position:absolute;left:22mm;right:22mm;bottom:14mm;display:flex;justify-content:space-between;border-top:.3mm solid {C['ink200']};padding-top:4mm;font:400 7pt/1 var(--mono);color:{C['ink600']};letter-spacing:.1em"><span>ALBERT GREEN</span><span>01 / 01</span></div>
 </div></div>"""
page("light", "Media", f"""
<div class="g">
  <div style="grid-column:1/7" class="col">
    {eb("18 &nbsp;Media — business card &amp; letterhead")}
    <h2 class="h1 mt1">Paper, at 1:1.</h2>
    <div class="row mt2" style="gap:4mm;align-items:flex-start">{card_front}</div>
    <div class="mt1">{card_back}</div>
    <p class="small mt1">85 × 55 mm, shown at actual size. Front: matte black board, gradient printed in CMYK on a white underlay. Back: uncoated white, green 700 for the address.</p>
  </div>
  <div style="grid-column:8/13;display:flex;flex-direction:column;align-items:flex-end">
    {letter}
    <p class="small mt1" style="width:115.5mm">Letterhead, A4 at 55 %. Wordmark on light, accent bar, one column of 150 mm.</p>
  </div>
</div>""", toc="Media")

# =====================================================================================  30 MEDIA: email signature, social post, GitHub header
sig = f"""<div style="background:#fff;border:.25mm solid {C['ink200']};border-radius:3mm;overflow:hidden;color:{C['ink']}">
  <div style="padding:3mm 5mm;border-bottom:.25mm solid {C['ink200']};font:400 6.6pt/1.6 var(--body);color:{C['ink600']}"><b style="color:{C['ink']}">Re: architecture review</b><br>From: Albert Green · info@albertgreen.life</div>
  <div style="padding:5mm;font:400 7.4pt/1.6 var(--body)">
    <p>Thanks — the summary and the next steps are attached.</p>
    <div style="margin-top:5mm;display:flex;gap:4mm;align-items:center">
      <div style="width:12mm">{logo("monogram-gradient-on-dark")}</div>
      <div style="border-left:.3mm solid {C['ink200']};padding-left:4mm">
        <div style="font:600 8pt/1.3 var(--body)">Albert Green</div>
        <div style="font:400 6.6pt/1.4 var(--body);color:{C['ink600']}">Systems Architect &amp; Full-Stack Engineer</div>
        <div style="font:400 6.4pt/1.6 var(--mono);margin-top:.6mm"><span style="color:{C['green700']}">albertgreen.life</span> · info@albertgreen.life</div>
      </div></div>
    <div style="height:.6mm;background:{GRAD['bar']};margin-top:4mm;width:46mm"></div>
  </div></div>"""
post = f"""<div style="width:60mm;height:60mm;background:{C['canvas']};border-radius:2mm;position:relative;overflow:hidden">
  <div class="bp strong" style="position:absolute;inset:0"></div>
  <div style="position:absolute;inset:0;background:radial-gradient(50mm 40mm at 80% 100%,rgba(31,170,114,.35),transparent)"></div>
  <div style="position:absolute;left:6mm;top:6mm">{eb("~/notes")}</div>
  <div style="position:absolute;left:6mm;right:6mm;top:15mm;font:400 22pt/.92 var(--display);letter-spacing:.02em;color:var(--text)">The dot means <span class="grad">done<span style="-webkit-text-fill-color:{C['mint']};color:{C['mint']}">.</span></span></div>
  <p style="position:absolute;left:6mm;right:14mm;bottom:14mm;font:300 7pt/1.5 var(--body);color:var(--text2)">Shipped, tested, running in production. Not a demo.</p>
  <div style="position:absolute;left:6mm;bottom:6mm;width:24mm">{logo("wordmark-horizontal-gradient-on-dark")}</div>
  <div style="position:absolute;right:6mm;bottom:5mm;width:7mm">{logo("monogram-gradient-on-dark")}</div></div>"""
gh = f"""<div style="height:46mm;background:{C['canvas']};border-radius:2.5mm;position:relative;overflow:hidden;border:.25mm solid var(--line)">
  <div class="bp strong" style="position:absolute;inset:0"></div>
  {network(1200, 260, n=30, seed=17, mint=7, scale=1.2, edge_op=.28, style="position:absolute;right:0;top:0;width:150mm;height:50mm;opacity:.85")}
  <div style="position:absolute;inset:0;background:linear-gradient(90deg,{C['canvas']} 40%,transparent 85%)"></div>
  <div style="position:absolute;left:10mm;top:8mm;width:110mm">{logo("wordmark-horizontal-gradient-on-dark")}</div>
  <div style="position:absolute;left:10mm;top:29mm;font:300 9pt/1.4 var(--body);color:var(--text)">Systems Architect &amp; Full-Stack Engineer · founder</div>
  <div style="position:absolute;left:10mm;bottom:8mm;font:400 7pt/1 var(--mono);color:var(--text2)"><span class="mint">~ $</span> designs and builds complex systems — from the database schema to the edge</div></div>"""
page("", "Media", f"""
<div class="g">
  <div style="grid-column:1/8">{eb("18 &nbsp;Media — e-mail, social, GitHub")}<h2 class="h1 mt1">Same parts, every channel.</h2></div>
  <div style="grid-column:9/13;align-self:end"><p class="body muted">The monogram signs, the bar underlines, the grid sits behind. Nothing new is invented per channel.</p></div>
  <div style="grid-column:1/8;margin-top:5mm">{sig}<div class="lbl mt05">E-mail signature · light, HTML-safe</div></div>
  <div style="grid-column:9/13;margin-top:5mm;display:flex;flex-direction:column;align-items:flex-end">{post}<div class="lbl mt05" style="width:60mm">Social post · 1080 × 1080</div></div>
  <div style="grid-column:1/13;margin-top:4mm">{gh}<div class="lbl mt05">GitHub profile header · 1280 × 320 safe area</div></div>
</div>""")

# =====================================================================================  31 MEDIA: title slide + website on phone
slide = f"""<div style="aspect-ratio:16/9;width:100%;background:{C['canvas']};border-radius:2.5mm;position:relative;overflow:hidden;border:.25mm solid var(--line);box-shadow:0 6mm 14mm rgba(0,0,0,.4)">
  <div class="bp strong" style="position:absolute;inset:0"></div>
  {network(800, 450, n=20, seed=31, mint=5, scale=1.1, edge_op=.28, style="position:absolute;right:-10mm;top:-6mm;width:110mm;height:70mm;opacity:.8")}
  <div style="position:absolute;left:12mm;top:11mm">{eb("Architecture review &nbsp;·&nbsp; 2026")}</div>
  <div style="position:absolute;left:12mm;top:30mm;width:120mm;font:400 34pt/.92 var(--display);letter-spacing:.02em;color:var(--text)">From the database schema <span class="grad">to the edge.</span></div>
  <div style="position:absolute;left:12mm;right:12mm;bottom:9mm;display:flex;justify-content:space-between;align-items:center">
    <div style="width:46mm">{logo("wordmark-horizontal-gradient-on-dark")}</div><span style="font:400 6pt/1 var(--mono);color:var(--text2);letter-spacing:.14em">ALBERTGREEN.LIFE</span></div></div>"""
phone = f"""<div class="phone" style="width:68mm;height:140mm">
  <div class="bp strong" style="position:absolute;inset:0"></div>
  <div style="position:absolute;left:50%;top:2.4mm;width:18mm;height:4.2mm;margin-left:-9mm;border-radius:3mm;background:#000"></div>
  <div style="position:absolute;inset:11mm 5mm 5mm">
    <div class="row" style="justify-content:space-between"><div style="width:7mm">{logo("monogram-gradient-on-dark")}</div>
      <div style="display:grid;gap:1mm"><i style="width:5mm;height:.4mm;background:var(--text);display:block"></i><i style="width:5mm;height:.4mm;background:var(--text);display:block"></i></div></div>
    <div style="margin-top:12mm">{eb("Systems architect", "font-size:5.2pt")}</div>
    <div style="width:46mm;margin-top:4mm">{logo("wordmark-stacked-gradient-on-dark")}</div>
    <p style="font:300 7.4pt/1.5 var(--body);color:var(--text);margin-top:5mm">I design and build complex systems — from the database schema to the edge.</p>
    <span class="btn pri" style="margin-top:5mm;width:100%;justify-content:center">Book a consultation</span>
    <span class="btn sec" style="margin-top:2mm;width:100%;justify-content:center">See the work</span>
    <div style="position:absolute;left:0;right:0;bottom:2mm;text-align:center;font:400 5.6pt/1 var(--body);color:var(--text2)">{CREATED}</div>
  </div></div>"""
page("bp", "Media", f"""
<div class="g">
  <div style="grid-column:1/8">{eb("18 &nbsp;Media — slides &amp; the website")}<h2 class="h1 mt1">Title slide. First screen.</h2></div>
  <div style="grid-column:1/9;margin-top:7mm">{slide}<div class="row mt1" style="justify-content:space-between"><span class="lbl">Title slide · 16:9</span><span class="small">One idea, set in display caps. The highlight is the signature gradient.</span></div></div>
  <div style="grid-column:9/13;margin-top:-14mm;display:flex;flex-direction:column;align-items:flex-end">{phone}<div class="lbl mt05" style="width:68mm">Website first screen · 390 px</div></div>
</div>""")

# =====================================================================================  32 FINAL
page("bp strong", "Final", f"""
<div class="bg">{network(1400, 990, n=36, seed=41, mint=8, rose=1, edge_op=.18, scale=1.2,
                         style="position:absolute;left:0;top:0;width:297mm;height:210mm;opacity:.55")}
  <div style="position:absolute;inset:0;background:radial-gradient(140mm 80mm at 50% 50%,{C['canvas']} 30%,transparent 100%)"></div></div>
<div style="height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center">
  <div style="width:22mm">{logo("monogram-gradient-on-dark")}</div>
  <div style="width:190mm;margin-top:12mm">{logo("wordmark-horizontal-gradient-on-dark")}</div>
  <div class="bar" style="width:24mm;margin-top:10mm"></div>
  <div style="font:500 7.4pt/1 var(--mono);letter-spacing:.32em;text-transform:uppercase;color:var(--text);margin-top:8mm">Albert Green &nbsp;·&nbsp; Brand book v3 &nbsp;·&nbsp; 2026</div>
  <div style="font:400 7pt/1 var(--mono);color:var(--text2);margin-top:4mm;letter-spacing:.06em">albertgreen.life</div>
</div>""", toc="Final")
