---

name: qa-automation
description: Full QA and audit automation for UI and web products — lint, typecheck, unit/integration/E2E tests, Playwright width matrix, keyboard and focus tests, accessibility/axe, contrast, reduced-motion, visual regression, Lighthouse/Core Web Vitals, console/network error gates and audit reports. Use on every build before declaring anything done or production ready. TRIGGER ON - qa, quality assurance, test automation, e2e, playwright, cypress, axe, accessibility test, lighthouse, core web vitals, visual regression, smoke test, test matrix, audit report, ship check, quality gate.
---

# QA Automation

Automated checks are the floor; manual keyboard and screen-reader checks are still required.

## 1. Test layers

| Layer | Covers | Gate |
|---|---|---|
| Unit | pure logic, utilities, token/contrast math | all pass |
| Component/integration | states, validation, dialogs, error/empty/loading | all pass |
| E2E | primary user journeys, auth, checkout/forms | all pass |
| Visual | key screenshots at 1440/768/390 | no unintended diff |
| Accessibility | axe/smoke + keyboard journey + focus return | 0 critical/serious blockers |
| Responsive | 320/390/768/1280/1440, 200% zoom | no horizontal overflow/clipping |
| Performance | Lighthouse or PerformanceObserver budgets | LCP <2.5s, INP <200ms, CLS <0.1 |
| Content | placeholder/lorem/dead links/broken images | zero |

## 2. Playwright matrix

- Run on Chromium at minimum; add Firefox/WebKit where the product targets them.
- Viewports: 1440×900, 1280×800, 768×1024, 390×844, 320×640; reduced-motion context too.
- Check: console errors, page errors, failed requests/4xx-5xx, horizontal overflow, broken images, missing alt/labels/names, duplicate IDs, small touch targets, focus-visible, dialogs focus trap/Escape/return, layout clipping.
- Capture screenshots and save alongside the report.
- Run against the production build or live URL — not only dev server.

## 3. Accessibility checks

- Automated: axe-core or equivalent; zero critical/serious.
- Manual: keyboard-only primary flow, skip link, focus order, dialogs, form errors, screen-reader smoke, 200% zoom, 320px reflow, reduced motion/transparency, forced colors, contrast on all states including glass/overlays.
- Mark incomplete manual items `NOT VERIFIED` and say exactly what a human must test.

## 4. Performance checks

- Lighthouse mobile on production build when available; fallback to Playwright navigation timing + PerformanceObserver for LCP/CLS/FCP.
- Budgets: LCP <2.5s, INP <200ms, CLS <0.1.
- Check hero image preload/eager, lazy below-fold with sizes, no base64 image bloat, self-hosted/subset fonts, no blocking third-party scripts, no scroll loop layout reads, loops paused hidden/offscreen, reduced-motion fallback.
- Optional 4× CPU throttle scroll smoke.

## 5. Security and content gates

- Delegate to `security-audit`; QA report includes its verdict.
- Completeness scan: no TODO/FIXME/lorem/placeholder brand/fake testimonial/href="#"; no dead primary links.
- Verify demo/pricing/disclaimer accuracy.

## 6. Test automation patterns

- Test user-visible behavior, not implementation internals.
- Deterministic data/fixtures; no reliance on live third-party state.
- Stable selectors: role/label or data-testid; never brittle nth-child chains.
- Clean up temp files; use throwaway HOME/profile for installer tests.
- Fail CI on unexpected console errors and unhandled rejections.
- Keep tests fast: parallel workers, smoke suite on every PR, full matrix on main/release.

## 7. Output / evidence

Use `ui-ux-pro` scripts (`audit.mjs`, `screenshot-matrix.mjs`, `contrast.py`) and `scripts/production-gate.py` to produce:

- `audit-report.md` and `audit-report.json`
- screenshots at the tested widths
- per-gate status: `PASS` / `FAIL` / `NOT VERIFIED`
- exact commands and tool versions used

No-ship conditions: any failed test, critical accessibility finding, overflow, console error, broken flow, or missing evidence. Do not hide skipped or unavailable checks; list them under `Left / Not verified`.
