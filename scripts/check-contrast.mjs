#!/usr/bin/env node
/**
 * WCAG 2.x contrast gate for semantic colour tokens.
 *
 * Every semantic token that declares
 *   $extensions["life.albertgreen"].contrast = { on: [bg token paths], level }
 * is checked against each listed background, in both themes.
 *   level "text"      → ≥ 4.5:1 (WCAG 1.4.3 AA, normal text)
 *   level "large"     → ≥ 3:1   (WCAG 1.4.3 AA, large text ≥ 24px / 18.66px bold)
 *   level "non-text"  → ≥ 3:1   (WCAG 1.4.11 AA, UI boundaries, focus, icons)
 * Translucent colours are composited over the theme canvas first.
 *
 * Writes dist/contrast.json (used by the docs) and exits 1 on any failure.
 */
import fs from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const DIST = path.join(ROOT, 'dist');
const MIN = { text: 4.5, large: 3, 'non-text': 3 };

const read = async (f) => JSON.parse(await fs.readFile(path.join(DIST, f), 'utf8'));
const base = await read('tokens.json');
const lightOverrides = await read('tokens.light.json');

export function parseColor(input) {
  const s = String(input).trim().toLowerCase();
  let m = s.match(/^#([0-9a-f]{3,8})$/);
  if (m) {
    let h = m[1];
    if (h.length <= 4) h = [...h].map((c) => c + c).join('');
    const n = (i) => parseInt(h.slice(i, i + 2), 16);
    return { r: n(0), g: n(2), b: n(4), a: h.length === 8 ? n(6) / 255 : 1 };
  }
  m = s.match(/^rgba?\(([^)]+)\)$/);
  if (m) {
    const [r, g, b, a = '1'] = m[1].split(/[\s,/]+/).filter(Boolean);
    return { r: +r, g: +g, b: +b, a: parseFloat(a) };
  }
  throw new Error(`Unsupported colour: ${input}`);
}

const over = (fg, bg) => ({
  r: fg.r * fg.a + bg.r * (1 - fg.a),
  g: fg.g * fg.a + bg.g * (1 - fg.a),
  b: fg.b * fg.a + bg.b * (1 - fg.a),
  a: 1,
});
const lum = ({ r, g, b }) => {
  const f = (v) => ((v /= 255) <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4);
  return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b);
};
export const ratio = (a, b) => {
  const [x, y] = [lum(a), lum(b)].sort((p, q) => q - p);
  return (x + 0.05) / (y + 0.05);
};

const themes = {
  dark: base,
  light: { ...base, ...lightOverrides },
};

const byPath = (map) => Object.fromEntries(Object.values(map).map((t) => [t.path, t]));
const results = [];
let failures = 0;

for (const [theme, map] of Object.entries(themes)) {
  const tokens = byPath(map);
  const canvas = parseColor(tokens['color.bg.canvas'].value);
  const solid = (p) => {
    const c = parseColor(tokens[p].value);
    return c.a < 1 ? over(c, canvas) : c;
  };
  for (const t of Object.values(tokens)) {
    if (!t.contrast || t.layer !== 'semantic') continue;
    const { on, level } = t.contrast;
    for (const bgPath of on) {
      const bg = solid(bgPath);
      const fgRaw = parseColor(t.value);
      const fg = fgRaw.a < 1 ? over(fgRaw, bg) : fgRaw;
      const r = ratio(fg, bg);
      const pass = r >= MIN[level];
      if (!pass) failures++;
      results.push({ theme, fg: t.path, fgValue: t.value, bg: bgPath, bgValue: tokens[bgPath].value, level, ratio: Math.round(r * 100) / 100, min: MIN[level], pass });
    }
  }
}

await fs.writeFile(path.join(DIST, 'contrast.json'), JSON.stringify(results, null, 2) + '\n');

const pad = (s, n) => String(s).padEnd(n);
console.log(`${pad('theme', 6)} ${pad('foreground', 30)} ${pad('background', 18)} ${pad('level', 9)} ratio`);
for (const r of results) {
  const mark = r.pass ? '✓' : '✗';
  console.log(`${pad(r.theme, 6)} ${pad(r.fg, 30)} ${pad(r.bg.replace('color.', ''), 18)} ${pad(r.level, 9)} ${r.ratio.toFixed(2).padStart(5)} ${mark}${r.pass ? '' : `  (needs ${r.min})`}`);
}
console.log(`\n${results.length - failures}/${results.length} pairs pass WCAG 2.2 AA.`);
if (failures) {
  console.error(`✗ ${failures} pair(s) below the minimum. Fix the semantic tokens before shipping.`);
  process.exit(1);
}
