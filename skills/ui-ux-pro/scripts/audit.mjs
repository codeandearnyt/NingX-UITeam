#!/usr/bin/env node
/**
 * ui-ux-pro · deterministic UI audit
 *
 * Usage:
 *   node scripts/audit.mjs <url> [--out <dir>] [--json] [--full]
 *
 * Requires Playwright (not bundled):
 *   npm i -D playwright && npx playwright install chromium
 *
 * Checks desktop/mobile/reduced-motion states for console errors, failed
 * requests, overflow, missing names/labels/alt, duplicate IDs, broken images,
 * touch-target warnings and un-gated motion. Exits 1 on hard-gate failures.
 */
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';

const args = process.argv.slice(2);
const url = args.find(a => !a.startsWith('--'));
const jsonOut = args.includes('--json');
const fullPage = args.includes('--full');
const outIdx = args.indexOf('--out');
const outDir = outIdx >= 0 ? args[outIdx + 1] : null;

if (!url || args.includes('--help')) {
  console.log('Usage: node scripts/audit.mjs <url> [--out <dir>] [--json] [--full]');
  process.exit(url ? 0 : 2);
}

let chromium;
try {
  ({ chromium } = await import('playwright'));
} catch {
  try {
    const requireFromCwd = createRequire(path.join(process.cwd(), 'package.json'));
    ({ chromium } = requireFromCwd('playwright'));
  } catch {
    console.error('Playwright is required. Install it in the project:\n  npm i -D playwright && npx playwright install chromium');
    process.exit(2);
  }
}

if (outDir) fs.mkdirSync(outDir, { recursive: true });

const VIEWPORTS = [
  { name: 'desktop', viewport: { width: 1440, height: 900 }, reducedMotion: 'no-preference' },
  { name: 'mobile', viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, reducedMotion: 'no-preference' },
  { name: 'reduced', viewport: { width: 1280, height: 800 }, reducedMotion: 'reduce' },
];

const report = { url, generatedAt: new Date().toISOString(), results: [], failures: [], warnings: [] };
const browser = await chromium.launch();

for (const vp of VIEWPORTS) {
  const ctx = await browser.newContext({ ...vp });
  const page = await ctx.newPage();
  const errors = [];
  const requests = [];
  page.on('pageerror', e => errors.push(`pageerror: ${e.message}`));
  page.on('console', m => { if (m.type() === 'error') errors.push(`console: ${m.text()}`); });
  page.on('requestfailed', r => errors.push(`requestfailed: ${r.url()} (${r.failure()?.errorText || 'failed'})`));
  page.on('response', r => { if (r.status() >= 400) errors.push(`http ${r.status()}: ${r.url()}`); });
  page.on('request', r => { try { if (new URL(r.url()).origin !== new URL(url).origin) requests.push(r.url()); } catch {} });

  await page.addInitScript(() => {
    window.__lcp = 0;
    try {
      new PerformanceObserver(list => {
        const entries = list.getEntries();
        const last = entries[entries.length - 1];
        if (last) window.__lcp = Math.round(last.startTime);
      }).observe({ type: 'largest-contentful-paint', buffered: true });
    } catch {}
  });

  let navError = null;
  try {
    await page.goto(url, { waitUntil: 'networkidle', timeout: 45000 });
    await page.evaluate(() => document.fonts?.ready);
    await page.waitForTimeout(800);
  } catch (e) {
    navError = String(e.message || e);
    errors.push(`navigation: ${navError}`);
  }

  let data = {};
  if (!navError) {
    data = await page.evaluate(() => {
      const visible = el => {
        const cs = getComputedStyle(el);
        const r = el.getBoundingClientRect();
        return cs.display !== 'none' && cs.visibility !== 'hidden' && r.width > 0 && r.height > 0 && !el.closest('[aria-hidden="true"]');
      };
      const nameOf = el => {
        const aria = el.getAttribute('aria-label');
        if (aria && aria.trim()) return aria.trim();
        const labelledby = el.getAttribute('aria-labelledby');
        if (labelledby) {
          const t = labelledby.split(/\s+/).map(id => document.getElementById(id)?.textContent || '').join(' ').trim();
          if (t) return t;
        }
        if (el.getAttribute('title')?.trim()) return el.getAttribute('title').trim();
        if (el.tagName === 'INPUT') {
          const id = el.id;
          const lbl = id ? document.querySelector(`label[for="${CSS.escape(id)}"]`) : null;
          if (lbl?.textContent.trim()) return lbl.textContent.trim();
          if (el.closest('label')?.textContent.trim()) return el.closest('label').textContent.trim();
          if (['submit', 'button', 'reset'].includes(el.type)) return el.value || el.type;
        }
        const text = (el.innerText || el.textContent || '').trim();
        return text;
      };
      const ids = [...document.querySelectorAll('[id]')].map(e => e.id);
      const dupIds = [...new Set(ids.filter((x, i) => ids.indexOf(x) !== i))];
      const imgs = [...document.images];
      const visibleButtons = [...document.querySelectorAll('button, [role="button"], a[href], input:not([type="hidden"]), select, textarea')].filter(visible);
      const unnamed = [...document.querySelectorAll('button, a[href], [role="button"]')].filter(el => !nameOf(el));
      const unlabeled = [...document.querySelectorAll('input:not([type="hidden"]):not([type="submit"]):not([type="button"]):not([type="reset"]), select, textarea')].filter(el => !nameOf(el));
      const emptyLinks = [...document.querySelectorAll('a[href]')].filter(el => {
        const href = el.getAttribute('href') || '';
        return !nameOf(el) && href !== '#';
      });
      const symbols = new Set([...document.querySelectorAll('symbol[id]')].map(s => s.id));
      const badUse = [...document.querySelectorAll('use')].map(u => u.getAttribute('href') || u.getAttribute('xlink:href') || '').filter(h => h.startsWith('#') && !symbols.has(h.slice(1)));
      const smallTargets = visibleButtons.filter(el => {
        const cs = getComputedStyle(el);
        if (el.tagName === 'A' && cs.display === 'inline') return false;
        const r = el.getBoundingClientRect();
        return r.width < 24 || r.height < 24;
      }).slice(0, 8).map(el => { const r = el.getBoundingClientRect(); return `${el.tagName.toLowerCase()} ${Math.round(r.width)}x${Math.round(r.height)} "${nameOf(el).slice(0, 24)}"`; });
      const activeAnimations = [...document.querySelectorAll('*')].map(el => {
        const cs = getComputedStyle(el);
        const dur = parseFloat(cs.animationDuration) || 0;
        return { el, name: cs.animationName, dur };
      }).filter(x => x.name !== 'none' && x.dur > 0.05).slice(0, 8).map(x => `${x.el.tagName.toLowerCase()}.${String(x.el.className || '').split(' ')[0]} ${x.name} ${x.dur}s`);
      const nav = performance.getEntriesByType('navigation')[0];
      const paint = Object.fromEntries(performance.getEntriesByType('paint').map(p => [p.name, Math.round(p.startTime)]));
      return {
        title: document.title || '',
        lang: document.documentElement.lang || '',
        description: document.querySelector('meta[name="description"]')?.content || '',
        h1Count: [...document.querySelectorAll('h1')].filter(visible).length,
        scrollWidth: document.documentElement.scrollWidth,
        innerWidth: window.innerWidth,
        dupIds,
        imgs: { total: imgs.length, missingAlt: imgs.filter(i => !i.hasAttribute('alt')).map(i => i.currentSrc || i.src).slice(0, 6), broken: imgs.filter(i => i.complete && i.naturalWidth === 0).map(i => i.currentSrc || i.src).slice(0, 6) },
        unnamedCount: unnamed.length, unnamed: unnamed.slice(0, 6).map(el => `${el.tagName.toLowerCase()}: ${(el.getAttribute('class') || '').slice(0, 32)}`),
        unlabeledCount: unlabeled.length, unlabeled: unlabeled.slice(0, 6).map(el => `${el.tagName.toLowerCase()}#${el.id || '?'}`),
        emptyLinksCount: emptyLinks.length,
        badUse: badUse.slice(0, 6),
        smallTargets,
        activeAnimations,
        ttfb: nav ? Math.round(nav.responseStart) : null,
        dcl: nav ? Math.round(nav.domContentLoadedEventEnd) : null,
        fcp: paint['first-contentful-paint'] ?? null,
        lcp: window.__lcp || null,
      };
    });
  }

  if (outDir && !navError) {
    try { await page.screenshot({ path: path.join(outDir, `audit-${vp.name}.png`), fullPage }); } catch {}
  }

  const overflow = !!data.scrollWidth && data.scrollWidth > data.innerWidth + 1;
  const failures = [];
  if (navError) failures.push(`navigation failed: ${navError}`);
  for (const e of errors) failures.push(e);
  if (overflow) failures.push(`horizontal overflow: ${data.scrollWidth}px > ${data.innerWidth}px`);
  if (data.dupIds?.length) failures.push(`duplicate ids: ${data.dupIds.join(', ')}`);
  if (data.imgs?.missingAlt?.length) failures.push(`${data.imgs.missingAlt.length} image(s) missing alt`);
  if (data.imgs?.broken?.length) failures.push(`broken images: ${data.imgs.broken.join(', ')}`);
  if (data.unnamedCount) failures.push(`${data.unnamedCount} control(s) without accessible name`);
  if (data.unlabeledCount) failures.push(`${data.unlabeledCount} form field(s) without label`);
  if (data.badUse?.length) failures.push(`svg use missing target: ${data.badUse.join(', ')}`);
  if (!data.lang) failures.push('html lang missing');
  if (!data.title) failures.push('title missing');
  if (vp.name === 'reduced' && data.activeAnimations?.length) failures.push(`reduced-motion has ${data.activeAnimations.length} animation(s) >50ms`);

  const warnings = [];
  if (!data.description) warnings.push('meta description missing');
  if (data.h1Count !== 1) warnings.push(`visible h1 count is ${data.h1Count} (expected 1)`);
  if (data.emptyLinksCount) warnings.push(`${data.emptyLinksCount} link(s) with no accessible name`);
  if (data.smallTargets?.length) warnings.push(`small targets (<24px): ${data.smallTargets.join('; ')}`);

  const result = { viewport: vp.name, width: vp.viewport.width, height: vp.viewport.height, errors, externalRequests: [...new Set(requests)].slice(0, 10), failures, warnings, data };
  report.results.push(result);
  report.failures.push(...failures.map(f => `[${vp.name}] ${f}`));
  report.warnings.push(...warnings.map(w => `[${vp.name}] ${w}`));
  await ctx.close();
}
await browser.close();
report.summary = { passed: report.failures.length === 0, failures: report.failures.length, warnings: report.warnings.length };

if (jsonOut) {
  console.log(JSON.stringify(report, null, 2));
} else {
  console.log(`UI audit: ${url}`);
  for (const r of report.results) {
    console.log(`\n[${r.viewport}] ${r.width}x${r.height}  TTFB=${r.data.ttfb ?? '?'}ms FCP=${r.data.fcp ?? '?'}ms LCP=${r.data.lcp ?? '?'}ms`);
    if (r.failures.length) r.failures.forEach(f => console.log(`  FAIL ${f}`));
    if (r.warnings.length) r.warnings.forEach(w => console.log(`  WARN ${w}`));
    if (r.externalRequests.length) console.log(`  external: ${r.externalRequests.join(', ')}`);
    if (!r.failures.length && !r.warnings.length) console.log('  PASS');
  }
  console.log(`\nSummary: ${report.summary.passed ? 'PASS' : 'FAIL'} (${report.failures.length} failures, ${report.warnings.length} warnings)`);
}
process.exit(report.failures.length ? 1 : 0);
