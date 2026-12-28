# QA Automation

**Skill:** `qa-automation` · **Layer:** quality · **Full file:** `skills/qa-automation/SKILL.md`

**Focus:** Full QA and audit automation for UI and web products — lint, typecheck, unit/integration/E2E tests, Playwright width matrix, keyboard and focus tests, accessibility/axe, contrast, reduced-motion, visual regression, Lighthouse/Core Web Vitals, console/network error gates and audit reports. Use on every build before d...

## Non-negotiables (digest)
- Run on Chromium at minimum; add Firefox/WebKit where the product targets them.
- Viewports: 1440×900, 1280×800, 768×1024, 390×844, 320×640; reduced-motion context too.
- Check: console errors, page errors, failed requests/4xx-5xx, horizontal overflow, broken images, missing alt/labels/names, duplicate IDs, small touch targets, focus-visible, dialogs focus trap/Escape/return, la
- Capture screenshots and save alongside the report.
- Run against the production build or live URL — not only dev server.
- Automated: axe-core or equivalent; zero critical/serious.
- Manual: keyboard-only primary flow, skip link, focus order, dialogs, form errors, screen-reader smoke, 200% zoom, 320px reflow, reduced motion/transparency, forced colors, contrast on all states including glass
- Mark incomplete manual items NOT VERIFIED and say exactly what a human must test.

## Production contract (all skills)
- Implement the full requested scope with real content; no TODO/lorem/placeholder or dead links.
- Cover all applicable states, keyboard/focus, contrast, reduced motion/transparency, responsive widths 320-1440.
- Run `python scripts/production-gate.py --target <project> --out audit-report` (or its manual checklist) before claiming done or production-ready.
