---
description: Run the full QA matrix — lint, typecheck, tests, build, responsive widths, keyboard, accessibility, reduced motion, visual checks, performance and console/network errors — and write an evidence report.
argument-hint: <project-dir> [url]
---

# /test-all

1. Load `qa-automation`, `accessibility-lead` rules and `production-readiness`.
2. Run `python scripts/production-gate.py --target <project-dir> [--url <url>] --out audit-report`.
3. For UI projects, also run `skills/ui-ux-pro/scripts/audit.mjs` and `screenshot-matrix.mjs` when Playwright is installed in the target; otherwise mark UI audit `NOT VERIFIED` and list manual steps.
4. Manually verify keyboard-only flow, dialog focus trap/return, 320px reflow, 200% zoom, reduced motion/transparency and forced colors.
5. Report per-gate status (`PASS` / `FAIL` / `NOT VERIFIED`), evidence commands, screenshots/report paths and top blockers. Never claim done while a gate fails.
