#!/usr/bin/env node
/**
 * Portable preview: copies the build (site/) to preview-portable/ and rewrites every absolute
 * `/handbook/...` reference to a relative one, so the pages open straight from disk (file://)
 * or from any path prefix.
 *
 * - Links to directories get an explicit `index.html` (file:// has no directory index).
 * - External ES module scripts are re-bundled as classic deferred scripts (browsers refuse
 *   module scripts from file://). Inline modules are left alone — they need no fetch.
 * - The language picker navigates with `location.href` instead of `location.pathname`.
 * - Pagefind search needs a server and may not work from file://. Everything else does.
 *
 * Usage: npm run build && npm run preview:portable
 */
import fs from 'node:fs/promises';
import path from 'node:path';
import { build } from 'esbuild';

const ROOT = path.resolve('site');
const OUT = path.resolve('preview-portable');
const BASE = '/handbook/';

await fs.rm(OUT, { recursive: true, force: true });
await fs.cp(ROOT, OUT, { recursive: true });

const walk = async (dir) =>
  (await fs.readdir(dir, { withFileTypes: true })).flatMap((e) =>
    e.isDirectory() ? [] : [path.join(dir, e.name)],
  ).concat(
    ...(await Promise.all(
      (await fs.readdir(dir, { withFileTypes: true })).filter((e) => e.isDirectory()).map((e) => walk(path.join(dir, e.name))),
    )),
  );

const files = await walk(OUT);
const relRoot = (file) => {
  const r = path.relative(path.dirname(file), OUT).split(path.sep).join('/');
  return r ? r + '/' : './';
};

/** Turn "<rel>some/dir/" or "<rel>some/dir/#x" into ".../index.html[#x]" when it points at a directory. */
const withIndex = async (file, url) => {
  const m = url.match(/^([^#?]*)([?#].*)?$/);
  let [p, rest = ''] = [m[1], m[2]];
  if (!p || /^[a-z]+:/i.test(p)) return url;
  const abs = path.resolve(path.dirname(file), p);
  if (p.endsWith('/') || (await fs.stat(abs).then((s) => s.isDirectory(), () => false))) {
    p = (p.endsWith('/') ? p : p + '/') + 'index.html';
  }
  return p + rest;
};

// 1. Re-bundle each page's external module scripts into ONE classic IIFE script, so chunks
//    they share (custom elements, helpers) are included — and defined — only once.
const bundles = new Map();
const bundleModules = async (srcs) => {
  const key = srcs.join('|');
  if (bundles.has(key)) return bundles.get(key);
  const outfile = path.join(OUT, '_astro', `portable-${bundles.size}.js`);
  await build({
    stdin: { contents: srcs.map((s) => `import ${JSON.stringify('./' + path.basename(s))};`).join('\n'), resolveDir: path.join(OUT, '_astro') },
    bundle: true, format: 'iife', outfile, logLevel: 'silent', target: 'es2020',
  });
  bundles.set(key, outfile);
  return outfile;
};

let pages = 0;
for (const file of files) {
  if (file.endsWith('.html')) {
    pages++;
    const rel = relRoot(file);
    let s = await fs.readFile(file, 'utf8');

    // Module scripts with a src → one classic deferred bundle per page.
    const mods = [...s.matchAll(/<script type="module" src="(\/handbook\/[^"]+)"><\/script>/g)];
    if (mods.length) {
      const out = await bundleModules(mods.map(([, src]) => src));
      const relOut = rel + path.relative(OUT, out).split(path.sep).join('/');
      mods.forEach(([tag], i) => { s = s.replace(tag, i === 0 ? `<script defer src="${relOut}"></script>` : ''); });
    }

    // Absolute base references → relative.
    for (const q of ['"', "'", '(']) s = s.replaceAll(q + BASE, q + rel);
    s = s.replaceAll(`"${BASE.slice(0, -1)}"`, `"${rel}"`);

    // Directory links → explicit index.html (href and <option value>).
    const attrs = [...s.matchAll(/\b(href|value)="([^"]*)"/g)];
    const done = new Map();
    for (const [whole, attr, url] of attrs) {
      if (done.has(whole) || !(url.startsWith('./') || url.startsWith('../'))) continue;
      if (/\.[a-z0-9]{2,5}([?#].*)?$/i.test(url.replace(/\/$/, ''))) continue; // a file, not a page
      done.set(whole, `${attr}="${await withIndex(file, url)}"`);
    }
    for (const [from, to] of done) s = s.replaceAll(from, to);
    if (rel === './') s = s.replaceAll('href="./"', 'href="./index.html"');

    // Language picker: navigate by href so relative values resolve.
    s = s.replaceAll('window.location.pathname=t.currentTarget.value', 'window.location.href=t.currentTarget.value');

    await fs.writeFile(file, s);
  } else if (file.endsWith('.css')) {
    const rel = relRoot(file);
    let s = await fs.readFile(file, 'utf8');
    for (const q of ['', '"', "'"]) s = s.replaceAll(`url(${q}${BASE}`, `url(${q}${rel}`);
    await fs.writeFile(file, s);
  }
}

console.log(`preview-portable/: ${pages} pages rewritten, ${bundles.size} script bundles.`);
console.log(`Open ${path.join(OUT, 'index.html')} in a browser.`);
