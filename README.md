# Albert Green Handbook

How **Albert Green** designs, builds, and runs data-intensive, security-critical systems — in public.
Case studies, engineering standards, how to work together, and the brand system behind it all.
Published at **[albertgreen.life/handbook](https://albertgreen.life/handbook/)** in English and Russian.

Repository: `Dzhagaev/handbook`. See [CHANGELOG.md](CHANGELOG.md).

## What's inside

| Section | URL | Source |
| --- | --- | --- |
| Home | `/handbook/` | `src/content/docs/index.mdx` + `src/components/hub/HubHero.astro` |
| About | `/handbook/about/` | `src/content/docs/about.mdx` |
| Work — six case studies | `/handbook/work/…` | `src/content/docs/work/`, facts in `src/data/cases.ts` |
| Engineering — principles, data, security, operations, AI, stack | `/handbook/engineering/…` | `src/content/docs/engineering/` |
| Work with me | `/handbook/work-with-me/` | `src/content/docs/work-with-me.mdx` |
| Brand — identity, design system, components, resources | `/handbook/brand/…` | `src/content/docs/brand/` |
| Changelog | `/handbook/changelog/` | `src/content/docs/changelog.mdx` |

Russian lives under `/handbook/ru/…` (`src/content/docs/ru/`).

| Path | What it is |
| --- | --- |
| `tokens/` | W3C DTCG tokens in three layers: `primitive/` → `semantic/{dark,light}` → `component/` |
| `dist/` | Generated token builds (CSS, SCSS, JS, JSON, Tailwind preset). Not committed; run `npm run tokens` |
| `public/assets/logo/`, `public/assets/png/` | Outlined logo SVGs and PNG exports |
| `public/assets/work/` | Public product screenshots used in the case studies |
| `src/styles/brand.css` | Component CSS (`.ag-*` classes), tokens only |
| `src/components/brand/` | The ten documented UI components |
| `src/components/hub/` | Handbook components: `ArchDiagram`, `CaseHeader`, `CaseCard`, `Pillar`, `Principle`, `Engagement`, `CtaBand`, `StackGroups` |
| `src/lib/url.ts` | `withBase()` / `page()` — every hand-written link in a component goes through these |
| `scripts/` | Token build, contrast gate, logo outlining, PNG export, screenshots, portable preview |
| `brandbook/` | Source of the 32-page brand book (Python + headless Chromium). Output: `public/assets/brandbook/albert-green-brand-book-v3.pdf`, published at [albertgreen.life/handbook/assets/brandbook/albert-green-brand-book-v3.pdf](https://albertgreen.life/handbook/assets/brandbook/albert-green-brand-book-v3.pdf) |

## Quick start

```sh
nvm use          # Node 22
npm ci
npm run dev      # http://localhost:4321/handbook/
```

| Script | Does |
| --- | --- |
| `npm run tokens` | Builds `tokens/` into `dist/` with Style Dictionary v5 |
| `npm run contrast` | Checks every declared text/UI pair against WCAG 2.2 AA in both themes and fails the build if one is below |
| `npm run build` | Tokens, then contrast, then the static site (output in `site/`) |
| `npm run check` | Tokens, contrast, `astro check`, and the build. This is what CI runs |
| `npm run preview` | Serves the build at `http://localhost:4321/handbook/` |
| `npm run preview:portable` | Builds, then writes `preview-portable/`: a copy with every `/handbook/…` link made relative, so it opens from `file://` or any path prefix (search needs a server) |
| `npm run screenshots` | Visual QA at 1440 and 390 px, dark and light (needs Playwright; run `npm run preview` first) |
| `npm run logos` | Re-outlines the logos from the Bebas Neue subset and re-exports the PNGs. Needs `python3 -m pip install fonttools brotli uharfbuzz` |

### Base path

The site is built with Astro `base: '/handbook'`. Starlight prefixes its own links; content links
are written with the `/handbook/` prefix, and components use `withBase()` / `page()` from
`src/lib/url.ts`. Don't hard-code root-relative links without the base.

### Publication rules

The handbook is public. Case studies use only facts that are public on albertgreen.life. Nothing in
the source names a host, IP address, port, server or hosting provider, software version, network
layout, admin URL, or an e-mail address other than `info@albertgreen.life`.

## Using the tokens

`npm run tokens` writes:

| File | Format |
| --- | --- |
| `dist/tokens.css` | CSS custom properties (`--ag-*`). Dark by default; light under `[data-theme="light"]` or `prefers-color-scheme: light`. Works on any subtree |
| `dist/tokens.json` | Flat map (dark/default), with path, layer, alias reference, and contrast metadata |
| `dist/tokens.light.json` | Light-theme overrides |
| `dist/tokens.scss` | SCSS variables. Primitives are raw values; semantic and component variables point at CSS variables so they follow the theme |
| `dist/tokens.js` | ESM: named exports (`agColorBgCanvas`), `tokens`, `lightTokens`, `cssVar()` |
| `dist/tailwind-preset.js` | Tailwind CSS v3 preset (colors, type, spacing, radius, shadows, motion) |

```html
<link rel="stylesheet" href="tokens.css" />
<html data-theme="dark">  <!-- or "light"; omit it to follow the OS -->
```

```css
.card {
  background: var(--ag-card-bg);
  border: 1px solid var(--ag-card-border);
  border-radius: var(--ag-card-radius);
}
```

```js
// tailwind.config.js
import preset from './dist/tailwind-preset.js';
export default { presets: [preset], content: ['./src/**/*.{astro,html,js,ts}'] };
```

### A note on the color format

Colors are authored as **hex strings** (`#rrggbb` / `#rrggbbaa`), not as DTCG 2025.10 color
objects (`{ "colorSpace": "srgb", "components": [...] }`). Style Dictionary v5's built-in color
transforms and formats don't handle the object form end to end, and hex keeps every output (CSS,
SCSS, JS, Tailwind, the contrast checker) correct. We'll migrate once Style Dictionary supports the
object form natively. Two other deviations: fluid sizes (`clamp()`) are stored as `dimension`
strings, and the gradient angle is stored in `$extensions["life.albertgreen"].angle`.

## Accessibility

Every semantic text and UI color declares the backgrounds it's used on:

```json
"$extensions": { "life.albertgreen": { "contrast": { "on": ["color.bg.canvas"], "level": "text" } } }
```

`npm run contrast` composites translucent colors over the canvas and checks text pairs at 4.5:1
and large-text/non-text pairs at 3:1. **Current result: 82 of 82 pairs pass** in dark and light.
Values changed from the original spec to pass are listed in the
[Changelog](CHANGELOG.md#changed-relative-to-the-live-site).

## Logos

All logo files are outlined `<path>` geometry generated from the self-hosted Bebas Neue subset
(HarfBuzz shaping with kerning). They contain no `<text>` and need no fonts. **Never retype the
logo in live text.**

| Mark | Variants |
| --- | --- |
| `wordmark-horizontal-*` | `gradient-on-dark`, `gradient-on-light`, `white`, `dark` |
| `wordmark-stacked-*` | `gradient-on-dark`, `gradient-on-light`, `white`, `dark` |
| `monogram-*` | `gradient-on-dark` (with plate), `white`, `dark` |
| `favicon-16` | 16 px only: `AG` without the dot |

## Deployment

The handbook is a static site served under **`albertgreen.life/handbook`**, next to the main site.
The container builds it and serves it with unprivileged nginx on port 8080 from `/handbook/`, with
security headers (strict CSP included) and long-lived caching for fingerprinted assets.

```sh
docker build -t albertgreen/handbook .
docker run --rm -p 8080:8080 albertgreen/handbook   # http://localhost:8080/handbook/
```

`docker-compose.yml` runs the `handbook` service on the external `proxy` network behind Traefik.
Its router matches `Host(albertgreen.life) && PathPrefix(/handbook)` with `priority=100`, above the
main site's `Host(albertgreen.life)` router, so `/handbook/*` comes here and everything else stays
with the main site. The prefix is not stripped — the build expects it. Set `TRAEFIK_CERTRESOLVER`
to your resolver's name; it defaults to `letsencrypt`.

## Stack

Astro 5 + Starlight 0.37, Style Dictionary 5, self-hosted WOFF2 subsets (Bebas Neue, Oswald, Outfit,
Manrope, JetBrains Mono) split by `unicode-range`. No external CDNs.

## License

- **Code, build scripts, design tokens, and documentation text:** [MIT](LICENSE).
- **The Albert Green name, logos, monogram, and photography:** all rights reserved. See [BRAND-LICENSE.md](BRAND-LICENSE.md).
- **Typefaces:** SIL Open Font License 1.1, by their respective authors.

Contributions: see [CONTRIBUTING.md](CONTRIBUTING.md).
