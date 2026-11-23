"""Render the brand book HTML to PDF + page PNGs and run automatic QA.

Runs where Chromium and Python Playwright exist (e.g. the ri-playwright image), offline:
    python3 render.py book.html out/            ->  out/albert-green-brand-book-v3.pdf, out/qa/pNN.png,
                                                    out/preview/pNN.png (60 dpi), out/report.txt
"""
import json
import re
import sys
import zlib
from pathlib import Path

from playwright.sync_api import sync_playwright

SRC = Path(sys.argv[1]).resolve()
OUT = Path(sys.argv[2]).resolve()
PDF = OUT / "albert-green-brand-book-v3.pdf"
ALLOWED = {"Bebas Neue", "Oswald", "Outfit", "Manrope", "JetBrains Mono"}
(OUT / "qa").mkdir(parents=True, exist_ok=True)
(OUT / "preview").mkdir(parents=True, exist_ok=True)
report = []

OVERFLOW_JS = """() => {
  const out = [];
  document.querySelectorAll('section.page').forEach((s, i) => {
    const r = s.getBoundingClientRect();
    s.querySelectorAll('*').forEach(el => {
      if (el.closest('svg') || el.closest('.bg')) return;
      const own = [...el.childNodes].some(n => n.nodeType === 3 && n.nodeValue.trim());
      if (!own) return;
      const b = el.getBoundingClientRect();
      if (!b.width) return;
      if (b.right > r.right + 0.5 || b.bottom > r.bottom + 0.5 || b.left < r.left - 0.5 || b.top < r.top - 0.5)
        out.push(`p${i + 1} outside page: <${el.tagName.toLowerCase()} class="${el.className}"> "${el.textContent.trim().slice(0, 40)}"`);
      // clipped by an ancestor with overflow hidden
      let a = el.parentElement;
      while (a && a !== s) {
        const cs = getComputedStyle(a);
        if (cs.overflow !== 'visible') {
          const ab = a.getBoundingClientRect();
          if (b.right > ab.right + 1 || b.bottom > ab.bottom + 1)
            out.push(`p${i + 1} clipped: "${el.textContent.trim().slice(0, 40)}" by <${a.tagName.toLowerCase()} class="${a.className}"> (${Math.round(b.right - ab.right)}, ${Math.round(b.bottom - ab.bottom)})`);
          break;
        }
        a = a.parentElement;
      }
      if (el.scrollWidth > el.clientWidth + 1 && getComputedStyle(el).overflow !== 'visible')
        out.push(`p${i + 1} text overflow: "${el.textContent.trim().slice(0, 40)}"`);
    });
    // content running into the footer band
    const f = s.querySelector('footer.folio');
    if (f) {
      const fb = f.getBoundingClientRect();
      s.querySelectorAll('*').forEach(el => {
        if (el === f || f.contains(el) || el.closest('svg') || el.closest('.bg')) return;
        const own = [...el.childNodes].some(n => n.nodeType === 3 && n.nodeValue.trim());
        if (!own) return;
        const b = el.getBoundingClientRect();
        if (b.bottom > fb.top - 1 && b.top < fb.bottom && getComputedStyle(el).position !== 'absolute' && !el.closest('[style*="absolute"]'))
          out.push(`p${i + 1} touches footer: "${el.textContent.trim().slice(0, 40)}"`);
      });
    }
  });
  return out;
}"""


def pdf_fonts(path):
    raw = path.read_bytes()
    blobs = [raw]
    for m in re.finditer(rb"stream\r?\n", raw):
        start = m.end()
        end = raw.find(b"endstream", start)
        try:
            blobs.append(zlib.decompress(raw[start:end]))
        except Exception:
            pass
    names, files = set(), 0
    for b in blobs:
        names |= {n.decode("latin1").split("+")[-1] for n in re.findall(rb"/FontName\s*/([^\s/>\]]+)", b)}
        files += len(re.findall(rb"/FontFile[23]?\b", b))
    pages = len(re.findall(rb"/Type\s*/Page\b", raw))
    return sorted(names), files, pages


with sync_playwright() as pw:
    br = pw.chromium.launch()
    ctx = br.new_context(viewport={"width": 1123, "height": 794}, device_scale_factor=1)
    page = ctx.new_page()
    page.goto(SRC.as_uri(), wait_until="load")
    page.evaluate("document.fonts.ready.then(() => true)")
    page.emulate_media(media="screen")

    issues = page.evaluate(OVERFLOW_JS)
    report.append(f"layout issues: {len(issues)}")
    report += ["  " + x for x in issues]

    # fonts actually used for every text node (catches silent system fallbacks)
    cdp = ctx.new_cdp_session(page)
    cdp.send("DOM.enable")
    cdp.send("CSS.enable")
    doc = cdp.send("DOM.getDocument", {"depth": -1})
    ids = cdp.send("DOM.querySelectorAll", {"nodeId": doc["root"]["nodeId"], "selector": "section.page *"})["nodeIds"]
    used, bad = {}, []
    for nid in ids:
        try:
            fonts = cdp.send("CSS.getPlatformFontsForNode", {"nodeId": nid})["fonts"]
        except Exception:
            continue
        for f in fonts:
            used[f["familyName"]] = used.get(f["familyName"], 0) + f["glyphCount"]
            fam = f["familyName"].replace(" (Fontations)", "")
            if not any(fam == a or fam.startswith(a + " ") for a in ALLOWED):
                bad.append((nid, f["familyName"], f["glyphCount"]))
    report.append("fonts used (glyphs): " + json.dumps(used, ensure_ascii=False))
    for nid, fam, cnt in bad[:40]:
        node = cdp.send("DOM.describeNode", {"nodeId": nid})["node"]
        try:
            html = cdp.send("DOM.getOuterHTML", {"nodeId": nid})["outerHTML"][:160]
        except Exception:
            html = node.get("nodeName")
        report.append(f"  FALLBACK {fam} x{cnt}: {html}")

    page.emulate_media(media="print")
    page.pdf(path=str(PDF), width="297mm", height="210mm", print_background=True, prefer_css_page_size=True)
    page.emulate_media(media="screen")

    secs = page.query_selector_all("section.page")
    for i, s in enumerate(secs):
        s.screenshot(path=str(OUT / "qa" / f"p{i + 1:02d}.png"))
    ctx2 = br.new_context(viewport={"width": 1123, "height": 794}, device_scale_factor=0.625)
    p2 = ctx2.new_page()
    p2.goto(SRC.as_uri(), wait_until="load")
    p2.evaluate("document.fonts.ready.then(() => true)")
    for i, s in enumerate(p2.query_selector_all("section.page")):
        s.screenshot(path=str(OUT / "preview" / f"p{i + 1:02d}.png"))
    br.close()

names, files, pages = pdf_fonts(PDF)
report.append(f"pdf: {PDF.stat().st_size} bytes, pages={pages}, embedded font files={files}")
report.append("pdf fonts: " + ", ".join(names))
(OUT / "report.txt").write_text("\n".join(report) + "\n", encoding="utf-8")
print("\n".join(report))
