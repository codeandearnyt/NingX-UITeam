---
description: MANDATORY TRIGGER - activate whenever the prompt contains: prefers-reduced-motion, prefers reduced motion, reduced motion, accessible animation, motion sickness, vestibular, reduce motion, wcag 2.3.3. This skill should be used when the user asks to "respect prefers-reduced-motion", "honor reduced motion", "make my animations accessible", "fix vestibular / motion-sickness issues", "add a useReducedMotion hook", "gate G...
globs: ["**/*.html", "**/*.css", "**/*.scss", "**/*.js", "**/*.jsx", "**/*.ts", "**/*.tsx", "**/*.vue", "**/*.svelte"]
alwaysApply: false
---
# Accessible Animation (Reduced Motion, Tiered) - Cursor Rule

**Skill:** `accessible-animation` · **Layer:** motion · **Made by Nitin Sharma**

**MANDATORY TRIGGER KEYWORDS:** Whenever the user prompt contains any of these (case-insensitive, including plural/derivative forms), activate this skill: prefers-reduced-motion, prefers reduced motion, reduced motion, accessible animation, motion sickness, vestibular, reduce motion, wcag 2.3.3.

**Full skill:** `skills/accessible-animation/SKILL.md` (relative to the NingX-UITeam repository root). Read it before implementing.

## What this skill does

This skill should be used when the user asks to "respect prefers-reduced-motion", "honor reduced motion", "make my animations accessible", "fix vestibular / motion-sickness issues", "add a useReducedMotion hook", "gate GSAP / Framer Motion / Lenis for reduced motion", or "meet WCAG 2.3.3 / C39". Provides tiered (not all-or-nothing) reduced-motion patterns in CSS and JS. TRIGGER ON - prefers-reduced-motion, prefers reduced motion, reduced motion, accessible animation, motion sickness, vestibular, reduce motion, wcag 2.3.3.

## Working contract

- Follow root `AGENTS.md`, `DESIGN-LAW.md`, and `rules/*.md`. If this adapter and the constitution disagree, the constitution wins.
- Inspect the existing UI before editing; state a one-line Design Read and dial values for non-trivial work.
- Load other matched skills via `references/keyword-triggers.json`. Do not load skills that do not match the task.
- Verify keyboard access, contrast, reduced motion, responsive widths and console cleanliness before claiming done.

## Focus checklist

- 2.3.3 Animation from Interactions (AAA). Motion triggered by interaction (scroll, hover) must be disable-able unless essential. Honoring prefers-reduced-motion is the standard technique.
- C39 (CSS technique). Use the prefers-reduced-motion query to prevent motion. This is the named sufficient technique.
- 2.2.2 Pause, Stop, Hide (A). Any auto-playing motion lasting >5s must offer pause/stop. Auto-carousels and marquees fail this regardless of the media query — give a control too.
- One .html file with the full motion AND its tiered reduced-motion overrides (CSS query + matchMedia/gsap.matchMedia() for JS-driven motion).
- A seek harness to freeze a frame, plus a way to force the reduced-motion code path for screenshots.
- Opens standalone — no console errors, CDN (if any) loads.

## Install

Copy this file to `.cursor/rules/accessible-animation.mdc`, or place this skill folder in `~/.cursor/skills/accessible-animation/`.

