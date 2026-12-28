#!/usr/bin/env node
/**
 * ui-ux-pro · responsive + reduced-motion screenshot matrix
 *
 * Usage:
 *   node scripts/screenshot-matrix.mjs <url> [--out <dir>] [--full]
 *
 * Requires Playwright:
 *   npm i -D playwright && npx playwright install chromium
 *
 * Captures 1440/1280/768/390/320 plus reduced-motion and reports horizontal
 * overflow or console errors per viewport. Exits 1 on overflow/errors.
 */
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';

const args = process.argv.slice(2);
const url = args.find(a => !a.startsWith('--'));
const outIdx = args.indexOf('--out');
const outDir = outIdx >= 0 ? args[outIdx + 1] : 'ui-ux-shots';
const fullPage = args.includes('--full');
if (!url || args.includes('--help')) {
  console.log('Usage: node scripts/screenshot-matrix.mjs <url> [--out <dir>] [--full]');
  process.exit(url ? 0 : 2);
}
fs.mkdirSync(outDir, { recursive: true });

let chromium;
try {
  ({ chromium } = await import('playwright'));
} catch {
  try {
    const requireFromCwd = createRequire(path.join(process.cwd(), 'package.json'));
    ({ chromium } = requireFromCwd('playwright'));
  } catch {
    console.error('Playwright is required. Install it:\n  npm i -D playwright && npx playwright install chromium');
    process.exit(2);
  }
}

const MATRIX = [
  { name: 'desktop-1440', viewport: { width: 1440, height: 900 } },
  { name: 'laptop-1280', viewport: { width: 1280, height: 800 } },
  { name: 'tablet-768', viewport: { width: 768, height: 1024 } },
  { name: 'mobile-390', viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true },
  { name: 'small-320', viewport: { width: 320, height: 640 }, isMobile: true, hasTouch: true },
  { name: 'reduced-motion', viewport: { width: 1280, height: 800 }, reducedMotion: 'reduce' },
];

const browser = await chromium.launch();
const results = [];
for (const item of MATRIX) {
  const ctx = await browser.newContext({ ...item });
  const page = await ctx.newPage();
  const errors = [];
  page.on('pageerror', e => errors.push(e.message));
  page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  try {
    await page.goto(url, { waitUntil: 'networkidle', timeout: 45000 });
    await page.evaluate(() => document.fonts?.ready);
    await page.waitForTimeout(500);
    const metrics = await page.evaluate(() => ({
      scrollWidth: document.documentElement.scrollWidth,
      innerWidth: innerWidth,
      scrollHeight: document.documentElement.scrollHeight,
      title: document.title,
    }));
    const file = path.join(outDir, `${item.name}.png`);
    await page.screenshot({ path: file, fullPage });
    const overflow = metrics.scrollWidth > metrics.innerWidth + 1;
    results.push({ name: item.name, file, overflow, errors, ...metrics });
  } catch (e) {
    results.push({ name: item.name, error: String(e.message || e), errors });
  }
  await ctx.close();
}
await browser.close();

let failed = false;
for (const r of results) {
  if (r.error || r.overflow || r.errors?.length) failed = true;
  const status = (r.error || r.overflow || r.errors?.length) ? 'FAIL' : 'PASS';
  console.log(`${status} ${r.name}  ${r.innerWidth ?? '?'}w  scrollW=${r.scrollWidth ?? '?'}  pageH=${r.scrollHeight ?? '?'}  -> ${r.file || ''}`);
  if (r.overflow) console.log(`  overflow: ${r.scrollWidth}px > ${r.innerWidth}px`);
  if (r.error) console.log(`  error: ${r.error}`);
  if (r.errors?.length) r.errors.forEach(e => console.log(`  console: ${e}`));
}
console.log(`\nShots in ${path.resolve(outDir)} · ${failed ? 'FAIL' : 'PASS'}`);
process.exit(failed ? 1 : 0);
