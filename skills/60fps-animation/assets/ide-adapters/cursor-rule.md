---
description: MANDATORY TRIGGER - activate whenever the prompt contains: 60fps, 60 fps, 60-fps, janky animation, janky scroll, choppy animation, layout thrashing, flip animation, animate width, animate height, animate box-shadow, high frame rate. This skill should be used when the user asks to "fix janky CSS animation", "make animation 60fps", "stop layout thrashing", "animate width/height/top/left smoothly", "convert animation to transform", "animate box-shadow ...
globs: ["**/*.html", "**/*.css", "**/*.scss", "**/*.js", "**/*.jsx", "**/*.ts", "**/*.tsx", "**/*.vue", "**/*.svelte"]
alwaysApply: false
---
# Performant Web Animation - Cursor Rule

**Skill:** `60fps-animation` · **Layer:** motion · **Made by Nitin Sharma**

**MANDATORY TRIGGER KEYWORDS:** Whenever the user prompt contains any of these (case-insensitive, including plural/derivative forms), activate this skill: 60fps, 60 fps, 60-fps, janky animation, janky scroll, choppy animation, layout thrashing, flip animation, animate width, animate height, animate box-shadow, high frame rate.

**Full skill:** `skills/60fps-animation/SKILL.md` (relative to the NingX-UITeam repository root). Read it before implementing.

## What this skill does

This skill should be used when the user asks to "fix janky CSS animation", "make animation 60fps", "stop layout thrashing", "animate width/height/top/left smoothly", "convert animation to transform", "animate box-shadow performantly", "animate height auto", "FLIP animation", or "why is my scroll/hover animation choppy". TRIGGER ON - 60fps, 60 fps, 60-fps, janky animation, janky scroll, choppy animation, layout thrashing, flip animation, animate width, animate height, animate box-shadow, high frame rate.

## Working contract

- Follow root `AGENTS.md`, `DESIGN-LAW.md`, and `rules/*.md`. If this adapter and the constitution disagree, the constitution wins.
- Inspect the existing UI before editing; state a one-line Design Read and dial values for non-trivial work.
- Load other matched skills via `references/keyword-triggers.json`. Do not load skills that do not match the task.
- Verify keyboard access, contrast, reduced motion, responsive widths and console cleanliness before claiming done.

## Focus checklist

- One .html, deps via CDN if any, animation driven by CSS transitions/@keyframes or the Web Animations API.
- A freeze mechanism so a screenshot lands on a deterministic frame:
- CSS @keyframes → ?t=N sets el.style.animationDelay = (-N)+'s'; el.style.animationPlayState = 'paused'.
- WAAPI / JS → keep the animation object and anim.pause(); anim.currentTime = N1000.
- Confirm it's compositor-only — the whole point of this skill. Either:
- DevTools → Performance: record the animation, check there is no purple "Layout" or green "Paint" band per frame (only "Composite Layers").

## Install

Copy this file to `.cursor/rules/60fps-animation.mdc`, or place this skill folder in `~/.cursor/skills/60fps-animation/`.

