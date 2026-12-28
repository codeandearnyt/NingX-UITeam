# Performance as UX

Speed is part of the interface. A slow reveal, blocked font or janky scroll is a design failure.

## 1. Budgets

| Metric | Mobile target |
|---|---:|
| Largest Contentful Paint (LCP) | < 2.5s |
| Interaction to Next Paint (INP) | < 200ms |
| Cumulative Layout Shift (CLS) | < 0.1 |
| Time to First Byte (TTFB) | < 0.8s ideal |
| Total blocking time | < 200ms |

Also set project budgets for initial HTML, CSS, JS, fonts and images; enforce in CI when possible. Measure field data (RUM) plus lab data (Lighthouse, Playwright, PerformanceObserver).

## 2. Images and media

- Hero/LCP image: preload when it is the largest above-fold element; `fetchpriority="high"`, eager loading, correctly sized responsive source.
- Below-fold images: `loading="lazy"`, `decoding="async"`, explicit `width`/`height` (or aspect-ratio) to prevent CLS.
- Serve WebP/AVIF; keep alpha transparency instead of baking black backgrounds.
- Use `srcset`/`sizes` so mobile does not download desktop-sized assets.
- Never ship base64 image blobs in HTML/JS/CSS: they bloat parse, block caching and prevent lazy loading.
- Deduplicate repeated images; cache with content-hashed filenames and long max-age.
- Alt text for informative images; background videos have poster + reduced-motion fallback.

## 3. Fonts

- Self-host WOFF2; subset to used scripts/characters.
- Preload only critical faces (typically display/body used above the fold); don't preload everything.
- `font-display: swap` plus tuned fallback metrics (`size-adjust`, `ascent-override`, `descent-override`) to reduce CLS.
- Variable font = one file for multiple weights where the family supports it.
- Avoid external font providers that add third-party connections/render blocking; check license terms.
- LCP text should not wait on non-critical fonts; fallback must be readable and close in metrics.

## 4. JavaScript and CSS

- Keep initial JS lean; code-split route/feature modules; defer non-critical scripts.
- Avoid hydration of static marketing sections when the stack allows server rendering.
- Remove unused CSS/JS, dead routes and abandoned experiments.
- Prefer CSS for hover/reveal/simple transitions; use JS only where state requires.
- Avoid layout thrash: batch DOM reads before writes; don't query layout inside scroll/pointer loops.
- Long tasks >50ms need splitting or deferral; measure INP on interactions, not only load.

## 5. Animation performance

- Animate transform/opacity; no per-frame layout or paint-heavy properties.
- Avoid blur/backdrop-filter on scrolling cards, sticky navs, large lists; if used, crossfade static layers instead of animating radius.
- Pause rAF/loops when tab hidden or element offscreen.
- Use `content-visibility: auto` with `contain-intrinsic-size` for long below-fold sections where safe.
- Limit compositor layers; don't blanket `will-change`.
- Test with 4x CPU throttle and mobile viewport; a 60fps desktop reading is not proof for low-end phones.

## 6. Delivery and caching

- Compress HTML/CSS/JS (Brotli/gzip); serve over HTTP/2+.
- Hashed static assets: `Cache-Control: public, max-age=31536000, immutable`.
- HTML: short cache with revalidation (`max-age=0, must-revalidate`) so updates appear.
- CDN edge caching for static sites; verify live TTFB.
- Avoid render-blocking third-party scripts; load analytics/chat after interaction/idle if truly needed.

## 7. Production handoff checks (adjacent, not core design)

- Security headers: CSP, HSTS, X-Content-Type-Options, Referrer-Policy, X-Frame-Options, Permissions-Policy.
- CORS: explicit origins; no wildcard with credentials.
- Secrets: no API keys in client code, HTML, source maps or git; `.env*`, tokens and keys ignored by git/deploy.
- Debug mode/verbose errors off in production; source maps private or omitted.
- Remove unused dependencies/routes/test endpoints; run dependency audit.
- Check `.env`, `.git`, backup and config exposure returns 404/403.

## 8. Measuring

- Lab: Lighthouse mobile (production build), Playwright navigation timing + PerformanceObserver for LCP/CLS, CDP CPU throttling.
- Field: real-user LCP, INP and CLS by template/device.
- Observability: measure TTFB, error rate, asset 404s and JS exceptions; don't ship console errors.
- After deployment, re-check warm + cold load; verify compressed HTML size and cache headers live.

## 9. Anti-patterns

- 2MB single HTML with inline images; dozens of base64 assets.
- Unoptimized PNG/JPEG product photos shipped at 4x display size.
- Google Fonts `<link>` + multiple heavy weights loaded in production.
- Hero dependent on JavaScript fetch with no placeholder; blank first paint.
- Animating blur/box-shadow/width on scroll; scroll listeners doing layout reads.
- Carousels/tickers running offscreen or while tab hidden.
- Header sends `no-store` for immutable assets, or immutable cache for `index.html`.
- Shipping secrets/source maps/config files to public hosting.

## 10. Checklist

- [ ] LCP/INP/CLS targets defined and measured.
- [ ] Hero image preloaded/eager; below-fold images lazy with dimensions.
- [ ] No base64 image bloat; 13 unique assets not 29 duplicates.
- [ ] Fonts self-hosted, subset, critical preload only, fallback metrics.
- [ ] Initial JS/CSS budget respected; non-critical scripts deferred.
- [ ] Animation is compositor-only and pauses offscreen/hidden.
- [ ] Tested at 4x CPU throttle + mobile viewport.
- [ ] Compressed + cached correctly; live TTFB checked.
- [ ] Zero console errors/broken requests.
- [ ] Security headers and secret-file exposure checked before shipping.
