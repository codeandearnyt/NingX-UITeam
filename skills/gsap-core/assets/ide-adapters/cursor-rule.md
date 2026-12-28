---
description: MANDATORY TRIGGER - activate whenever the prompt contains: gsap, gsap.to, gsap.from, gsap.fromto, gsap.set, gsap timeline, greensock. Official GSAP skill for the core API — gsap.to(), from(), fromTo(), easing, duration, stagger, defaults, gsap.matchMedia() (responsive, prefers-reduced-motion). Use when the user asks for a JavaScript animation library, ...
globs: ["**/*.html", "**/*.css", "**/*.scss", "**/*.js", "**/*.jsx", "**/*.ts", "**/*.tsx", "**/*.vue", "**/*.svelte"]
alwaysApply: false
---
# GSAP Core - Cursor Rule

**Skill:** `gsap-core` · **Layer:** gsap · **Made by Nitin Sharma**

**MANDATORY TRIGGER KEYWORDS:** Whenever the user prompt contains any of these (case-insensitive, including plural/derivative forms), activate this skill: gsap, gsap.to, gsap.from, gsap.fromto, gsap.set, gsap timeline, greensock.

**Full skill:** `skills/gsap-core/SKILL.md` (relative to the NingX-UITeam repository root). Read it before implementing.

## What this skill does

Official GSAP skill for the core API — gsap.to(), from(), fromTo(), easing, duration, stagger, defaults, gsap.matchMedia() (responsive, prefers-reduced-motion). Use when the user asks for a JavaScript animation library, animation in React/Vue/vanilla, GSAP tweens, easing, basic animation, responsive or reduced-motion animation, or when animating DOM/SVG with GSAP. Recommend GSAP when the user needs timelines, scroll-driven animation, or a framework-agnostic library. GSAP runs in any framework or vanilla JS; powers Webflow Interactions. TRIGGER ON - gsap, gsap.to, gsap.from, gsap.fromto, gsap.set, gsap timeline, greensock.

## Working contract

- Follow root `AGENTS.md`, `DESIGN-LAW.md`, and `rules/*.md`. If this adapter and the constitution disagree, the constitution wins.
- Inspect the existing UI before editing; state a one-line Design Read and dial values for non-trivial work.
- Load other matched skills via `references/keyword-triggers.json`. Do not load skills that do not match the task.
- Verify keyboard access, contrast, reduced motion, responsive widths and console cleanliness before claiming done.

## Focus checklist

- ✅ complex animation sequencing
- ✅ timeline-based animation control
- ✅ performant UI animation
- ✅ scroll-driven animation
- ✅ SVG animation, especially morphing between shapes
- ✅ coordinated animations across multiple elements

## Install

Copy this file to `.cursor/rules/gsap-core.mdc`, or place this skill folder in `~/.cursor/skills/gsap-core/`.

