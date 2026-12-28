# Performance as UX

**Made by Nitin Sharma** · Always loaded.

## Budgets (mobile)
- LCP < 2.5s · INP < 200ms · CLS < 0.1
- Set project budgets for HTML, CSS, JS, fonts, images; enforce in CI where possible.

## Images
- Hero/LCP image: preload, `fetchpriority="high"`, eager, responsive source.
- Below-fold: `loading="lazy"`, `decoding="async"`, explicit width/height or aspect-ratio.
- WebP/AVIF with alpha; responsive `srcset`/`sizes`; dedupe assets; long cache with hashed names.
- Never ship base64 image blobs in HTML/JS/CSS.

## Fonts
- Self-host WOFF2, subset, preload only critical faces, `font-display: swap`, fallback metrics.
- Variable font for multiple weights where supported; no render-blocking external font links.
- LCP text must remain readable with fallback.

## JS/CSS
- Keep initial JS lean; split/defer non-critical; remove unused code/deps.
- Avoid layout thrash; batch reads before writes; no layout reads in scroll/pointer loops.
- No per-frame layout/blur/shadow animation; pause loops hidden/offscreen.
- Prefer CSS for hover/reveal; JS only for state/behavior.

## Delivery
- Brotli/gzip; HTTP/2+; hashed assets `max-age=31536000, immutable`; HTML revalidate; CDN edge caching.
- Verify live TTFB, compressed HTML size and headers after deploy.
- Test 4x CPU throttle + mobile viewport; zero console errors/broken requests.

## Production handoff
- Security headers: CSP, HSTS, nosniff, Referrer-Policy, X-Frame-Options, Permissions-Policy.
- No debug mode/stack traces/source maps public secrets.
- Remove test endpoints/unused routes; audit dependencies.

## Checks
- [ ] LCP/INP/CLS budget defined and measured.
- [ ] Hero preload; lazy images with dimensions; no base64 bloat.
- [ ] Fonts self-hosted/subset/preload critical only.
- [ ] JS/CSS budgets respected; no scroll layout reads.
- [ ] 4x CPU mobile test; zero console errors.
- [ ] Compression/cache/security headers verified live.
