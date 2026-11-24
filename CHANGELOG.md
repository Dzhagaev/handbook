# Changelog

All notable changes to the Albert Green Handbook and its brand system. Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/); versions follow [SemVer](https://semver.org/) for the token API.

## [2.1.1] — 2026-11-24 — iNCRYPTO facts match incrypto.me

### Changed

- iNCRYPTO case (EN/RU), its card line, tags and screenshot now match the live site: one account and ledger, six of eight networks on own nodes, wallet available, exchange (nine assets, routed to a major trading venue) and merchant payments in pre-launch. Removed claims that are no longer true (no sign-up, 20+ coins, named venues, "live in production" for the exchange); the Security baseline no longer cites iNCRYPTO for "no accounts".

## [2.1.0] — 2026-11-24 — One identity across albertgreen.life, the handbook, and the brief

### Changed

- Header rebuilt as on albertgreen.life (floating, no bar): wordmark “ALBERT GREEN.” → albertgreen.life in the page language, “/ handbook” → handbook home, compact search pill, status pill → start.albertgreen.life, social pill, compact theme toggle, EN/RU pill. Overrides: `Header`, `SiteTitle`, `SocialIcons`, `ThemeSelect`, `LanguageSelect`, `MobileMenuFooter`; shared styles in `src/styles/ag-shell.css` (copied verbatim into the brief).
- Buttons match albertgreen.life (tokens `button.*` → new semantic `action.button.*`; radius 6 px, label 0.74 rem).
- RU pages use Manrope for all body text (Manrope Latin subset added); EN pages keep Outfit.
- Lead paragraphs: weight 400, new `text.lead` token (`ink.200` dark / `ink.700` light).
- Article text 17 px, measure ~70 characters per line (`--ag-measure`: 34 rem EN, 40 rem RU); table of contents line-height 1.45.
- Mobile menu: language, theme, social and status at the top; EN/RU also in the header on pages without the menu.

### Removed

- The “albertgreen.life” back-link pill in the header (the wordmark links home now).

## [2.0.0] — 2026-11-22 — Albert Green Handbook

The brand guide becomes a public handbook at **albertgreen.life/handbook** (repository `Dzhagaev/handbook`).

### Added

- Home, About, Work (six case studies), Engineering (principles, data, security, operations, AI, stack), Work with me, and a site-wide changelog — in English and Russian.
- `ArchDiagram`, `CaseHeader`, `CaseCard`, `Pillar`, `Principle`, `Engagement`, `CtaBand`, and `StackGroups` components (`src/components/hub/`), all on brand tokens.
- `src/data/cases.ts` — one source for case facts used by the home grid, the work index, and each case header.
- `npm run preview:portable` — a copy of the build with relative links that works from `file://` and under any prefix.
- Header link back to albertgreen.life.

### Changed

- Astro `base: '/handbook'`, `site: 'https://albertgreen.life'`.
- The brand guide and design system moved under `/handbook/brand/` (identity, design system, components, resources); the Brand group is collapsed in the sidebar.
- Brand files moved from `public/brand/` to `public/assets/` (served at `/handbook/assets/`).
- Role line: “Systems Architect · Full-Stack Engineer” → “Systems Architect · Data · Security · Infrastructure”.
- Container serves the site from `/handbook/`; Traefik routes `Host(albertgreen.life) && PathPrefix(/handbook)` with a priority above the main site.
- Package renamed to `albert-green-handbook`.

## [1.0.0-draft] — 2026-11-22

First systematized version, extracted from albertgreen.life (`site.css?v=5`, `fonts.css?v=2`). Status: **pending final approval**.

### Decisions

- **Palette** stays Electric Indigo `#6c63ff` + Signal Cyan `#00d4ff`. Green is not promoted to a lead color.
- **Body type** stays Outfit (Latin) + Manrope (Cyrillic).

### Added

- W3C DTCG tokens in three layers (primitive → semantic → component), built with Style Dictionary v5 into CSS, SCSS, JS, JSON, and a Tailwind v3 preset.
- Full **light theme** for documents, print, and light-mode visitors.
- Full primitive scales (50–950) for violet, cyan, rose, mint; a 16-step ink scale; `danger` for forms.
- WCAG contrast gate (`npm run contrast`) in CI.
- Outlined, font-independent logo SVGs and PNG exports; stacked wordmark; mono white and mono dark versions; on-light gradient.
- Ten documented components with live previews: Button, Eyebrow & section heading, Card & project card, Stat, Chip, Status pill, Language switch, Terminal block (with capability bars), Form field, Footer.

### Changed (relative to the live site)

- **Type scale:** 30+ ad-hoc font sizes → 11 named, fluid steps.
- **Radius:** 10 values → 8 named steps + the 22 % plate.
- **Dim text** `rgba(232,234,246,.38)` (3.0:1) → `text.tertiary` `#7e808a` (≥ 4.75:1).
- **Primary button:** translucent indigo with white text on `#6c63ff` hover (4.32:1) → solid `violet.600` (5.47:1), hover `violet.700` (7.01:1) + glow.
- **Light `text.tertiary`:** spec value `#6b6e7b` (4.45:1 on `bg.raised`) → `#666975` (≥ 4.8:1).
- **Light `status.online`:** `mint.700` (2.9:1 on surface) → `mint.800`.
- **New `border.control`** for inputs: the 20 % indigo border (1.6:1) can’t identify a control on its own.
- **Language switch active state:** translucent gradient → solid `action.primary.bg`.
- **Stack chips** lose their hover glow (they aren’t interactive).
- **Contact form** labels become visible.
- **Monogram:** `AG.` with the dot everywhere at ≥ 32 px, including the e-mail mark; `AG` only for the 16 px favicon.

### To do after approval

- Ship the token CSS and component classes to albertgreen.life and retire the literals in `site.css`.
- Replace the e-mail mark (`AG` → `AG.`).
- Migrate colors to DTCG 2025.10 color objects once Style Dictionary supports them end to end.
