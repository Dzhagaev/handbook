# Albert Green — Brand book v3 «Evergreen» (PDF)

Source of the identity book `public/assets/brandbook/albert-green-brand-book-v3.pdf`:
A4 landscape, 32 pages, 21 sections, fonts embedded, all marks and graphics vector.

Every color, gradient and logo is read from this repository at build time — `tokens/primitive/*.tokens.json`,
`tokens/semantic/{dark,light}.tokens.json`, `public/assets/logo/*.svg`, `src/assets/fonts/*.woff2` — so the book
follows the tokens. Contrast ratios are computed in code (WCAG 2.x relative luminance), never typed by hand.

## Files

| File | What |
| --- | --- |
| `src/lib.py` | tokens, WCAG math, CMYK, base64 `@font-face`, logo inliner, node-network motif, 18 icons |
| `src/pages.py` | the 32 pages (one `page(...)` call each) |
| `src/style.css` | print stylesheet: 297 × 210 mm pages, 12-col grid, 18 mm side margins, 4 mm rhythm, footer |
| `src/build.py` | assembles one self-contained HTML (fonts, logos inlined; TOC and footers generated) |
| `src/render.py` | Chromium + Playwright: HTML → PDF, page PNGs, automatic QA report |

## Build

1. HTML (any machine, Python 3.9+, standard library only):

   ```sh
   cd brandbook/src && python3 build.py            # -> brandbook/out/albert-green-brand-book-v3.html
   ```

2. PDF + PNGs + QA — needs Chromium and Python Playwright, works offline, e.g. in the `ri-playwright:1.55` image:

   ```sh
   docker run --rm --network none -u "$(id -u):$(id -g)" -e HOME=/tmp \
     -v "$PWD/brandbook:/w" -w /w ri-playwright:1.55 \
     python3 src/render.py out/albert-green-brand-book-v3.html out/render
   ```

   Output in `out/render/`: `albert-green-brand-book-v3.pdf`, `qa/pNN.png` (1123 × 794 px),
   `preview/pNN.png` (60 dpi) and `report.txt`.

3. Copy the PDF to `public/assets/brandbook/`. Page previews go to `brandbook/preview/` (not committed).

## QA (`report.txt`)

- **layout issues** — text outside the page, clipped by an `overflow` box, or touching the running footer. Must be 0.
- **fonts used** — the font Chromium actually used for every text node (`CSS.getPlatformFontsForNode`);
  any family other than Bebas Neue, Oswald, Outfit, Manrope or JetBrains Mono is listed as `FALLBACK`. Must be empty.
- **pdf fonts** — `/FontName` entries of the embedded font files. The variable fonts appear under their default
  instance names (`Outfit-Thin`, `Manrope-ExtraLight`); the weights used are 300–700.

Then look at every page PNG. Glyphs outside the Latin and Cyrillic subsets (→, ≈, ✓, ♥, emoji) are not in
the brand fonts: draw them as SVG (`heart()`, `arrow()`, `check()` in `lib.py`) or rephrase.

## Content rules

Only verified facts about Albert Green and his products (see `src/pages.py`). The only contact shown is
`info@albertgreen.life`, and only on the stationery mockups. No phone numbers, addresses, legal name,
server names or IPs.
