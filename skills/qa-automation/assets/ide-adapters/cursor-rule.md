---
description: MANDATORY TRIGGER - activate whenever the prompt contains: qa, quality assurance, test automation, e2e, playwright, cypress, axe, accessibility test, lighthouse, core web vitals, visual regression, smoke test, test matrix, audit report. Full QA and audit automation for UI and web products — lint, typecheck, unit/integration/E2E tests, Playwright width matrix, keyboard and focus tests, accessibility/axe, contrast, reduced-motion, visual regression, Light...
globs: ["**/*.html", "**/*.css", "**/*.scss", "**/*.js", "**/*.jsx", "**/*.ts", "**/*.tsx", "**/*.vue", "**/*.svelte"]
alwaysApply: false
---
# QA Automation - Cursor Rule

**Skill:** `qa-automation` · **Layer:** quality · **Made by Nitin Sharma**

**MANDATORY TRIGGER KEYWORDS:** Whenever the user prompt contains any of these (case-insensitive, including plural/derivative forms), activate this skill: qa, quality assurance, test automation, e2e, playwright, cypress, axe, accessibility test, lighthouse, core web vitals, visual regression, smoke test, test matrix, audit report.

**Full skill:** `skills/qa-automation/SKILL.md` (relative to the NingX-UITeam repository root). Read it before implementing.

## What this skill does

Full QA and audit automation for UI and web products — lint, typecheck, unit/integration/E2E tests, Playwright width matrix, keyboard and focus tests, accessibility/axe, contrast, reduced-motion, visual regression, Lighthouse/Core Web Vitals, console/network error gates and audit reports. Use on every build before declaring anything done or production ready. TRIGGER ON - qa, quality assurance, test automation, e2e, playwright, cypress, axe, accessibility test, lighthouse, core web vitals, visual regression, smoke test, test matrix, audit report, ship check, quality gate.

## Working contract

- Follow root `AGENTS.md`, `DESIGN-LAW.md`, and `rules/*.md`. If this adapter and the constitution disagree, the constitution wins.
- Inspect the existing UI before editing; state a one-line Design Read and dial values for non-trivial work.
- Load other matched skills via `references/keyword-triggers.json`. Do not load skills that do not match the task.
- Verify keyboard access, contrast, reduced motion, responsive widths and console cleanliness before claiming done.

## Focus checklist

- Run on Chromium at minimum; add Firefox/WebKit where the product targets them.
- Viewports: 1440×900, 1280×800, 768×1024, 390×844, 320×640; reduced-motion context too.
- Capture screenshots and save alongside the report.
- Run against the production build or live URL — not only dev server.
- Automated: axe-core or equivalent; zero critical/serious.
- Mark incomplete manual items NOT VERIFIED and say exactly what a human must test.

## Install

Copy this file to `.cursor/rules/qa-automation.mdc`, or place this skill folder in `~/.cursor/skills/qa-automation/`.

