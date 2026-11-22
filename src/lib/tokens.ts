import base from '../../dist/tokens.json';
import lightOverrides from '../../dist/tokens.light.json';
import contrastResults from '../../dist/contrast.json';

export interface FlatToken {
  value: unknown;
  type: string;
  path: string;
  layer: 'primitive' | 'semantic' | 'component';
  description?: string;
  ref?: string;
  contrast?: { on: string[]; level: string; note?: string };
}
export interface ContrastResult {
  theme: 'dark' | 'light'; fg: string; fgValue: string; bg: string; bgValue: string;
  level: string; ratio: number; min: number; pass: boolean;
}

export const dark = base as unknown as Record<string, FlatToken>;
export const light = lightOverrides as unknown as Record<string, FlatToken>;
export const contrast = contrastResults as unknown as ContrastResult[];

export const all = Object.entries(dark).map(([name, t]) => ({ name, ...t }));
export const byPath = (p: string) => all.find((t) => t.path === p);
export const group = (prefix: string) => all.filter((t) => t.path.startsWith(prefix + '.'));
export const lightValue = (name: string) => light[name]?.value;
export const cssVar = (name: string) => `var(--${name})`;
export const str = (v: unknown) => (typeof v === 'string' ? v : Array.isArray(v) ? v.join(', ') : JSON.stringify(v));

/* WCAG maths (mirrors scripts/check-contrast.mjs) */
export function hexToRgb(hex: string) {
  let h = hex.replace('#', '');
  if (h.length <= 4) h = [...h].map((c) => c + c).join('');
  const n = (i: number) => parseInt(h.slice(i, i + 2), 16);
  return { r: n(0), g: n(2), b: n(4), a: h.length === 8 ? n(6) / 255 : 1 };
}
const lum = ({ r, g, b }: { r: number; g: number; b: number }) => {
  const f = (v: number) => ((v /= 255) <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4);
  return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b);
};
export function ratio(a: string, b: string) {
  const [x, y] = [lum(hexToRgb(a)), lum(hexToRgb(b))].sort((p, q) => q - p);
  return Math.round(((x + 0.05) / (y + 0.05)) * 100) / 100;
}
/** Pick the more legible label colour for a solid swatch. */
export function onColor(hex: string) {
  return ratio(hex, '#ffffff') >= ratio(hex, '#0b1020') ? '#ffffff' : '#0b1020';
}
