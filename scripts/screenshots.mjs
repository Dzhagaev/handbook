#!/usr/bin/env node
/**
 * Visual QA: screenshots of key pages at 1440 px and 390 px, dark and light.
 * Usage: npm run preview (in another shell), then  node scripts/screenshots.mjs [baseUrl] [outDir]
 * baseUrl includes the site base, e.g. http://localhost:4321/handbook
 * Also reports horizontal overflow at 390 px.
 */
import { createRequire } from 'node:module';
// Playwright is not a project dependency (CI doesn't need it); resolve a global install via NODE_PATH.
const { chromium } = createRequire(import.meta.url)('playwright');
import fs from 'node:fs/promises';

const BASE = process.argv[2] ?? 'http://localhost:4321/handbook';
const OUT = process.argv[3] ?? 'docs-internal/screens-hub';
const ONLY = process.env.ONLY?.split(',');
const pages = [
  ['home-en', '/'],
  ['home-ru', '/ru/'],
  ['work', '/work/'],
  ['work-rosindustry', '/work/rosindustry/'],
  ['engineering-ai', '/engineering/ai/'],
  ['work-with-me', '/work-with-me/'],
  ['brand-logo', '/brand/logo/'],
].filter(([n]) => !ONLY || ONLY.includes(n));
const widths = (process.env.WIDTHS ?? '1440,390').split(',').map(Number);
const themes = (process.env.THEMES ?? 'dark,light').split(',');
const full = process.env.FULL !== '0';

await fs.mkdir(OUT, { recursive: true });
const browser = await chromium.launch();
const problems = [];
for (const theme of themes) {
  for (const width of widths) {
    const ctx = await browser.newContext({ viewport: { width, height: width > 800 ? 900 : 844 }, deviceScaleFactor: width > 800 ? 1 : 2 });
    await ctx.addInitScript((t) => localStorage.setItem('starlight-theme', t), theme);
    const page = await ctx.newPage();
    for (const [name, path] of pages) {
      await page.goto(BASE + path, { waitUntil: 'networkidle' });
      await page.evaluate(() => document.fonts.ready);
      // Trigger lazy images before a full-page capture.
      await page.evaluate(async () => {
        document.querySelectorAll('img[loading="lazy"]').forEach((i) => (i.loading = 'eager'));
        await Promise.all([...document.images].map((i) => (i.complete ? null : new Promise((r) => { i.onload = i.onerror = r; }))));
      });
      const overflow = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
      if (overflow > 0) {
        const culprits = await page.evaluate(() => [...document.querySelectorAll('body *')]
          .filter((el) => el.getBoundingClientRect().right > window.innerWidth + 1)
          .slice(0, 5).map((el) => `${el.tagName.toLowerCase()}.${[...el.classList].join('.')}`));
        problems.push(`${name} ${width}px ${theme}: overflow ${overflow}px → ${culprits.join(', ')}`);
      }
      const file = `${OUT}/${name}-${width}-${theme}.png`;
      await page.screenshot({ path: file, fullPage: full });
      console.log('  ✓', file);
    }
    await ctx.close();
  }
}
await browser.close();
if (problems.length) { console.log('\nOverflow:\n' + problems.join('\n')); process.exitCode = 1; }
