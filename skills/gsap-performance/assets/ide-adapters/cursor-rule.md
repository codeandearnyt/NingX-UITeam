---
description: MANDATORY TRIGGER - activate whenever the prompt contains: gsap performance, gsap jank, gsap scroll performance, gsap lag, gsap will-change. Official GSAP skill for performance — prefer transforms, avoid layout thrashing, will-change, batching. Use when optimizing GSAP animations, reducing jank, or when the user asks about animation performance, FPS, or smoot...
globs: ["**/*.html", "**/*.css", "**/*.scss", "**/*.js", "**/*.jsx", "**/*.ts", "**/*.tsx", "**/*.vue", "**/*.svelte"]
alwaysApply: false
---
# GSAP Performance - Cursor Rule

**Skill:** `gsap-performance` · **Layer:** gsap · **Made by Nitin Sharma**

**MANDATORY TRIGGER KEYWORDS:** Whenever the user prompt contains any of these (case-insensitive, including plural/derivative forms), activate this skill: gsap performance, gsap jank, gsap scroll performance, gsap lag, gsap will-change.

**Full skill:** `skills/gsap-performance/SKILL.md` (relative to the NingX-UITeam repository root). Read it before implementing.

## What this skill does

Official GSAP skill for performance — prefer transforms, avoid layout thrashing, will-change, batching. Use when optimizing GSAP animations, reducing jank, or when the user asks about animation performance, FPS, or smooth 60fps. TRIGGER ON - gsap performance, gsap jank, gsap scroll performance, gsap lag, gsap will-change.

## Working contract

- Follow root `AGENTS.md`, `DESIGN-LAW.md`, and `rules/*.md`. If this adapter and the constitution disagree, the constitution wins.
- Inspect the existing UI before editing; state a one-line Design Read and dial values for non-trivial work.
- Load other matched skills via `references/keyword-triggers.json`. Do not load skills that do not match the task.
- Verify keyboard access, contrast, reduced motion, responsive widths and console cleanliness before claiming done.

## Focus checklist

- ✅ Prefer: x, y, scale, rotation, opacity.
- ❌ Avoid when possible: width, height, top, left, margin, padding (they trigger layout and can cause jank).
- Use stagger instead of many separate tweens with manual delays when the animation is the same; it’s more efficient.
- For long lists, consider virtualization or animating only visible items; avoid creating hundreds of simultaneous tweens if it causes jank.
- Reuse timelines where possible; avoid creating new timelines every frame.
- pin: true promotes the pinned element; pin only what’s needed.

## Install

Copy this file to `.cursor/rules/gsap-performance.mdc`, or place this skill folder in `~/.cursor/skills/gsap-performance/`.

