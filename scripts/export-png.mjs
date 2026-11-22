#!/usr/bin/env node
/** Rasterise the outline SVG logos to PNG (no fonts involved — SVGs are pure paths). */
import fs from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import sharp from 'sharp';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const SRC = path.join(ROOT, 'public/assets/logo');
const OUT = path.join(ROOT, 'public/assets/png');
await fs.mkdir(OUT, { recursive: true });

const jobs = [
  ['monogram-gradient-on-dark', 'monogram-512', { width: 512 }],
  ['monogram-gradient-on-dark', 'monogram-180', { width: 180 }],
  ['monogram-gradient-on-dark', 'monogram-32', { width: 32 }],
  ['favicon-16', 'favicon-16', { width: 16 }],
  ['monogram-white', 'monogram-white-512', { width: 512 }],
  ['monogram-dark', 'monogram-dark-512', { width: 512 }],
  ['wordmark-horizontal-gradient-on-dark', 'wordmark-horizontal-gradient-on-dark@2x', { width: 1600 }],
  ['wordmark-horizontal-gradient-on-light', 'wordmark-horizontal-gradient-on-light@2x', { width: 1600 }],
  ['wordmark-horizontal-white', 'wordmark-horizontal-white@2x', { width: 1600 }],
  ['wordmark-horizontal-dark', 'wordmark-horizontal-dark@2x', { width: 1600 }],
  ['wordmark-stacked-gradient-on-dark', 'wordmark-stacked-gradient-on-dark@2x', { width: 800 }],
  ['wordmark-stacked-dark', 'wordmark-stacked-dark@2x', { width: 800 }],
];

for (const [src, out, { width }] of jobs) {
  const svg = await fs.readFile(path.join(SRC, `${src}.svg`));
  const intrinsic = Number(/width="([\d.]+)"/.exec(svg.toString())?.[1] ?? width);
  const density = Math.min(2400, Math.max(72, Math.ceil((72 * width) / intrinsic) * 2));
  await sharp(svg, { density }).resize({ width }).png({ compressionLevel: 9 }).toFile(path.join(OUT, `${out}.png`));
  console.log('  ✓', `${out}.png`);
}
