---
description: MANDATORY TRIGGER - activate whenever the prompt contains: svg animation, animate svg, stroke-dashoffset, draw-on, path morph, motion path, animated icon, svg line. This skill should be used when the user asks to "animate an SVG", "make a line draw itself on", "do a stroke draw-on / signature animation", "morph one shape into another", "move an element along a path", "animate an ico...
globs: ["**/*.html", "**/*.css", "**/*.scss", "**/*.js", "**/*.jsx", "**/*.ts", "**/*.tsx", "**/*.vue", "**/*.svelte"]
alwaysApply: false
---
# SVG Animation - Cursor Rule

**Skill:** `svg-animation` · **Layer:** visual · **Made by Nitin Sharma**

**MANDATORY TRIGGER KEYWORDS:** Whenever the user prompt contains any of these (case-insensitive, including plural/derivative forms), activate this skill: svg animation, animate svg, stroke-dashoffset, draw-on, path morph, motion path, animated icon, svg line.

**Full skill:** `skills/svg-animation/SKILL.md` (relative to the NingX-UITeam repository root). Read it before implementing.

## What this skill does

This skill should be used when the user asks to "animate an SVG", "make a line draw itself on", "do a stroke draw-on / signature animation", "morph one shape into another", "move an element along a path", "animate an icon/logo", or "animate an SVG gradient or filter". Covers stroke-dashoffset draw-on, path morphing, motion-along-path, and animated icons/gradients/filters via CSS, SMIL, and GSAP. TRIGGER ON - svg animation, animate svg, stroke-dashoffset, draw-on, path morph, motion path, animated icon, svg line.

## Working contract

- Follow root `AGENTS.md`, `DESIGN-LAW.md`, and `rules/*.md`. If this adapter and the constitution disagree, the constitution wins.
- Inspect the existing UI before editing; state a one-line Design Read and dial values for non-trivial work.
- Load other matched skills via `references/keyword-triggers.json`. Do not load skills that do not match the task.
- Verify keyboard access, contrast, reduced motion, responsive widths and console cleanliness before claiming done.

## Focus checklist

- Stroke "draw-on" of icons, illustrations, signatures, maps
- Shape/path morphing and animated icon state changes (menu ↔ close, play ↔ pause)
- Moving an element along a path (motion path)
- Animated gradients, filters (glow, displacement), and animated logos
- JS (most reliable): const len = path.getTotalLength(); path.style.setProperty("--len", len);
- No-JS trick: set pathLength="1" on the <path>, then stroke-dasharray: 1; stroke-dashoffset: 1; and animate to 0. This normalizes any path to a 0–1 length so no measurement is needed.

## Install

Copy this file to `.cursor/rules/svg-animation.mdc`, or place this skill folder in `~/.cursor/skills/svg-animation/`.

